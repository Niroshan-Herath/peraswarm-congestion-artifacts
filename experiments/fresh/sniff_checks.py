#!/usr/bin/env python3
"""Three checks of what sniff_holds.py finds in a capture, for the marked settings on the quiet network in which the
computers had a Block Ack agreement for the commands' class (1-3), one for the experiment that switched their power
saving, F14 (4), and two of the runs under load (5 and 6, with --data).

1. Its NAV model (section 7) lets every frame with a Duration set the NAV of the stations that it is not for, the
   access point's own among them. A station may answer the one that reserved the time, though, so an RTS of the access
   point's can be answered while its own frame keeps the modelled NAV set. For the access point's first attempts at
   each computer while the NAV was set in both models: the frame that had set it, and the share answered.
2. Its replay of the driver (section 3) rests on the computers' Block Acks. How complete the sniffer's record of them
   is: of the access point's RTS that a computer answered, the share after which that computer's Block Ack was seen
   before the access point's next RTS and within 6 ms, per run; and beside it, from sniff_holds.py's --json, the share of
   the run's late commands that the replay explains.
3. The late commands that the replay does not explain (--data, the experiment's folder with its runs): how late they
   came. With one message in flight (newest only) no later segment follows a lost one, so TCP sends it again only when
   its retransmission timer runs out, over 200 ms after it was sent.
4. Where a setting switched the computers' power saving off: how long each computer had announced that it slept, in every setting on
   the quiet network. A station announces it with the Power Management bit of a frame, and its end with a frame without the bit.
5. The runs behind the transfer between two computers in which no receiver at all got a command for over a second: how many Block Acks
   a second the access point sent the laptop, whose commands were due, in that time and in the rest of the run, and how many the
   devices sent.
6. Where the download from the laptop waited: how many of its packets the access point still held for the computer that took it when
   the last one had come from the laptop. Each packet goes as one frame, so the Block Acks of both hops count them.

    python3 sniff_checks.py <capture prefix> <address list or its names-only copy> [--agreements FILE]
        [--holds FILE] [--data DIR] [--json FILE] [--jobs N]

A long capture goes in parts (sniff_split.py): their prefixes, with commas between them. --agreements is
sniff_agreements.py's --json, --holds sniff_holds.py's.
"""
import argparse
import json
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

import f8
import robot_stops
from sniff_agreements import TID, declined_runs, setting_of
from sniff_holds import LATE_MS, PIS, Run, acked_seqs, airtimes, at_release, capture_runs, nav_model, replay
from sniff_parse import names_of

ANSWER = 100  # us from an RTS to the CTS that answers it, at most
EXCHANGE = 6000  # us from an answered RTS to the Block Ack that ends the exchange, at most
TIMER = (200, 250)  # ms after its send stamp at which a command comes that waited for TCP's shortest retransmission timer
SILENT_US = 1_000_000  # a time without a command at any receiver counts from this length on
DOWNLOAD = "opi21"  # the computer that takes the download
AFTER_US = 2_000_000  # it ends within this time after a run
KINDS = {(1, 8): "BAR", (1, 9): "Block Ack", (1, 11): "RTS", (1, 12): "CTS", (1, 13): "ACK"}


def followed(t, starts, within):
    """For each of the times starts, whether one of the sorted times t comes after it, within so many us."""
    j = np.searchsorted(t, starts, side="right")
    return (j < len(t)) & (np.append(t, 0)[np.minimum(j, len(t))] - starts <= within)


def setters(r, ap, dev, names, air, cfe_t):
    """(the frame that kept dev's NAV set, whether dev answered) for each of the access point's first attempts at it while
    its NAV was set in both of sniff_holds.py's models."""
    tq, first, ans, cls, _since, _end = nav_model(r, ap, dev, air, cfe_t)
    q = np.flatnonzero(r.mask(1, 11) & (r.a2 == ap) & (r.a1 == dev))
    cf = (r.ftype == 1) & ((r.sub == 14) | (r.sub == 15))
    own = (r.mask(1, 13) | r.mask(1, 12)) & (r.a1 == ap)  # may be the device's own answer
    s = np.flatnonzero((r.dur > 0) & (r.dur < 32768) & ~r.mask(1, 10) & ~cf & ~own & (r.a1 != dev) & (r.a2 != dev))
    end = r.t[s] + air[s] + r.dur[s].astype(np.int64)
    name = lambda i: names[i] if 0 <= i < len(names) else "another"  # noqa: E731
    for i in np.flatnonzero((cls == 2) & first).tolist():
        c = int(np.searchsorted(cfe_t, tq[i], side="right"))
        a = int(np.searchsorted(r.t[s], cfe_t[c - 1])) if c else 0
        b = int(np.searchsorted(s, q[i]))
        a = max(a, b - 400)
        if a >= b or end[a:b].max() <= tq[i]:
            yield "an answer to the access point", bool(ans[i])
            continue
        k = int(s[a + int(np.argmax(end[a:b]))])
        kind = KINDS.get((int(r.ftype[k]), int(r.sub[k])), "data or other frame")
        yield (f"{kind} of {name(r.a2[k])} to {name(r.a1[k])}" if kind not in ("CTS", "ACK") else f"{kind} to {name(r.a1[k])}"), bool(ans[i])


