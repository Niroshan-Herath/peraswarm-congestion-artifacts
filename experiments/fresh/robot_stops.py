#!/usr/bin/env python3
"""Why commands to an ESP32 robot stop now and then: each stop at the robot's program against its TCP
connection's headers (robotcap.py), taken at the broker.

A stop is a gap of --least ms or more between two commands' arrivals at the robot's program, or from the
stream's start to the first arrival, by the robot's own record (the run's run.json), on the experiments'
clock. What held the next command up is told by the longest stretch of the stop in which the robot
acknowledged nothing new:

  lost, sent again    the broker sent a segment again in it, and the acknowledgement moved on only after a
                      copy: the segment, or every acknowledgement of it, had been lost. The broker's timer
                      doubles with each copy, so the longest wait for one is given. Of the copy that ended
                      the stop: whether the broker's timer sent it, how long after the last acknowledgement
                      that had moved on, and for how long the robot's further segments had been arriving
                      since then: the link was open, and the timer not yet due
  held on the way     no copy was sent: the data or its acknowledgement stood somewhere on the way
  nothing to send     nothing was outstanding, and the broker sent nothing
  not read            there was no such stretch of half the stop or more: the robot's TCP took and acknowledged
                      data all along, and its program did not read it

It also gives, per setting and robot, the robot's largest window, the data the broker had outstanding
when the stop began, the round trips (from a segment sent once to the acknowledgement that covers it)
and how often the connection's sent data filled the window.

    python3 robot_stops.py <experiment folder> [--least 300] [--list] [--json out.json]
"""
import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

import f6

WRAP = 1 << 32
KINDS = ("lost, sent again", "held on the way", "nothing to send", "not read")


def headers(path):
    """robot -> its segments: time (us), to the robot?, seq, ack, window, flags, payload bytes."""
    out = {"0": [], "2": []}
    with open(path) as f:
        for line in f:
            x = line.split()
            if len(x) >= 9:
                out[x[1]].append((int(x[0]), x[2] == ">", int(x[3]), int(x[4]), int(x[5]), int(x[6]), int(x[7])))
    return {k: np.array(v, dtype=np.int64) for k, v in out.items() if v}


def arrivals(run, name, device=None):
    """The commands' arrivals at a robot's program, or at another receiver on a device, us on this host's clock."""
    pre, post = (f6.offset(run[k].get(device or name, [])) for k in ("syncPre", "syncPost"))
    if pre is None:
        return np.array([])
    if post is not None and post[2] > 20000 and post[2] > 4 * pre[2]:
        post = None

    def local(remote):
        if post is None or post[1] == pre[1]:
            return remote - pre[0]
        k, off = (post[0] - pre[0]) / (post[1] - pre[1]), pre[0]
        for _ in range(2):
            off = pre[0] + k * (remote - off - pre[1])
        return remote - off

    return np.array(sorted(local(t) for t, _ in f6.records(run["dumps"][name])))


def silence(run):
    """The longest time of a run in which no receiver at all got a command: from and to, us on this host's clock."""
    t0, t1 = 1000 * run["stamps"][0], 1000 * run["stamps"][-1]
    x = np.sort(np.concatenate([arrivals(run, k, run["receivers"][k]["device"]) for k in run["dumps"]]))
    x = np.concatenate(([t0], x[(x > t0) & (x < t1)], [t1]))
    i = int(np.argmax(np.diff(x)))
    return float(x[i]), float(x[i + 1])


