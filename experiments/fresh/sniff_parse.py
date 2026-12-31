#!/usr/bin/env python3
"""Decodes the over-the-air capture (sniff_capture.ps1's <out>.bin, from the sniffer board in
sniffer/) into frames, and summarises it.

    python3 sniff_parse.py <out> <macs file> [--npz]

The macs file gives the names of the address indices (the order the capture sent them in). Records:
[0xA5][kind][n][n bytes][XOR]; a record that fails its check is skipped and the decoder resyncs at
the next byte. A two-hour capture holds some 12 million frames, so the decoding works on whole
arrays (about 50 bytes a frame). With --npz the frames go to <out>.frames.npz (one array per field)
and the clocks to <out>.clock.npz.
"""
import argparse
import sys

import numpy as np
from numpy.lib.stride_tricks import sliding_window_view

SYNC = 0xA5
BASE = [("t", "<u4"), ("fc0", "u1"), ("fc1", "u1"), ("a1", "u1"), ("a2", "u1"), ("dur", "<u2"), ("seq", "<u2"),
        ("qos", "<u2"), ("len", "<u2"), ("phy", "u1"), ("rate", "u1"), ("rssi", "i1"), ("ampdu", "u1")]
FIELDS = tuple(f for f, _ in BASE)  # rx time, fc0, fc1, a1, a2, duration, seq, qos, length, phy, rate, rssi, ampdu
# A frame: the fields above; extra: a Block Ack's bitmap (or the first 8 bytes of an action frame's
# body); off: the record's offset in the file; cb: the callback time (esp_timer's low 32 bits), -1 in
# frame records from before it was kept
COLUMNS = np.dtype(BASE + [("extra", "<u8"), ("off", "<i8"), ("cb", "<i8")])
# (kind, payload length) -> the record's layout. Frame records are 20 or 28 bytes without the
# callback time, 24 or 32 with it. R: a compact RTS; A: a compact CTS or ACK.
LAYOUTS = {
    (ord("F"), 20): np.dtype(BASE),
    (ord("F"), 28): np.dtype(BASE + [("extra", "<u8")]),
    (ord("F"), 24): np.dtype(BASE + [("cb", "<u4")]),
    (ord("F"), 32): np.dtype(BASE + [("cb", "<u4"), ("extra", "<u8")]),
    (ord("R"), 15): np.dtype([("t", "<u4"), ("a1", "u1"), ("a2", "u1"), ("dur", "<u2"), ("phy", "u1"),
                              ("rate", "u1"), ("rssi", "i1"), ("cb", "<u4")]),
    (ord("A"), 13): np.dtype([("t", "<u4"), ("fc0", "u1"), ("a1", "u1"), ("phy", "u1"), ("rate", "u1"),
                              ("rssi", "i1"), ("cb", "<u4")]),
}
# From the F13 capture on the frames come in packs ('P'; main.cpp gives the format): a record's code -> its
# fields, after its rx time's offset from the pack's base (M, a frame seen but not decoded, has none)
_RTS, _CTS, _SIG = [("a1", "u1"), ("a2", "u1"), ("dur", "<u2")], [("fc0", "u1"), ("a1", "u1"), ("dur", "<u2")], \
    [("rate", "u1"), ("rssi", "i1")]
PACKED = {ord(k): np.dtype(v) for k, v in {
    "R": _RTS + _SIG, "r": _RTS + [("phy", "u1")] + _SIG + [("cb", "<u4")],
    "A": _CTS + _SIG, "a": _CTS + [("phy", "u1")] + _SIG + [("cb", "<u4")],
    "B": _RTS + [("seq", "<u2"), ("qos", "<u2")] + _SIG + [("extra", "<u8")],
    "F": BASE[1:], "f": BASE[1:] + [("cb", "<u4")],
    "G": BASE[1:] + [("extra", "<u8")], "g": BASE[1:] + [("cb", "<u4"), ("extra", "<u8")],
    "M": [("cb", "<u4"), ("len", "<u2"), ("phy", "u1"), ("rate", "u1"), ("rssi", "i1")]}.items()}
