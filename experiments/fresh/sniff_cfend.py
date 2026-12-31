#!/usr/bin/env python3
"""Why the computers did not always clear the laptop's reservation (EF on the quiet network): does the
access point send at the moment of the laptop's CF-End? From the over-the-air captures that keep CF-End
frames (F10 on). Decode the capture first (sniff_parse.py --npz).

The laptop's RTS reserves its whole TXOP, and the access point's Block Ack repeats the reservation. The
laptop ends it with a CF-End one PIFS (SIFS and a slot) after the Block Ack. The access point is the
addressee, so the reservation does not bind it, and in the video category an access point may wait only
one PIFS too: if its backoff has run out, it starts in the same slot as the CF-End. The sniffer, beside the
laptop, then hears only the CF-End, and the computers miss it. (We first took this for a matter of strength;
but opi14 missed it beside the laptop as well, F16.) What the access point sent under a CF-End leaves traces:

  a hidden exchange   the first frame seen after the CF-End is a device's answer to the access point (a
                      Block Ack, or an ACK of a single frame), as long after it as such answers follow the
                      frame with which the access point starts an exchange (a CTS to itself), to a few
                      microseconds, and sooner than any exchange that waited for the CF-End can end
  a hidden first try  the first RTS seen to a computer is already at the retries' rate (6 Mbit/s; a first
                      try goes at 24), and the chain up to the BAR counts one try less than the others
  a hidden try to a   its first frame seen comes later than its longest backoff before a first try (7 slots in the
  robot               video category), and is a robot's, sent again, with no earlier try seen: that try had begun with the
                      CF-End and was lost
  a late frame        its first frame seen comes as late, and is a robot's sent for the first time (nothing was hidden: it
                      had nothing to send until then), or another, which may be either

Per setting: (1) the timing, in 1 us bins; (2) the CF-Ends inside a reservation by what the access point did,
and the share of its first RTS to each computer in the rest of that reservation that were answered, also apart by
what that computer could overhear since the CF-End (STATES: an RTS left unanswered lets the stations that heard it
reset their NAV, so the computer asked first shows whether the CF-End was heard). An RTS in time that another
station's answer to the access point had just reserved is a state of its own: a device's ACK of a single frame often
carries a Duration for the access point's next frame, and sets the NAV of the others, CF-End or not; (3) the
tries seen in the chains that a BAR of the commands' TID ended (marked commands only); (4) those chains by what the access point did at the last CF-End;
(5) the chains whose first RTS, after a CF-End in a reservation, stayed unanswered: how many ended in a BAR rather than an
answer, by the time left in the reservation at that RTS; how long the tries took, and what was left at the last one: a computer
that missed the CF-End stays silent until the reservation ends, so its frames are given up only if the last try falls into it; and the same for
the computer asked first after a CF-End that the access point covered (a hidden exchange, first try or try to a robot);
(6) the frames it gave up at the robots, which get no RTS: whether the sniffer saw any try of them, against the
frames the robots acknowledged; how many of those exchanges began with a CF-End; how many of the BARs that gave
a frame up came with nothing of the access point's seen since a CF-End, against what chance would give; and, agreement
or not, how many of the commands' frames that the sniffer decoded had been sent before, and how many of these the same
way: with nothing seen of an earlier try since a CF-End; (7) whose frame the access point started with a CF-End, and
whose after one had passed, for the exchanges that it begins with a CTS to itself and a Block Ack ends: its backoff does not
know the addressee, so at a device where the first kind is much rarer than at the others, against the second, the overlap
costs the device the access point's frame as well; with the strength at which the sniffer hears the laptop, the access
point and each device. The frames that the sniffer could not decode are left out:
their times are only known from when the board got to them, often after the frame that followed.

    python3 sniff_cfend.py <capture prefix> <address list or its names-only copy> [--settings ef-quiet,...]
        [--by-run] [--json FILE] [--agreements FILE]

A long capture goes in parts (sniff_split.py): their prefixes, with commas between them. --json: the counts
behind the text, for the paper's figure. --agreements (sniff_agreements.py's --json): the runs in which the
computers had declined the commands' class are listed apart, as settings with a ~ after the marking (ef~-quiet).
"""
import argparse
import json
from collections import Counter, defaultdict

import numpy as np

import f8
from sniff_agreements import TID, declined_runs, setting_of
from sniff_holds import PIS, ROBOTS, Run, acked_seqs, airtimes, capture_runs, mbps
from sniff_parse import names_of

