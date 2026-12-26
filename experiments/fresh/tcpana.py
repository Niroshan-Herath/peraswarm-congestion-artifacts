"""The capture of nagle_local.sh (tcpcap.py's lines): the publisher's data segments to the broker,
their sizes, how soon the broker acknowledged each, the acknowledgements that no data segment
prompted, and the first events after 3 s.

    tcpana.py cap-q0.txt
"""
import bisect, statistics as st, sys
from collections import defaultdict
rows = [tuple(map(int, l.split())) for l in open(sys.argv[1]) if l.strip()]
BROKER = 1883
# the publisher: the client port that sent the most payload to the broker
sent = defaultdict(int)
for t, sp, dp, seq, ack, fl, ln in rows:
    if dp == BROKER:
        sent[sp] += ln
pub = max(sent, key=sent.get)
ev = [(t, sp, dp, seq, ack, fl, ln) for t, sp, dp, seq, ack, fl, ln in rows if pub in (sp, dp)]
t0 = ev[0][0]
data = [(t, seq, ln) for t, sp, dp, seq, ack, fl, ln in ev if sp == pub and ln > 0]
acks = [(t, ack, ln) for t, sp, dp, seq, ack, fl, ln in ev if dp == pub]
print(f"publisher port {pub}: {len(data)} data segments, {len(acks)} segments from the broker "
      f"({sum(1 for a in acks if a[2] > 0)} with data)")
sizes = [ln for _, _, ln in data]
print(f"segment payload: median {st.median(sizes)} B, max {max(sizes)}; per second {len(data) / ((ev[-1][0] - t0) / 1e9):.0f}")
# for each data segment: time until the broker acknowledged its last byte
ack_delay, gap_after_ack = [], []
j = 0
for t, seq, ln in data:
    end = (seq + ln) & 0xFFFFFFFF
    while j < len(acks) and acks[j][0] < t:
        j += 1
    k = j
    while k < len(acks) and ((acks[k][1] - end) & 0xFFFFFFFF) > 0x7FFFFFFF:
        k += 1
    if k < len(acks):
        ack_delay.append((acks[k][0] - t) / 1e6)
q = lambda xs, p: sorted(xs)[int(p * (len(xs) - 1))]
print(f"time to the broker's ACK of a data segment (ms): p10 {q(ack_delay, .1):.2f} p50 {q(ack_delay, .5):.2f} "
      f"p90 {q(ack_delay, .9):.2f} max {max(ack_delay):.2f}")
# data segments sent within 0.2 ms after an ACK (released by it) vs not
ai = 0; released = 0
at = [a[0] for a in acks]
for t, seq, ln in data:
    i = bisect.bisect_right(at, t) - 1
    if i >= 0 and t - at[i] < 200_000:
        released += 1
print(f"data segments sent within 0.2 ms of a broker ACK: {released} of {len(data)}")
# the broker's ACKs that no data segment prompted: more than 1 ms after the publisher's last one
# (its delayed-ACK timer, or its reading the data)
dt = [d[0] for d in data]
lone = []
for t, a, ln in acks:
    i = bisect.bisect_right(dt, t) - 1
    if ln == 0 and i >= 0 and t - dt[i] > 1_000_000:
        lone.append((t - dt[i]) / 1e6)
print(f"broker ACKs more than 1 ms after the publisher's last data segment: {len(lone)}"
      + (f", after {min(lone):.2f}-{max(lone):.2f} ms (median {st.median(lone):.2f})" if lone else ""))
# a few ticks in full
print("first 40 events after 3 s (ms, dir, len, seq/ack):")
n = 0
for t, sp, dp, seq, ack, fl, ln in ev:
    if t - t0 < 3e9:
        continue
    d = "pub->mq" if sp == pub else "mq->pub"
    print(f"  {(t - t0) / 1e6:9.3f} {d} len {ln:4d} " + (f"seq {seq % 100000}" if sp == pub else f"ack {ack % 100000}"))
    n += 1
    if n >= 40:
        break
