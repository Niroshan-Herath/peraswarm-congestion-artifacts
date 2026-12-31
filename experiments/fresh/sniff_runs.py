#!/usr/bin/env python3
"""The over-the-air capture per run (sniff_capture.ps1, with f8.py's markers; decode it first with
sniff_parse.py --npz). For each run and each device: how the device answered the access point's RTS,
and how it acknowledged what the access point sent it, from the frames the sniffer could decode.

The access point protects its aggregates with an RTS; a device answers with a CTS to the access
point a SIFS later (within 100 us of the RTS here); an RTS left unanswered is sent again, at
6 Mbit/s, and after some 7 tries the access point sends a Block Ack Request (BAR) at 1 Mbit/s,
which the device answers whatever its NAV. The sniffer's rx time is stale for 1 Mbit/s frames, so
theirs is taken from the callback time (esp_timer, less its offset from the rx time).

The access point's data frames to the Pis are mostly beyond the sniffer, but the Pis' Block Acks are
not, and each carries a 64-frame bitmap of what the Pi has received. So the gaps in the access
point's frames to a device come from the device's Block Acks and the access point's BARs, per
traffic identifier (TID: 0 best effort, 5 video, 6 voice):
  a gap opens when a Block Ack acknowledges a frame after one the device has not received;
  it is filled when a later Block Ack acknowledges the missing frame (it arrived late);
  it is given up when a BAR from the access point moves the window past it;
  it is passed when a Block Ack's window has moved past it with neither seen: the device's reorder
  timeout released the frames held behind it (100 ms in the Pis' driver, as in Linux's mac80211),
  or the Block Ack or BAR that ended it was missed.
A gap lasts from the first Block Ack that shows it to the frame that ends it. While a gap is open,
the frames after it wait in the device's reorder buffer.

    python3 sniff_runs.py <capture prefix> <macs file> [--runs rid,rid]

A long capture goes in parts (sniff_split.py): their prefixes, with commas between them.
"""
import argparse
import os
from collections import Counter, defaultdict

import numpy as np

from sniff_parse import names_of, unwrap_us

DEVICES = ("opi14", "opi20", "opi21", "esp0", "esp2")
HOW = ("filled", "given up", "passed")


def windows(prefix):
    """rid -> the run's stream: byte offsets in the capture, this host's clock (QPC us), WSL's clock (us)."""
    starts, out = {}, {}
    for line in open(prefix + ".mk"):
        qpc, _utc, off, text = line.rstrip("\n").split(",", 3)
        f = text.split()
        if len(f) >= 3 and f[0] == "start":
            starts[f[1]] = (int(off), int(qpc), int(f[2]))
        elif len(f) >= 3 and f[0] == "end" and f[1] in starts:
            s = starts.pop(f[1])
            out[f[1]] = dict(off0=s[0], off1=int(off), qpc0=s[1], qpc1=int(qpc), wsl0=s[2], wsl1=int(f[2]))
    return out


def load(prefix):
    """The frames' columns, with one time base: the rx time, unwrapped; for 1 Mbit/s and other 11b
    frames, the callback time less its least offset from the rx time."""
    z = np.load(prefix + ".frames.npz")
    c = {k: z[k] for k in ("t", "fc0", "fc1", "a1", "a2", "dur", "seq", "qos", "phy", "rate", "cb", "off")}
    extra = z["extra"]
    c["bm"] = extra.view("<u8").ravel() if extra.ndim == 2 else extra  # older files kept the 8 bytes apart
    t32 = c["t"].astype(np.int64)
    cb = c["cb"].astype(np.int64)
    b11 = ((c["phy"] >> 6) == 0) & (c["rate"] < 8) & (cb >= 0)
    ofdm = ~b11 & (cb >= 0)
    offset = int(np.percentile((cb[ofdm] - t32[ofdm]) % (1 << 32), 0.1)) if ofdm.any() else 0
    t32 = np.where(b11, (cb - offset) % (1 << 32), t32)
    c["time"] = unwrap_us(t32)
    c["ftype"], c["sub"] = (c["fc0"] >> 2) & 3, c["fc0"] >> 4
    return c, offset