SLOT, SIFS, EXT = 9, 10, 6  # us (2.4 GHz, short slot; EXT: the signal extension after an OFDM frame)
PIFS = SIFS + SLOT
LONG_US = 1000  # a Block Ack to the laptop that reserves more than this carries the rest of a TXOP
WAITED = (66, 145)  # us after a CF-End (start to start): the access point's next frame if it waited for it (0-7 slots)
HIDDEN = (118, 200)  # us after a CF-End: a device's answer in an exchange that began with it (one that waited ends after 205 us or later)
SOON = 300  # us after a CF-End: a first RTS seen at the retries' rate within this had its first try under it
LATE = 400  # us after a CF-End: a hidden exchange that failed is over, and the next frame sent, by then
CHAIN = 3000  # us: a later try of the same chain follows within this
LEFT = 50  # us: the bins of the time left in a reservation
AFTER = 2000  # us after a CF-End: a BAR to a robot within this, with nothing of the access point's seen since, follows a try under it
EXCHANGE = 170  # us: from the start of an exchange with a robot to its Block Ack, at most
BEFORE = 10000  # us: an earlier try of a robot's frame is looked for this far back
CLASSES = ("waited", "hidden exchange", "hidden first try", "hidden try to a robot", "late first try", "late", "idle")
COVERED = CLASSES[1:4]  # the access point had started with the CF-End
WITH, AFTER_ONE = "started with a CF-End", "waited for one"  # an exchange begun with a CTS to itself
# a computer's first RTS after a CF-End: in time that another station's answer had reserved, or else by the access
# point's RTS to other computers since the CF-End
STATES = ("first asked", "after others' answered RTS", "after another's unanswered RTS", "in time another's answer reserved")


def hist1(x, lo, hi):
    """The most common 1 us values in [lo, hi), with their counts, in order of time."""
    x = [v for v in x if lo <= v < hi]
    return ", ".join(f"{v}: {n}" for v, n in sorted(Counter(x).most_common(12))) + f" (of {len(x)})"


def decoded(r):
    """The run without the frames the sniffer could not decode (type 3)."""
    out, keep = object.__new__(Run), r.ftype != 3
    for k, v in vars(r).items():
        setattr(out, k, v[keep] if isinstance(v, np.ndarray) else v)
    return out