# What the compact records leave out. An undecoded frame has no frame control: UNDECODED stands in for
# it (type 3, subtype 15, which no frame here has)
UNDECODED = 0xFF
FILL = {ord("R"): dict(fc0=0xB4, len=20), ord("A"): dict(a2=0xFD, len=14), ord("B"): dict(fc0=0x94, len=32),
        ord("M"): dict(fc0=UNDECODED, a1=0xFD, a2=0xFD)}
FILL.update({ord("r"): FILL[ord("R")], ord("a"): FILL[ord("A")]})
CLOCK = np.dtype([("now", "<i8"), ("ts", "<u4"), ("cb", "<i8")])  # T, every second: esp_timer; the last frame's rx and callback times
STATS = np.dtype([("seen", "<u4"), ("kept", "<u4"), ("dropped", "<u4"), ("free", "<u4")])  # S, every second
SUBTYPES = {(0, 0): "assoc req", (0, 1): "assoc resp", (0, 4): "probe req", (0, 5): "probe resp", (0, 8): "beacon",
            (0, 10): "disassoc", (0, 11): "auth", (0, 12): "deauth", (0, 13): "action", (1, 8): "BAR", (1, 9): "BA",
            (1, 10): "PS-Poll", (1, 11): "RTS", (1, 12): "CTS", (1, 13): "ACK", (1, 14): "CF-End",
            (1, 15): "CF-End+Ack", (2, 0): "data", (2, 4): "null",
            (2, 8): "QoS data", (2, 12): "QoS null", (3, 15): "undecoded"}


def names_of(path):
    out = []
    for line in open(path):
        f = line.split("#")[0].split()
        if len(f) >= 3:
            out.append(f[0])
    return out


def unwrap_us(t):
    """The sniffer's 32-bit microsecond times, unwrapped (they wrap every 71.6 minutes). A step back over a
    wrap, as after a frame it could not decode, whose time is rough, takes the wrap back."""
    t = np.asarray(t).astype(np.int64)
    step = np.diff(t)
    wraps = np.concatenate(([0], np.cumsum((step < -(1 << 31)).astype(np.int64) - (step > (1 << 31)))))
    return t + wraps * (1 << 32)


def find_records(data):
    """The records the decoder keeps, in order: their offsets, kinds and payload lengths.

    The decoder takes the first record that passes its check at or after the end of the last one.
    On whole arrays: every sync byte whose record passes its check is a candidate, each candidate
    leads to the first candidate at or after its end, and the records kept are the candidates that
    the first one leads to (the others are sync bytes inside a record that happened to pass)."""
    n = len(data)
    px = np.zeros(n + 1, dtype=np.uint8)  # px[j]: the XOR of the first j bytes
    np.bitwise_xor.accumulate(data, out=px[1:])
    c = np.flatnonzero(data[:max(n - 3, 0)] == SYNC)
    m = data[c + 2].astype(np.int64)
    end = c + 3 + m  # the check byte
    ok = end < n
    c, m, end = c[ok], m[ok], end[ok]
    ok = np.isin(data[c + 1], np.frombuffer(b"FRAPTSL", dtype=np.uint8)) & ((px[end] ^ px[c]) == data[end])
    c, m = c[ok], m[ok]
    del px, end, ok
    nc = len(c)
    nxt = np.searchsorted(c, c + 4 + m)
    keep = np.ones(nc, dtype=bool)
    while nc:  # drop the candidates that no kept candidate leads to, until none is left to drop
        led = np.bincount(nxt[keep & (nxt < nc)], minlength=nc)
        drop = keep & (led == 0)
        drop[0] = False
        if not drop.any():
            break
        keep &= ~drop
    c, m = c[keep], m[keep]
    return c, data[c + 1], m


def table(data, off, rows, dt):
    """The records at offsets off whose payloads have layout dt."""
    if not len(off):
        return np.zeros(0, dtype=dt)
    return np.ascontiguousarray(sliding_window_view(data, dt.itemsize)[off[rows] + 3]).view(dt)[:, 0]