def unexplained(r, ap, idx, tid, run, to_sniff):
    """The run's late commands at the computers that arrived at a release of the replayed driver, and the delays (ms) of the others."""
    at, rest = 0, []
    for d in PIS:
        x = sorted((to_sniff((s + dl) * 1000), dl) for n in run["dumps"] if run["receivers"][n]["device"] == d
                   for s, dl in f8.first_delays(run, n).items() if dl > LATE_MS)
        if x:
            hit = at_release(np.array([t for t, _dl in x]), np.array([y[0] for y in replay(acked_seqs(r, ap, idx[d], tid)[0])]))
            at += int(hit.sum())
            rest += [round(dl, 1) for (_t, dl), h in zip(x, hit) if not h]
    return at, rest


def slept(r, dev):
    """For how long the device had announced power saving, s. (The compact records of its control frames keep no such bit.)"""
    k = np.flatnonzero((r.a2 == dev) & (r.ftype != 1))
    q = np.flatnonzero(r.fc1[k] & 0x10)
    return float((np.append(r.t[k], r.t[-1])[q + 1] - r.t[k][q]).sum()) / 1e6


def silent(r, ap, laptop, run, to_sniff):
    """Of a run in which no receiver got a command for over a second: how long that was, s, and the Block Acks a second that the access
    point sent the laptop and that the devices sent it, each then and in the rest of the stream; or None."""
    a, b = robot_stops.silence(run)
    if b - a <= SILENT_US:
        return None
    a, b, t0, t1 = (to_sniff(x) for x in (a, b, 1000 * run["stamps"][0], 1000 * run["stamps"][-1]))
    out = [round((b - a) / 1e6, 1)]
    for m in (r.a1 == laptop, (r.a1 == ap) & (r.a2 != laptop)):
        t = r.t[r.mask(1, 9) & m]
        n, of = int(((t > a) & (t < b)).sum()), int(((t > t0) & (t < t1)).sum())
        out.append([round(1e6 * n / (b - a), 1), round(1e6 * (of - n) / (t1 - t0 - b + a), 1)])
    return out


def taken(c, lo, hi, by, of):
    """The Block Acks of one receiver in best effort from the frames lo to hi: their times, and how many frames each had moved on past."""
    k = lo + np.flatnonzero((c["ftype"][lo:hi] == 1) & (c["sub"][lo:hi] == 9) & (c["a2"][lo:hi] == by) & (c["a1"][lo:hi] == of) & ((c["qos"][lo:hi] >> 12) == 0) & (c["bm"][lo:hi] > 0))
    top = np.array([(int(s) >> 4) + int(b).bit_length() - 1 for s, b in zip(c["seq"][k], c["bm"][k])], dtype=np.int64)
    return c["time"][k], np.maximum.accumulate(np.concatenate(([0], np.cumsum((np.diff(top) + 2048) % 4096 - 2048)))) if len(k) else np.zeros(0)


def last_of(t, n):
    """The last Block Ack of a bulk flow: the last that moved on by 5 frames or more, up to the last time that 40 frames had come within 50 ms."""
    busy, step = np.flatnonzero(n - np.interp(t - 50_000, t, n) >= 40), np.flatnonzero(np.diff(n) >= 5) + 1
    step = step[step <= busy[-1]] if len(busy) else step[:0]
    return int(step[-1]) if len(step) else None


def held_back(c, w, ap, laptop, dev):
    """[the packets of the download that the access point still held for dev when the laptop's last one had come, how many a second dev had
    taken in the five seconds before]; None if either flow's end does not show."""
    lo, i1 = np.searchsorted(c["off"], [w["off0"], w["off1"]])
    hi = np.searchsorted(c["time"], c["time"][i1 - 1] + AFTER_US)
    (tu, nu), (td, nd) = taken(c, lo, hi, ap, laptop), taken(c, lo, hi, dev, ap)
    i, j = last_of(tu, nu), last_of(td, nd)
    if i is None or j is None:
        return None
    then = np.interp(tu[i], td, nd)
    return [round(max(0.0, float(nd[j] - then))), round(float(then - np.interp(tu[i] - 5_000_000, td, nd)) / 5)]


