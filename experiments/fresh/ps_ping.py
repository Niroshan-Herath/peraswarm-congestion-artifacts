#!/usr/bin/env python3
"""Do the Pis doze between packets? Idle pings, one every 0.5 s, from this host to the three Pis and
the two ESP32 robots, with the Pis' Wi-Fi power saving on, off, then on again (F8c's check).

A client that dozes between pings answers only after it next wakes for the access point's beacon;
an awake one answers in a few ms. The robots (modem sleep off in firmware 1.0.3) are the awake
reference. Power saving is switched with `iw` as in f8.py (run time only, nothing saved), and set
back as found at the end.

    ~/pxenv/bin/python ps_ping.py   (as root in WSL, like f8.py)
"""
import re
import statistics as st
import subprocess
import time

import f8

HOSTS = {"opi14": "192.168.1.14", "opi20": "192.168.1.20", "opi21": "192.168.1.21",
         "robot 0": "192.168.1.22", "robot 2": "192.168.1.23"}
N, GAP = 100, 0.5


def ping_all() -> dict:
    procs = {h: subprocess.Popen(["ping", "-n", "-i", str(GAP), "-c", str(N), "-W", "2", ip],
                                 stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
             for h, ip in HOSTS.items()}
    return {h: [float(x) for x in re.findall(r"time=([\d.]+) ms", p.communicate()[0])] for h, p in procs.items()}


def pct(xs, q):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(q * len(xs)))]


def main():
    ps0 = f8.pi_ps_get()
    print("power saving at the start:", ps0, flush=True)
    try:
        for phase, want in (("A", "on"), ("B", "off"), ("C", "on")):
            f8.pi_ps_set(want)
            time.sleep(3)
            print(f"{time.strftime('%H:%M:%S')} phase {phase}: set {want}, read back {f8.pi_ps_get()}", flush=True)
            for h, xs in ping_all().items():
                if not xs:
                    print(f"  {h:8s} no replies", flush=True)
                    continue
                print(f"  {h:8s} n={len(xs):3d}/{N} median {st.median(xs):6.1f}  mean {st.mean(xs):6.1f}  "
                      f"p90 {pct(xs, .9):6.1f}  p99 {pct(xs, .99):6.1f}  max {max(xs):6.1f} ms  "
                      f"over 20 ms {sum(x > 20 for x in xs) / len(xs):.2f}", flush=True)
    finally:
        f8.pi_ps_set(ps0)
        time.sleep(2)
        print(f"{time.strftime('%H:%M:%S')} set back:", f8.pi_ps_get(), flush=True)


if __name__ == "__main__":
    main()
