#!/usr/bin/env python3
"""Which traffic identifiers (TIDs) each device has a Block Ack agreement for, from an over-the-air capture.

802.11n sends a station several frames at once, or one it need not acknowledge by itself, only under a Block Ack
agreement for the frames' TID. The access point asks for one (an ADDBA request) when it first has a frame of
that TID for the station; the station accepts (status 0) or declines, and an agreement lasts until one of them
deletes it or the station joins the network again. This access point takes the TID from the top three bits of
the packet's DSCP: unmarked 0, CS1 1, CS4 4, EF 5, CS6 6, CS7 7. Two reports:

1. Since each device joined the network (its authentication frame; or since the capture began), the TIDs for
   which the access point asked: when each was accepted, and which were declined, how often, with what status.
2. Per run: the TID of the setting's marking, and whether each device had an agreement for it: it acknowledged
   the access point's frames of that TID by Block Acks (it had one), or it declined every request for that TID
   and sent no Block Ack for it (it had none). Anything else is shown as unclear. With it, the access point's
   Block Ack requests (BARs) of that TID to the device: it sends one when it has given a frame up.

sniff_holds.py, sniff_cfend.py, wifi_tables.py and paper_figures.py take the --json file (declined_runs) to
list the runs in which the computers had declined a setting's class apart, as a setting of their own: ef~-quiet.

    python3 sniff_agreements.py <capture prefix> <address list or its names-only copy> [--json FILE] [--jobs 3]

Takes the whole capture as recorded (<prefix>.bin, .idx, .mk), not split or decoded: it reads it in pieces of
PIECE bytes, so its memory does not grow with the capture. Times are seconds since the capture began.
"""
import argparse
import bisect
import json
import os
import tempfile
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

import f8
from sniff_parse import decode, names_of
from sniff_split import markers

PIECE = 96_000_000
OVERLAP = 4096  # a piece reads on a little, so that a pack across its end is not lost
DEVICES = ("opi14", "opi20", "opi21", "esp0", "esp2")
TID = {False: 0, True: 5, "EF": 5, "CS1": 1, "CS4": 4, "CS6": 6, "CS7": 7}
DECLINED = "~"  # after the marking in a setting's name: the computers had declined its class
JOIN = {11: "authenticates", 0: "asks to associate", 2: "asks to associate again", 10: "leaves", 12: "is dropped"}


def declined_runs(path):
    """The runs (of the --json file at path) in which every computer had declined the commands' class; none
    without a file. A run in which they differ, or are unclear, is an error: it belongs to neither kind."""
    if not path:
        return set()
    out = set()
    for rid, v in json.loads(Path(path).read_text())["runs"].items():
        has = {v[d]["agreement"] for d in DEVICES[:3]}
        if len(has) != 1 or None in has:
            raise SystemExit(f"{path}: {rid}: the computers' agreements differ or are unclear")
        if has == {False}:
            out.add(rid)
    return out


def setting_of(rid, declined=()):
    """A run's setting as the reports name it: cond-load, or cond~-load if it is one of the declined runs."""
    cond, load, _rep = rid.rsplit("-", 2)
    return f"{cond}{DECLINED if rid in declined else ''}-{load}"