class Flow:
    """One robot's connection during a run, with sequence numbers from its first segment on."""

    def __init__(self, seg):
        d, u = seg[seg[:, 1] == 1], seg[seg[:, 1] == 0]
        base = int(d[0, 2])
        rel = lambda x: (x - base + WRAP // 2) % WRAP - WRAP // 2  # noqa: E731
        d = d[d[:, 6] > 0]
        self.dt, self.s, self.e = d[:, 0], rel(d[:, 2]), rel(d[:, 2]) + d[:, 6]
        self.ut, self.k, self.w = u[:, 0], rel(u[:, 3]), u[:, 4]
        self.top = np.maximum.accumulate(self.e) if len(self.e) else self.e  # the highest byte sent so far
        before = np.concatenate(([-WRAP], self.top[:-1])) if len(self.e) else self.e
        self.again = self.s < before  # a copy of data sent before
        self.kmax = np.maximum.accumulate(self.k) if len(self.k) else self.k

    def acked(self, t):
        i = int(np.searchsorted(self.ut, t, side="right"))
        return int(self.kmax[i - 1]) if i else 0

    def sent(self, t):
        i = int(np.searchsorted(self.dt, t, side="right"))
        return int(self.top[i - 1]) if i else 0

    def round_trips(self, t0, t1):
        """ms, from each segment sent only once to the first acknowledgement that covers it."""
        i0, i1 = np.searchsorted(self.dt, (t0, t1))
        copies = {int(s) for s in self.s[self.again]}
        out = []
        for i in range(i0, i1):
            if self.again[i] or int(self.s[i]) in copies:
                continue
            j = int(np.searchsorted(self.kmax, self.e[i]))
            if j < len(self.ut) and self.ut[j] >= self.dt[i]:
                out.append((self.ut[j] - self.dt[i]) / 1000)
        return out


def last_copy(fl, a, b):
    """The copy that ended a stop from a to b (us). timer: the robot had sent nothing in the 5 ms before it, so that the broker's
    timer sent it and not an acknowledgement; since: ms from the last acknowledgement that had moved on, or from when the
    broker had last sent the same bytes if that was later; back: ms from the robot's first further segment after that moment."""
    k = np.flatnonzero(fl.again & (fl.dt > a - 5000) & (fl.dt < b))
    k = k[fl.e[k] > fl.acked(a)]
    if not len(k):
        return {}
    k = int(k[-1])
    at, first = int(fl.dt[k]), np.flatnonzero((fl.s[:k] <= fl.s[k]) & (fl.e[:k] > fl.s[k]))
    n = int(np.searchsorted(fl.ut, at))  # the robot's segments before it
    if not len(first) or not n:
        return {}
    moved = np.flatnonzero(np.diff(np.concatenate(([fl.kmax[0] - 1], fl.kmax[:n]))) > 0)
    last = max(int(fl.ut[moved[-1]]), int(fl.dt[first[-1]]))
    heard = fl.ut[:n][fl.ut[:n] > last]
    return dict(timer=bool(at - fl.ut[n - 1] >= 5000), since=round((at - last) / 1000, 1), back=round((at - int(heard[0])) / 1000, 1) if len(heard) else 0.0)


def stop(fl, a, b):
    """What held up the command that ended the stop from a to b (us)."""
    up = np.concatenate(([False], np.diff(fl.kmax) > 0)) if len(fl.kmax) else fl.kmax
    moved = fl.ut[up & (fl.ut > a) & (fl.ut <= b + 50000)].tolist()  # the acknowledgement of what ended it may come a little later
    edges = [a] + moved + ([] if moved and moved[-1] >= b else [b])
    i = int(np.argmax(np.diff(edges)))
    t0, t1 = edges[i], edges[i + 1]
    acked = fl.acked(t0)
    sent = np.flatnonzero((fl.dt > t0 - 5000) & (fl.dt < t1))
    copies = [k for k in sent if fl.again[k] and fl.e[k] > acked]
    res = dict(ms=(b - a) / 1000, still=(t1 - t0) / 1000, outstanding=fl.sent(t0) - acked, copies=len(copies))
    if res["still"] < res["ms"] / 2:
        res["why"] = "not read"
    elif copies:
        res["why"] = "lost, sent again"
        waits, before = [], None
        for k in copies:  # each copy's wait: since the broker had last sent the same bytes
            x = np.flatnonzero((fl.s[:k] <= fl.s[k]) & (fl.e[:k] > fl.s[k]))
            before = int(fl.dt[x[-1]]) if len(x) else int(fl.dt[k])
            waits.append((int(fl.dt[k]) - before) / 1000)
        res.update(wait=max(waits), **last_copy(fl, a, b))
    elif res["outstanding"] <= 0 and not (fl.dt[sent] < t0 + 500 * res["still"]).any():
        res["why"] = "nothing to send"
    else:
        res["why"] = "held on the way"
    return res


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("data")
    ap.add_argument("--least", type=int, default=300)
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--json")
    a = ap.parse_args()
    d = Path(a.data)
    h = headers(d / "tcp" / "robots.tcp")
    rows = [json.loads(x) for x in (d / "results.jsonl").read_text().splitlines() if x.strip()]
    out = defaultdict(lambda: dict(runs=0, stops=[], rtt=[], windowMax=0, full=[], copies=0, segments=0))
    for r in rows:
        if "error" in r:
            continue
        run = json.loads((d / "runs" / r["id"] / "run.json").read_text())
        for n, rb in (("esp0", "0"), ("esp2", "2")):
            if rb not in h or not (h[rb][0, 0] < run["startedUs"] and h[rb][-1, 0] > run["endedUs"]):
                continue
            seg = h[rb]
            seg = seg[(seg[:, 0] >= run["startedUs"] - 500000) & (seg[:, 0] <= run["endedUs"] + 500000)]
            if not (seg[:, 1] == 1).any():
                continue
            fl, t = Flow(seg), arrivals(run, n)
            v = out[f"{r['cond']}-{r['load']}", n]
            v["runs"] += 1
            v["rtt"] += fl.round_trips(run["startedUs"], run["endedUs"])
            v["windowMax"] = max(v["windowMax"], int(fl.w.max()))
            i0, i1 = np.searchsorted(fl.dt, (run["startedUs"], run["endedUs"]))
            k = np.searchsorted(fl.ut, fl.dt[i0:i1], side="right") - 1
            v["full"] += (fl.top[i0:i1] - fl.kmax[np.maximum(k, 0)] >= fl.w[np.maximum(k, 0)] - 200).tolist()
            v["copies"] += int(fl.again[i0:i1].sum())
            v["segments"] += int(i1 - i0)
            if len(t) and t[0] > run["startedUs"]:
                t = np.concatenate(([run["startedUs"]], t))
            for i in np.flatnonzero(np.diff(t) >= 1000 * a.least):
                s = dict(run=r["id"], at=round((t[i] - run["startedUs"]) / 1e6, 2), **stop(fl, t[i], t[i + 1]))
                v["stops"].append(s)
                if a.list:
                    print(f"{r['id']:24s} {n} at {s['at']:6.2f} s for {s['ms']:6.0f} ms: {s['why']:16s} nothing new acknowledged for {s['still']:6.0f} ms, "
                          f"{s['outstanding']:5d} B outstanding" + (f", {s['copies']} copies, longest wait for one {s['wait']:.0f} ms, the robot heard {s.get('back', 0):.0f} ms before the last"
                                                                    if "wait" in s else ""))
    print(f"\n# The robots' stops of {a.least} ms or more against their TCP headers, {d.name}\n")
    print("| Setting | Robot | Runs | Largest window (B) | Round trip, median / 95th (ms) | Window full (% of segments) | Sent again (%) | Stops | " +
          " | ".join(KINDS) + " |")
    print("|---|---|---|---|---|---|---|---|" + "---|" * len(KINDS))
    for (s, n), v in sorted(out.items()):
        c = defaultdict(list)
        for x in v["stops"]:
            c[x["why"]].append(x["ms"])
        q = np.percentile(v["rtt"], (50, 95)) if v["rtt"] else (float("nan"),) * 2
        print(f"| {s} | {n} | {v['runs']} | {v['windowMax']} | {q[0]:.0f} / {q[1]:.0f} | {100 * np.mean(v['full'] or [0]):.1f} | {100 * v['copies'] / max(v['segments'], 1):.2f} | {len(v['stops'])} | " +
              " | ".join(f"{len(c[w])} ({np.median(c[w]):.0f} ms, up to {max(c[w]):.0f})" if c[w] else "0"
                         for w in KINDS) + " |")
    if a.json:
        Path(a.json).write_text(json.dumps({f"{s} {n}": dict(runs=v["runs"], windowMax=v["windowMax"], rttMs=[round(float(x), 1) for x in (np.percentile(v["rtt"], (5, 25, 50, 75, 95, 99)) if v["rtt"] else [])],
                                                             windowFull=round(float(np.mean(v["full"] or [0])), 4), sentAgain=v["copies"], segments=v["segments"], stops=v["stops"])
                                             for (s, n), v in sorted(out.items())}, indent=1))


if __name__ == "__main__":
    sys.exit(main())
