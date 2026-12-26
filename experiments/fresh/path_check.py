"""F10's check: each run's commands left the laptop by the intended adapter (its byte counters during
the stream), and every receiver got its commands.

    python3 path_check.py <data dir> <adapters_log.ps1's CSV>
Exit 1 if any run fails.
"""
import csv
import json
import sys
from pathlib import Path

data, csv_path = Path(sys.argv[1]), sys.argv[2]
series = {}
for row in csv.reader(open(csv_path)):
    if len(row) == 4 and row[0].isdigit():
        series.setdefault(row[1], []).append((int(row[0]) / 1000, int(row[3])))


def rate(name, t0, t1):
    """Bytes sent per second between the first and last samples inside [t0, t1]."""
    s = [x for x in series.get(name, []) if t0 <= x[0] <= t1]
    if len(s) < 2 or s[-1][0] <= s[0][0]:
        return None
    return (s[-1][1] - s[0][1]) / (s[-1][0] - s[0][0])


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