def analyse(r, idx, out, own_tid):
    """Adds one run's counts to out (see the module's text). own_tid: the commands' TID, 0 if they are unmarked."""
    ap, laptop = idx["ap"], idx["laptop"]
    pis, devs = [idx[d] for d in PIS], [idx[d] for d in PIS + ROBOTS]
    t, air = r.t, airtimes(r)
    rate = np.array([mbps(int(p), int(q)) or 0 for p, q in zip(r.phy, r.rate)])
    rts = r.mask(1, 11) & (r.a2 == ap)
    cts_i = np.flatnonzero(r.mask(1, 12) & (r.a1 == ap))
    cts = t[cts_i]
    rts_t = t[rts]
    # a CTS to the access point is a device's answer within 100 us of its RTS, else the access point's own
    k = np.searchsorted(rts_t, cts, side="right") - 1
    own = np.zeros(len(t), dtype=bool)
    own[cts_i[~((k >= 0) & (cts - rts_t[np.maximum(k, 0)] <= 100))]] = True
    from_ap = own | ((r.a2 == ap) & (r.ftype != 1)) | rts | (r.mask(1, 8) & (r.a2 == ap))  # not its Block Acks

    def answered(x):
        j = np.searchsorted(cts, x, side="right")
        return bool(j < len(cts) and cts[j] - x <= 100)

    ba = np.flatnonzero(r.mask(1, 9) & (r.a2 == ap) & (r.a1 == laptop) & (r.dur > LONG_US) & (r.dur < 32768))
    cf_t = t[(r.ftype == 1) & ((r.sub == 14) | (r.sub == 15))]
    lap_rts = t[r.mask(1, 11) & (r.a2 == laptop)]
    dev_ba = np.flatnonzero(r.mask(1, 9) & (r.a1 == ap) & np.isin(r.a2, devs))
    # the exchanges the access point starts with a CTS to itself: from it to the device's Block Ack
    own_i = np.flatnonzero(own)
    j = np.searchsorted(t[dev_ba], t[own_i], side="right")
    for a, b in zip(own_i[j < len(dev_ba)].tolist(), dev_ba[j[j < len(dev_ba)]].tolist()):
        if t[b] - t[a] < 400 and b == a + 1:
            out["seen" if r.a2[b] in pis else "seen_robots"].append(int(t[b] - t[a]))
    # the same to a device's ACK (which names no sender), with nothing but the access point's data frames between them
    dev_ack = np.flatnonzero(r.mask(1, 13) & (r.a1 == ap))
    j = np.searchsorted(t[dev_ack], t[own_i], side="right")
    for a, b in zip(own_i[j < len(dev_ack)].tolist(), dev_ack[j[j < len(dev_ack)]].tolist()):
        if t[b] - t[a] < 400 and all(r.a2[x] == ap and r.a1[x] in devs and r.ftype[x] == 2 for x in range(a + 1, b)):
            out["seen_ack"].append(int(t[b] - t[a]))
    # the answers to the access point that reserve time after them: the NAV of every other station that hears them is set
    says = np.flatnonzero((r.mask(1, 9) | r.mask(1, 13)) & (r.a1 == ap) & (r.dur > 0) & (r.dur < 32768))
    until = t[says] + air[says] + r.dur[says]

    def reserved(i):
        """Whether frame i, an RTS to a computer, went out in time that another station's last answer had reserved."""
        k = int(np.searchsorted(says, i)) - 1
        return bool(k >= 0 and until[k] > t[i] and not (r.sub[says[k]] == 9 and r.a2[says[k]] == r.a1[i]))

    per = {d: np.flatnonzero(rts & (r.a1 == d)) for d in pis}
    own_bars = {d: t[r.mask(1, 8) & (r.a2 == ap) & (r.a1 == d) & ((r.qos >> 12) == own_tid)] for d in pis}

    def ended(d, q):
        """How the chain of tries to computer d ended whose first RTS, the q-th to it, stayed unanswered: (the time of the
        last try, the BAR's), (the time of the answered try, None), or None (neither seen)."""
        x, bars = t[per[d]], own_bars[d]
        while True:
            b = int(np.searchsorted(bars, x[q]))
            bar = int(bars[b]) if b < len(bars) and bars[b] - x[q] < CHAIN else None
            if q + 1 >= len(x) or x[q + 1] - x[q] >= CHAIN or (bar is not None and bar < x[q + 1]):
                return None if bar is None else (int(x[q]), bar)
            q += 1
            if answered(x[q]):
                return int(x[q]), None

    for name, m in {"laptop": r.mask(1, 11) & (r.a2 == laptop), "ap": r.mask(1, 9) & (r.a2 == ap),
                    **{d: r.mask(1, 9) & (r.a1 == ap) & (r.a2 == idx[d]) for d in PIS + ROBOTS}}.items():
        for v, n in zip(*(x.tolist() for x in np.unique(r.rssi[m], return_counts=True))):
            out["signal"][name, v] += n
    pi_rts = np.flatnonzero(rts & np.isin(r.a1, pis))
    name_of = {idx[d]: d for d in PIS + ROBOTS}

    def whose(i):
        """The device whose Block Ack ends the exchange that the access point's CTS to itself, frame i, begins (None: not seen)."""
        g = i + 1
        while g < len(t) and t[g] - t[i] < 400 and r.ftype[g] == 2 and r.a2[g] == ap:
            g += 1
        return name_of.get(int(r.a2[g])) if g < len(t) and t[g] - t[i] < 400 and r.ftype[g] == 1 and r.sub[g] == 9 and r.a1[g] == ap else None

    to_robot, again = np.flatnonzero((r.ftype == 2) & (r.a2 == ap) & np.isin(r.a1, [idx[d] for d in ROBOTS])), (r.fc1 >> 3 & 1).astype(bool)

    def late(f):
        """The class of a CF-End after which the access point's first frame seen, f, came late."""
        g = f + 1 if own[f] else f  # after its CTS to itself, the frame it sent
        if g >= len(t) or t[g] - t[f] > 200 or r.ftype[g] != 2 or r.a2[g] != ap or r.a1[g] in pis or r.a1[g] not in devs:
            return "late"
        if not again[g]:
            return "late first try"
        k = int(np.searchsorted(to_robot, g)) - 1
        while k >= 0 and t[g] - t[to_robot[k]] < BEFORE:
            if r.a1[to_robot[k]] == r.a1[g] and r.seq[to_robot[k]] == r.seq[g]:
                return "late"  # begun before this CF-End
            k -= 1
        return "hidden try to a robot"

    cls_t, cls_v, last = [], [], -1  # each CF-End in a reservation: its time and class
    for b in ba.tolist():
        c = int(np.searchsorted(cf_t, t[b], side="right"))
        end = int(t[b] + air[b] + r.dur[b])
        if c >= len(cf_t) or cf_t[c] >= end or c == last:
            continue
        last = c
        t0 = int(cf_t[c])
        out["ba_cf"].append(int(t0 - t[b]))
        n = int(np.searchsorted(lap_rts, t0))  # the laptop's next RTS makes a new reservation
        stop = min(end, int(lap_rts[n])) if n < len(lap_rts) else end
        i = int(np.searchsorted(t, t0, side="right"))
        cls, target = "idle", None
        if i < len(t) and t[i] < stop:
            dt = int(t[i] - t0)
            f = i
            while f < len(t) and t[f] < stop and not from_ap[f]:
                f += 1
            dt_ap = int(t[f] - t0) if f < len(t) and t[f] < stop else None
            if r.ftype[i] == 1 and r.a1[i] == ap and (r.sub[i] == 13 or r.sub[i] == 9 and r.a2[i] in devs):
                out["cf_ack" if r.sub[i] == 13 else "cf_ba" if r.a2[i] in pis else "cf_ba_robots"].append(dt)
                if HIDDEN[0] <= dt < HIDDEN[1]:
                    cls = "hidden exchange"
                    if r.sub[i] == 9:
                        out["whose"][WITH, name_of[int(r.a2[i])]] += 1
            if cls == "idle" and dt_ap is not None and dt_ap <= LATE:
                to_pi = rts[f] and r.a1[f] in per
                if to_pi and rate[f] == 6 and dt_ap <= SOON:
                    x = per[int(r.a1[f])]
                    j = int(np.searchsorted(x, f))
                    if j == 0 or t[f] - t[x[j - 1]] >= CHAIN:  # no try to it seen in the 3 ms before
                        cls, target = "hidden first try", int(r.a1[f])
                        out["cf_retry"].append(dt_ap)
                    else:
                        cls = "in a chain"  # begun before this CF-End: left out
                elif f == i and WAITED[0] <= dt_ap <= WAITED[1] and (own[f] or (rts[f] and rate[f] == 24)):
                    cls = "waited"
                    if own[f] and whose(f):
                        out["whose"][AFTER_ONE, whose(f)] += 1
                elif dt_ap > WAITED[1]:
                    cls = late(f)
                else:
                    cls = "unclear"
                if f == i and (own[f] or (rts[f] and rate[f] == 24)):
                    out["cf_ap"].append(dt_ap)
        out["class"][cls] += 1
        cls_t.append(t0)
        cls_v.append(cls)
        for name in PIS:
            p = per[idx[name]]
            q = int(np.searchsorted(t[p], t0))
            if q < len(p) and t[p[q]] < stop and (q == 0 or t[p[q]] - t[p[q - 1]] >= CHAIN or t[p[q - 1]] < t[b] - 300):
                a = answered(t[p[q]])
                since = pi_rts[np.searchsorted(t[pi_rts], t0):np.searchsorted(pi_rts, p[q])]
                since = since[r.a1[since] != idx[name]]
                state = (STATES[3] if reserved(p[q]) else STATES[0] if not len(since)
                         else STATES[1] if all(answered(x) for x in t[since].tolist()) else STATES[2])
                e = ended(idx[name], q) if own_tid and not a and (q == 0 or t[p[q]] - t[p[q - 1]] >= CHAIN) else None
                if e:
                    x = (end - int(t[p[q]])) // LEFT * LEFT
                    for k in ("left", "left_covered") if cls in COVERED and state == STATES[0] else ("left",):
                        out[k][x][0] += 1
                        out[k][x][1] += e[1] is not None
                    if e[1] is not None:
                        out["to_bar"].append(e[1] - int(t[p[q]]))
                        out["to_last"].append(e[0] - int(t[p[q]]))
                        out["last_left"].append(end - e[0])
                for key in [(cls, name), (cls + ", " + state, name)] + ([(cls + ", to it", name)] if target == idx[name] else []):
                    out["answers"][key][0] += 1
                    out["answers"][key][1] += a
    cls_t = np.array(cls_t, dtype=np.int64)
    # the chains of tries that a BAR ended, in the marked commands' TID
    for name in PIS:
        p = per[idx[name]]
        tp, ra = t[p], rate[p]
        for x in t[r.mask(1, 8) & (r.a2 == ap) & (r.a1 == idx[name]) & ((r.qos >> 12) == own_tid)].tolist() if own_tid else ():
            q, prev, n, first = int(np.searchsorted(tp, x)) - 1, x, 0, None
            while q >= 0 and prev - tp[q] < CHAIN and not answered(tp[q]):
                n, prev, first = n + 1, tp[q], q
                q -= 1
            if not n:
                continue
            out["tries"][(int(ra[first]), n)] += 1
            c = int(np.searchsorted(cls_t, tp[first], side="right")) - 1
            out["chains"][cls_v[c] if c >= 0 and tp[first] - cls_t[c] < CHAIN else "no CF-End in the 3 ms before"] += 1
        # from a first try to the second, both seen
        for q in np.flatnonzero((ra[:-1] == 24) & (ra[1:] == 6) & (np.diff(tp) < 400)).tolist():
            if (q == 0 or tp[q] - tp[q - 1] >= CHAIN) and not answered(tp[q]):
                out["first_second"].append(int(tp[q + 1] - tp[q]))
    robots(r, idx, own_i, from_ap, rate, own_tid, out)


