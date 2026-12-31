#!/usr/bin/env python3
"""Why EF made the Pis' commands late on the quiet network: the over-the-air captures of F9, F10 and
F12 against f8.py's runs. Decode the capture first (sniff_parse.py --npz). Per setting:

1. The access point's RTS to the devices, and the NAV of its last Block Ack to the laptop (the
   broker's host). The laptop sends each tick's commands to the access point in the commands'
   access category; under EF (video) the access point's Block Ack carries the rest of the laptop's
   TXOP in its Duration (about 2.7 ms), and a station whose NAV is set may not answer an RTS. The
   share answered inside and outside that NAV, for the first RTS of an exchange (not a retry
   within 3 ms) and for all. Also the Duration of the laptop's own RTS (the time it reserves).
2. The frames the access point gave up: per device and TID, the sequence numbers never
   acknowledged in any Block Ack although later ones were, and whether a BAR moved the window past.
3. The commands that came late at the Pis (over 60 ms) against those skipped frames. Each run's
   host clock (the command stamps) is aligned to the sniffer's by the capture's own records
   (sniff_runs.host_clock; the capture's .idx file is needed); then the time from each skip on a Pi to
   the arrival of each late command at that Pi, against the same with the skips moved 25 ms.
   The Pis' driver (Unisoc UWE5622, sprdwl_ng) holds the frames after a missing one for reordering
   until its 100 ms timeout; it does not act on the access point's BAR. At a timeout it lets go only
   the frames up to the next missing one, and starts the timer again. So the driver's logic, as its
   source gives it (reorder.c), is also replayed on the frames each Pi acknowledged, which gives the
   moments at which it let held frames go; the late commands that arrived at such a moment, against
   the same with the moments moved.
4. Over the air: the pauses between frames newly acknowledged by a device (the commands come
   every 16.7 ms per receiver), so a hold in the device shows apart from one at the access point.
5. The access point's attempts to set up a Block Ack agreement (ADDBA) with each device, by TID
   and the device's answer (status 0 accepted, 1 unspecified failure, 37 declined); the rates of
   these frames, and their time on the air with the ACKs that answer them.
6. CF-End frames (the F10 capture on; F9's firmware did not keep them): a TXOP holder sends one to
   end its TXOP early, and it resets the NAV of the stations that hear it. Who sent them (their
   signal against the laptop's own RTS), how many of the Block Acks to the laptop were followed by
   one inside their NAV, and how soon.
7. Each device's NAV, modelled from the kept frames: every frame not sent by the device or to it,
   with a Duration, sets the NAV to the frame's end plus that Duration; a CF-End resets it (model
   A) or not (model B). The access point's RTS to the device answered, for first attempts and
   retries, when idle in both models, idle only because a CF-End reset it, and busy in both; for
   the Pis, the first attempts freed by a CF-End by time since it; and after such a first attempt
   went unanswered, the device's next answer and the access point's next BAR to it against the end
   of the NAV that the CF-End should have cleared. The model is a lower bound on what a device
   hears: the captures of F9-F12 keep CTS and ACK frames without their Duration, and all miss the
   frames the sniffer cannot decode (most of the laptop's data frames). From F13 on CTS and ACK
   frames set the NAV too, except the device's own CTS (one to the access point within 100 us of
   its RTS to the device) and ACKs to the access point, whose sender the frame does not give.

    python3 sniff_holds.py <capture prefix> <address list or its names-only copy> <data dir> [--by-device] [--json FILE]
        [--agreements FILE]

A long capture goes in parts (sniff_split.py): their prefixes, with commas between them.
--agreements (sniff_agreements.py's --json): the runs in which the computers had declined the commands' class are
listed apart, as settings with a ~ after the marking (ef~-quiet).
--by-device gives sections 2 and 4 per device rather than per kind (F12: opi14 and opi20 against opi21),
and adds section 8: per run, the laptop's bursts, the CF-Ends and the frames given up at each device, and
their ratios between settings, paired by repeat. --json: the replay's counts (3), per setting and per run, and per
run the frames given up at each computer per minute, in the commands' class.
"""
import argparse
import json
import math
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

import f8
from sniff_agreements import DECLINED, TID, declined_runs, setting_of
from sniff_parse import names_of
from sniff_runs import host_clock, load, windows

PIS = ("opi14", "opi20", "opi21")
ROBOTS = ("esp0", "esp2")
BA_AIR = 44  # a 32-byte Block Ack at 24 Mbit/s (us)
BURST_GAP = 5000  # us without a Block Ack to the laptop: its next frames are a new burst
LATE_MS = 60.0
WIN = (95.0, 125.0)  # a late command "after a skip": the skip 95-125 ms before its arrival
SHIFT_US = 25000
HOLD_US = 104000.0  # the driver's timeout: HZ/10, 25 ticks of 4 ms, and the tick by which Linux's timers round up
WINDOW = 64  # its reorder window (frames)
NEAR = (-4000.0, 20000.0)  # a late command "at a release": the first timeout of a hold takes 100-104 ms, and a frame
# given up still has to come again from the broker's TCP once the frames behind it are let go
MOVES = (25000.0, 50000.0)  # the releases moved, for comparison
FITS = [(w, HOLD_US) for w in (16, 32, 48, 96, 128)] + [(WINDOW, 1000.0 * t) for t in (96, 100, 108, 112)]  # other
# windows and timeouts, to see whether the late commands tell the driver's own apart (quiet network only)
OFDM_MBPS = {11: 6, 15: 9, 10: 12, 14: 18, 9: 24, 13: 36, 8: 48, 12: 54}  # the sniffer's rate codes
DSSS_MBPS = {0: 1, 1: 2, 2: 5.5, 3: 11, 5: 2, 6: 5.5, 7: 11}  # 5-7: short preamble
SIFS = 10


def mbps(phy, rate):
    """A non-HT frame's rate (Mbit/s); None for HT frames."""
    return None if phy >> 6 else OFDM_MBPS.get(rate, DSSS_MBPS.get(rate))


def airtime_us(phy, rate, length):
    """A non-HT frame's time on the air (us): its preamble and header, then the frame; HT: None."""
    m = mbps(phy, rate)
    if m is None:
        return None
    if rate in OFDM_MBPS:
        return 20 + 4 * math.ceil((22 + 8 * length) / (4 * m))
    return (192 if rate < 4 else 96) + length * 8 / m


_RATE_MBPS = np.full(256, np.nan)
for _k, _v in {**DSSS_MBPS, **OFDM_MBPS}.items():
    _RATE_MBPS[_k] = _v
NAV_G = np.int64(1) << 40  # spaces the NAV model's groups (between CF-Ends) apart in one running maximum
SINCE_BINS = (0, 100, 200, 400, 700, 1000, 1500, 2000)  # us since the CF-End
END_EDGES = (-10 ** 9, -1000, -500, -200, -100, 0, 100, 200, 500, 1000, 2000, 10 ** 9)  # us against the NAV's end


def airtimes(r):
    """airtime_us for each of a run's frames, as integers; 0 for HT frames."""
    m = _RATE_MBPS[r.rate]
    ofdm = np.isin(r.rate, list(OFDM_MBPS))
    with np.errstate(invalid="ignore", divide="ignore"):
        a = np.where(ofdm, 20 + 4 * np.ceil((22 + 8 * r.len.astype(np.float64)) / (4 * m)),
                     np.where(r.rate < 4, 192, 96) + r.len * 8 / m)
    return np.where(((r.phy >> 6) != 0) | np.isnan(a), 0, np.nan_to_num(a)).astype(np.int64)