def piece(args):
    """One piece's management frames of interest, and per run its Block Acks to the access point, the access
    point's BARs and its RTS: ([(offset, device, what, tid, status)], {(run, device, tid): Block Acks},
    {(run, device, tid): BARs}, {(run, device): RTS})."""
    path, lo, hi, size, windows, devs, scratch = args
    with tempfile.TemporaryDirectory(dir=scratch) as tmp:
        with open(path, "rb") as f, open(tmp + "/p.bin", "wb") as g:
            f.seek(lo)
            g.write(f.read(min(hi + OVERLAP, size) - lo))
        fr = decode(tmp + "/p")[0]
    fr = fr[fr["off"] < hi - lo]
    off, ftype, sub = fr["off"] + lo, (fr["fc0"] >> 2) & 3, fr["fc0"] >> 4
    a1, a2 = fr["a1"].astype(int), fr["a2"].astype(int)
    events = []
    for i in np.flatnonzero((ftype == 0) & ((sub == 13) | np.isin(sub, list(JOIN))) & ((a1 == 0) | (a2 == 0))).tolist():
        dev = a1[i] if a2[i] == 0 else a2[i]
        if dev not in devs:
            continue
        if sub[i] != 13:
            if a2[i] == dev or sub[i] in (10, 12):
                events.append((int(off[i]), devs[dev], JOIN[int(sub[i])], None, None))
            continue
        by = int(fr["extra"][i]).to_bytes(8, "little")
        if by[0] != 3 or by[1] > 2:  # not a Block Ack action
            continue
        down = (a2[i] == 0) == (by[1] != 1)  # the access point's data: its request, or the device's answer
        if by[1] == 0 and down:
            events.append((int(off[i]), devs[dev], "asked", ((by[3] | by[4] << 8) >> 2) & 15, None))
        elif by[1] == 1 and down:
            events.append((int(off[i]), devs[dev], "answered", ((by[5] | by[6] << 8) >> 2) & 15, by[3] | by[4] << 8))
        elif by[1] == 2:  # deleted, by either; the bit tells whether the frames' sender deleted it
            if (a2[i] == 0) == bool(by[3] >> 3 & 1):
                events.append((int(off[i]), devs[dev], "deleted", by[3] >> 4, None))
    starts = [w[0] for w in windows]
    k = np.searchsorted(starts, off, side="right") - 1
    ends = np.array([w[1] for w in windows] or [0])
    inside = (k >= 0) & (off < ends[np.maximum(k, 0)])
    acks, bars, rts = Counter(), Counter(), Counter()
    for n, s, to, by in ((acks, 9, a1, a2), (bars, 8, a2, a1)):  # Block Acks to the access point; its BARs
        i = np.flatnonzero(inside & (ftype == 1) & (sub == s) & (to == 0) & np.isin(by, list(devs)))
        for run, dev, tid in zip(k[i].tolist(), by[i].tolist(), (fr["qos"][i] >> 12).tolist()):
            n[(windows[run][2], devs[dev], tid)] += 1
    r = np.flatnonzero(inside & (ftype == 1) & (sub == 11) & (a2 == 0) & np.isin(a1, list(devs)))
    for run, dev in zip(k[r].tolist(), a1[r].tolist()):
        rts[(windows[run][2], devs[dev])] += 1
    return events, acks, bars, rts


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("capture")
    p.add_argument("names")
    p.add_argument("--json")
    p.add_argument("--jobs", type=int, default=3)
    a = p.parse_args()
    names = names_of(a.names)
    devs = {i: n for i, n in enumerate(names) if n in DEVICES}
    size = os.path.getsize(a.capture + ".bin")
    rows, _runs, _dropped, _least = markers(a.capture + ".mk")
    t0, open_, windows = rows[0][0], {}, []
    for qpc, _utc, off, text in rows:
        f = text.split()
        if f[0] == "start":
            open_[f[1]] = off
        elif f[0] == "end" and f[1] in open_:
            windows.append((open_.pop(f[1]), off, f[1]))
    windows.sort()
    index = [ln.rstrip("\n").split(",") for ln in open(a.capture + ".idx") if ln.endswith("\n") and ln.count(",") == 2]
    at, qpc = [int(x[2]) for x in index], [int(x[0]) for x in index]
    secs = lambda off: (qpc[min(bisect.bisect_left(at, off), len(qpc) - 1)] - t0) / 1e6  # noqa: E731
    jobs = [(a.capture + ".bin", lo, min(lo + PIECE, size), size, windows, devs, None) for lo in range(0, size, PIECE)]
    events, acks, bars, rts = [], Counter(), Counter(), Counter()
    with ProcessPoolExecutor(a.jobs) as ex:
        for e, b, q, r in ex.map(piece, jobs):
            events += e
            acks += b
            bars += q
            rts += r
    events.sort()

    print("## 1. Since each device joined: the TIDs the access point asked about\n")
    print("| Device | Joined (s) | Accepted, in order: TID (s after joining) | Declined: TID (status; times; from-to, s after joining) |")
    print("|---|---|---|---|")
    joins = []
    for dev in DEVICES:
        spans = [dict(device=dev, joined=None, accepted=[], declined={})]
        last = None
        for off, d, what, tid, status in events:
            if d != dev:
                continue
            t = secs(off)
            if what in JOIN.values():
                if what == "authenticates" and (last is None or t - last > 5):
                    spans.append(dict(device=dev, joined=t, accepted=[], declined={}))
                last = t if what == "authenticates" else last
                continue
            s = spans[-1]
            since = t - (s["joined"] or 0)
            if what == "answered" and status == 0:
                if tid not in [x[0] for x in s["accepted"]]:
                    s["accepted"].append((tid, round(since, 1)))
            elif what == "answered":
                x = s["declined"].setdefault(tid, dict(status=status, times=0, first=round(since, 1), last=None))
                x["times"] += 1
                x["last"] = round(since, 1)
            elif what == "deleted":
                s["accepted"] = [x for x in s["accepted"] if x[0] != tid]
                s.setdefault("deleted", []).append((tid, round(since, 1)))
        for s in spans:
            if not s["accepted"] and not s["declined"]:
                continue
            joins.append(s)
            print(f"| {dev} | {'before the capture' if s['joined'] is None else format(s['joined'], '.0f')} | "
                  + (", ".join(f"{t} ({x:.0f})" for t, x in s["accepted"]) or "–") + " | "
                  + ("; ".join(f"{t} ({v['status']}; {v['times']}; {v['first']:.0f}-{v['last']:.0f})"
                               for t, v in sorted(s["declined"].items())) or "–")
                  + (f"; deleted {s['deleted']}" if s.get("deleted") else "") + " |")

    asked, answers = Counter(), defaultdict(Counter)
    starts = [w[0] for w in windows]
    for off, dev, what, tid, status in events:
        k = bisect.bisect_right(starts, off) - 1
        if k >= 0 and off < windows[k][1]:
            if what == "asked":
                asked[(windows[k][2], dev, tid)] += 1
            elif what == "answered":
                answers[(windows[k][2], dev, tid)][status] += 1
    runs = {}
    for _lo, _hi, rid in windows:
        cond = rid.rsplit("-", 2)[0]
        tid = TID[f8.CONDS[cond]["ef"]]
        runs[rid] = {}
        for dev in DEVICES:
            ans, n = answers[(rid, dev, tid)], acks[(rid, dev, tid)]
            no = sum(v for s, v in ans.items() if s)
            has = True if n and not no else False if no and not n else None
            runs[rid][dev] = dict(tid=tid, agreement=has, blockAcks=n, bars=bars[(rid, dev, tid)], asked=asked[(rid, dev, tid)],
                                  declined=no, rts=rts[(rid, dev)])
    print("\n## 2. Per setting: the runs in which each device had an agreement for the commands' TID\n")
    print("y: with an agreement (Block Acks for that TID), n: without (declined), ?: unclear; one letter per repeat, in order.\n")
    print("| Setting | TID | " + " | ".join(DEVICES) + " |")
    print("|---|---|" + "---|" * len(DEVICES))
    by = defaultdict(dict)
    for rid in runs:
        name, rep = rid.rsplit("-r", 1)
        by[name][int(rep)] = runs[rid]
    order = list(f8.CONDS)
    for name in sorted(by, key=lambda n: (f8.LOADS.index(n.rsplit("-", 1)[1]), order.index(n.rsplit("-", 1)[0]))):
        reps = [by[name][k] for k in sorted(by[name])]
        print(f"| {name} | {reps[0]['opi14']['tid']} | " + " | ".join(
            "".join({True: "y", False: "n", None: "?"}[r[d]["agreement"]] for r in reps) for d in DEVICES) + " |")
    print("\nThe access point's BARs of the commands' TID per run and device, with an agreement / without: the mean.\n")
    print("| Setting | " + " | ".join(DEVICES) + " |")
    print("|---|" + "---|" * len(DEVICES))
    for name in sorted(by, key=lambda n: (f8.LOADS.index(n.rsplit("-", 1)[1]), order.index(n.rsplit("-", 1)[0]))):
        cells = []
        for d in DEVICES:
            x = [[r[d]["bars"] for r in by[name].values() if r[d]["agreement"] is s] for s in (True, False)]
            cells.append(" / ".join(f"{np.mean(v):.0f}" if v else "–" for v in x))
        print(f"| {name} | " + " | ".join(cells) + " |")
    if a.json:
        json.dump(dict(joins=joins, runs=runs), open(a.json, "w"), indent=0)


if __name__ == "__main__":
    main()