def robots(r, idx, own_i, from_ap, rate, own_tid, out):
    """The robots' frames: per robot, the acknowledged ones, those that a BAR passed over and those sent again (counts of each kind)."""
    ap, t = idx["ap"], r.t
    cf = (r.ftype == 1) & ((r.sub == 14) | (r.sub == 15))
    cf_i, ap_i = np.flatnonzero(cf), np.flatnonzero(from_ap)
    # the time after a CF-End in which nothing of the access point's was seen, up to the next one or AFTER
    edges = np.flatnonzero(cf | from_ap)
    nxt = np.append(t[edges], np.iinfo(np.int64).max)
    quiet = int(np.minimum(nxt[np.searchsorted(nxt, t[cf_i], side="right")] - t[cf_i], AFTER).sum())
    is_ba = r.mask(1, 9) & (r.a1 == ap)
    # the access point's CTS to itself with no Block Ack (from any station) by the end of its reservation; the
    # captures before F13 keep no Duration for a CTS
    ends = np.append(t[is_ba], np.iinfo(np.int64).max)
    wait = np.where(r.dur[own_i] > 0, r.dur[own_i].astype(np.int64) + 30, EXCHANGE)
    failed = t[own_i[ends[np.searchsorted(ends, t[own_i], side="right")] - t[own_i] > wait]]
    for name in ROBOTS:
        dev, o = idx[name], out["robots"][name]
        data = np.flatnonzero((r.ftype == 2) & (r.sub == 8) & (r.a2 == ap) & (r.a1 == dev))
        ba = np.flatnonzero(is_ba & (r.a2 == dev) & (rate > 1))  # 1 Mbit/s: an answer to a BAR
        for kind, i in (("own CTS seen", own_i), ("data frame seen", data)):
            k = np.searchsorted(t[i], t[ba], side="right") - 1
            o["acknowledged, " + kind] += int(((k >= 0) & (t[ba] - t[i[np.maximum(k, 0)]] < EXCHANGE)).sum()) if len(i) else 0
        o["acknowledged"] += len(ba)
        o["acknowledged, begun with a CF-End"] += int((cf[ba[ba > 0] - 1] & (t[ba[ba > 0]] - t[ba[ba > 0] - 1] >= HIDDEN[0])
                                                       & (t[ba[ba > 0]] - t[ba[ba > 0] - 1] < HIDDEN[1])).sum())
        o["us after a CF-End"] += quiet
        # the commands' frames sent again: each from the start of its exchange, and what was seen last before that
        mine = data[(r.qos[data] & 15) == own_tid]
        again = mine[(r.fc1[mine] >> 3 & 1) == 1]
        o["frames seen"] += len(mine)
        o["sent again"] += len(again)
        if len(again) and len(own_i):
            k = np.maximum(np.searchsorted(own_i, again) - 1, 0)
            start = np.where((own_i[k] < again) & (t[again] - t[own_i[k]] < EXCHANGE), own_i[k], again)
            e = edges[np.maximum(np.searchsorted(edges, start) - 1, 0)]
            o["sent again after a CF-End"] += int((cf[e] & (e < start) & (t[start] - t[e] < AFTER)).sum())
        for tid in np.unique(r.qos[r.mask(1, 8) & (r.a2 == ap) & (r.a1 == dev)] >> 12).tolist():
            acked, bars = acked_seqs(r, ap, dev, tid)
            sn, when = np.array(list(acked)), np.array(list(acked.values()))
            for x, start in bars:
                before = sn[when < x] if len(sn) else sn
                if not len(before) or not 1 < start - before.max() < 64:
                    continue
                passed = range(int(before.max()) + 1, start)
                last = int(when[when < x].max())
                o["BARs"] += 1
                b = int(np.searchsorted(t, x))
                c, q = (int(np.searchsorted(i, b)) - 1 for i in (cf_i, ap_i))
                o["BARs after a CF-End"] += bool(c >= 0 and x - t[cf_i[c]] < AFTER and (q < 0 or ap_i[q] < cf_i[c]))
                o["passed over"] += len(passed)
                recent = data[(t[data] > x - 40000) & (t[data] < x)]
                numbers = set((r.seq[recent] >> 4).tolist())
                o["passed over, data frame seen"] += sum((q - 100000) % 4096 in numbers for q in passed)
                o["BARs with an own CTS unanswered since its last acknowledgement"] += bool(((failed > last) & (failed < x)).any())
                out["since"][name].append((x - last) / 1000)


