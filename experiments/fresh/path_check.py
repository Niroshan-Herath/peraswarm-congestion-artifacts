"""F10's and F14's check: each run's commands left the laptop by the intended adapter (the adapters' byte
counters, second by second during the stream), and every receiver got its commands. The commands are a steady
stream, so the median second tells: a burst of the laptop's other traffic does not count.

    python3 path_check.py <data dir> <adapters_log.ps1's CSV>
Exit 1 if any run fails.
"""
import csv
import json
import statistics
import sys
from pathlib import Path

data, csv_path = Path(sys.argv[1]), sys.argv[2]
series = {}
for row in csv.reader(open(csv_path)):
    if len(row) >= 4 and row[0].isdigit():
        series.setdefault(row[1], []).append((int(row[0]) / 1000, int(row[3])))


def rate(name, t0, t1):
    """Bytes sent in the median second of the samples inside [t0, t1]."""
    s = [x for x in series.get(name, []) if t0 <= x[0] <= t1]
    v = [(b[1] - a[1]) / (b[0] - a[0]) for a, b in zip(s, s[1:]) if b[0] > a[0]]
    return statistics.median(v) if v else None


results = {}
for line in (data / "results.jsonl").read_text().splitlines():
    if line.strip():
        r = json.loads(line)
        if "error" not in r:
            results[r["id"]] = r
bad = 0
for rid in sorted(results):
    run = json.loads((data / "runs" / rid / "run.json").read_text())
    t0, t1 = run["wall"]
    wifi, eth = rate("Wi-Fi", t0 + 1, t1 - 1), rate("Ethernet", t0 + 1, t1 - 1)
    want = {"wifi": "Wi-Fi", "wired": "Ethernet"}.get(run.get("path"))
    deliv = min(v.get("delivered", 0) for v in results[rid]["receivers"].values())
    ok = wifi is not None and eth is not None and deliv >= 0.98
    if ok and want == "Wi-Fi":
        ok = wifi > 30000 and eth < 0.2 * wifi
    elif ok and want == "Ethernet":
        ok = eth > 30000 and wifi < 0.2 * eth
    bad += not ok
    print(f"{rid}: path {run.get('path')} ({run.get('pathDev')}), put back {len(run.get('pathFixesUs') or [])} times; "
          f"sent Wi-Fi {0 if wifi is None else wifi / 1000:.1f} kB/s, Ethernet {0 if eth is None else eth / 1000:.1f} kB/s; "
          f"least delivered {deliv:.3f}: {'ok' if ok else 'FAILED'}")
print(f"{len(results)} runs, {bad} failed the check")
sys.exit(1 if bad or not results else 0)
