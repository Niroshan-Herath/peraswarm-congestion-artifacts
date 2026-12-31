#!/usr/bin/env python3
"""The Block Ack agreements that a single-board computer's driver gave up, and its timeouts in a row before each.

The driver (uwe5622, reorder.c) holds the frames behind a missing one until its timer runs out. It counts the
timeouts in a row; the count goes back to zero when no frame is held any more. Above 60 the driver drops the
agreement (MAX_TIMEOUT_CNT, send_delba), and the access point, which still has frames of that traffic identifier
(TID), asks for one again. So a request for a TID for which the computer had an agreement shows on the air when
one was given up. Three reports, over the whole capture, the attempts that failed included:

1. every such request: the run (or attempt) it fell in; the longest row of timeouts just before it, from the replay
   of the driver's logic on the frames that the computer acknowledged (sniff_holds.replay), and how long that row
   lasted; how often the access point then asked, and how often the computer answered; when the computer last had
   something of its own to send (its last RTS), after which it was silent; and how many data frames it had still sent
   by then, from the sequence numbers that the access point acknowledged. A request long after the last Block Ack,
   without such a row and answered at once, is no such case: the computer had joined again and the capture had missed
   it (the access point had come back on another channel);
2. per setting: the longest row in any finished run (and the 10 s after it), for the TIDs of the video and voice
   classes;
3. with --data, each finished run in which an agreement was given up, by the periods between these moments (each the
   last Block Ack of the class from that computer): per computer, its place in the tick among those that then had an
   agreement, how many commands were lost, how long the others took, and how often the access point gave frames up
   (BARs) and got an answer to its first RTS of a tick. The JSON also keeps every command's delay at one receiver of
   each computer in these runs, for the paper's figure.

Why such a computer never answers and falls silent, from the driver's code: send_delba() queues a record of 9 bytes, but
sprdwl_do_work() reads it as the 18 bytes of an answer to a request (struct sprdwl_ba_event_data) and follows the
pointer in its second half, which was never set. That fault stops the driver's work queue, whose items run one after
another. The answers to further requests wait in it, and so does the return of used send buffers. There are 800 of these
(SDIO_TX_DATA_PORT), so the computer can send about as many more frames, and then nothing.

    python3 sniff_gaveup.py <capture prefix> <address list or its names-only copy> [--data DIR] [--json FILE] [--jobs 3]

Takes the capture as recorded (<prefix>.bin, .idx, .mk), in pieces, like sniff_agreements.py.
"""
import argparse
import bisect
import json
import os
import tempfile
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

import f8
from sniff_agreements import OVERLAP, PIECE
from sniff_holds import LATE_MS, acked_seqs, replay
from sniff_parse import decode, names_of
from sniff_split import markers

COMPUTERS = ("opi14", "opi20", "opi21")
LIMIT = 60  # the driver's MAX_TIMEOUT_CNT: it gives an agreement up when the count is above it
BEFORE = 90_000_000  # us: how far back the replay starts before a request
HELD = 1_000_000  # us: Block Acks over at least this long show that there was an agreement
LEAST = 500  # frames acknowledged in a run that the replay needs
TAIL = 10_000_000  # us: a row can go on after a run's last command
PAUSE = 5_000  # us without an RTS to a computer: the next one is its first of a tick (the ticks are 16.7 ms apart)
CTS_US = 100  # us: a CTS to the access point that comes sooner answers its RTS (as in sniff_cfend.py)
END = 1000  # ms at the end of a stream left out: with no newer frames the driver's window no longer moves


class Acks:
    """Block Acks and BARs as sniff_holds.acked_seqs takes them."""

    def __init__(self, x):
        self.t, self.ftype = x["t"], np.ones(len(x["t"]), dtype=int)
        self.sub, self.a1, self.a2, self.qos, self.seq, self.bm = (x[k] for k in ("sub", "a1", "a2", "qos", "seq", "bm"))

    def mask(self, ftype, sub):
        return (self.ftype == ftype) & (self.sub == sub)


