#!/usr/bin/env python3
"""The access point's frames to the robots in a capture: how many it gave up, how soon, and on which link.

The access point sends a robot its frames one at a time, each after a CTS to itself. A robot with an agreement for
their TID answers with a Block Ack; after the last try the access point gives a frame up, with a BAR that moves the
robot's window past it. The broker's TCP then has to send the command again. Decode the capture first
(sniff_parse.py --npz). Per setting and robot, for the TID of the commands:

1. the frames acknowledged, and those given up: never acknowledged although later ones were (sniff_holds.skips, as for
   the computers), per 1,000 acknowledged;
2. the time from the tick's send stamp (whole ms) to the start of an acknowledged frame's exchange (the access point's
   CTS to itself) and to the start of the BAR that gave a frame up. The difference is about the time for which the
   access point kept trying: a class with priority contends with short windows, so its tries follow each other faster
   and end sooner;
3. before such a BAR, how long the sniffer had seen no frame at all of the access point or our devices since the tick
   began, and how many of the tries it had seen (the access point's CTS to itself), against the share of the
   acknowledged frames before which it saw one. It keeps no other network's frames, so one of those would leave such
   a gap;
4. the first count again, by the signal of the robot's own frames at the sniffer in that second: strong, or weak
   (at most WEAK dBm). Robot 0's link changed between the two; robot 2's did not.

A robot that declined the agreement for the TID acknowledges with plain ACKs, which name no sender, and gets no BAR:
nothing can be counted then, and the setting is left out for it.

    python3 robot_frames.py <data dir> [--load quiet] [--json FILE]
<data dir>: an experiment's folder, with runs/<id>/run.json and capture/ (capture_names.txt, parts/cap-r*).
"""
import argparse
import json
import warnings
from collections import defaultdict
from pathlib import Path

import numpy as np

import f8
from sniff_agreements import TID
from sniff_cfend import decoded
from sniff_holds import DSSS_MBPS, ROBOTS, Run, acked_seqs, airtime_us, capture_runs, skips
from sniff_parse import names_of

WEAK = -70  # dBm
CTS_GAP = 120  # us: a CTS this soon after the access point's RTS answers it, and is not one to itself
EXCHANGE = 300  # us: from the CTS to itself to the robot's acknowledgement, at most
LEAST = 20  # frames given up that a median needs
Q = (5, 25, 50, 75, 95)


def own_cts(r, ap):
    """The times of the access point's CTS frames to itself."""
    i = np.flatnonzero(r.mask(1, 12) & (r.a1 == ap))
    p = np.maximum(i - 1, 0)
    answer = (i > 0) & (r.ftype[p] == 1) & (r.sub[p] == 11) & (r.a2[p] == ap) & (r.t[i] - r.t[p] < CTS_GAP)
    return r.t[i[~answer]]


