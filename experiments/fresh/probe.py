#!/usr/bin/env python3
"""Command-stream probe for the paper-2 experiments (experiments/fresh/README.md).

Publishes velocity commands for N robots at a fixed rate the way the PeraSwarm back end does
(one connection for all robots, the same topic and payload shapes), receives them on one
connection per robot, and reports the age of the newest command each robot holds at every
control tick. Publisher and receivers run in this process and share one monotonic clock, so
no clock synchronisation is involved. It checks mechanisms quickly, without the simulation.

  probe.py --pub HOST:PORT --sub HOST:PORT [--n 10] [--hz 60] [--secs 30] [--warmup 5]
           [--qos 0] [--expiry SECONDS] [--tag TEXT] [--out FILE]

--expiry: publish over MQTT 5 with this message expiry interval (whole seconds).
"""
import argparse
import json
import random
import sys
import threading
import time
import uuid

import paho.mqtt.client as mqtt
from paho.mqtt.packettypes import PacketTypes
from paho.mqtt.properties import Properties


def host_port(text):
    host, _, port = text.rpartition(':')
    return host, int(port)


def quantile(sorted_values, q):
    if not sorted_values:
        return None
    i = min(len(sorted_values) - 1, max(0, round(q * (len(sorted_values) - 1))))
    return sorted_values[i]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pub', required=True, help='broker address for the publisher (host:port)')
    ap.add_argument('--sub', required=True, help='broker address for the receivers (host:port)')
    ap.add_argument('--n', type=int, default=10)
    ap.add_argument('--hz', type=float, default=60)
    ap.add_argument('--secs', type=float, default=30)
    ap.add_argument('--warmup', type=float, default=5, help='seconds left out of the statistics')
    ap.add_argument('--grace', type=float, default=2, help='seconds to wait for late arrivals')
    ap.add_argument('--qos', type=int, default=0, choices=(0, 1))
    ap.add_argument('--expiry', type=int, default=0)
    ap.add_argument('--tag', default='')
    ap.add_argument('--out')
    a = ap.parse_args()

    test = str(uuid.uuid4())
    topics = [f'robot/robot-{test}-{i}/VIRTUAL/move' for i in range(a.n)]
    arrivals = [[] for _ in range(a.n)]  # (arrival ns, tick) per robot
    subscribed = threading.Semaphore(0)
    connects = [0] * a.n

    receivers = []
    for i in range(a.n):
        c = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id=f'probe-{test[:8]}-{i}', protocol=mqtt.MQTTv311)

        def on_connect(client, userdata, flags, reason, props, i=i):
            connects[i] += 1
            client.subscribe(topics[i], qos=a.qos)

        def on_subscribe(client, userdata, mid, reasons, props):
            subscribed.release()

        def on_message(client, userdata, msg, i=i):
            now = time.monotonic_ns()
            p = msg.payload
            k = p.rfind(b'"timestamp":')
            arrivals[i].append((now, int(p[k + 12:p.index(b'}', k)])))

        c.on_connect, c.on_subscribe, c.on_message = on_connect, on_subscribe, on_message
        c.connect(*host_port(a.sub), keepalive=60)
        c.loop_start()
        receivers.append(c)
    for _ in range(a.n):
        if not subscribed.acquire(timeout=30):
            sys.exit('receivers did not subscribe in time')

    v5 = a.expiry > 0
    pub = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id=f'probe-{test[:8]}-pub',
                      protocol=mqtt.MQTTv5 if v5 else mqtt.MQTTv311)
    pub.max_inflight_messages_set(65535)
    pub.max_queued_messages_set(0)
    pub.connect(*host_port(a.pub), keepalive=60)
    pub.loop_start()
    props = None
    if v5:
        props = Properties(PacketTypes.PUBLISH)
        props.MessageExpiryInterval = a.expiry
    time.sleep(0.5)

    # The payload is the back end's ({"velocity":[vx,vz],"timestamp":ms}); the timestamp, unique
    # per tick, identifies the tick
    period = int(1e9 / a.hz)
    ticks = int(a.secs * a.hz)
    sent = []  # send time (ns) of each tick
    tick_of = {}  # timestamp -> tick
    stamp = 0
    t0 = time.monotonic_ns() + period
    for k in range(ticks):
        target = t0 + k * period
        while True:
            d = target - time.monotonic_ns()
            if d <= 0:
                break
            time.sleep(min(d, 2_000_000) / 1e9)
        sent.append(time.monotonic_ns())
        stamp = max(stamp + 1, int(time.time() * 1000))
        tick_of[stamp] = k
        for i in range(a.n):
            v = [random.uniform(-0.3, 0.3), random.uniform(-0.3, 0.3)]
            payload = json.dumps({'velocity': v, 'timestamp': stamp}, separators=(',', ':'))
            pub.publish(topics[i], payload, qos=a.qos, properties=props)
    end = time.monotonic_ns()
    time.sleep(a.grace)
    for c in receivers + [pub]:
        c.disconnect()
        c.loop_stop()
    arrivals = [[(t, tick_of[s]) for t, s in got if s in tick_of] for got in arrivals]

    # Age of the newest command held at each tick: sampled just before tick k is published
    ages, latencies, per_robot, stall = [], [], [], 0
    first = int(a.warmup * a.hz)
    for i in range(a.n):
        got = sorted(arrivals[i])
        j, newest, robot_ages = 0, None, []
        for k in range(first, ticks):
            t = t0 + k * period
            while j < len(got) and got[j][0] <= t:
                newest = got[j][1] if newest is None else max(newest, got[j][1])
                j += 1
            if newest is not None:
                robot_ages.append((t - sent[newest]) / 1e6)
        ages += robot_ages
        per_robot.append(sum(robot_ages) / len(robot_ages) if robot_ages else None)
        latencies += [(t - sent[k]) / 1e6 for t, k in got if k >= first]
        stall = max(stall, max(robot_ages, default=0))
    ages.sort()
    latencies.sort()
    delivered = sum(len({k for _, k in arrivals[i] if k >= first}) for i in range(a.n))
    expected = a.n * (ticks - first)
    out = {
        'tag': a.tag, 'n': a.n, 'hz': a.hz, 'secs': a.secs, 'qos': a.qos, 'expiry': a.expiry,
        'ticks': ticks, 'publishOverrunMs': round((end - t0) / 1e6 - a.secs * 1000, 1),
        'ageMs': {
            'mean': round(sum(ages) / len(ages), 1) if ages else None,
            'p50': quantile(ages, 0.5), 'p95': quantile(ages, 0.95), 'p99': quantile(ages, 0.99),
            'max': round(stall, 1), 'over100': round(sum(x > 100 for x in ages) / len(ages), 4) if ages else None,
        },
        'latencyMs': {'p50': quantile(latencies, 0.5), 'p99': quantile(latencies, 0.99)},
        'delivered': round(delivered / expected, 4),
        'reconnects': sum(x - 1 for x in connects),
        'perRobotMeanAgeMs': [round(x, 1) if x is not None else None for x in per_robot],
    }
    for key in ('p50', 'p95', 'p99'):
        if out['ageMs'][key] is not None:
            out['ageMs'][key] = round(out['ageMs'][key], 1)
    for key in ('p50', 'p99'):
        if out['latencyMs'][key] is not None:
            out['latencyMs'][key] = round(out['latencyMs'][key], 1)
    if a.out:
        with open(a.out, 'a') as f:
            f.write(json.dumps(out) + '\n')
    m = out['ageMs']
    print(f"{a.tag:<28} age mean {m['mean']} p50 {m['p50']} p99 {m['p99']} max {m['max']} >100ms {m['over100']} "
          f"delivered {out['delivered']} reconnects {out['reconnects']} overrun {out['publishOverrunMs']} ms", flush=True)


if __name__ == '__main__':
    sys.exit(main())