def piece(args):
    """One piece's Block Acks from and to the computers and BARs to them, their own RTS, the access point's RTS to them and
    the CTS to it, and the frames about agreements and joins: columns, (offset, device), (offset, time, device or -1 for a
    CTS), [(offset, device, what, tid)]."""
    path, lo, hi, size, devs = args
    with tempfile.TemporaryDirectory() as tmp:
        with open(path, "rb") as f, open(tmp + "/p.bin", "wb") as g:
            f.seek(lo)
            g.write(f.read(min(hi + OVERLAP, size) - lo))
        fr = decode(tmp + "/p")[0]
    fr = fr[fr["off"] < hi - lo]
    off, ftype, sub = fr["off"] + lo, (fr["fc0"] >> 2) & 3, (fr["fc0"] >> 4).astype(int)
    a1, a2, own = fr["a1"].astype(int), fr["a2"].astype(int), list(devs)
    t, cb = fr["t"].astype(np.int64), fr["cb"].astype(np.int64)
    b11 = ((fr["phy"] >> 6) == 0) & (fr["rate"] < 8) & (cb >= 0)  # an 11b frame's time comes from its callback (sniff_runs.load)
    ofdm = ~b11 & (cb >= 0)
    if ofdm.any():
        t = np.where(b11, (cb - int(np.percentile((cb[ofdm] - t[ofdm]) % (1 << 32), 0.1))) % (1 << 32), t)
    k = np.flatnonzero((ftype == 1) & (((sub == 9) & (a1 == 0) & np.isin(a2, own)) | (((sub == 8) | (sub == 9)) & (a2 == 0) & np.isin(a1, own))))
    extra = fr["extra"][k]
    cols = dict(off=off[k], t32=t[k], sub=sub[k], a1=a1[k], a2=a2[k], qos=fr["qos"][k].astype(int), seq=fr["seq"][k].astype(np.int64),
                bm=extra.view("<u8").ravel() if extra.ndim == 2 else extra)
    r = np.flatnonzero((ftype == 1) & (sub == 11) & np.isin(a2, own))
    q = np.flatnonzero((ftype == 1) & (((sub == 11) & (a2 == 0) & np.isin(a1, own)) | ((sub == 12) & (a1 == 0))))
    events = []
    for i in np.flatnonzero((ftype == 0) & ((sub == 13) | (sub == 11)) & ((a1 == 0) | (a2 == 0))).tolist():
        dev = a1[i] if a2[i] == 0 else a2[i]
        if dev not in devs:
            continue
        if sub[i] == 11:
            if a2[i] == dev:
                events.append((int(off[i]), dev, "joins", None))
            continue
        by = int(fr["extra"][i]).to_bytes(8, "little")
        if by[0] == 3 and by[1] == 0 and a2[i] == 0:
            events.append((int(off[i]), dev, "asked", ((by[3] | by[4] << 8) >> 2) & 15))
        elif by[0] == 3 and by[1] == 1 and a2[i] == dev:
            events.append((int(off[i]), dev, "answered", ((by[5] | by[6] << 8) >> 2) & 15))
    return cols, (off[r], a2[r]), (off[q], t[q], np.where(sub[q] == 11, a1[q], -1)), events


def rows_of(x, dev, tid):
    """The replay's timeouts for one computer and TID: [(time us, the timeout's number in a row)], and the frames acknowledged."""
    acked, _ = acked_seqs(Acks(x), 0, dev, tid)
    return [(t, n) for t, why, n in replay(acked) if why == "timeout"] if acked else [], len(acked)