def low_line(q, lag):
    """The line under a delay that is at least its floor: through the least of every 10 s, leaving out the
    10 s in which even the least waited. (The fit, the time it is centred on.)"""
    b = (q - q[0]) // 10_000_000
    low = [m[np.argmin(lag[m])] for m in (np.flatnonzero(b == k) for k in np.unique(b)) if len(m) >= 50]
    x, y = q[low].astype(float), lag[low]
    x0, keep = x.mean(), np.ones(len(x), dtype=bool)
    for _ in range(6):
        fit = np.polyfit(x[keep] - x0, y[keep], 1)
        rest = y - np.polyval(fit, x - x0)
        new = rest <= max(200.0, np.percentile(rest[keep], 60))
        if new.sum() < 6 or (new == keep).all():
            break
        keep = new
    return fit, x0


def host_clock(prefix, c, offset):
    """rid -> (a function from the host's clock, WSL's in us, to the sniffer's as in c["time"]; the sniffer's
    drift, ppm; the frames' wait taken off, us), from the capture's own records; {} without its .idx. c,
    offset: from load().

    A marker holds WSL's clock and is stamped with Windows's (QPC) as it arrives. An .idx line gives the bytes
    that had arrived at a QPC time, and the last frame before them has the sniffer's time. Both delays are at
    least zero, so the least of them give the offsets: over all the capture's markers (sniff_split.py leaves
    their least in each part) for WSL's clock, which keeps step with QPC; for the sniffer's, which drifts, a
    line per run, from two minutes before it to two after. A frame
    also waits for its pack and the pack for the USB line (3 ms from F13 on). The board's own clock, written
    every second outside the packs, shows how long, the same for all the runs, and that is taken off."""
    if not os.path.exists(prefix + ".idx"):
        return {}
    marks = [ln.rstrip("\n").split(",", 3) for ln in open(prefix + ".mk")]
    to_qpc = min([int(q) - int(t.split()[2]) for q, _u, _o, t in marks if t.split()[0] in ("start", "end") and len(t.split()) >= 3]
                 + [int(t.split()[1]) for *_x, t in marks if t.split()[0] == "least"])
    rows = [ln.split(",") for ln in open(prefix + ".idx") if ln.endswith("\n")]
    ix = np.array([[int(v) for v in x] for x in rows if len(x) == 3], dtype=np.int64)
    j = np.searchsorted(c["off"], ix[:, 2]) - 1
    q, lag = ix[j >= 0, 0], (ix[j >= 0, 0] - c["time"][j[j >= 0]]).astype(float)
    ck = np.load(prefix + ".clock.npz")["clocks"]
    k = np.searchsorted(c["off"], ck[:, 3]) - 1
    i = np.searchsorted(ix[:, 2], ck[:, 3] + 24)  # the first line after the whole record (24 bytes) had arrived
    ok = (k >= 0) & (i < len(ix))
    ref, cq = c["time"][k[ok]], ix[i[ok], 0]
    clag = cq - (ref + (ck[ok, 0] - offset - ref + (1 << 31)) % (1 << 32) - (1 << 31))  # its time on the frames' base
    near = lambda x, w: (x >= w["qpc0"] - 120_000_000) & (x <= w["qpc1"] + 120_000_000)  # noqa: E731
    lines, waits = {}, []
    for rid, w in windows(prefix).items():
        m = near(q, w)
        if m.sum() < 500:
            continue
        lines[rid] = fit, x0 = low_line(q[m], lag[m])
        m = near(cq, w)
        if m.any():
            waits.append((clag[m] - np.polyval(fit, cq[m] - x0)).min())
    wait = np.percentile(waits, 10) if waits else 0.0

    def clock(fit, x0):
        return lambda us: (us + to_qpc) - np.polyval(fit, us + to_qpc - x0) - wait
    return {rid: (clock(*x), -x[0][0] * 1e6, float(-wait)) for rid, x in lines.items()}


