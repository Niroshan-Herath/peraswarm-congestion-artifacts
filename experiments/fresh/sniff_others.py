#!/usr/bin/env python3
"""Other devices' traffic during each run, by the sniffer's own counters (every second: the frames it has seen, and
those of them it has kept, which are the frames to or from one of our devices, the access point's beacons, and the
frames that it could not decode). What it saw and did not keep belongs to other devices on the same channel; frames
on the channels beside it, which overlap ours, are mostly beyond it, as are those it did not hear at all.

    python3 sniff_others.py <experiment>=<capture prefix>[,<prefix of the next part>...] ... [--json FILE]

The captures are decoded first (sniff_parse.py --npz). Per experiment: the runs, and over them the mean number of
other devices' frames a second and their share of all frames seen; then the frames that the board lost as its buffer
was full, as a share of those it kept.
"""
import argparse
import json

import numpy as np

from sniff_runs import windows

SEEN, KEPT, DROPPED, OFFSET = 0, 1, 2, 4  # the counters' columns


def runs_of(prefixes):
    """rid -> seconds, and the frames a second: seen, others', lost."""
    out = {}
    for prefix in prefixes.split(","):
        s = np.load(prefix + ".clock.npz")["stats"]
        for rid, w in windows(prefix).items():
            i, j = np.searchsorted(s[:, OFFSET], [w["off0"], w["off1"]])
            if j - i < 5:
                continue
            seen, kept, lost = (np.diff(s[i:j, k]) % (1 << 32) for k in (SEEN, KEPT, DROPPED))
            out[rid] = {"seconds": int(j - i - 1), "seen": float(seen.mean()), "others": float((seen - kept).mean()),
                        "othersMost": float((seen - kept).max()), "lostShare": float(lost.sum() / max(kept.sum(), 1))}
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument("captures", nargs="+", help="experiment=prefix[,prefix...]")
    p.add_argument("--json", default="")
    a = p.parse_args()
    out = {}
    print("| Experiment | Runs | Others' frames a second: median | 95th percentile | Most | Of all frames seen: median (%) | Most (%) | "
          "Lost by the board, of the frames kept: median (%) | Most (%) |\n|---|---|---|---|---|---|---|---|---|")
    for x in a.captures:
        exp, prefixes = x.split("=", 1)
        out[exp] = r = runs_of(prefixes)
        if not r:
            continue
        n = np.array([v["others"] for v in r.values()])
        share = np.array([100 * v["others"] / v["seen"] for v in r.values()])
        lost = np.array([100 * v["lostShare"] for v in r.values()])
        print(f"| {exp.upper()} | {len(r)} | {np.median(n):.0f} | {np.percentile(n, 95):.0f} | {n.max():.0f} | {np.median(share):.1f} | "
              f"{share.max():.1f} | {np.median(lost):.2f} | {lost.max():.1f} |")
    for exp, r in out.items():
        for rid, v in sorted(r.items(), key=lambda k: -k[1]["others"])[:3]:
            print(f"\n- {exp.upper()}, among the most: {rid}, {v['others']:.0f} a second (at most {v['othersMost']:.0f} in one second)", end="")
    print()
    if a.json:
        with open(a.json, "w") as f:
            json.dump(out, f, indent=0)


if __name__ == "__main__":
    main()