def part(args):
    """One part of the capture: ({setting: {setter: [first attempts, answered]}}, {run: [answered RTS, Block Acks seen]},
    {run: (late commands at a release, the other late commands' delays)}, {run: [its length, how long each computer slept]},
    {run: silent()'s result}, {run: held_back()'s result})."""
    prefix, names, declined, data = args
    idx = {n: i for i, n in enumerate(names)}
    ap, nav, seen, late, sleep, quiet, held = idx["ap"], defaultdict(lambda: defaultdict(lambda: [0, 0])), {}, {}, {}, {}, {}
    for rid, w, c, clock in capture_runs(prefix, clocks=bool(data)):
        cond, load, _rep = rid.rsplit("-", 2)
        i0, i1 = np.searchsorted(c["off"], [w["off0"], w["off1"]])
        if i1 - i0 < 1000:
            continue
        r, f = Run(c, i0, i1), Path(data) / "runs" / rid / "run.json"
        if load != "quiet":
            if load == "pibulk" and data and clock is not None and f.exists():
                quiet[rid] = silent(r, ap, idx["laptop"], json.loads(f.read_text()), clock[0])
            elif load == "bulk":
                held[rid] = held_back(c, w, ap, idx["laptop"], idx[DOWNLOAD])
            continue
        sleep[rid] = [r.secs] + [slept(r, idx[d]) for d in PIS]
        if not f8.CONDS[cond]["ef"] or cond.endswith("wired") or rid in declined:
            continue
        air, cfe_t = airtimes(r), r.t[(r.ftype == 1) & ((r.sub == 14) | (r.sub == 15))]
        cts, rts = r.t[r.mask(1, 12) & (r.a1 == ap)], np.flatnonzero(r.mask(1, 11) & (r.a2 == ap))
        n = [0, 0]
        for d in PIS:
            for what, ok in setters(r, ap, idx[d], names, air, cfe_t):
                nav[setting_of(rid)][what][0] += 1
                nav[setting_of(rid)][what][1] += ok
            q = r.t[rts[r.a1[rts] == idx[d]]]
            q = q[followed(cts, q, ANSWER)]
            j = np.searchsorted(r.t[rts], q, side="right")
            until = np.minimum(np.append(r.t[rts], q[-1:] + EXCHANGE)[j] - q, EXCHANGE) if len(q) else q
            n = [n[0] + len(q), n[1] + int(followed(r.t[r.mask(1, 9) & (r.a1 == ap) & (r.a2 == idx[d])], q, until).sum())]
        seen[rid] = n
        if data and clock is not None and f.exists():
            late[rid] = unexplained(r, ap, idx, TID[f8.CONDS[cond]["ef"]], json.loads(f.read_text()), clock[0])
    return {k: dict(v) for k, v in nav.items()}, seen, late, sleep, quiet, held


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("prefix")
    p.add_argument("macs")
    p.add_argument("--agreements", default="")
    p.add_argument("--holds", default="")
    p.add_argument("--data", default="", help="the experiment's folder, for the third check")
    p.add_argument("--json", default="")
    p.add_argument("--jobs", type=int, default=4)
    a = p.parse_args()
    names, declined = names_of(a.macs), declined_runs(a.agreements)
    nav, seen, late, sleep, quiet, held = defaultdict(lambda: defaultdict(lambda: [0, 0])), {}, {}, {}, {}, {}
    with ProcessPoolExecutor(a.jobs) as ex:
        for x, *more in ex.map(part, [(q, names, declined, a.data) for q in a.prefix.split(",")]):
            for all_of, y in zip((seen, late, sleep, quiet, held), more):
                all_of.update(y)
            for s, v in x.items():
                for k, (n, ok) in v.items():
                    nav[s][k][0] += n
                    nav[s][k][1] += ok
    order = sorted(nav, key=lambda s: list(f8.CONDS).index(s.rsplit("-", 1)[0]))
    print("# What had set a computer's modelled NAV\n\nThe access point's first attempts (RTS) at a computer while the NAV was set in both models, by the "
          "frame that had set it: how many, and the share answered.\n")
    out = {"nav": {}, "seen": {}}
    for s in order:
        tot = [sum(v[i] for v in nav[s].values()) for i in (0, 1)]
        bar = [sum(v[i] for k, v in nav[s].items() if k in {f"BAR of ap to {d}" for d in PIS}) for i in (0, 1)]
        rest = [x - y for x, y in zip(tot, bar)]
        out["nav"][s] = {"all": tot, "own BAR to another computer": bar, "setters": {k: v for k, v in sorted(nav[s].items(), key=lambda x: -x[1][0])}}
        print(f"- {s}: {tot[0]:,}, {100 * tot[1] / tot[0]:.1f}% answered; after the access point's own BAR to another computer {bar[0]:,} "
              f"({100 * bar[0] / tot[0]:.0f}%), {100 * bar[1] / max(1, bar[0]):.1f}% answered; the rest {100 * rest[1] / max(1, rest[0]):.1f}%. The most frequent: "
              + "; ".join(f"{k} {v[0]:,}, {100 * v[1] / v[0]:.0f}%" for k, v in list(out["nav"][s]["setters"].items())[:8]))
    print("\n# The computers' Block Acks that the sniffer saw\n\nOf the access point's RTS that a computer answered, the share after which that computer's Block Ack was "
          "seen: over the runs together (the runs' range)" + ("; and the share of the late commands that the driver's replay explains." if a.holds else ".") + "\n")
    runs = json.loads(Path(a.holds).read_text())["runs"] if a.holds else {}
    for s in order:
        v = {rid: x for rid, x in seen.items() if setting_of(rid) == s and x[0]}
        share = [100 * x[1] / x[0] for x in v.values()]
        out["seen"][s] = dict(runs=len(v), answered=sum(x[0] for x in v.values()), seen=sum(x[1] for x in v.values()), least=round(min(share), 1), most=round(max(share), 1))
        got = [runs[rid] for rid in v if runs.get(rid, {}).get("replayed")]
        print(f"- {s}, {len(v)} runs: {100 * out['seen'][s]['seen'] / out['seen'][s]['answered']:.1f}% ({min(share):.1f}-{max(share):.1f}) of {out['seen'][s]['answered']:,}"
              + (f"; replay {100 * sum(x['at'] for x in got) / sum(x['replayed'] for x in got):.1f}%" if got else ""))
    if late:
        out["unexplained"] = {}
        print(f"\n# The late commands that the replay does not explain\n\nHow many of how many, the quartiles of their delays, and the share that came "
              f"{TIMER[0]} to {TIMER[1]} ms after they were sent.\n")
        for s in order:
            v = [late[rid] for rid in late if setting_of(rid) == s]
            x = np.array([d for _at, y in v for d in y])
            if len(x):
                q = [round(float(k)) for k in np.percentile(x, (25, 50, 75))]
                o = out["unexplained"][s] = dict(late=len(x) + sum(at for at, _y in v), unexplained=len(x), quartiles=q, timer=int(((x >= TIMER[0]) & (x < TIMER[1])).sum()))
                print(f"- {s}: {len(x):,} of {o['late']:,} ({100 * len(x) / o['late']:.1f}%); {q[0]}, {q[1]} and {q[2]} ms; {100 * o['timer'] / len(x):.0f}%")
    if any("psoff" in rid for rid in sleep):
        out["asleep"] = {}
        print("\n# Whether the computers slept\n\nHow long each computer had announced power saving, s, in the runs of each setting together.\n")
        for s in sorted({setting_of(rid) for rid in sleep}):
            v = np.sum([x for rid, x in sleep.items() if setting_of(rid) == s], axis=0)
            out["asleep"][s] = dict(zip(("secs",) + tuple(PIS), [round(float(x), 1) for x in v]))
            print(f"- {s}, {v[0]:.0f} s: " + ", ".join(f"{d} {x:.1f}" for d, x in zip(PIS, v[1:])))
    if quiet:
        out["silent"] = {"runs": len(quiet), **{rid: quiet[rid] for rid in sorted(quiet) if quiet[rid]}}
        print(f"\n# No command at any receiver for over a second\n\nIn {len(out['silent']) - 1} of the {len(quiet)} runs behind the transfer: how long, and the Block Acks a "
              "second then (and in the rest of the run) from the access point to the laptop, and from the devices to the access point.\n")
        for rid, x in list(out["silent"].items())[1:]:
            print(f"- {rid}: {x[0]:.1f} s; " + "; ".join(f"{then:.0f} ({rest:.0f})" for then, rest in x[1:]))
    if held:
        out["held"] = {rid: held[rid] for rid in sorted(held) if held[rid]}
        print("\n# The download's packets at the access point\n\nHow many the access point still held when the last one had come from the laptop: the median over a setting's runs "
              "(their range), and at the rate of the five seconds before.\n")
        for s in sorted({setting_of(rid) for rid in out["held"]}):
            x = np.array([v for rid, v in out["held"].items() if setting_of(rid) == s], dtype=float)
            print(f"- {s}, {len(x)} runs: {np.median(x[:, 0]):.0f} ({x[:, 0].min():.0f}-{x[:, 0].max():.0f}), {np.median(1000 * x[:, 0] / x[:, 1]):.0f} ms")
    if a.json:
        Path(a.json).write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
