#!/usr/bin/env python3
"""Splits a long over-the-air capture into parts, one per repeat, so that each fits in memory: F13's holds
some ten hours. The cuts fall midway between two repeats' runs. Where the runs paused for over PAUSE_S, the
part ends MARGIN_S after the last run before the pause and another begins MARGIN_S before the next, so what
the network did in between is left out, as is all from MARGIN_S after the last run; a repeat that was not run
in one go has more than one part.

    python3 sniff_split.py <capture prefix> <parts' prefix>

Writes <parts' prefix>-r<repeat>.bin, .mk and .idx (-r<repeat>b, c ... for a repeat's further parts), the
offsets in them counted from the part's start, and prints the parts' prefixes with commas between them, as
sniff_runs.py, sniff_cfend.py and sniff_holds.py take them. A run that failed and was done again has its
markers more than once: only the last pair is kept, as f8.py's records hold only that attempt. Each part's
.mk begins with "least <us>": the least delay of all the capture's markers, for sniff_runs.host_clock.
Decode each part first (sniff_parse.py --npz; it starts at the first whole record).
"""
import bisect
import os
import sys

PAUSE_S = 600
MARGIN_S = 150  # sniff_runs.host_clock looks two minutes to either side of a run


def markers(path):
    """The markers, without those of attempts that were done again; the runs in order: (repeat, start's row,
    end's row); how many were left out; and the least of Windows's clock at a marker less WSL's in it (us)."""
    rows = []
    for line in open(path):
        qpc, utc, off, text = line.rstrip("\n").split(",", 3)
        rows.append((int(qpc), utc, int(off), text))
    open_, last = {}, {}
    for i, (*_x, text) in enumerate(rows):
        f = text.split()
        if len(f) >= 2 and f[0] == "start":
            open_[f[1]] = i
        elif len(f) >= 2 and f[0] == "end" and f[1] in open_:
            last[f[1]] = (open_.pop(f[1]), i)
    kept = {i for pair in last.values() for i in pair}
    named = {i for i, (*_x, text) in enumerate(rows) if text.split()[0] in ("start", "end")}
    dropped = len(named - kept)
    runs = sorted((i, j, rid.rsplit("-r", 1)[1]) for rid, (i, j) in last.items())
    least = min(r[0] - int(r[3].split()[2]) for i, r in enumerate(rows) if i in named and len(r[3].split()) >= 3)
    return ([r for i, r in enumerate(rows) if i in kept or i not in named], [(rep, rows[i], rows[j]) for i, j, rep in runs],
            dropped, least)


def main():
    src, dst = sys.argv[1], sys.argv[2]
    rows, runs, dropped, least = markers(src + ".mk")
    index = [ln.rstrip("\n").split(",") for ln in open(src + ".idx") if ln.endswith("\n")]
    size = os.path.getsize(src + ".bin")
    index = [(int(x[0]), x[1], int(x[2])) for x in index if len(x) == 3 and int(x[2]) <= size]
    times = [x[0] for x in index]

    def at(qpc):
        """The bytes that had arrived by then."""
        k = bisect.bisect_right(times, qpc) - 1
        return index[k][2] if k >= 0 else 0
    parts = []  # [repeat, its first byte, its last]
    for k, (rep, start, _end) in enumerate(runs):
        if k:
            before = runs[k - 1][2]  # the end of the run before
            if start[0] - before[0] > PAUSE_S * 1_000_000:
                parts[-1][2] = at(before[0] + MARGIN_S * 1_000_000)
                parts.append([rep, at(start[0] - MARGIN_S * 1_000_000), size])
            elif rep != runs[k - 1][0]:
                parts[-1][2] = (before[2] + start[2]) // 2
                parts.append([rep, parts[-1][2], size])
        else:
            parts.append([rep, 0, size])
    parts[-1][2] = at(runs[-1][2][0] + MARGIN_S * 1_000_000)
    out, seen = [], {}
    with open(src + ".bin", "rb") as f:
        for rep, lo, hi in parts:
            seen[rep] = seen.get(rep, 0) + 1
            name = f"{dst}-r{rep}" + ("" if seen[rep] == 1 else chr(ord("a") + seen[rep] - 1))
            f.seek(lo)
            with open(name + ".bin", "wb") as g:
                left = hi - lo
                while left:
                    b = f.read(min(left, 1 << 24))
                    if not b:
                        sys.exit(f"{src}.bin ends early")
                    g.write(b)
                    left -= len(b)
            with open(name + ".mk", "w") as g:
                g.write(f"{rows[0][0]},{rows[0][1]},0,least {least}\n")
                for qpc, utc, off, text in rows:
                    if lo <= off < hi or off == hi == size:
                        g.write(f"{qpc},{utc},{off - lo},{text}\n")
            with open(name + ".idx", "w") as g:
                for qpc, utc, off in index:
                    if lo <= off <= hi:
                        g.write(f"{qpc},{utc},{off - lo}\n")
            out.append(name)
    print(",".join(out))
    print(f"{len(runs)} runs in {len(out)} parts; {sum(hi - lo for _r, lo, hi in parts) / 1e6:.0f} of {size / 1e6:.0f} MB; "
          f"{dropped} markers of attempts done again or not finished left out", file=sys.stderr)


if __name__ == "__main__":
    main()