def gaps_of(ev_t, ev_bar, ev_seq, ev_bm):
    """The gaps in one device's (and TID's) frames, in time order: (opened, ended, how, seq); and the
    gaps still open at the end."""
    pending, out = {}, []
    for t, bar, seqctl, bm in zip(ev_t.tolist(), ev_bar.tolist(), ev_seq.tolist(), ev_bm.tolist()):
        ssn = seqctl >> 4
        if bar:
            for s, t0 in list(pending.items()):
                if (s - ssn) % 4096 >= 2048:
                    out.append((t0, t, 1, s))
                    del pending[s]
            continue
        if bm == 0:
            continue
        for s, t0 in list(pending.items()):
            d = (s - ssn) % 4096
            if d < 64:
                if bm >> d & 1:
                    out.append((t0, t, 0, s))
                    del pending[s]
            elif d >= 2048:
                out.append((t0, t, 2, s))
                del pending[s]
        hi = bm.bit_length() - 1
        holes = ~bm & ((1 << hi) - 1) if hi > 0 else 0
        while holes:
            low = holes & -holes
            pending.setdefault((ssn + low.bit_length() - 1) % 4096, t)
            holes ^= low
    return out, pending


def rts_answers(c, ap, dev):
    """The access point's RTS to dev (indices, time-ordered) and whether each was answered."""
    ft, sb, a1, a2, t = c["ftype"], c["sub"], c["a1"], c["a2"], c["time"]
    r = np.flatnonzero((ft == 1) & (sb == 11) & (a2 == ap) & (a1 == dev))
    cts = np.sort(t[(ft == 1) & (sb == 12) & (a1 == ap)])
    j = np.searchsorted(cts, t[r], side="right")
    ans = (j < len(cts)) & (np.where(j < len(cts), cts[np.minimum(j, len(cts) - 1)], 0) - t[r] <= 100)
    o = np.argsort(t[r], kind="stable")
    return r[o], ans[o]


def pct(xs, p):
    return float(np.percentile(xs, p)) if len(xs) else float("nan")


def runs_of(prefix, idx, only, per_set):
    """One capture (or part): its line of clock and runs, and the table's row per run and device;
    adds its runs to per_set."""
    lines = []
    c, offset = load(prefix)
    t, ft, sb, a1, a2, qos, off = c["time"], c["ftype"], c["sub"], c["a1"], c["a2"], c["qos"], c["off"]
    AP = idx["ap"]
    wins = windows(prefix)
    runs = [(rid, w) for rid, w in wins.items() if not only or rid in only]
    span = {rid: np.searchsorted(off, [w["off0"], w["off1"]]) for rid, w in runs}
    span = {rid: (int(i0), int(i1), t[i0:i1].min(), t[i0:i1].max()) for rid, (i0, i1) in span.items() if i1 > i0}
    head = f"Callback time less rx time (the least, us): {offset}; runs: {len(span)}"

    # Every gap over the whole capture, per device and TID; each counts in the run in which it opened
    gaps = {}
    for d in DEVICES:
        k = idx[d]
        is_ba = (ft == 1) & (sb == 9) & (a2 == k) & (a1 == AP)
        is_bar = (ft == 1) & (sb == 8) & (a2 == AP) & (a1 == k)
        sel = np.flatnonzero(is_ba | is_bar)
        sel = sel[np.argsort(t[sel], kind="stable")]
        tids = qos[sel] >> 12
        for tid in np.unique(tids).tolist():
            s = sel[tids == tid]
            gl, _p = gaps_of(t[s], is_bar[s], c["seq"][s].astype(np.int64), c["bm"][s])
            gaps[(d, tid)] = np.array(gl, dtype=np.int64).reshape(-1, 4)
    rts = {d: rts_answers(c, AP, idx[d]) for d in DEVICES}

    for rid, (i0, i1, t0, t1) in span.items():
        secs = (t1 - t0) / 1e6
        cond = rid.rsplit("-", 1)[0]
        for d in DEVICES:
            k = idx[d]
            kind = "Pi" if d.startswith("opi") else "robot"
            r, ans = rts[d]
            m = (r >= i0) & (r < i1)
            ans_r = ans[m]
            unans = np.concatenate(([0], (~ans_r).astype(int), [0]))
            edges = np.flatnonzero(np.diff(unans))
            runs_len = edges[1::2] - edges[0::2]
            bursts = int((runs_len >= 3).sum())
            sl = slice(i0, i1)
            ba_m = (ft[sl] == 1) & (sb[sl] == 9) & (a2[sl] == k) & (a1[sl] == AP)
            bar_m = (ft[sl] == 1) & (sb[sl] == 8) & (a2[sl] == AP) & (a1[sl] == k)
            ba_tid = Counter((qos[sl][ba_m] >> 12).tolist())
            bar_tid = Counter((qos[sl][bar_m] >> 12).tolist())
            bat = np.sort(t[sl][ba_m])
            silence = float(np.diff(bat).max() / 1000) if len(bat) > 1 else float("nan")
            g = np.concatenate([gl[(gl[:, 0] >= t0) & (gl[:, 0] <= t1)] for (dd, _tid), gl in gaps.items() if dd == d]
                               or [np.zeros((0, 4), dtype=np.int64)])
            how = Counter(g[:, 2].tolist())
            lens = (g[:, 1] - g[:, 0]) / 1000
            lines.append(
                f"| {rid} | {d} | {len(ans_r) / secs:.0f} | {ans_r.mean() if len(ans_r) else float('nan'):.2f} | "
                f"{bursts} | " + ", ".join(f"{v / secs:.0f} ({tid})" for tid, v in sorted(ba_tid.items())) + " | "
                + ", ".join(f"{v} ({tid})" for tid, v in sorted(bar_tid.items())) + f" | {len(g)} | "
                f"{how[0]} | {how[1]} | {how[2]} | {pct(lens, 50):.0f} / {pct(lens, 90):.0f} / "
                f"{lens.max() if len(lens) else float('nan'):.0f} | {silence:.0f} |")
            p = per_set[(cond, kind)]
            p["rts"].append(len(ans_r))
            p["answered"].append(int(ans_r.sum()))
            p["bursts"].append(bursts)
            p["secs"].append(secs)
            p["gaps"].append(g)
    return head, lines