class Capture:
    """The capture's Block Acks (x), RTS and events, on this host's clock (us)."""

    def __init__(self, prefix, devs, jobs):
        self.devs, self.size = devs, os.path.getsize(prefix + ".bin")
        self.index = np.array([[int(v) for v in ln.split(",")] for ln in open(prefix + ".idx")
                               if ln.endswith("\n") and ln.count(",") == 2], dtype=np.int64)
        marks = [ln.rstrip("\n").split(",", 3) for ln in open(prefix + ".mk")]
        # every attempt: its offset, its run, and this host's clock less WSL's, which the runs' stamps use (us)
        self.begun = [(int(m[2]), m[3].split()[1], int(m[0]) - int(m[3].split()[2])) for m in marks if m[3].split()[0] == "start"]
        rows, _runs, _dropped, _least = markers(prefix + ".mk")
        open_, self.windows = {}, []  # the finished runs: from, to, name
        for _q, _u, off, text in rows:
            f = text.split()
            if f[0] == "start":
                open_[f[1]] = off
            elif f[0] == "end" and f[1] in open_:
                self.windows.append((open_.pop(f[1]), off, f[1]))
        pieces = [(prefix + ".bin", lo, min(lo + PIECE, self.size), self.size, devs) for lo in range(0, self.size, PIECE)]
        with ProcessPoolExecutor(jobs) as ex:
            parts = list(ex.map(piece, pieces))
        self.x = x = {k: np.concatenate([q[0][k] for q in parts]) for k in parts[0][0]}
        self.rts = tuple(np.concatenate([q[1][i] for q in parts]) for i in (0, 1))
        self.asks = tuple(np.concatenate([q[2][i] for q in parts]) for i in (0, 1, 2))
        self.events = sorted(e for q in parts for e in q[3])
        # one time base: this host's clock says roughly when a frame came, the sniffer's (32 bits, us) exactly
        self.h = self.hosts(x["off"])
        lag = int(np.median(((x["t32"] - self.h) % (1 << 32))[:2000]))
        exact = lambda t32, h: h + ((t32 - h) % (1 << 32) - lag + (1 << 31)) % (1 << 32) - (1 << 31)  # noqa: E731
        x["t"] = exact(x["t32"], self.h)
        self.asks = (exact(self.asks[1], self.hosts(self.asks[0])), self.asks[2])

    def hosts(self, off):
        return self.index[np.minimum(np.searchsorted(self.index[:, 2], off), len(self.index) - 1), 0]

    def host(self, off):
        return int(self.hosts(np.array([off]))[0])

    def cut(self, m):
        return {k: v[m] for k, v in self.x.items()}


def given_up(c):
    """Every request for a TID for which the computer had an agreement: a list of dicts."""
    out = []
    for dev, name in c.devs.items():
        mine = (c.x["sub"] == 9) & (c.x["a2"] == dev)
        for tid in range(8):
            b = np.flatnonzero(mine & ((c.x["qos"] >> 12) == tid))
            bo, bt, joined, gone = c.x["off"][b], c.x["t"][b], 0, False
            for off, who, what, of in c.events:
                if who != dev:
                    continue
                if what == "joins":
                    joined, gone = off, False
                if what != "asked" or of != tid or gone:
                    continue
                i, j = np.searchsorted(bo, [joined, off])
                if j - i < 2 or bt[j - 1] - bt[i] < HELD:
                    continue
                gone = True
                out.append(dict(device=name, tid=tid) | one_request(c, dev, tid, off, joined, int(bt[j - 1])))
    return sorted(out, key=lambda g: g["secs"])


def one_request(c, dev, tid, off, joined, last_ack):
    """What came before and after the first new request (at offset off)."""
    at, begin = c.host(off), c.index[0, 0]
    near = c.cut((c.x["off"] < off) & (c.x["t"] > last_ack - BEFORE) & (c.x["off"] >= joined))
    outs, _n = rows_of(near, dev, tid)
    d = dict(secs=round((at - begin) / 1e6, 1), attempt=None, row=0, rowSecs=0.0, sinceRow=None, sinceAck=round((at - last_ack) / 1e6, 1))
    if outs:
        m = max(range(len(outs)), key=lambda q: outs[q][1])
        first = next((q for q in range(m, -1, -1) if outs[q][1] == 1), 0)
        d |= dict(row=outs[m][1], rowSecs=round((outs[m][0] - outs[first][0]) / 1e6, 1), sinceRow=round((at - outs[m][0]) / 1e6, 1))
    until = next((o for o, w, e, _t in c.events if w == dev and e == "joins" and o > off), c.size)
    for e in ("asked", "answered"):
        d[e] = sum(1 for o, w, k, q in c.events if w == dev and k == e and q == tid and off <= o < until)
    d["sent"] = None if d["answered"] else own_frames(c, dev, at, joined, until)
    own = c.rts[0][(c.rts[1] == dev) & (c.rts[0] >= off) & (c.rts[0] < until)]
    d["lastOwn"] = round((c.host(own[-1]) - at) / 1e6) if len(own) else None
    d["silent"] = round((c.host(min(until, c.size) - 1) - c.host(own[-1])) / 1e6) if len(own) else None
    s = bisect.bisect_right([b[0] for b in c.begun], off) - 1
    if s >= 0:
        d |= dict(attempt=c.begun[s][1], lastAckMs=round((last_ack - c.begun[s][2]) / 1000))
    return d