def unpack(data, off, m):
    """The frames in the packs at offsets off (payload lengths m), in the order received. All the packs
    are walked at once, a record each per step; one with an unknown code is left there."""
    size = np.zeros(256, dtype=np.int64)  # a record's bytes after its code
    for k, dt in PACKED.items():
        size[k] = dt.itemsize + (0 if k == ord("M") else 2)
    at, end, live = off + 7, off + 3 + m, np.arange(len(off))
    where, whose = [], []
    while len(live):
        live = live[at[live] < end[live]]
        n = size[data[at[live]]]
        live = live[(n > 0) & (at[live] + n < end[live])]
        where.append(at[live].copy())
        whose.append(live)
        at[live] += 1 + size[data[at[live]]]
    where, whose = np.concatenate(where or [off[:0]]), np.concatenate(whose or [off[:0]])
    o = np.argsort(where, kind="stable")
    where, whose = where[o], whose[o]
    base = table(data, off, np.arange(len(off)), np.dtype("<u4")).astype(np.int64)
    code = data[where]
    frames = np.zeros(len(where), dtype=COLUMNS)
    frames["cb"], frames["off"] = -1, where
    for k, dt in PACKED.items():
        sel = np.flatnonzero(code == k)
        for s in range(0, len(sel), 1 << 21):
            part = sel[s:s + (1 << 21)]
            timed = k != ord("M")
            rec = table(data, where - 3 + 1 + 2 * timed, part, dt)
            for f in dt.names:
                frames[f][part] = rec[f]
            if timed:
                frames["t"][part] = (base[whose[part]] + table(data, where - 2, part, np.dtype("<u2"))) % (1 << 32)
            for f, v in FILL.get(k, {}).items():
                frames[f][part] = v
    return frames


def cb_offset(f):
    """The callback time less the rx time (us, the least: the 0.1th percentile), over the OFDM and HT
    frames that have both; 0 if none has."""
    m = (f["cb"] >= 0) & (f["fc0"] != UNDECODED) & ~(((f["phy"] >> 6) == 0) & (f["rate"] < 8))
    return int(np.percentile((f["cb"][m].astype(np.int64) - f["t"][m].astype(np.int64)) % (1 << 32), 0.1)) if m.any() else 0