def new_counts():
    return dict(ba_cf=[], cf_ap=[], seen=[], cf_ba=[], seen_robots=[], cf_ba_robots=[], seen_ack=[], cf_ack=[], cf_retry=[], first_second=[], to_bar=[], to_last=[], last_left=[], tries=Counter(), chains=Counter(), whose=Counter(), signal=Counter(),
                answers=defaultdict(lambda: [0, 0]), left=defaultdict(lambda: [0, 0]), left_covered=defaultdict(lambda: [0, 0]),
                robots=defaultdict(Counter), since=defaultdict(list), secs=0.0, runs=0,
                **{"class": Counter()})


def signals(v):
    """The median strength (dBm) at the sniffer of the laptop's RTS, and of the access point's and each device's Block Acks."""
    out = {}
    for name in ("laptop", "ap") + tuple(PIS + ROBOTS):
        x = sorted((dbm, n) for (k, dbm), n in v["signal"].items() if k == name)
        half, seen = sum(n for _, n in x) / 2, 0
        for dbm, n in x:
            seen += n
            if seen >= half:
                out[name] = dbm
                break
    return out


def as_json(v, hists=True):
    """One setting's (or run's) counts: histograms in 1 us bins up to 400 us, and plain numbers."""
    out = {"secs": round(v["secs"], 1), "class": dict(v["class"]), "chains": dict(v["chains"]),
           "answers": {}, "robots": {k: dict(x) for k, x in v["robots"].items()},
           **{k: {str(us): x for us, x in sorted(v[k].items())} for k in ("left", "left_covered")}}
    for (cl, dev), x in v["answers"].items():
        out["answers"].setdefault(cl, {})[dev] = x
    out["whose"] = {k: {d: v["whose"][k, d] for d in PIS + ROBOTS} for k in (WITH, AFTER_ONE)}
    out["signal"] = signals(v)
    if hists:
        out["runs"] = v["runs"]
        out["tries"] = {f"{ra} Mbit/s, {n}": c for (ra, n), c in sorted(v["tries"].items())}
        for k in ("to_bar", "to_last", "last_left"):  # in 10 us bins
            out[k] = {str(us): n for us, n in sorted(Counter(x // 10 * 10 for x in v[k]).items())}
        for k in ("ba_cf", "cf_ap", "cf_ba", "seen", "cf_ba_robots", "seen_robots", "cf_ack", "seen_ack", "first_second", "cf_retry"):
            out[k] = {str(us): n for us, n in sorted(Counter(x for x in v[k] if x < 400).items())}
    return out


def share(o):
    return f"{100 * o[1] / o[0]:.1f}% ({o[0]:,})" if o[0] else "–"


def quantiles(x):
    return ", ".join(f"{p}%: {np.percentile(x, p):.0f}" for p in (5, 10, 25, 50, 75, 90)) + f" ({len(x)})" if len(x) else "–"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("prefix", help="the capture's prefix, or its parts' with commas between them")
    p.add_argument("macs")
    p.add_argument("--settings", default="", help="only these (setting-load), with commas between them")
    p.add_argument("--by-run", action="store_true", help="the classes and answers per run as well")
    p.add_argument("--json", default="", help="also write the counts to this file")
    p.add_argument("--agreements", default="", help="sniff_agreements.py's JSON: lists the runs apart in which the computers had "
                                                    "declined the commands' class")
    a = p.parse_args()
    declined = declined_runs(a.agreements)
    idx = {n: i for i, n in enumerate(names_of(a.macs))}
    only = set(a.settings.split(",")) if a.settings else None
    res, per_run = defaultdict(new_counts), {}
    for rid, w, c, _clock in capture_runs(a.prefix, clocks=False):
        s = setting_of(rid, declined)
        if only and s not in only:
            continue
        i0, i1 = np.searchsorted(c["off"], [w["off0"], w["off1"]])
        if i1 - i0 < 1000:
            continue
        r = decoded(Run(c, i0, i1))
        one = new_counts()
        analyse(r, idx, one, TID[f8.CONDS[rid.rsplit("-", 2)[0]]["ef"]])
        one["secs"], one["runs"] = r.secs, 1
        per_run[rid] = {k: one[k] for k in ("class", "answers", "chains", "left", "left_covered", "robots", "whose", "signal", "secs")}
        for k, v in one.items():
            if isinstance(v, list):
                res[s][k] += v
            elif isinstance(v, Counter):
                res[s][k] += v
            elif k in ("robots", "since"):
                for kk, vv in v.items():
                    res[s][k][kk] += vv
            elif isinstance(v, dict):
                for kk, vv in v.items():
                    res[s][k][kk][0] += vv[0]
                    res[s][k][kk][1] += vv[1]
            else:
                res[s][k] += v
    if a.json:
        with open(a.json, "w", encoding="utf-8", newline="\n") as f:
            json.dump({"settings": {s: as_json(v) for s, v in res.items()},
                       "runs": {rid: as_json(v, hists=False) for rid, v in sorted(per_run.items())}}, f, indent=1, sort_keys=True)
            f.write("\n")
    every, res = res, {s: v for s, v in res.items() if v["ba_cf"]}  # those with CF-Ends in a reservation
    print("# The access point's frames at the laptop's CF-Ends\n")
    print("## 1. Timing (us, start of a frame to start of the next)\n")
    print(f"A Block Ack takes 32 us at 24 Mbit/s, a CF-End 52 us at 6 Mbit/s, each with {EXT} us of signal extension; one PIFS "
          f"is {PIFS} us. So a CF-End one PIFS after the Block Ack starts {32 + EXT + PIFS} us after it, and a station that waits "
          f"one PIFS and k slots after the CF-End starts {52 + EXT + PIFS} + {SLOT}k us after it.\n")
    for s, v in res.items():
        print(f"- {s}")
        print(f"  - the access point's Block Ack to the CF-End: {hist1(v['ba_cf'], 0, 120)}")
        print(f"  - the CF-End to the access point's next frame, where that is the first seen: {hist1(v['cf_ap'], 60, 150)}")
        for kind, k in (("computer", ""), ("robot", "_robots")):
            print(f"  - the access point's CTS to itself to a {kind}'s Block Ack, nothing between them: {hist1(v['seen' + k], 60, 200)}")
            print(f"  - the CF-End to a {kind}'s Block Ack, nothing seen between them: {hist1(v['cf_ba' + k], 60, 200)}")
        if v["cf_ack"]:
            print(f"  - the access point's CTS to itself to a device's ACK, only its data frame between them: {hist1(v['seen_ack'], 60, 200)}")
            print(f"  - the CF-End to a device's ACK, nothing seen between them: {hist1(v['cf_ack'], 60, 200)}")
        print(f"  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: {quantiles(v['first_second'])}")
        print(f"  - the CF-End to the second try, the first not seen: {quantiles(v['cf_retry'])}")
    print("\n## 2. What the access point did at each CF-End inside a reservation, and the computers' answers after it\n")
    print(f"Waited: its next frame came {WAITED[0]}-{WAITED[1]} us after the CF-End, the first frame seen. Hidden exchange: the first "
          f"frame seen was a device's Block Ack or ACK {HIDDEN[0]}-{HIDDEN[1]} us after it. Hidden first try: its first frame seen, within {SOON} us, "
          "was an RTS to a computer at the retries' rate; to it: the answers of that computer. Hidden try to a robot: its first frame seen came "
          f"later than its backoff before a first try can last, up to {LATE} us, and was a robot's sent again, no earlier try of it seen. Late first "
          "try: as late, a robot's sent for the first time. Late: as late, another frame (after a hidden exchange that failed, or with nothing "
          "to send until then). Idle: later still, or none. Answered: its first RTS to each computer in the rest of the reservation (how many).\n")
    print("| Setting | At the CF-End | CF-Ends | per minute | Share | " + " | ".join(PIS) + " | All |")
    print("|---|---|---|---|---|" + "---|" * (len(PIS) + 1))
    for s, v in res.items():
        n = sum(v["class"].values())
        for cl in CLASSES + ("hidden first try, to it", "in a chain", "unclear"):
            o = [v["answers"][(cl, d)] for d in PIS]
            k = v["class"][cl.split(",")[0]]
            print(f"| {s} | {cl} | {k:,} | {60 * k / v['secs']:.0f} | {100 * k / n:.1f}% | "
                  + " | ".join(share(x) for x in o) + f" | {share([sum(x[0] for x in o), sum(x[1] for x in o)])} |")
    print("\nThe same answers by what the computer could overhear since the CF-End: no RTS to another computer (first asked), "
          "only answered ones, or one left unanswered; apart from these, the RTS sent in time that another station's answer "
          "to the access point had just reserved (its Duration), which sets the computer's NAV anew.\n")
    print("| Setting | At the CF-End | " + " | ".join(STATES) + " | first asked: " + " | ".join(PIS) + " |")
    print("|---|---|" + "---|" * (len(STATES) + len(PIS)))
    for s, v in res.items():
        for cl in CLASSES:
            o = {st: [v["answers"][(f"{cl}, {st}", d)] for d in PIS] for st in STATES}
            print(f"| {s} | {cl} | " + " | ".join(share([sum(x[0] for x in o[st]), sum(x[1] for x in o[st])]) for st in STATES)
                  + " | " + " | ".join(share(x) for x in o[STATES[0]]) + " |")
    print("\n## 3. The tries seen in the chains that a BAR of the commands' TID ended, by the rate of the first one seen\n")
    print("| Setting | First seen at | Chains | " + " | ".join(str(i) for i in range(4, 11)) + " | Others |")
    print("|---|---|---|" + "---|" * 8)
    for s, v in res.items():
        for ra in (24, 6):
            x = {n: c for (q, n), c in v["tries"].items() if q == ra}
            if x:
                print(f"| {s} | {ra} Mbit/s | {sum(x.values())} | " + " | ".join(str(x.get(i, 0)) for i in range(4, 11))
                      + f" | {sum(c for n, c in x.items() if not 4 <= n <= 10)} |")
    print("\n## 4. The same chains by what the access point did at the last CF-End before their first try (3 ms)\n")
    for s, v in res.items():
        n = sum(v["chains"].values())
        print(f"- {s}: {n} chains; " + ", ".join(f"{k}: {c} ({100 * c / n:.0f}%)" for k, c in v["chains"].most_common()))
    print("\n## 5. The chains whose first RTS stayed unanswered after a CF-End, by the time left in the reservation at that RTS\n")
    print("The share of them that ended in a BAR, not an answer (how many chains), in steps of 100 us of the time left; and, for the chains "
          "that did, the time from the first RTS to the BAR and to the last try, and what was left of the reservation at the last try (us). Covered: only the computer asked first after a hidden exchange, first try or try to a robot.\n")
    for s, v in res.items():
        n, x = sum(o[0] for o in v["left"].values()), v["to_bar"]
        if not n:
            continue
        print(f"- {s}: {n:,} chains, {100 * len(x) / n:.1f}% ended in a BAR, after {quantiles(x)}")
        print(f"  - to the last try: {quantiles(v['to_last'])}; left at it: {quantiles(v['last_left'])}")
        for what, k in (("all", "left"), ("covered", "left_covered")):
            wide = defaultdict(lambda: [0, 0])
            for us, o in v[k].items():
                for i in (0, 1):
                    wide[us // 100 * 100][i] += o[i]
            print(f"  - {what}, {share([sum(o[i] for o in wide.values()) for i in (0, 1)])}: "
                  + "; ".join(f"{us}-{us + 100}: {share(o)}" for us, o in sorted(wide.items()) if o[0] >= 20))
    print("\n## 6. The robots: their frames acknowledged, and those the access point gave up (passed over by a BAR)\n")
    print("The access point sends each of these frames after a CTS to itself. Seen: by the sniffer. An unanswered CTS may have "
          "been for another device's frame.\n")
    print("| Setting | Robot | Acknowledged exchanges | the CTS seen | the data frame seen | Frames given up | per minute "
          "| a try's data frame seen | BARs | with an unanswered CTS since the last acknowledgement | ms since then, median (10th-90th percentile) "
          f"| Acknowledged, begun with a CF-End | BARs with only a CF-End in the {AFTER / 1000:.0f} ms before, not the access point | by chance "
          "| The commands' frames seen | of these, sent before | with only a CF-End seen before them |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for s, v in every.items():
        for name in ROBOTS:
            o, x = v["robots"][name], v["since"][name]
            n = max(o["acknowledged"], 1)
            print(f"| {s} | {name} | {o['acknowledged']:,} | {100 * o['acknowledged, own CTS seen'] / n:.1f}% | "
                  f"{100 * o['acknowledged, data frame seen'] / n:.1f}% | {o['passed over']} | "
                  f"{60 * o['passed over'] / v['secs']:.1f} | {o['passed over, data frame seen']} | {o['BARs']} | "
                  f"{o['BARs with an own CTS unanswered since its last acknowledgement']} | "
                  + (f"{np.median(x):.1f} ({np.percentile(x, 10):.1f}-{np.percentile(x, 90):.1f})" if x else "–")
                  + f" | {o['acknowledged, begun with a CF-End']} | {o['BARs after a CF-End']} | "
                  f"{o['BARs'] * o['us after a CF-End'] / 1e6 / v['secs']:.1f} | {o['frames seen']:,} | "
                  + (f"{o['sent again']:,} ({100 * o['sent again'] / o['frames seen']:.1f}%)" if o["frames seen"] else "–")
                  + " | " + (f"{100 * o['sent again after a CF-End'] / o['sent again']:.1f}%" if o["sent again"] else "–") + " |")
    print("\n## 7. Whose exchanges started with a CF-End\n")
    print("Of the exchanges that the access point began with a CTS to itself and a device's Block Ack ended, how many had started with a CF-End, "
          "and how many had waited for one, per device; and the first against the second. The access point's backoff does not know the "
          "addressee, so where this ratio is far below the other computers', the overlap cost the device the access point's frame too.\n")
    print("| Setting | Exchanges | " + " | ".join(PIS + ROBOTS) + " |")
    print("|---|---|" + "---|" * len(PIS + ROBOTS))
    for s, v in res.items():
        for k in (WITH, AFTER_ONE):
            print(f"| {s} | {k} | " + " | ".join(f"{v['whose'][k, d]:,} ({60 * v['whose'][k, d] / v['secs']:.0f}/min)" for d in PIS + ROBOTS) + " |")
        print(f"| {s} | ratio | " + " | ".join(f"{v['whose'][WITH, d] / v['whose'][AFTER_ONE, d]:.2f}" if v["whose"][AFTER_ONE, d] else "–" for d in PIS + ROBOTS) + " |")
    print("\nThe median strength at the sniffer (dBm), of the laptop's RTS and of the others' Block Acks:\n")
    for s, v in res.items():
        print(f"- {s}: " + ", ".join(f"{d} {x}" for d, x in signals(v).items()))
    if a.by_run:
        print("\n## 8. Per run\n")
        print("| Run | " + " | ".join(f"{cl}: share; answered" for cl in CLASSES) + " |")
        print("|---|" + "---|" * len(CLASSES))
        for rid, v in sorted(per_run.items()):
            n = sum(v["class"].values())
            if n:
                print(f"| {rid} | " + " | ".join(
                    f"{100 * v['class'][cl] / n:.1f}%; " + share([sum(v["answers"][(cl, d)][i] for d in PIS) for i in (0, 1)])
                    for cl in CLASSES) + " |")


if __name__ == "__main__":
    main()