def main():
    ap_ = argparse.ArgumentParser()
    ap_.add_argument("prefix", help="the capture's prefix, or its parts' with commas between them")
    ap_.add_argument("macs")
    ap_.add_argument("--runs", default="")
    a = ap_.parse_args()
    names = names_of(a.macs)
    idx = {n: i for i, n in enumerate(names)}
    only = set(a.runs.split(",")) if a.runs else None
    per_set = defaultdict(lambda: defaultdict(list))
    parts = [runs_of(prefix, idx, only, per_set) for prefix in a.prefix.split(",")]
    for head, _lines in parts:
        print(head)
    print("\nPer run and device, over the stream: the access point's RTS to the device per second and the share "
          "answered; the bursts of 3 or more unanswered RTS in a row; the device's Block Acks per second, by TID; "
          "the access point's BARs, by TID; the gaps that opened, and how they ended (filled / given up / passed), "
          "with their lengths (median, 90th percentile, largest, ms); the longest silence between two of the "
          "device's Block Acks (ms).\n")
    print("| Run | Device | RTS/s | Answered | Bursts | Block Acks/s (TID) | BARs (TID) | Gaps | Filled | Given up | "
          "Passed | Length median / p90 / max (ms) | Longest silence (ms) |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for _head, lines in parts:
        print("\n".join(lines))
    print("\nPer setting and device kind (all runs): the RTS answered; bursts of 3 or more unanswered RTS per "
          "device-minute; the gaps per device-minute and how they ended, by length (ms); the median length of "
          "those given up and of those passed.\n")
    print("| Setting | Devices | RTS answered | Bursts/min | Gaps/min | Filled < 20 | Filled 20-80 | Filled ≥ 80 | "
          "Given up | Passed | Given up: median (ms) | Passed: median (ms) | Passed: 10th-90th pct. (ms) |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for (cond, kind), p in sorted(per_set.items()):
        g = np.concatenate(p["gaps"]) if p["gaps"] else np.zeros((0, 4), dtype=np.int64)
        mins = sum(p["secs"]) / 60
        ln = (g[:, 1] - g[:, 0]) / 1000
        fil, giv, pas = ln[g[:, 2] == 0], ln[g[:, 2] == 1], ln[g[:, 2] == 2]
        print(f"| {cond} | {kind} | {sum(p['answered']) / max(sum(p['rts']), 1):.3f} ({sum(p['rts'])}) | "
              f"{sum(p['bursts']) / mins:.1f} | {len(g) / mins:.1f} | {int((fil < 20).sum())} | "
              f"{int(((fil >= 20) & (fil < 80)).sum())} | {int((fil >= 80).sum())} | {len(giv)} | {len(pas)} | "
              f"{pct(giv, 50):.0f} | {pct(pas, 50):.0f} | {pct(pas, 10):.0f}-{pct(pas, 90):.0f} |")


if __name__ == "__main__":
    main()
