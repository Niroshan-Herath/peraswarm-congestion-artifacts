#!/usr/bin/env python3
"""The laptop's Wi-Fi link rate in each run, and what marking cost the computers at each: the frames that the
access point gave up at them, on the quiet network, in the runs in which they had a Block Ack agreement for the
commands' class and the commands left by the Wi-Fi.

The rate is the one at which Windows says that the laptop sends (adapters_log.ps1, every second). With one spatial
stream it is 72 Mbit/s at most, with two up to 144. A run counts as fast if the rate was under 80 Mbit/s for less than
a tenth of its seconds, and as slow if it was for half of them or more. The frames given up are those of
sniff_holds.py --by-device (its section 8, a minute and device), the agreements sniff_agreements.py's.

    python3 link_rates.py <data dir> <logs dir> [--exps f13,f14,f16,f17,f18] [--json FILE]

<data dir>/<experiment> holds results.jsonl and capture/{holds_by_device.md,agreements.json}, <logs dir>/<experiment>
adapters.csv.
"""
import argparse
import json
import re
from pathlib import Path

import numpy as np
from scipy import stats

import f6
from sniff_agreements import declined_runs
from sniff_holds import PIS

SLOW = 80  # Mbit/s
CLASSES = {"video": ("ef", "ef-r2first", "efpsoff", "cs4"), "voice": ("cs6",)}
ROW = re.compile(r"^\| ([a-z0-9-]+-quiet-r\d+) \| [\d.]+ \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|", re.M)


def rates(path):
    """The Wi-Fi's rates, a row a second: unix time (s), receiving, sending (Mbit/s)."""
    x = [ln.split(",") for ln in Path(path).read_text().splitlines()]
    return np.array([[float(c[0]) / 1000, float(c[4]), float(c[5])] for c in x if len(c) > 5 and c[1] == "Wi-Fi" and c[4] and c[5]])


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("data", type=Path)
    p.add_argument("logs", type=Path)
    p.add_argument("--exps", default="f13,f14,f16,f17,f18")
    p.add_argument("--json", default="")
    a = p.parse_args()
    runs = {}
    for exp in a.exps.split(","):
        d, log = a.data / exp, rates(a.logs / exp / "adapters.csv")
        declined = declined_runs(str(d / "capture" / "agreements.json"))
        lost = {m[1]: [int(m[i]) for i in (3, 4, 5)] for m in ROW.finditer((d / "capture" / "holds_by_device.md").read_text(encoding="utf-8"))}
        for r in f6.latest_rows(d):
            x = log[(log[:, 0] >= r["wall"][0]) & (log[:, 0] < r["wall"][1])] if r.get("wall") else log[:0]
            if len(x) < 30:
                continue
            o = dict(seconds=len(x), sending=float(np.median(x[:, 2])), receiving=float(np.median(x[:, 1])), slow=round(float((x[:, 2] < SLOW).mean()), 3))
            if r["load"] == "quiet" and r["id"] in lost and r["id"] not in declined:
                o["givenUp"] = dict(zip(PIS, lost[r["id"]]))
            runs.setdefault(exp, {})[r["id"]] = o
    kind = {c: k for k, v in CLASSES.items() for c in v}
    out = {}
    print("# The laptop's link rate and the frames given up at the computers\n")
    print("Per minute and computer, on the quiet network, in the runs with an agreement for the commands' class: the median over the runs (the range). "
          f"Fast: the laptop sent at under {SLOW} Mbit/s in less than a tenth of the run's seconds; slow: in at least half. Spearman: the share of such seconds against the frames given up.\n")
    print("| Class | Experiments | Fast: runs | given up | Between: runs | given up | Slow: runs | given up | Spearman |\n|---|---|---|---|---|---|---|---|---|")
    for k in CLASSES:
        for exps in [[e] for e in runs] + [list(runs)]:
            x = [(o["slow"], np.mean(list(o["givenUp"].values()))) for e in exps for rid, o in runs[e].items()
                 if "givenUp" in o and kind.get(rid.rsplit("-", 2)[0]) == k]
            if not x:
                continue
            s, g = np.array(x).T
            part = {"fast": g[s < 0.1], "between": g[(s >= 0.1) & (s < 0.5)], "slow": g[s >= 0.5]}
            rho = stats.spearmanr(s, g) if len(x) > 4 and len(set(s.tolist())) > 2 else None
            name = exps[0].upper() if len(exps) == 1 else "All"
            out.setdefault(k, {})[name.lower()] = {**{q: dict(runs=len(v), median=round(float(np.median(v)), 1), least=round(float(v.min()), 1), most=round(float(v.max()), 1))
                                                      for q, v in part.items() if len(v)}, **({} if rho is None else {"spearman": round(float(rho[0]), 3), "p": float(rho[1])})}
            print(f"| {k} | {name} | " + " | ".join(f"{len(v)} | " + (f"{np.median(v):.0f} ({v.min():.0f}-{v.max():.0f})" if len(v) else "–") for v in part.values())
                  + " | " + (f"{rho[0]:.2f}, p {rho[1]:.1e}" if rho is not None else "–") + " |")
    print("\n# The rate per experiment\n\n| Experiment | Load | Runs | Sending, median of the runs (range) | Runs with a tenth of the seconds or more under "
          f"{SLOW} Mbit/s |\n|---|---|---|---|---|")
    for e, v in runs.items():
        for load in ("quiet", "bulk", "pibulk"):
            x = [o for rid, o in v.items() if rid.rsplit("-", 2)[1] == load]
            if x:
                s = [o["sending"] for o in x]
                print(f"| {e.upper()} | {load} | {len(x)} | {np.median(s):.0f} ({min(s):.0f}-{max(s):.0f}) | {sum(o['slow'] >= 0.1 for o in x)} |")
    if a.json:
        Path(a.json).write_text(json.dumps({"summary": out, "runs": runs}, indent=1, sort_keys=True) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
