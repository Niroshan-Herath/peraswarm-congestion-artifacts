#!/usr/bin/env python3
"""Nagle's algorithm at the sender, on this host alone (the article's supplement; nagle_local.sh runs it).

f6.py's command stream (ten topics a tick at 60 Hz on one connection, the same payloads, paho,
MQTT 3.1.1) to a broker, received by one paho client per topic, each in a process of its own on
this host, so that sending and receiving share one clock (CLOCK_MONOTONIC_RAW). Prints and
appends to --out, per receiver in the order of each tick's commands, the median, mean and 99th
percentile delay and the mean age of the newest command held, sampled as each tick is published.

    ~/pxenv/bin/python nagle_probe.py --host <broker> [--qos 0|1] [--nodelay] [--secs 30] [--warmup 5]
        [--n 10 --hz 60 --pad 0] [--tag name] [--out results.jsonl]

--nodelay sets TCP_NODELAY on the publisher's socket. F7's sensing stream is --n 2 --hz 10 --pad 100.
"""
import argparse, json, math, multiprocessing as mp, socket, statistics as st, sys, time

import paho.mqtt.client as mqtt

N, HZ = 10, 60
TOPICS = [f"robot/robot-f6-{k}/VIRTUAL/move" for k in range(N)]


def now_ns():
    return time.clock_gettime_ns(time.CLOCK_MONOTONIC_RAW)


def rx(i, host, qos, ready, stop, out):
    got = []
    c = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id=f"nagle-rx-{i}")
    c.on_connect = lambda cl, *_: cl.subscribe(TOPICS[i], qos=qos)
    c.on_subscribe = lambda *_: ready.release()

    def on_message(_c, _u, msg):
        t = now_ns()
        p = msg.payload
        k = p.rfind(b'"timestamp":')
        got.append((int(p[k + 12:p.index(b"}", k)]), t))
    c.on_message = on_message
    c.connect(host, 1883, keepalive=30)
    c.loop_start()
    stop.wait()
    c.loop_stop()
    c.disconnect()
    out.put((i, got))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--host", required=True)
    ap.add_argument("--qos", type=int, default=0)
    ap.add_argument("--nodelay", action="store_true")
    ap.add_argument("--secs", type=float, default=30)
    ap.add_argument("--warmup", type=float, default=5)
    ap.add_argument("--tag", default="")
    ap.add_argument("--out")
    ap.add_argument("--n", type=int, default=10, help="topics (receivers) per tick, in order")
    ap.add_argument("--hz", type=float, default=60)
    ap.add_argument("--pad", type=int, default=0, help="extra payload bytes (F7's sensing: --n 2 --hz 10 --pad 100)")
    a = ap.parse_args()
    global N, HZ, TOPICS  # before the receivers fork
    N, HZ = a.n, a.hz
    TOPICS = [f"robot/robot-f6-{k}/VIRTUAL/move" for k in range(N)]

    ctx = mp.get_context("fork")
    ready, stop, out = ctx.Semaphore(0), ctx.Event(), ctx.Queue()
    procs = [ctx.Process(target=rx, args=(i, a.host, a.qos, ready, stop, out)) for i in range(N)]
    for p in procs:
        p.start()
    for _ in range(N):
        if not ready.acquire(timeout=30):
            sys.exit("receivers did not subscribe")

    c = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="nagle-pub")
    c.max_inflight_messages_set(1000)
    c.connect(a.host, 1883, keepalive=30)
    if a.nodelay:
        c.socket().setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
    c.loop_start()
    time.sleep(1)

    # f6.py's Bus.stream, with the send time of each tick kept on the receivers' clock
    n = int(a.secs * HZ)
    sent = {}
    t0 = time.monotonic() + 0.2
    last = 0
    for k in range(n):
        d = t0 + k / HZ - time.monotonic()
        if d > 0:
            time.sleep(d)
        stamp = max(last + 1, int(time.time() * 1000))
        last = stamp
        sent[stamp] = (k, now_ns())
        for i, topic in enumerate(TOPICS):
            vx, vz = 0.1 + 0.05 * math.sin((k + 7 * i) / 30), 0.3 * math.cos((k + 7 * i) / 45)
            body = json.dumps({"velocity": [round(vx, 6), round(vz, 6)], **({"pad": "x" * a.pad} if a.pad else {}),
                               "timestamp": stamp}, separators=(",", ":"))
            c.publish(topic, body, qos=a.qos)
    time.sleep(1.5)
    stop.set()
    res = dict(out.get(timeout=30) for _ in range(N))
    for p in procs:
        p.join(5)
    c.loop_stop()
    c.disconnect()

    tick_ns = [None] * n
    for s, (k, t) in sent.items():
        tick_ns[k] = t
    first = int(a.warmup * HZ)
    row = {"tag": a.tag, "qos": a.qos, "nodelay": a.nodelay, "n": N, "hz": HZ, "pad": a.pad, "pos": []}
    for i in range(N):
        arr = sorted((t, sent[s][0]) for s, t in res[i] if s in sent)
        lat = sorted((t - tick_ns[k]) / 1e6 for t, k in arr if k >= first)
        # age of the newest command held, sampled just before each tick is published (probe.py)
        ages, j, newest = [], 0, None
        for k in range(first, n):
            t = tick_ns[k]
            while j < len(arr) and arr[j][0] <= t:
                newest = arr[j][1] if newest is None else max(newest, arr[j][1])
                j += 1
            if newest is not None:
                ages.append((t - tick_ns[newest]) / 1e6)
        row["pos"].append({"n": len(lat), "latP50": round(lat[len(lat) // 2], 2), "latMean": round(st.mean(lat), 2),
                           "latP99": round(lat[int(0.99 * (len(lat) - 1))], 2), "ageMean": round(st.mean(ages), 2)})
    line = json.dumps(row)
    if a.out:
        with open(a.out, "a") as f:
            f.write(line + "\n")
    print(f"{a.tag:<14} " + " ".join(f"{p['latP50']:5.1f}/{p['ageMean']:4.1f}" for p in row["pos"]), flush=True)


if __name__ == "__main__":
    main()