def link_state(r, dev):
    """For each second of the run: 0 strong, 1 weak, -1 too few frames of the robot's own to tell."""
    s = ((r.t - r.t[0]) // 1000000).astype(int)
    m = (r.a2 == dev) & (r.rssi < 0)
    out = np.full(int(s[-1]) + 1, -1)
    for k in range(len(out)):
        x = r.rssi[m & (s == k)]
        if len(x) >= 5:
            out[k] = int(np.median(x) <= WEAK)
    return out


def look(r, ap, dev, tid, stamps):
    """One robot's frames in one run; None if it had no agreement for the TID."""
    acked, bars = acked_seqs(r, ap, dev, tid)
    if len(acked) < 100:
        return None
    sn, when = np.array(list(acked)), np.array(list(acked.values()))
    state, own = link_state(r, dev), own_cts(r, ap)
    second = lambda t: np.minimum(((np.asarray(t) - r.t[0]) // 1000000).astype(int), len(state) - 1)  # noqa: E731
    lost = [x[0] for x in skips(acked, bars)]
    k = np.searchsorted(stamps, when) - 1
    c = np.searchsorted(own, when) - 1
    near = (c >= 0) & (when - (own[np.maximum(c, 0)] if len(own) else 0) < EXCHANGE)
    bar_i = np.flatnonzero(r.mask(1, 8) & (r.a2 == ap) & (r.a1 == dev))
    by = lambda q: [int((state[second(when)] == q).sum()), int((state[second(lost)] == q).sum()) if lost else 0]  # noqa: E731
    o = dict(acked=len(acked), given=len(lost), strong=by(0), weak=by(1), bars=0, tries=0,
             cts=int(near.sum()), firstMs=((own[np.maximum(c, 0)] - stamps[np.maximum(k, 0)])[near & (k >= 0)] / 1000).tolist() if len(own) else [],
             barMs=[], silentMs=[])
    passed = 0  # up to here a BAR has moved the window already: the access point repeats a BAR that got no answer
    for x, start in bars:
        before = when < x
        if not before.any():
            continue
        top = max(int(sn[before].max()), passed)
        passed = max(passed, start - 1)
        j = int(np.searchsorted(stamps, x)) - 1
        if not 1 < start - top < 64 or j < 0:
            continue
        since = max(stamps[j], when[before].max())
        i = int(np.searchsorted(r.t, x)) - 1
        b = bar_i[np.searchsorted(r.t[bar_i], x)]  # the time of an 11b frame is its end's: sniff_runs.load
        began = x - (airtime_us(int(r.phy[b]), int(r.rate[b]), int(r.len[b])) if int(r.rate[b]) in DSSS_MBPS and not int(r.phy[b]) >> 6 else 0)
        o["bars"] += 1
        o["barMs"].append((began - stamps[j]) / 1000)
        o["silentMs"].append(max(began - max(r.t[i], since), 0) / 1000)
        o["tries"] += int(((own > since) & (own < x)).sum())
    return o


def main():
    p = argparse.ArgumentParser()
    p.add_argument("data")
    p.add_argument("--load", default="quiet")
    p.add_argument("--json", default="", help="also write the counts per run, and the quantiles per setting, to this file")
    a = p.parse_args()
    warnings.filterwarnings("ignore")
    d = Path(a.data)
    idx = {n: i for i, n in enumerate(names_of(str(d / "capture/capture_names.txt")))}
    parts = sorted({str(q)[:-len(".frames.npz")] for q in (d / "capture/parts").glob("cap-r*.frames.npz")})
    runs, pool = {}, defaultdict(lambda: defaultdict(list))
    for rid, w, c, clock in capture_runs(",".join(parts)):
        cond, load, _ = rid.rsplit("-", 2)
        if load != a.load or cond not in f8.CONDS or clock is None:
            continue
        i0, i1 = np.searchsorted(c["off"], [w["off0"], w["off1"]])
        if i1 - i0 < 1000:
            continue
        r = decoded(Run(c, i0, i1))
        at = json.loads((d / "runs" / rid / "run.json").read_text())["stamps"]
        stamps = np.asarray(clock[0](np.array(at, dtype=np.int64) * 1000.0))
        for n in ROBOTS:
            o = look(r, idx["ap"], idx[n], TID[f8.CONDS[cond]["ef"]], stamps)
            if o is None:
                continue
            for key in ("firstMs", "barMs", "silentMs"):
                pool[(cond, n)][key] += o.pop(key)
            runs.setdefault(rid, {})[n] = o
    settings = {}
    for (cond, n), v in pool.items():
        mine = [x[n] for rid, x in runs.items() if rid.rsplit("-", 2)[0] == cond and n in x]
        s = {k: sum(x[k] for x in mine) for k in ("acked", "given", "bars", "tries", "cts")}
        s.update({k: [sum(x[k][i] for x in mine) for i in (0, 1)] for k in ("strong", "weak")}, runs=len(mine))
        s.update({k: [round(float(q), 3) for q in np.percentile(v[k], Q)] if len(v[k]) >= LEAST else None for k in ("firstMs", "barMs", "silentMs")})
        settings.setdefault(f"{cond}-{a.load}", {})[n] = s
    k = lambda g, n: f"{1000 * g / n:6.1f}" if n >= 1000 else "     -"  # noqa: E731
    m = lambda x: f"{x[2]:5.2f}" if x else "    -"  # noqa: E731
    print("given up per 1,000 acknowledged: all, strong, weak | ms from the stamp to the first try of one acknowledged, to the BAR | ms of silence before it, "
          "tries seen (the acknowledged ones: share with one)")
    for cond in f8.CONDS:
        for n, s in sorted(settings.get(f"{cond}-{a.load}", {}).items()):
            print(f"{cond:16s} {n:5s} {s['runs']:3d} runs | {k(s['given'], s['acked'])} {k(s['strong'][1], s['strong'][0])} {k(s['weak'][1], s['weak'][0])}"
                  f" | {m(s['firstMs'])} {m(s['barMs'])} | {m(s['silentMs'])}, {s['tries'] / max(s['bars'], 1):.2f} of {s['bars']} ({100 * s['cts'] / s['acked']:.0f}%)")
    if a.json:
        Path(a.json).write_text(json.dumps(dict(weakDbm=WEAK, quantiles=Q, settings=settings, runs=runs), indent=1))


if __name__ == "__main__":
    main()