def own_frames(c, dev, at, joined, until):
    """How many data frames the computer sent after the time at, by the sequence numbers in the access point's Block Acks."""
    up, n = Acks(c.cut((c.x["off"] >= joined) & (c.x["off"] < until) & (c.x["t"] > at - BEFORE))), 0
    for tid in range(8):
        acked, _ = acked_seqs(up, dev, 0, tid)
        new = [q for q, t in acked.items() if t >= at]
        if new:
            n += max(new) - max((q for q, t in acked.items() if t < at), default=min(new) - 1)
    return n


def longest_rows(c):
    """{(load, setting): [(the longest row in a run, computer, repeat)]}, finished runs only."""
    longest = defaultdict(list)
    for lo, hi, rid in c.windows:
        w = c.cut((c.x["off"] >= lo) & (c.h < c.host(hi) + TAIL))
        cond, load, rep = rid.rsplit("-", 2)
        for dev, name in c.devs.items():
            for tid in range(4, 8):
                outs, n = rows_of(w, dev, tid)
                if n >= LEAST:
                    longest[(load, cond)].append((max((q[1] for q in outs), default=0), name, rep))
    return longest


def turns(c, out, data):
    """The finished runs in which agreements were given up, by the periods between: (a list of dicts, one per period and
    computer; {run: {receiver: [every command's delay in ms, None if lost]}}, one receiver per computer)."""
    rows, trace = [], {}
    for rid in dict.fromkeys(g["attempt"] for g in out if g["row"] and not g["answered"]):
        f = Path(data) / "runs" / str(rid) / "run.json"
        if not f.exists():
            continue
        run = json.loads(f.read_text())
        stamps = np.array(run["stamps"], dtype=float)
        gave = {g["device"]: g for g in out if g["attempt"] == rid and stamps[0] < g["lastAckMs"] < stamps[-1]}
        if not gave:
            continue  # the record is another attempt's
        cuts = [stamps[0], *sorted(g["lastAckMs"] for g in gave.values()), stamps[-1] - END]
        shift = next(s for _o, r, s in reversed(c.begun) if r == rid)
        at = {n: f8.first_delays(run, n) for n in run["receivers"] if run["receivers"][n]["device"] in COMPUTERS}
        order = list(dict.fromkeys(run["receivers"][n]["device"] for n in at))  # as the commands are sent in each tick
        trace[rid] = {n: [round(at[n][s], 1) if s in at[n] else None for s in stamps] for n in
                      (next(n for n in at if run["receivers"][n]["device"] == d) for d in order)}
        for lo, hi in zip(cuts, cuts[1:]):
            agreed = [d for d in order if d not in gave or gave[d]["lastAckMs"] > lo]
            for dev in order:
                mine, tid = [n for n in at if run["receivers"][n]["device"] == dev], next(iter(gave.values()))["tid"]
                ticks = stamps[(stamps >= lo) & (stamps < hi)]
                took = np.array([at[n][s] for n in mine for s in ticks if s in at[n]])
                i = next(k for k, v in c.devs.items() if v == dev)
                w = c.cut((c.x["t"] >= lo * 1000 + shift) & (c.x["t"] < hi * 1000 + shift) & ((c.x["qos"] >> 12) == tid))
                asked, cts = c.asks[0][c.asks[1] == i], c.asks[0][c.asks[1] == -1]
                first = asked[1:][np.diff(asked) > PAUSE]
                first = first[(first >= lo * 1000 + shift) & (first < hi * 1000 + shift)]
                j = np.searchsorted(cts, first)
                rows.append(dict(run=rid, start=round((lo - stamps[0]) / 1000, 1), end=round((hi - stamps[0]) / 1000, 1), device=dev,
                                 place=agreed.index(dev) + 1 if dev in agreed else None, receivers=len(mine),
                                 lost=round(100 * (1 - len(took) / (len(ticks) * len(mine))), 2), mean=round(float(took.mean()), 1),
                                 median=round(float(np.median(took)), 1), p99=round(float(np.percentile(took, 99)), 1),
                                 late=round(100 * float((took > LATE_MS).mean()), 1),
                                 bars=round(int(((w["sub"] == 8) & (w["a1"] == i)).sum()) / (hi - lo) * 1000, 2),
                                 answered=round(100 * float(np.mean([q < len(cts) and cts[q] - a <= CTS_US for q, a in zip(j, first)])), 1)
                                 if dev in agreed and len(first) else None))
    return rows, trace