def nav_model(r, ap, dev, air, cfe_t):
    """The access point's RTS to dev against dev's NAV as modelled from the kept frames (see 7 above).
    Per RTS: its time, first attempt (not a retry: the access point's RTS before it went to another
    device or over 3 ms before), answered (a CTS to the access point within 100 us), class (0 idle in
    both models, 1 idle only because a CF-End reset it, 2 busy in both, 3 busy in A only), the time
    since the last CF-End (us; -1: none) and the end of the NAV in model B."""
    rts_all = np.flatnonzero(r.mask(1, 11) & (r.a2 == ap))
    q = rts_all[r.a1[rts_all] == dev]
    tq = r.t[q]
    pos = np.searchsorted(rts_all, q)
    prev = np.where(pos > 0, rts_all[np.maximum(pos - 1, 0)], -1)
    first = ~((prev >= 0) & (r.a1[np.maximum(prev, 0)] == dev) & (tq - r.t[np.maximum(prev, 0)] < 3000))
    cts = r.t[r.mask(1, 12) & (r.a1 == ap)]
    j = np.searchsorted(cts, tq, side="right")
    ans = (j < len(cts)) & (np.where(j < len(cts), cts[np.minimum(j, len(cts) - 1)] if len(cts) else 0, 0) - tq <= 100)
    cf = (r.ftype == 1) & ((r.sub == 14) | (r.sub == 15))
    own = r.mask(1, 13) & (r.a1 == ap)  # an ACK to the access point may be the device's own
    ci = np.flatnonzero(r.mask(1, 12) & (r.a1 == ap))
    p = np.searchsorted(tq, r.t[ci], side="right") - 1
    if len(tq):
        own[ci[(p >= 0) & (r.t[ci] - tq[np.maximum(p, 0)] <= 100)]] = True  # the device's own CTS
    s = np.flatnonzero((r.dur > 0) & (r.dur < 32768) & ~r.mask(1, 10) & ~cf & ~own & (r.a1 != dev) & (r.a2 != dev))
    nav_a = nav_b = np.zeros(len(tq), dtype=np.int64)
    if len(s) and len(tq):
        ts, es = r.t[s], r.t[s] + air[s] + r.dur[s].astype(np.int64)
        cum_b = np.maximum.accumulate(es)
        cum_a = np.maximum.accumulate(np.searchsorted(cfe_t, ts, side="right").astype(np.int64) * NAV_G + es)
        k = np.searchsorted(ts, tq, side="left") - 1  # the setters before the RTS
        k0 = np.maximum(k, 0)
        nav_b = np.where(k >= 0, cum_b[k0], 0)
        gq = np.searchsorted(cfe_t, tq, side="right").astype(np.int64)
        same = (k >= 0) & (cum_a[k0] // NAV_G == gq)  # a setter since the last CF-End
        nav_a = np.where(same, cum_a[k0] - gq * NAV_G, 0)
    busy_a, busy_b = nav_a > tq, nav_b > tq
    cls = np.where(busy_a, np.where(busy_b, 2, 3), np.where(busy_b, 1, 0))
    lc = np.searchsorted(cfe_t, tq, side="right") - 1
    since = np.where(lc >= 0, tq - (cfe_t[np.maximum(lc, 0)] if len(cfe_t) else 0), -1)
    return tq, first, ans, cls, since, nav_b


class Run:
    """One run's frames (time-ordered) from the capture."""

    def __init__(self, c, i0, i1):
        o = np.argsort(c["time"][i0:i1], kind="stable")
        self.t = c["time"][i0:i1][o]
        for k in ("ftype", "sub", "a1", "a2", "dur", "seq", "qos", "bm", "fc1", "phy", "rate", "len", "rssi"):
            setattr(self, k, c[k][i0:i1][o])
        self.a1 = self.a1.astype(int)
        self.a2 = self.a2.astype(int)
        self.secs = (self.t[-1] - self.t[0]) / 1e6

    def mask(self, ftype, sub):
        return (self.ftype == ftype) & (self.sub == sub)


def rts_vs_nav(r, ap, laptop, group):
    """(inside, answered, first attempt) for the access point's RTS to the devices in group."""
    ba_l = np.flatnonzero(r.mask(1, 9) & (r.a2 == ap) & (r.a1 == laptop) & (r.dur > 0))
    nav_end = np.maximum.accumulate(r.t[ba_l] + BA_AIR + r.dur[ba_l].astype(np.int64)) if len(ba_l) else np.zeros(0, np.int64)
    cts = r.t[r.mask(1, 12) & (r.a1 == ap)]
    rts_all = np.flatnonzero(r.mask(1, 11) & (r.a2 == ap))
    q = rts_all[np.isin(r.a1[rts_all], group)]
    j = np.searchsorted(cts, r.t[q], side="right")
    ans = (j < len(cts)) & (np.where(j < len(cts), cts[np.minimum(j, len(cts) - 1)], 0) - r.t[q] <= 100)
    k = np.searchsorted(r.t[ba_l], r.t[q], side="right") - 1
    inside = (k >= 0) & (r.t[q] < np.where(k >= 0, nav_end[np.maximum(k, 0)] if len(nav_end) else 0, 0))
    # a retry: the access point's previous RTS (to anyone) went to the same device within 3 ms
    pos = np.searchsorted(rts_all, q)
    prev = np.where(pos > 0, rts_all[np.maximum(pos - 1, 0)], -1)
    retry = (prev >= 0) & (r.a1[np.maximum(prev, 0)] == r.a1[q]) & (r.t[q] - r.t[np.maximum(prev, 0)] < 3000)
    return inside, ans, ~retry


def bar_chains(r, ap, dev, tid):
    """For each BAR from the access point to dev (TID tid): the RTS to dev just before it, each
    within 3 ms of the next (the attempts the access point made before giving the frames up), how
    many of those were answered, and the BAR's rate (Mbit/s)."""
    rts_i = np.flatnonzero(r.mask(1, 11) & (r.a2 == ap) & (r.a1 == dev))
    cts = r.t[r.mask(1, 12) & (r.a1 == ap)]
    out = []
    for b in np.flatnonzero(r.mask(1, 8) & (r.a2 == ap) & (r.a1 == dev) & ((r.qos >> 12) == tid)).tolist():
        k, last, chain = np.searchsorted(r.t[rts_i], r.t[b]) - 1, r.t[b], []
        while k >= 0 and last - r.t[rts_i[k]] < 3000:
            chain.append(r.t[rts_i[k]])
            last = r.t[rts_i[k]]
            k -= 1
        j = np.searchsorted(cts, np.array(chain, dtype=np.int64), side="right")
        answered = int(((j < len(cts)) & (np.where(j < len(cts), cts[np.minimum(j, len(cts) - 1)], 0)
                                          - np.array(chain, dtype=np.int64) <= 100)).sum()) if chain else 0
        out.append((len(chain), answered, mbps(int(r.phy[b]), int(r.rate[b]))))
    return out


def acked_seqs(r, ap, dev, tid):
    """Sequence number (unwrapped) -> the time it was first acknowledged by dev; and the BARs
    from the access point to dev: (time, unwrapped start)."""
    is_ba = r.mask(1, 9) & (r.a2 == dev) & (r.a1 == ap) & ((r.qos >> 12) == tid)
    is_bar = r.mask(1, 8) & (r.a2 == ap) & (r.a1 == dev) & ((r.qos >> 12) == tid)
    s = np.flatnonzero(is_ba | is_bar)
    acked, bars, last, cur = {}, [], None, 0
    for tt, bar, ssn, bm in zip(r.t[s].tolist(), is_bar[s].tolist(), (r.seq[s].astype(np.int64) >> 4).tolist(),
                                r.bm[s].tolist()):
        if last is None:
            cur = 100000 + ssn
        else:
            d = (ssn - last) % 4096
            cur += d - 4096 if d >= 2048 else d
        last = ssn
        if bar:
            bars.append((tt, cur))
            continue
        while bm:
            low = bm & -bm
            acked.setdefault(cur + low.bit_length() - 1, tt)
            bm ^= low
    return acked, bars


def skips(acked, bars):
    """The skipped sequence numbers: (time the frames after it were first acknowledged, moved past
    by a BAR: the BAR's time less that time, or None)."""
    if not acked:
        return []
    sns = np.array(sorted(acked))
    first = np.array([acked[x] for x in sns])
    later_first = np.minimum.accumulate(first[::-1])[::-1]
    bt = np.array([b[0] for b in bars]) if bars else np.zeros(0)
    bs = np.array([b[1] for b in bars]) if bars else np.zeros(0)
    out = []
    for i in np.flatnonzero((np.diff(sns) > 1) & (np.diff(sns) < 64)).tolist():
        t_after = later_first[i + 1]
        for x in range(int(sns[i]) + 1, int(sns[i + 1])):
            m = (bs > x) & (bt >= t_after - 50000)
            out.append((t_after, float(bt[m].min() - t_after) if m.any() else None))
    return out


def replay(acked, window=WINDOW, hold=HOLD_US):
    """When the Pis' driver let frames go that it had held behind a missing one: (time us, why, the timeout's
    number in a row). acked: sequence number -> when first acknowledged. As its reorder.c does it: a frame
    after a missing one is held and starts the timer if none runs (reorder_msdu_process); the missing frame
    lets go those that follow it in order ("filled"); a frame a window or more past the window's start moves it
    and lets go what it leaves behind ("window", greater_than_seqhi); when the timer ends, the window moves to
    the first frame held, those in order go ("timeout", ba_reorder_timeout). The timer starts again whenever
    frames are still held after the window has moved."""
    ev = sorted((t, sn) for sn, t in acked.items())
    start = min(sn for t, sn in ev if t == ev[0][0])
    held, timer, row, out = set(), None, 0, []
    for t, sn in ev:
        while timer is not None and timer <= t:
            row += 1
            out.append((timer, "timeout", row))
            start = min(held)
            while start in held:
                held.discard(start)
                start += 1
            timer = timer + hold if held else None
            row = row if held else 0
        if sn < start:
            continue
        if sn == start and not held:
            start += 1
            continue
        moved = sn > start + window - 1
        if moved:
            before = len(held)
            start = sn - (window - 1)
            held = {x for x in held if x >= start}
            while start in held:
                held.discard(start)
                start += 1
            if len(held) < before:
                out.append((t, "window", 0))
        held.add(sn)
        if sn == start:
            if len(held) > 1:
                out.append((t, "filled", 0))
            while start in held:
                held.discard(start)
                start += 1
            timer = t + hold if held else None
        elif timer is None or moved:
            timer = t + hold
        row = row if held else 0
    return out


def at_release(late, rel, move=0.0):
    """Which of the (sorted) arrivals came within NEAR of a (sorted) release."""
    return np.searchsorted(rel + move, late - NEAR[0], side="right") > np.searchsorted(rel + move, late - NEAR[1])


def addba(r, ap, names):
    """(device, kind, key) -> count: ADDBA requests (TID), responses ((TID, status)), and each
    frame's rate ("rate", (request or response, Mbit/s)); and device -> the time on the air (us) of
    these frames and of the ACKs that answer them (a SIFS later)."""
    out, air = Counter(), Counter()
    acks = np.flatnonzero(r.mask(1, 13))
    q = np.flatnonzero(r.mask(0, 13))
    for i in q.tolist():
        b = int(r.bm[i])
        by = [(b >> (8 * j)) & 0xFF for j in range(8)]
        if by[0] != 3 or by[1] > 1:  # Block Ack category: ADDBA request (0) or response (1)
            continue
        src, dst = r.a2[i], r.a1[i]
        dev = dst if src == ap else src
        if (src != ap and dst != ap) or dev == ap or dev >= len(names):
            continue
        d = names[dev]
        if by[1] == 0:
            out[(d, "request", ((by[3] | by[4] << 8) >> 2) & 0xF)] += 1
        else:
            out[(d, "response", (((by[5] | by[6] << 8) >> 2) & 0xF, by[3] | by[4] << 8))] += 1
        out[(d, "rate", ("request" if by[1] == 0 else "response", mbps(int(r.phy[i]), int(r.rate[i]))))] += 1
        a = airtime_us(int(r.phy[i]), int(r.rate[i]), int(r.len[i]))
        if a is None:
            continue
        air[d] += a
        j = acks[np.searchsorted(r.t[acks], r.t[i] + 1):][:1]  # the next ACK, if it answers this frame
        if len(j) and r.a1[j[0]] == src and r.t[j[0]] - r.t[i] <= a + SIFS + 70:
            aa = airtime_us(int(r.phy[j[0]]), int(r.rate[j[0]]), int(r.len[j[0]]))
            air[d] += SIFS + (aa or 0)
    return out, air


def opened_by(r, ap, pis):
    """What opened each exchange that was acknowledged to the access point, by an ACK (from any device) or by a
    Block Ack from a Pi: its CTS to itself, its RTS, or a frame the sniffer did not see. Between them may lie
    only the access point's data frames, decoded or not."""
    n = np.arange(len(r.t))
    data = (r.ftype > 2) | ((r.ftype == 2) & (r.a2 == ap))
    last = np.maximum.accumulate(np.where(data, -1, n))
    before = np.concatenate(([-1], last[:-1]))  # the last frame before each that is not such data
    cts, rts = r.mask(1, 12) & (r.a1 == ap), r.mask(1, 11) & (r.a2 == ap)
    out = Counter()
    for kind, m in (("ACK", r.mask(1, 13) & (r.a1 == ap)), ("Block Ack", r.mask(1, 9) & (r.a1 == ap) & np.isin(r.a2, pis))):
        i = np.flatnonzero(m)
        j = before[i]
        near = (j >= 0) & (r.t[i] - r.t[j] < 4000)
        answer = near & cts[j] & (j > 0) & rts[j - 1] & (r.t[j] - r.t[j - 1] < 120)  # a station's CTS to its RTS
        out[f"{kind}: its RTS"] += int((answer | (near & rts[j])).sum())
        out[f"{kind}: its CTS to itself"] += int((near & cts[j] & ~answer).sum())
        out[f"{kind}: not seen"] += int((~near | ~(cts[j] | rts[j])).sum())
    return out


def capture_runs(prefixes, clocks=True):
    """Each run's id, its window, the frames of the capture's part that holds it, and, if asked, its clock
    (host_clock; None without)."""
    for prefix in prefixes.split(","):
        c, offset = load(prefix)
        z = np.load(prefix + ".frames.npz")
        c["len"], c["rssi"] = z["len"], z["rssi"]
        clock_of = host_clock(prefix, c, offset) if clocks else {}
        for rid, w in windows(prefix).items():
            yield rid, w, c, clock_of.get(rid)


def main():
    ap_ = argparse.ArgumentParser()
    ap_.add_argument("prefix", help="the capture's prefix, or its parts' with commas between them")
    ap_.add_argument("macs")
    ap_.add_argument("data")
    ap_.add_argument("--by-device", action="store_true",
                     help="the frames given up, the BARs and the pauses (sections 2 and 4) per device, not per kind")
    ap_.add_argument("--json", default="", help="also write the replay's counts (section 3) to this file")
    ap_.add_argument("--agreements", default="", help="sniff_agreements.py's JSON: lists the runs apart in which the computers "
                                                      "had declined the commands' class")
    a = ap_.parse_args()
    declined = declined_runs(a.agreements)
    names = names_of(a.macs)
    idx = {n: i for i, n in enumerate(names)}
    AP, LAPTOP = idx["ap"], idx["laptop"]
    pis, robots = [idx[d] for d in PIS], [idx[d] for d in ROBOTS]
    order = list(f8.CONDS)
    nav = defaultdict(lambda: np.zeros(4, dtype=np.int64))
    sk = defaultdict(lambda: defaultdict(list))
    pauses = defaultdict(lambda: defaultdict(list))
    churn = defaultdict(Counter)
    airs = defaultdict(Counter)
    durs = defaultdict(list)
    chains = defaultdict(list)
    secs = defaultdict(float)
    timing = defaultdict(lambda: defaultdict(list))
    cfends = defaultdict(list)
    lrts, lsig = defaultdict(list), defaultdict(list)  # the laptop's RTS: Duration, signal
    asig = defaultdict(list)  # the signal of the access point's RTS
    swaps = defaultdict(Counter)  # how the access point and the Pis exchange frames (--json)
    opens = defaultdict(Counter)  # and what opened the exchanges acknowledged to it (--json)
    ba_cfe = defaultdict(lambda: [0, 0])  # Block Acks to the laptop with a Duration; followed by a CF-End in their NAV
    ba_cfe_first = defaultdict(list)  # from such a Block Ack to its first CF-End (us)
    navm = defaultdict(lambda: [0, 0])  # (setting, kind, class, first attempt) -> [RTS, answered]
    navt = defaultdict(lambda: [0, 0])  # (setting, bin) -> the Pis' first attempts freed by a CF-End
    recov = defaultdict(list)  # (setting, "answer" or "BAR") -> against the end of the NAV in model B (us)
    failed = Counter()  # setting -> the Pis' first attempts freed by a CF-End and not answered
    per_run = defaultdict(dict)  # run -> the laptop's bursts/s; per minute, CF-Ends and each device's frames given up (8)
    aligned, firsts, waits = [], [], []
    back = defaultdict(lambda: dict(late=0, at=0, atTimeout=0, moved=[0] * len(MOVES), releases=Counter(), rows=defaultdict(lambda: [0, 0]),
                                    since=np.zeros(63, dtype=np.int64), sinceMoved=np.zeros(63, dtype=np.int64),
                                    fitLate=0, fits=[0] * len(FITS)))  # the replay, per setting
    back_run = {}  # and per run: late commands, those at a release, those with the releases moved
    got_run = {}  # run -> the commands that arrived at the computers' receivers, and those over 60 ms late
    up_run = defaultdict(dict)  # run -> computer -> its frames given up per minute, in the commands' TID
    for rid, w, c, clock in capture_runs(a.prefix):
        setting, load_ = setting_of(rid, declined), rid.rsplit("-", 2)[1]
        own = TID[f8.CONDS[rid.rsplit("-", 2)[0]]["ef"]]  # the commands' TID
        i0, i1 = np.searchsorted(c["off"], [w["off0"], w["off1"]])
        if i1 - i0 < 1000:
            continue
        r = Run(c, i0, i1)
        secs[setting] += r.secs
        bl = r.mask(1, 9) & (r.a2 == AP) & (r.a1 == LAPTOP)
        for tid in (0, 5, 6):
            durs[(setting, tid)] += r.dur[bl & ((r.qos >> 12) == tid)].tolist()
        if bl.any():  # the laptop's bursts, in the category that carried most of its frames
            tid = np.bincount((r.qos[bl] >> 12).astype(np.int64)).argmax()
            up = np.sort(r.t[bl & ((r.qos >> 12) == tid)])
            per_run[rid]["Bursts/s"] = (1 + int((np.diff(up) > BURST_GAP).sum())) / r.secs
        # CF-End frames (the F10 capture on): who sent them, and whether they fell inside the NAV of the
        # access point's last Block Ack to the laptop
        ba_t = r.t[bl & (r.dur > 0)]
        nav_end = ba_t + BA_AIR + r.dur[bl & (r.dur > 0)].astype(np.int64)
        for i in np.flatnonzero((r.ftype == 1) & ((r.sub == 14) | (r.sub == 15))).tolist():
            k = int(np.searchsorted(ba_t, r.t[i])) - 1
            cfends[setting].append(dict(sub=int(r.sub[i]), a2=int(r.a2[i]), rssi=int(r.rssi[i]),
                                        rate=mbps(int(r.phy[i]), int(r.rate[i])),
                                        since=float(r.t[i] - ba_t[k]) if k >= 0 else None,
                                        inside=bool(k >= 0 and r.t[i] < nav_end[k])))
        lap_rts = r.mask(1, 11) & (r.a2 == LAPTOP)
        lrts[setting] += r.dur[lap_rts].tolist()
        lsig[setting] += r.rssi[lap_rts].tolist()
        asig[setting] += r.rssi[r.mask(1, 11) & (r.a2 == AP)].tolist()
        for k_, m_ in (("apRtsToPis", r.mask(1, 11) & (r.a2 == AP) & np.isin(r.a1, pis)), ("piBlockAcks", r.mask(1, 9) & (r.a1 == AP) & np.isin(r.a2, pis)),
                       ("acksToAp", r.mask(1, 13) & (r.a1 == AP)), ("apDataToPis", (r.ftype == 2) & (r.a2 == AP) & np.isin(r.a1, pis))):
            swaps[setting][k_] += int(m_.sum())
        for k_, v_ in opened_by(r, AP, pis).items():
            opens[setting][k_] += v_
        cfe_t = r.t[(r.ftype == 1) & ((r.sub == 14) | (r.sub == 15))]
        per_run[rid]["CF-End"] = len(cfe_t) / (r.secs / 60)
        if len(ba_t):
            lo = np.searchsorted(cfe_t, ba_t, side="right")
            hi = np.searchsorted(cfe_t, nav_end, side="right")
            ba_cfe[setting][0] += len(ba_t)
            ba_cfe[setting][1] += int((hi > lo).sum())
            ba_cfe_first[setting] += (cfe_t[lo[hi > lo]] - ba_t[hi > lo]).tolist()
        # each device's NAV, modelled (7)
        air = airtimes(r)
        for d in PIS + ROBOTS:
            tq, first, ans, cls, since, nav_b = nav_model(r, AP, idx[d], air, cfe_t)
            kind = "Pi" if d in PIS else "robot"
            for cl in (0, 1, 2):
                for f_ in (True, False):
                    m = (cls == cl) & (first == f_)
                    navm[(setting, kind, cl, f_)][0] += int(m.sum())
                    navm[(setting, kind, cl, f_)][1] += int((m & ans).sum())
            if d not in PIS:
                continue
            f = (cls == 1) & first & (since >= 0)
            for s_, a_ in zip(since[f].tolist(), ans[f].tolist()):
                b = max(x for x in SINCE_BINS if s_ >= x)
                navt[(setting, b)][0] += 1
                navt[(setting, b)][1] += int(a_)
            t_ans = tq[ans]
            bars = np.sort(r.t[r.mask(1, 8) & (r.a2 == AP) & (r.a1 == idx[d])])
            for i in np.flatnonzero(f & ~ans).tolist():
                failed[setting] += 1
                j = np.searchsorted(t_ans, tq[i], side="right")
                if j < len(t_ans) and t_ans[j] - tq[i] < 20000:
                    recov[(setting, "answer")].append(int(t_ans[j] - nav_b[i]))
                j = np.searchsorted(bars, tq[i], side="right")
                if j < len(bars) and bars[j] - tq[i] < 20000:
                    recov[(setting, "BAR")].append(int(bars[j] - nav_b[i]))
        for g, grp in ((0, pis), (1, robots)):
            inside, ans, first = rts_vs_nav(r, AP, LAPTOP, grp)
            for f_ in (0, 1):
                m = first if f_ else np.ones(len(ans), dtype=bool)
                nav[(setting, g, f_)] += [int((m & inside).sum()), int((m & inside & ans).sum()),
                                          int((m & ~inside).sum()), int((m & ~inside & ans).sum())]
        counts, air = addba(r, AP, names)
        churn[setting] += counts
        airs[setting] += air
        pi_skips, pi_acked = {}, {}
        for d in PIS + ROBOTS:
            k = idx[d]
            kind = d if a.by_device else ("Pi" if d in PIS else "robot")
            for tid in (0, 5):
                chains[(setting, kind, tid)] += bar_chains(r, AP, k, tid)
            tids = r.qos[r.mask(1, 9) & (r.a2 == k) & (r.a1 == AP)] >> 12
            main_tid, most = None, 0
            for tid in np.unique(tids).tolist():
                acked, bars = acked_seqs(r, AP, k, tid)
                if len(acked) < 20:
                    continue
                s = skips(acked, bars)
                p = sk[(setting, kind, tid)]
                p["acked"].append(len(acked))
                p["skipped"].append(len(s))
                p["secs"].append(r.secs)
                p["bar"] += [x[1] / 1000 for x in s if x[1] is not None]
                p["nobar"].append(sum(x[1] is None for x in s))
                if tid == own and d in PIS:
                    up_run[rid][d] = round(len(s) / (r.secs / 60), 1)
                if tid == 5 and d in PIS:
                    pi_skips[d] = np.unique(np.array([x[0] for x in s], dtype=np.int64))
                if len(acked) > most:
                    main_tid, most, main_first = tid, len(acked), np.sort(np.array(list(acked.values())))
                    per_run[rid][d] = len(s) / (r.secs / 60)
                    if d in PIS and load_ == "quiet":
                        pi_acked[d] = acked
                if d in PIS and tid == own and tid > 3 and len(acked) >= 500:  # under load, only the priority classes are replayed
                    pi_acked[d] = acked
            if main_tid is not None:
                # the TID that carried the commands: the one with the most frames
                gaps = np.diff(main_first) / 1000
                pp = pauses[(setting, kind)]
                pp["secs"].append(r.secs)
                pp["frames"].append(len(main_first))
                pp["tids"].append(main_tid)
                pp["pauses"] += gaps[gaps > 60].tolist()
        # late commands at the Pis against the skips, on one clock
        run_path = Path(a.data) / "runs" / rid / "run.json"
        check = setting.replace(DECLINED, "") in ("q0-quiet", "ef-quiet") and bl.sum() > 1000
        if not run_path.exists():
            continue
        run = json.loads(run_path.read_text())
        dls = [x for n in run["dumps"] if run["receivers"][n]["device"] in PIS for x in f8.first_delays(run, n).values()]
        got_run[rid] = len(dls), sum(x > LATE_MS for x in dls)
        if not (pi_skips or pi_acked or check) or clock is None:
            continue
        to_sniff, drift, wait = clock
        if check:  # the alignment does not use the laptop's uplink: it must follow each tick within a few ms
            x = to_sniff(np.array(run["stamps"], dtype=np.float64) * 1000)
            up = np.sort(r.t[bl])
            j = np.searchsorted(up, x)
            firsts.append(float(np.percentile(up[j[j < len(up)]] - x[j < len(up)], 5)) / 1000)
        aligned.append((rid, drift))
        waits.append(wait / 1000)
        b, br = back[setting], [0, 0] + [0] * len(MOVES)
        for d, acked in pi_acked.items():
            rel = replay(acked)
            late = np.sort(np.array([to_sniff((s_ + dl) * 1000) for n in run["dumps"] if run["receivers"][n]["device"] == d
                                     for s_, dl in f8.first_delays(run, n).items() if dl > LATE_MS]))
            b["releases"].update(x[1] for x in rel)
            t_all, t_out = np.array([x[0] for x in rel]), np.array([x[0] for x in rel if x[1] == "timeout"])
            for t_, why, row in rel:
                if why == "timeout":
                    j = np.searchsorted(late, t_ + NEAR[0])
                    b["rows"][min(row, 4)][0] += 1
                    b["rows"][min(row, 4)][1] += int(j < len(late) and late[j] <= t_ + NEAR[1])
            if not len(late):
                continue
            hit = [at_release(late, t_all, m).sum() for m in (0.0,) + MOVES]
            br = [x + int(y) for x, y in zip(br, [len(late)] + hit)]
            b["atTimeout"] += int(at_release(late, t_out).sum())
            if setting.endswith("-quiet") and len(late) >= 100:
                b["fitLate"] += len(late)
                b["fits"] = [x + int(at_release(late, np.array([y[0] for y in replay(acked, *fit)])).sum()) for x, fit in zip(b["fits"], FITS)]
            for key_, m in (("since", 0.0), ("sinceMoved", MOVES[-1])):  # since the last release (2 ms bins from -4)
                if len(t_all):
                    j = np.searchsorted(t_all + m, late - NEAR[0], side="right") - 1
                    x = (late[j >= 0] - t_all[j[j >= 0]] - m - NEAR[0]) // 2000
                    b[key_] += np.bincount(np.minimum(x, 62).astype(np.int64), minlength=63)
        b["late"] += br[0]
        b["at"] += br[1]
        b["moved"] = [x + y for x, y in zip(b["moved"], br[2:])]
        back_run[rid] = br
        for d, skt in pi_skips.items():
            if not len(skt):
                continue
            arr = {"late": [], "all": []}
            for n in (n for n in run["dumps"] if run["receivers"][n]["device"] == d):
                for s_, dl in f8.first_delays(run, n).items():
                    x = to_sniff((s_ + dl) * 1000)
                    arr["all"].append(x)
                    if dl > LATE_MS:
                        arr["late"].append(x)
            for lab in ("late", "all"):
                xs = np.sort(np.array(arr[lab]))
                for shift, key in ((0, ""), (SHIFT_US, " moved")):
                    s2 = skt + shift
                    lo = np.searchsorted(s2, xs - 300000)
                    hi = np.searchsorted(s2, xs, side="right")
                    hit = []
                    for x, l_, h_ in zip(xs.tolist(), lo.tolist(), hi.tolist()):
                        dd = (x - s2[l_:h_]) / 1000
                        if lab == "late":
                            timing[setting]["since" + key] += dd.tolist()
                        hit.append(bool(((dd >= WIN[0]) & (dd <= WIN[1])).any()))
                    timing[setting][lab + key] += hit
            late = np.sort(np.array(arr["late"]))
            lo = np.searchsorted(late, skt + WIN[0] * 1000)
            hi = np.searchsorted(late, skt + WIN[1] * 1000, side="right")
            timing[setting]["held"] += (hi > lo).tolist()

    def key(s):  # the settings in f8's order, each on the quiet network first
        cond, load_ = s.rsplit("-", 1)
        return (f8.LOADS.index(load_) if load_ in f8.LOADS else 9, order.index(cond.rstrip(DECLINED)), cond)
    settings = sorted(secs, key=key)
    print("## 1. The access point's RTS and the NAV of its Block Acks to the laptop\n")
    print("The Duration of the access point's Block Acks to the laptop (the NAV they set, us), by TID: how many, "
          "the median and the 10th-90th percentiles.\n")
    print("| Setting | TID 0 | TID 5 | TID 6 |")
    print("|---|---|---|---|")
    for s in settings:
        cells = []
        for tid in (0, 5, 6):
            x = np.array(durs[(s, tid)])
            cells.append(f"{len(x)}: {np.median(x):.0f} ({np.percentile(x, 10):.0f}-{np.percentile(x, 90):.0f})"
                         if len(x) >= 20 else "–")
        print(f"| {s} | " + " | ".join(cells) + " |")
    print()
    print("The Duration of the laptop's RTS to the access point (us: the time its TXOP reserves): how many, the median "
          "and the 10th-90th percentiles.\n")
    print("| Setting | Laptop's RTS |")
    print("|---|---|")
    for s in settings:
        x = np.array(lrts[s])
        print(f"| {s} | " + (f"{len(x)}: {np.median(x):.0f} ({np.percentile(x, 10):.0f}-{np.percentile(x, 90):.0f})"
                             if len(x) >= 20 else "–") + " |")
    print()
    print("Per setting: the share of the access point's RTS to the devices answered with a CTS, for those inside "
          "the NAV of the access point's last Block Ack to the laptop and those outside it (in brackets: how many); "
          "first attempts (not a retry within 3 ms) and all.\n")
    print("| Setting | Pis, first: inside | outside | Pis, all: inside | outside | Robots, all: inside | outside |")
    print("|---|---|---|---|---|---|---|")
    fmt = lambda v: (f"{v[1] / v[0]:.3f} ({v[0]})" if v[0] else "–", f"{v[3] / v[2]:.3f} ({v[2]})" if v[2] else "–")  # noqa: E731
    for s in settings:
        p1, p0, r0 = fmt(nav[(s, 0, 1)]), fmt(nav[(s, 0, 0)]), fmt(nav[(s, 1, 0)])
        print(f"| {s} | {p1[0]} | {p1[1]} | {p0[0]} | {p0[1]} | {r0[0]} | {r0[1]} |")

    print("\n## 2. The frames the access point gave up\n")
    print("Per setting, device kind and TID: frames acknowledged; sequence numbers skipped (never acknowledged "
          "though later ones were) per device-minute and per 1,000 frames; of those, moved past by a BAR "
          "(median ms from the BAR to the first later frame acknowledged; negative: the BAR came first), or by "
          "nothing seen.\n")
    print("| Setting | Devices | TID | Acknowledged | Skipped/min | Skipped per 1,000 | Moved by a BAR | BAR, median (ms) | No BAR seen |")
    print("|---|---|---|---|---|---|---|---|---|")
    for (s, kind, tid), p in sorted(sk.items(), key=lambda kv: (key(kv[0][0]), kv[0][1], kv[0][2])):
        if sum(p["acked"]) < 1000:
            continue
        mins = sum(p["secs"]) / 60
        n = sum(p["skipped"])
        print(f"| {s} | {kind} | {tid} | {sum(p['acked'])} | {n / mins:.1f} | {1000 * n / sum(p['acked']):.1f} | "
              f"{len(p['bar'])} | {np.median(p['bar']) if p['bar'] else float('nan'):.1f} | {sum(p['nobar'])} |")
    print("\nThe access point's BARs: per setting, device kind and TID, how many; the RTS to the device in the chain "
          "just before each (each within 3 ms of the next): the median and the 10th-90th percentiles, and the share "
          "of them answered; the BARs' rates (Mbit/s: count).\n")
    print("| Setting | Devices | TID | BARs | RTS before, median (10th-90th) | Answered | Rates |")
    print("|---|---|---|---|---|---|---|")
    for (s, kind, tid), ch in sorted(chains.items(), key=lambda kv: (key(kv[0][0]), kv[0][1], kv[0][2])):
        if len(ch) < 20:
            continue
        n = np.array([x[0] for x in ch])
        rates = Counter(x[2] for x in ch)
        print(f"| {s} | {kind} | {tid} | {len(ch)} | {np.median(n):.0f} ({np.percentile(n, 10):.0f}-"
              f"{np.percentile(n, 90):.0f}) | {sum(x[1] for x in ch) / max(1, n.sum()):.3f} | "
              + ", ".join(f"{k}: {v}" for k, v in rates.most_common(3)) + " |")

    print("\n## 3. The Pis' late commands against the skipped frames\n")
    if aligned:
        dr = [x for _r, x in aligned]
        print(f"The clocks of {len(aligned)} runs aligned by the capture's own records; the sniffer's drifts "
              f"{min(dr):.0f} to {max(dr):.0f} ppm against the host's.\n")
    if firsts:
        print(f"A check, not used for it: in the {len(firsts)} q0 and ef runs on the quiet network sent by the Wi-Fi, the "
              f"laptop's first acknowledged uplink came {min(firsts):.1f} to {max(firsts):.1f} ms after a tick's send time "
              f"(each run's 5th percentile; median {np.median(firsts):.1f}).\n")
    print(f"Per setting: of the commands over {LATE_MS:.0f} ms late at a Pi's receivers (and of all its commands), the "
          f"share that arrived {WIN[0]:.0f}-{WIN[1]:.0f} ms after a frame the access point skipped for that Pi, against "
          f"the same with the skips moved {SHIFT_US // 1000} ms; the share of skips followed {WIN[0]:.0f}-{WIN[1]:.0f} ms "
          f"later by a late command at the Pi.\n")
    print("| Setting | Late commands | After a skip | Skips moved | All commands | After a skip | Skips moved | Skips followed by a late command |")
    print("|---|---|---|---|---|---|---|---|")
    for s in settings:
        tm = timing.get(s)
        if not tm or not tm["late"]:
            continue
        print(f"| {s} | {len(tm['late'])} | {np.mean(tm['late']):.3f} | {np.mean(tm['late moved']):.3f} | "
              f"{len(tm['all'])} | {np.mean(tm['all']):.3f} | {np.mean(tm['all moved']):.3f} | "
              f"{np.mean(tm['held']):.3f} ({len(tm['held'])}) |")
    print("\nThe late commands' arrival less every skip on their Pi in the 300 ms before it, in 2 ms bins from 80 ms "
          "(count; with the skips moved in brackets):\n")
    for s in settings:
        tm = timing.get(s)
        if not tm or not tm["since"]:
            continue
        h, e = np.histogram(tm["since"], bins=np.arange(80, 142, 2))
        hb, _ = np.histogram(tm["since moved"], bins=np.arange(80, 142, 2))
        print(f"- {s}: " + ", ".join(f"{int(e[i])}: {h[i]} ({hb[i]})" for i in range(len(h))))

    print(f"\nThe driver's logic replayed on the frames each Pi acknowledged (a window of {WINDOW} frames, a timeout of "
          f"{HOLD_US / 1000:.0f} ms), in the TID that carried its commands. Of the commands over {LATE_MS:.0f} ms late at the Pis' "
          f"receivers, the share that arrived {NEAR[0] / 1000:.0f} to +{NEAR[1] / 1000:.0f} ms from a moment at which it let held "
          f"frames go, and at a timeout; the same with those moments moved; the range over the runs with 100 late commands or "
          f"more; how often it let frames go, by the reason; and the timeouts followed by a late command within "
          f"{NEAR[1] / 1000:.0f} ms, by their number in a row. Settings with fewer than 100 late commands are left out.\n")
    print("| Setting | Late commands | At a release | At a timeout | " + " | ".join(f"Moved {m / 1000:.0f} ms" for m in MOVES)
          + " | Per run | Timeouts | Filled | Window | 1st followed | 2nd | 3rd | later |")
    print("|---" * (11 + len(MOVES)) + "|")
    for s in settings:
        b = back.get(s)
        if not b or b["late"] < 100:
            continue
        per = [x[1] / x[0] for rid, x in back_run.items() if setting_of(rid, declined) == s and x[0] >= 100]
        print(f"| {s} | {b['late']} | {b['at'] / b['late']:.3f} | {b['atTimeout'] / b['late']:.3f} | "
              + " | ".join(f"{x / b['late']:.3f}" for x in b["moved"])
              + (f" | {min(per):.3f}-{max(per):.3f} ({len(per)}) | " if per else " | – | ")
              + " | ".join(str(b["releases"][k]) for k in ("timeout", "filled", "window")) + " | "
              + " | ".join(f"{b['rows'][k][1] / b['rows'][k][0]:.3f} ({b['rows'][k][0]})" if b["rows"][k][0] else "–" for k in (1, 2, 3, 4)) + " |")
    print("\nThe share at a release with the replay's window (frames) or timeout (ms) changed, over the Pis with 100 late "
          "commands or more in a run, on the quiet network:\n")
    print("| Setting | Late commands | " + " | ".join(f"{w_}, {h_ / 1000:.0f} ms" for w_, h_ in FITS) + " |")
    print("|---" * (2 + len(FITS)) + "|")
    for s in settings:
        b = back.get(s)
        if b and b["fitLate"] >= 1000:
            print(f"| {s} | {b['fitLate']} | " + " | ".join(f"{x / b['fitLate']:.3f}" for x in b["fits"]) + " |")
    if a.json:
        out = {s: dict(b, rows={k: v for k, v in sorted(b["rows"].items())}, since=b["since"].tolist(), sinceMoved=b["sinceMoved"].tolist())
               for s, b in back.items()}
        Path(a.json).write_text(json.dumps(dict(
            about=dict(lateMs=LATE_MS, windowFrames=WINDOW, timeoutMs=HOLD_US / 1000, nearMs=[x / 1000 for x in NEAR],
                       movedMs=[x / 1000 for x in MOVES], fits=[[w_, h_ / 1000] for w_, h_ in FITS], sinceBins="2 ms from -4, the last open; sinceMoved: by the last of movedMs"),
            settings=out, runs={rid: dict(late=late_, commands=n_, givenUpPerMin=up_run.get(rid, {}), **(dict(
                zip(("replayed", "at"), back_run[rid]), moved=back_run[rid][2:]) if rid in back_run else {}))
                               for rid, (n_, late_) in sorted(got_run.items())},
            firstUplinkMs=[round(x, 2) for x in firsts], driftPpm=[round(x, 1) for _r, x in aligned],
            perMinute={s: {k: round(v / (secs[s] / 60), 1) for k, v in x.items()} for s, x in sorted(swaps.items())},
            openedBy={s: dict(x) for s, x in sorted(opens.items())},
            frameWaitMs=[round(x, 2) for x in sorted(set(waits))],  # one per part of the capture
            signalDbm={s: dict(laptopRts=float(np.median(lsig[s])) if lsig[s] else None, apRts=float(np.median(asig[s])) if asig[s] else None,
                               cfEnd=float(np.median([e['rssi'] for e in cfends[s]])) if cfends[s] else None)
                       for s in sorted(lsig.keys() | asig.keys() | cfends.keys())}), indent=1) + "\n", encoding="utf-8")

    print("\n## 4. Over the air: pauses in the frames newly acknowledged\n")
    print("Per setting and device kind, in the TID that carried each device's commands: frames newly acknowledged "
          "per device-minute; the pauses between them over 60 ms per device-minute; their count by length (ms).\n")
    bands = [60, 80, 100, 120, 140, 180, 240, 300, 10 ** 9]
    print("| Setting | Devices | TID | Frames/min | Pauses > 60 ms/min | " + " | ".join(
        f"{bands[i]}-{bands[i + 1]}" if bands[i + 1] < 10 ** 9 else f"> {bands[i]}" for i in range(len(bands) - 1)) + " |")
    print("|---|---|---|---|---|" + "---|" * (len(bands) - 1))
    for (s, kind), p in sorted(pauses.items(), key=lambda kv: (key(kv[0][0]), kv[0][1])):
        mins = sum(p["secs"]) / 60
        h, _ = np.histogram(p["pauses"], bins=bands)
        print(f"| {s} | {kind} | {','.join(str(x) for x in sorted(set(p['tids'])))} | {sum(p['frames']) / mins:.0f} | "
              f"{len(p['pauses']) / mins:.1f} | " + " | ".join(str(x) for x in h) + " |")

    print("\n## 5. Block Ack agreements the access point tried to set up\n")
    print("Per setting and device, per minute of stream: the access point's ADDBA requests by TID; the device's "
          "answers by (TID, status): 0 accepted, 1 unspecified failure, 37 declined; the frames by rate (Mbit/s); "
          "and the time these frames and the ACKs that answer them took on the air, in ms per second of stream. "
          "Settings with none are left out.\n")
    for s in settings:
        mins = secs[s] / 60
        for d in PIS + ROBOTS:
            req = {k[2]: v for k, v in churn[s].items() if k[0] == d and k[1] == "request"}
            resp = {k[2]: v for k, v in churn[s].items() if k[0] == d and k[1] == "response"}
            rates = {k[2]: v for k, v in churn[s].items() if k[0] == d and k[1] == "rate"}
            if req or resp:
                print(f"- {s}, {d}: requests " + ", ".join(f"TID {k}: {v / mins:.1f}" for k, v in sorted(req.items()))
                      + "; answers " + ", ".join(f"{k}: {v / mins:.1f}" for k, v in sorted(resp.items()))
                      + "; by rate " + ", ".join(f"{k[0]} at {k[1]}: {v / mins:.1f}" for k, v in sorted(rates.items()))
                      + f"; on the air {airs[s][d] / secs[s] / 1000:.1f} ms/s")
        total = sum(airs[s].values())
        if total:
            print(f"- {s}, all five devices: on the air {total / secs[s] / 1000:.1f} ms/s "
                  f"({100 * total / secs[s] / 1e6:.1f}% of the time)")

    print("\n## 6. CF-End frames (kept from the F10 capture on)\n")
    print("A CF-End ends a TXOP early and resets the NAV of every station that hears it. Per setting: CF-End and "
          "CF-End+CF-Ack frames whose BSSID (TA) is listed, per minute of stream; by that address (a non-AP station "
          "that ends its TXOP puts the BSSID there too); how many fell inside the NAV of the access point's last Block "
          "Ack to the laptop, and the median time after that Block Ack (ms); their signal (dBm, median) against the "
          "laptop's own RTS, and rates; the share of the Block Acks to the laptop with a Duration that a CF-End "
          "followed inside their NAV, and the time to the first (us, median and 10th-90th percentiles).\n")
    print("| Setting | Minutes | CF-End | CF-End+Ack | Per minute | By address | Inside the NAV | After the BA, median (ms) "
          "| Signal | Laptop's RTS | Rates | Block Acks followed by one | First after the BA (us) |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for s in settings:
        x = cfends.get(s, [])
        since = [e["since"] / 1000 for e in x if e["since"] is not None]
        by_addr = ", ".join(f"{names[k] if k < len(names) else k}: {v}" for k, v in Counter(e["a2"] for e in x).most_common())
        rates = ", ".join(f"{k}: {v}" for k, v in Counter(e["rate"] for e in x).most_common(3))
        med_since = f"{np.median(since):.1f}" if since else "–"
        med_rssi = f"{np.median([e['rssi'] for e in x]):.0f}" if x else "–"
        lap_rssi = f"{np.median(lsig[s]):.0f}" if lsig[s] else "–"
        n_ba, n_f = ba_cfe[s]
        followed = f"{n_f / n_ba:.3f} of {n_ba}" if n_ba else "–"
        ff = np.array(ba_cfe_first[s])
        first_after = f"{np.median(ff):.0f} ({np.percentile(ff, 10):.0f}-{np.percentile(ff, 90):.0f})" if len(ff) else "–"
        print(f"| {s} | {secs[s] / 60:.1f} | {sum(e['sub'] == 14 for e in x)} | {sum(e['sub'] == 15 for e in x)} | "
              f"{len(x) / (secs[s] / 60):.2f} | {by_addr or '–'} | {sum(e['inside'] for e in x)} | {med_since} | "
              f"{med_rssi} | {lap_rssi} | {rates or '–'} | {followed} | {first_after} |")

    print("\n## 7. The devices' NAV, modelled\n")
    print("Per setting and device kind: the share of the access point's RTS answered (in brackets: how many), for first "
          "attempts and retries, when the device's NAV as modelled from the kept frames was idle in both models, idle "
          "only because a CF-End reset it (freed by a CF-End), and busy in both. Frames the sniffer cannot decode are "
          "missing (and the captures of F9-F12 keep CTS and ACK frames without their Duration), so the model sets the "
          "NAV less than the devices may.\n")
    print("| Setting | Devices | Attempt | Idle in both | Freed by a CF-End | Busy in both |")
    print("|---|---|---|---|---|---|")
    for s in settings:
        for kind in ("Pi", "robot"):
            for f_, lab in ((True, "first"), (False, "retry")):
                cells = [f"{navm[(s, kind, cl, f_)][1] / navm[(s, kind, cl, f_)][0]:.3f} ({navm[(s, kind, cl, f_)][0]})"
                         if navm[(s, kind, cl, f_)][0] else "–" for cl in (0, 1, 2)]
                print(f"| {s} | {kind} | {lab} | " + " | ".join(cells) + " |")
    print("\nThe Pis' first attempts freed by a CF-End: the share answered by time since the CF-End (us; how many):\n")
    for s in settings:
        if any(navt[(s, b)][0] for b in SINCE_BINS):
            print(f"- {s}: " + ", ".join(f"{b}+: {navt[(s, b)][1] / navt[(s, b)][0]:.3f} ({navt[(s, b)][0]})"
                                        for b in SINCE_BINS if navt[(s, b)][0]))
    print("\nAfter a Pi left a first attempt freed by a CF-End unanswered: the Pi's next answer, and the access point's "
          "next BAR to it (each within 20 ms), against the end of the NAV that the CF-End should have cleared (model B; "
          "us, the share in each band):\n")
    labels = [f"{END_EDGES[i]} to {END_EDGES[i + 1]}" for i in range(len(END_EDGES) - 1)]
    labels[0], labels[-1] = f"under {END_EDGES[1]}", f"over {END_EDGES[-2]}"
    for s in settings:
        if not failed[s]:
            continue
        print(f"- {s}: {failed[s]} first attempts unanswered")
        for what in ("answer", "BAR"):
            x = recov.get((s, what), [])
            if x:
                h, _ = np.histogram(x, bins=END_EDGES)
                print(f"  - the next {what} ({len(x)}; median {np.median(x):.0f}): " + ", ".join(
                    f"{labels[i]}: {100 * h[i] / len(x):.0f}%" for i in range(len(h)) if h[i]))
    if a.by_device:
        report_runs(per_run, declined)


def report_runs(per_run, declined=()):
    """Section 8: per run and minute, the CF-Ends and the frames given up at each device, and the
    ratio between two settings, paired by repeat (as f6.paired_effects gives the ages' ratios)."""
    from scipy import stats
    cols = ["Bursts/s", "CF-End", *PIS, *ROBOTS]
    print("\n## 8. Per run: the laptop's bursts, CF-Ends, and the frames given up at each device\n")
    print(f"The laptop's bursts to the access point per second (a new one after {BURST_GAP // 1000} ms without a Block Ack "
          "to it); per minute, the CF-Ends and the frames given up at each device, in the category that carried its "
          "commands.\n")
    print("| Run | " + " | ".join(cols) + " |")
    print("|---|" + "---|" * len(cols))
    cells = {}
    for rid in sorted(per_run):
        rep = rid.rsplit("-", 1)[1]
        cells.setdefault(tuple(setting_of(rid, declined).rsplit("-", 1)), {})[rep] = per_run[rid]
        print(f"| {rid} | " + " | ".join(f"{per_run[rid][k]:.{1 if k == 'Bursts/s' else 0}f}" if k in per_run[rid] else "–"
                                         for k in cols) + " |")
    print("\nPer setting, the mean over its runs (and the range).\n")
    print("| Setting | " + " | ".join(cols) + " |")
    print("|---|" + "---|" * len(cols))
    for (cond, load_), runs in sorted(cells.items(), key=lambda kv: (kv[0][1], list(f8.CONDS).index(kv[0][0].rstrip(DECLINED)), kv[0][0])):
        v = {k: [x.get(k, 0) for x in runs.values()] for k in cols}
        print(f"| {cond}-{load_} | " + " | ".join(
            f"{np.mean(v[k]):.1f} ({min(v[k]):.{1 if k == 'Bursts/s' else 0}f}–{max(v[k]):.{1 if k == 'Bursts/s' else 0}f})"
            for k in cols) + " |")
    print("\nThe ratio of two settings, paired by repeat: the geometric mean [95% t-interval of the log ratio], and the "
          "p of the t-test of the log ratio; – where a run counts none.\n")
    print("| Load | Ratio | " + " | ".join(cols) + " |")
    print("|---|---|" + "---|" * len(cols))
    pairs = [(x + s, y + z) for x, y in (("ef", "q0"),) + f8.EXTRA_PAIRS for s in ("", DECLINED) for z in ("", DECLINED)]
    for x, y in pairs:
        for load_ in f8.LOADS:
            A, B = cells.get((x, load_), {}), cells.get((y, load_), {})
            reps = sorted(set(A) & set(B))
            if len(reps) < 2:
                continue
            out = []
            for k in cols:
                t, u = [A[i].get(k, 0) for i in reps], [B[i].get(k, 0) for i in reps]
                if min(t + u) <= 0:
                    out.append("–")
                    continue
                lr = np.log(np.array(t) / np.array(u))
                half = stats.t.ppf(0.975, len(lr) - 1) * lr.std(ddof=1) / math.sqrt(len(lr))
                out.append(f"{math.exp(lr.mean()):.2f} [{math.exp(lr.mean() - half):.2f}, {math.exp(lr.mean() + half):.2f}], "
                           f"p {stats.ttest_1samp(lr, 0).pvalue:.4f}")
            print(f"| {load_} | {x} / {y} | " + " | ".join(out) + " |")


if __name__ == "__main__":
    main()