def decode(path):
    """The capture's frames (COLUMNS, in the order received), clock records and counters (each with
    its record's offset), the board's text lines, the file's size and the bytes outside records."""
    data = np.fromfile(path + ".bin", dtype=np.uint8)
    off, kind, m = find_records(data)
    is_frame = np.zeros(len(off), dtype=bool)
    for k, ln in LAYOUTS:
        is_frame |= (kind == k) & (m == ln)
    pos = np.cumsum(is_frame) - 1
    frames = np.zeros(int(is_frame.sum()), dtype=COLUMNS)
    frames["cb"] = -1
    for (k, ln), dt in LAYOUTS.items():
        sel = np.flatnonzero((kind == k) & (m == ln))
        for s in range(0, len(sel), 1 << 21):
            part = sel[s:s + (1 << 21)]
            rec, dst = table(data, off, part, dt), pos[part]
            for f in dt.names:
                frames[f][dst] = rec[f]
            frames["off"][dst] = off[part]
            for f, v in FILL.get(k, {}).items():
                frames[f][dst] = v
    packs = np.flatnonzero(kind == ord("P"))
    if len(packs):
        frames = np.concatenate([frames, unpack(data, off[packs], m[packs])])
        frames = frames[np.argsort(frames["off"], kind="stable")] if is_frame.any() else frames
    und = frames["fc0"] == UNDECODED
    if und.any():  # an undecoded frame's rx time is stale, and its strength about the dBm + 96
        frames["t"][und] = (frames["cb"][und] - cb_offset(frames)) % (1 << 32)
        frames["rssi"][und] -= 96
    tc = np.flatnonzero((kind == ord("T")) & (m == CLOCK.itemsize))
    sc = np.flatnonzero((kind == ord("S")) & (m == STATS.itemsize))
    clocks, stats = table(data, off, tc, CLOCK), table(data, off, sc, STATS)
    lines = [data[o + 3:o + 3 + n].tobytes().decode(errors="replace")
             for o, n in zip(off[kind == ord("L")].tolist(), m[kind == ord("L")].tolist())]
    outside = len(data) - int((m + 4).sum())
    return frames, (clocks, off[tc]), (stats, off[sc]), lines, len(data), outside


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("macs")
    ap.add_argument("--npz", action="store_true")
    a = ap.parse_args()
    names = names_of(a.macs)
    name = lambda i: names[i] if i < len(names) else {0xFE: "group", 0xFF: "other", 0xFD: "-"}.get(i, str(i))  # noqa: E731
    frames, (clocks, clock_off), (stats, stats_off), lines, size, outside = decode(a.out)
    print(f"{size} bytes, {outside} outside records; {len(frames)} frames, {len(clocks)} clock records, "
          f"{len(stats)} counters")
    for s in lines[:30]:
        print("  board:", s)
    if len(stats):
        s1 = stats[-1]
        print(f"counters at the end: seen {s1['seen']}, kept {s1['kept']}, dropped {s1['dropped']}, buffer free "
              f"{s1['free']} (least free {stats['free'].min()})")
    if not len(frames):
        return
    t = unwrap_us(frames["t"])
    span = (t[-1] - t[0]) / 1e6 if len(t) > 1 else 0
    print(f"span {span:.1f} s, {len(frames) / max(span, 1e-9):.0f} frames/s")
    ftype, sub = (frames["fc0"] >> 2) & 3, frames["fc0"] >> 4
    key = (ftype.astype(np.int64) << 24) | (sub.astype(np.int64) << 16) | (frames["a2"].astype(np.int64) << 8) \
        | frames["a1"]
    u, cnt = np.unique(key, return_counts=True)
    print("\nframes by kind, transmitter -> receiver:")
    for i in np.argsort(-cnt, kind="stable")[:60]:
        k = int(u[i])
        kind = SUBTYPES.get((k >> 24, (k >> 16) & 0xFF), f"{k >> 24}/{(k >> 16) & 0xFF}")
        print(f"  {cnt[i]:8d}  {kind:9s} {name((k >> 8) & 0xFF):7s} -> {name(k & 0xFF)}")
    # data frames: TIDs, retries, PHY, aggregation
    print("\ndata frames per link: count, retries, TIDs, aggregated, PHY (sig_mode/rate or MCS):")
    d = np.flatnonzero(ftype == 2)
    link = (frames["a2"][d].astype(np.int64) << 8) | frames["a1"][d]
    lu, lc = np.unique(link, return_counts=True)
    for i in np.argsort(-lc, kind="stable"):
        f = frames[d[link == lu[i]]]
        qos_data = (f["fc0"] >> 4) & 8 > 0
        tids = dict(zip(*np.unique(f["qos"][qos_data] & 0xF, return_counts=True)))
        pk, pc = np.unique((f["phy"] >> 6).astype(np.int64) * 256 + f["rate"], return_counts=True)
        phys = {f"phy{k // 256}/{k % 256}": int(c) for k, c in sorted(zip(pk.tolist(), pc.tolist()), key=lambda x: -x[1])[:4]}
        print(f"  {name(int(lu[i]) >> 8):7s} -> {name(int(lu[i]) & 0xFF):7s} {lc[i]:7d}  "
              f"retry {int((f['fc1'] & 0x08 > 0).sum()):6d}  agg {int((f['phy'] & 0x08 > 0).sum()):6d}  "
              f"{ {f'tid{int(k)}': int(v) for k, v in tids.items()} }  {phys}")
    if a.npz:
        np.savez_compressed(a.out + ".frames.npz", **{f: frames[f] for f in COLUMNS.names}, names=np.array(names))
        clock_cols = np.stack([clocks["now"], clocks["ts"].astype(np.int64), clocks["cb"], clock_off], axis=1) \
            if len(clocks) else np.zeros((0, 4), dtype=np.int64)
        stats_cols = np.stack([stats[f].astype(np.int64) for f in STATS.names] + [stats_off], axis=1) \
            if len(stats) else np.zeros((0, 5), dtype=np.int64)
        np.savez_compressed(a.out + ".clock.npz", clocks=clock_cols, stats=stats_cols)
        print(f"\nwrote {a.out}.frames.npz and {a.out}.clock.npz (clocks: esp_timer, rx time, callback time, "
              f"offset; stats: seen, kept, dropped, free, offset)")


if __name__ == "__main__":
    sys.exit(main())