def table(heads, rows):
    print("| " + " | ".join(heads) + " |\n|" + "---|" * len(heads))
    for r in rows or [["none"] + [""] * (len(heads) - 1)]:
        print("| " + " | ".join(str(v) for v in r) + " |")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("capture")
    p.add_argument("names")
    p.add_argument("--data", help="the experiment's folder, with runs/<id>/run.json")
    p.add_argument("--json")
    p.add_argument("--jobs", type=int, default=3)
    a = p.parse_args()
    c = Capture(a.capture, {i: n for i, n in enumerate(names_of(a.names)) if n in COMPUTERS}, a.jobs)
    out, longest = given_up(c), longest_rows(c)
    rows3, trace = turns(c, out, a.data) if a.data else ([], {})

    print("## 1. The agreements that a computer's driver gave up\n")
    print(f"The driver gives one up at more than {LIMIT} timeouts in a row. Seconds since the capture began; the row and its length "
          "from the replay; the seconds from the last Block Ack to the first new request; the data frames that the computer still sent "
          "after that request; its last RTS of its own in seconds after it, and the seconds without one from then on, until it "
          "joined again or the capture ended.\n")
    table(("Computer", "TID", "At (s)", "Run", "Timeouts in a row", "Over (s)", "Since its last Block Ack (s)", "Asked again",
           "Answered", "Own frames after", "Last own RTS (s)", "Then silent (s)"),
          [(g["device"], g["tid"], round(g["secs"]), g["attempt"], g["row"], g["rowSecs"], g["sinceAck"], g["asked"], g["answered"],
            "-" if g["sent"] is None else g["sent"], g["lastOwn"], g["silent"]) for g in out])
    print("\n## 2. The longest row of timeouts in a finished run\n")
    order, rows = list(f8.CONDS), []
    for k in sorted(longest, key=lambda k: (f8.LOADS.index(k[0]), order.index(k[1]))):
        v = sorted(longest[k], reverse=True)
        rows.append((f"{k[1]}-{k[0]}", len(v), v[0][0], f"{v[0][1]}, {v[0][2]}", f"{np.median([q[0] for q in v]):g}"))
    table(("Setting", "Computers' runs", "Longest", "Where", "Median"), rows)
    if a.data:
        print("\n## 3. The runs with an agreement given up, by period\n")
        print(f"The place in the tick among the computers that then had an agreement; the commands at all of a computer's receivers, "
              f"late over {LATE_MS:g} ms after they were sent; the stream's last second left out.\n")
        keys = ("run", "start", "end", "device", "place", "receivers", "lost", "mean", "median", "p99", "late", "bars", "answered")
        table(("Run", "From (s)", "To (s)", "Computer", "Place", "Receivers", "Lost (%)", "Mean (ms)", "Median", "99th percentile",
               "Late (%)", "BARs/s", "A tick's first RTS answered (%)"), [["-" if q[k] is None else q[k] for k in keys] for q in rows3])
    if a.json:
        with open(a.json, "w") as f:
            json.dump(dict(limit=LIMIT, givenUp=out, turns=rows3, trace=trace,
                           longest={f"{k[1]}-{k[0]}": sorted(v, reverse=True) for k, v in longest.items()}), f, indent=0)


if __name__ == "__main__":
    main()
