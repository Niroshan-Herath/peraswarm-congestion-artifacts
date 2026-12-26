#!/usr/bin/env bash
# Does DSCP EF get small packets ahead of a bulk download on the real Wi-Fi? (paper 2, the F6
# check in paper_aoi_paper_2/PLAN.md: does the laptop's Wi-Fi driver, and the access point,
# serve EF from the WMM voice or video queue?)
#
# Pings two Pis at 20 Hz, unmarked and EF-marked side by side (so both see the same moments),
# first on the quiet network, then while a bulk TCP download runs from this host to a third Pi
# (iperf3, as in E7). Linux answers an echo request with the request's TOS, so both directions
# carry the mark. Nothing is changed on the Pis: opi21 runs a one-off iperf3 server, as in E7.
# Run as root in WSL (mirrored networking: the laptop's Wi-Fi address).
#
#   wmm_check.sh            results in ~/pxfresh/wmm/<time>/
set -euo pipefail

OUT=${PXFRESH:-$HOME/pxfresh}/wmm/$(date +%Y%m%d-%H%M%S)
TARGETS=${TARGETS:-192.168.1.14 192.168.1.20}
BULK_HOST=opi21
BULK_IP=192.168.1.21
N=${N:-600} # pings per stream, 50 ms apart
mkdir -p "$OUT"

pings() { # phase
  local pids=()
  for t in $TARGETS; do
    for tos in 0x00 0xb8; do
      taskset -c 14,15 ping -n -i 0.05 -c "$N" -Q "$tos" -W 2 "$t" > "$OUT/$1-$t-$tos.txt" 2>&1 &
      pids+=($!)
    done
  done
  wait "${pids[@]}" || true
}

echo "quiet network"
pings quiet
echo "bulk download to $BULK_HOST"
ssh -o BatchMode=yes "$BULK_HOST" 'pkill -x iperf3; nohup iperf3 -s -1 >/dev/null 2>&1 & sleep 0.5'
taskset -c 13 iperf3 -c "$BULK_IP" -t $((N / 20 + 15)) -J -i 1 > "$OUT/bulk-iperf3.json" 2> "$OUT/bulk-iperf3.err" &
bulk=$!
sleep 5
pings bulk
wait $bulk || true
ssh -o BatchMode=yes "$BULK_HOST" 'pkill -x iperf3' || true

/root/pxenv/bin/python - "$OUT" <<'PY'
import glob, json, os, re, sys
out = sys.argv[1]
def q(v, p):
    return v[min(len(v) - 1, int(p * (len(v) - 1) + 0.5))] if v else float('nan')
print(f"{'phase':<6} {'target':<14} {'DSCP':<5} {'sent':>5} {'lost':>5} {'p50':>7} {'p90':>7} {'p99':>7} {'max':>7}  (RTT, ms)")
for f in sorted(glob.glob(f'{out}/*-0x*.txt')):
    phase, target, tos = os.path.basename(f)[:-4].split('-')
    text = open(f).read()
    rtt = sorted(float(x) for x in re.findall(r'time=([\d.]+) ms', text))
    sent = re.search(r'(\d+) packets transmitted', text)
    sent = int(sent.group(1)) if sent else 0
    print(f"{phase:<6} {target:<14} {'EF' if tos == '0xb8' else 'none':<5} {sent:>5} {sent - len(rtt):>5} "
          f"{q(rtt, .5):>7.1f} {q(rtt, .9):>7.1f} {q(rtt, .99):>7.1f} {max(rtt, default=float('nan')):>7.1f}")
try:
    d = json.load(open(f'{out}/bulk-iperf3.json'))
    iv = [i['sum']['bits_per_second'] / 1e6 for i in d['intervals']]
    print(f"bulk download: {sum(iv) / len(iv):.1f} Mbit/s mean over {len(iv)} s")
except Exception as e:
    print('bulk download: no summary', e)
PY
echo "results in $OUT"
