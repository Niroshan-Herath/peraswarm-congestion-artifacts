#!/usr/bin/env python3
"""F7: physical robots acting on the sensing stream, held in place (wheels free), on the real Wi-Fi.

Firmware 1.0.3 has no velocity-command topic: a robot runs its program on its VM at 20 Hz and
acts on the virtual sensing the server streams to it (`sense`, subscribed at QoS 0, used for
1 s). Here this host stands in for the server and sends each of the two ESP32 robots its sense
stream at 10 Hz, with the back end's payload shape. The pose's x is the message's send time
(the tag, ms on this host's CLOCK_MONOTONIC_RAW). Each robot runs a probe program (uploaded on
the robots' `program` topic, replacing the program they store) which, every tick:

  - logs x, the tag of the newest sense message it has (`log` topic, with the program time);
  - logs its odometer, which the wheel encoders drive (36 slots per wheel turn);
  - drives at 0.05 or 0.10 m/s, switching every 2 s of the tag, so the wheels follow the sense
    stream. With --no-drive it asks for zero speed instead (robots without batteries: USB
    power cannot run their motors), and the wheel speeds are not measured.

The ticks run on the robot's clock every 50 ms; their times on this host's clock come from the
log messages' arrivals (the lower envelope, less half the fastest clock echo). The age at
actuation of a tick is its time less its tag. The robots must be held so that their wheels turn
freely without moving them.

That timing fails when a robot's loop stalls: the program time counts ticks, and the robot drops
the ticks it was too late for. Its log messages also wait behind the download, and publishing them
can itself stall the loop. With --serial the probe logs the tag only when it changes, and keeps
the wheels still. Each log line also goes to the robot's USB console, which serial_capture.ps1
reads on this laptop, asking for the robot's clock every 10 ms. A line written between two clock
readings is timed between them, and the clock echoes through the broker before and after the run
map the robot's clock onto this host's. The age of the message the robot acts on is then known
at every moment, stalls included.

Settings: the receivers' listener with EMQX's defaults (q0) or with its packets marked DSCP EF
(ef); newest only does not apply, as the robots take their sensing at QoS 0. Each on the quiet
network and behind a bulk download to opi21, in a new random order per repeat. As in f6.py, a
broker container (pf-hw-mq) takes host port 1883, and px1-mq is stopped meanwhile; here one
broker serves all the runs, and EF is a marking rule switched on and off between runs.

F15 (--exp f15) repeats F7 with TCP_NODELAY on the sender, as the back end set it in emulation.

    ~/pxenv/bin/python f7.py run [--exp f7|f15] [--repeats 5] [--secs 60] [--only q0-quiet,...] [--no-drive | --serial DIR]
    ~/pxenv/bin/python f7.py report [<data dir>] [--serial DIR]

Data: $PXFRESH/<exp> (default ~/pxfresh/f7): results.jsonl, runs/<run>/run.json, robots.json (the
programs the robots stored before). Stop after the running run: touch $PXFRESH/f7/STOP.
"""
import argparse
import bisect
import json
import math
import os
import random
import socket
import subprocess
import threading
import time
from collections import defaultdict
from pathlib import Path

import paho.mqtt.client as mqtt

import f6
from f6 import BG_PI, ESP32, OLD_MQ, Bulk, log, now_us, pct, sh

DATA = Path(os.environ.get("PXFRESH", str(Path.home() / "pxfresh"))) / "f7"
f6.DATA = DATA  # the broker's API key file goes here
ROBOTS = sorted(ESP32.values())  # robot ids
SENSE_HZ = 10
SYNC_ROUNDS = 120
BULK_LEAD_S = 10
CONDS = {"q0": dict(ef=False), "ef": dict(ef=True)}
# nodelay: TCP_NODELAY on the sender's socket (paho leaves Nagle's algorithm on)
EXPERIMENTS = {"f7": dict(seed=20261227, nodelay=False), "f15": dict(seed=20261237, nodelay=True)}
NODELAY = False  # set by run()
LOADS = ("quiet", "bulk")
SPEEDS = (0.05, 0.10)  # m/s, switching every SWITCH_MS of the tag
STILL = (0, 0)  # --no-drive: integers, so that the program's JSON (and so its hash) reads "0"
SWITCH_MS = 2000
WHEEL_WINDOW = 20  # ticks (1 s) over which a wheel speed is taken
SETTLE = 10  # ticks (0.5 s) after a switch before the window may start


# ---- the probe program ------------------------------------------------------------------------

def fnv1a(text: str) -> str:
    h = 0x811C9DC5
    for ch in text:
        h ^= ord(ch)
        h = (h * 0x01000193) & 0xFFFFFFFF
    return f"{h:08x}"


def program_doc(name, code, var_names, strings) -> dict:
    """A program in the robots' format (docs/ROBOT_PROGRAMS.md), run from its start; its hash as
    the back end's programHash computes it."""
    handlers = [{"event": 0, "arg": 0, "entry": 0}]  # on start
    canonical = json.dumps({"v": 1, "vars": len(var_names), "code": code,
                            "handlers": [[h["event"], h["arg"], h["entry"]] for h in handlers], "strings": strings},
                           separators=(",", ":"))
    return {"format": "peraswarm-program", "version": 1, "name": name, "hash": fnv1a(canonical), "vars": len(var_names),
            "code": code, "handlers": handlers, "strings": strings, "varNames": var_names}


def probe_program(speeds=SPEEDS) -> dict:
    """The probe that logs every tick. The same code with speeds (0, 0) keeps the wheels still."""
    PUSH, LOAD, STORE, ADD, MUL, DIV, MOD, FN, JMP, SENSE, ACT, YIELD = 1, 2, 3, 10, 12, 13, 14, 30, 40, 50, 60, 70
    POS_X, ODOMETER, FLOOR, DRIVE, LOG = 11, 14, 9, 0, 5
    lo, step = speeds[0], speeds[1] - speeds[0]
    code = [
        SENSE, POS_X, STORE, 0,                    # 0   tag = x
        PUSH, 0, LOAD, 0, ACT, LOG,                # 4   log("x", tag)
        PUSH, 1, SENSE, ODOMETER, ACT, LOG,        # 10  log("o", odometer)
        PUSH, lo, PUSH, step, LOAD, 0, PUSH, SWITCH_MS, DIV, FN, FLOOR, PUSH, 2, MOD, MUL, ADD,  # 16  speed
        PUSH, 0, ACT, DRIVE,                       # 32  drive(speed, 0)
        YIELD,                                     # 36
        JMP, 0,                                    # 37
    ]
    return program_doc("F7 probe" if any(speeds) else "F7 probe, still", code, ["tag"], ["x", "o"])


def change_probe() -> dict:
    """--serial: the probe that logs the tag only when it changes, and keeps the wheels still. A
    robot then publishes about 10 log messages a second, not 40. Publishing blocks the robot's
    loop while the network holds its packets, and with the probe above the robots dropped ticks
    behind the download, so this one publishes as little as it can."""
    PUSH, LOAD, STORE, NE, JMP, JZ, SENSE, ACT, YIELD = 1, 2, 3, 21, 40, 41, 50, 60, 70
    POS_X, DRIVE, LOG = 11, 0, 5
    code = [
        SENSE, POS_X, STORE, 0,                    # 0   tag = x
        LOAD, 0, LOAD, 1, NE, JZ, 21,              # 4   if tag != last:
        PUSH, 0, LOAD, 0, ACT, LOG,                # 11      log("x", tag)
        LOAD, 0, STORE, 1,                         # 17      last = tag
        PUSH, 0, PUSH, 0, ACT, DRIVE,              # 21  drive(0, 0)
        YIELD,                                     # 27
        JMP, 0,                                    # 28
    ]
    return program_doc("F7 probe, on change", code, ["tag", "last"], ["x"])


PROGRAM = probe_program()


def sense_payload(tag_ms: int) -> str:
    """The back end's sense message (fleetService.publishSensing), with the tag as the pose's x:
    no obstacles in range, no neighbours."""
    return json.dumps({"t": round(time.time(), 2), "pose": {"x": tag_ms, "z": 0, "heading": 0}, "dist": [10, 10, 10, 10],
                       "nb": {"count": 0, "nearestDist": 10, "nearestBearing": 0, "centroidBearing": 0, "centroidDist": 10,
                              "alignment": 0}}, separators=(",", ":"))


# ---- MQTT side --------------------------------------------------------------------------------

class Bus:
    def __init__(self, host):
        self.lock = threading.Lock()
        self.logs = defaultdict(list)  # robot -> [(arrival us, text, value, program time)]
        self.status = defaultdict(list)  # robot -> [(arrival us, status)]
        self.acks = {}
        self.sync = defaultdict(list)  # robot -> [(t_send, remote, t_recv)]
        self.up = threading.Event()
        self.c = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id=f"px-f7-{os.getpid()}")
        self.c.max_inflight_messages_set(1000)
        self.c.on_message = self.on_message
        self.c.on_connect = self.on_connect
        self.c.connect(host, 1883, keepalive=30)
        self.c.loop_start()
        if not self.up.wait(15):
            raise RuntimeError("the bus did not connect")

    def on_connect(self, c, *_):
        if NODELAY:
            c.socket().setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        p = "peraswarm/robot/+/"
        c.subscribe([(p + "log", 0), (p + "status", 0), (p + "program/ack", 1), (p + "tsync/r", 0)])
        self.up.set()

    def on_message(self, _c, _u, msg):
        t = now_us()
        parts = msg.topic.split("/", 3)
        if len(parts) < 4 or not parts[2].isdigit() or int(parts[2]) not in ROBOTS:
            return
        rid, suffix = int(parts[2]), parts[3]
        with self.lock:
            if suffix == "log":
                try:
                    d = json.loads(msg.payload)
                    self.logs[rid].append((t, d.get("text"), d.get("value"), d.get("t")))
                except ValueError:
                    pass
            elif suffix == "status":
                self.status[rid].append((t, json.loads(msg.payload)))
            elif suffix == "program/ack":
                self.acks[rid] = json.loads(msg.payload)
            elif suffix == "tsync/r":
                f = msg.payload.decode().split()
                if len(f) == 3 and f[0] == "px":
                    self.sync[rid].append((int(f[1]), int(f[2]), t))

    def latest_status(self, rid, timeout=10.0):
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            with self.lock:
                if self.status[rid]:
                    return self.status[rid][-1][1]
            time.sleep(0.2)
        return None

    def upload(self, program, timeout=20.0):
        """Stores the program on both robots (not started); returns their acknowledgements."""
        with self.lock:
            self.acks.clear()
        for rid in ROBOTS:
            self.c.publish(f"peraswarm/robot/{rid}/program", json.dumps({"program": program, "run": False}), qos=1)
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            with self.lock:
                if all(rid in self.acks for rid in ROBOTS):
                    return dict(self.acks)
            time.sleep(0.2)
        raise RuntimeError(f"no program ack from {[r for r in ROBOTS if r not in self.acks]}")

    def control(self, action):
        for rid in ROBOTS:
            self.c.publish(f"peraswarm/robot/{rid}/control", json.dumps({"action": action}), qos=1)

    def clock_sync(self, rounds=SYNC_ROUNDS):
        """Echoes through the broker at random gaps: here only for the fastest round trip."""
        with self.lock:
            self.sync.clear()
        rnd = random.Random()
        for _ in range(rounds):
            for rid in ROBOTS:
                self.c.publish(f"peraswarm/robot/{rid}/tsync", f"px {now_us()}", qos=0)
                time.sleep(rnd.uniform(0.001, 0.004))
            time.sleep(rnd.uniform(0.010, 0.040))
        time.sleep(1.0)
        with self.lock:
            return {str(r): list(v) for r, v in self.sync.items()}

    def stream(self, secs, start_after=1.0):
        """The sense stream to both robots for start_after + secs; the robots' programs are
        started after start_after (so they start with fresh sensing) and stopped at the end."""
        n = int((start_after + secs) * SENSE_HZ)
        stamps, late, started, stopped = [], [], None, None
        t0 = time.monotonic() + 0.1
        last = 0
        for k in range(n):
            target = t0 + k / SENSE_HZ
            d = target - time.monotonic()
            if d > 0:
                time.sleep(d)
            else:
                late.append(round(-d * 1000, 2))
            if k == int(start_after * SENSE_HZ):
                self.control("run")
                started = now_us()
            stamp = max(last + 1, now_us() // 1000)
            last = stamp
            body = sense_payload(stamp)
            for rid in ROBOTS:
                self.c.publish(f"peraswarm/robot/{rid}/sense", body, qos=0)
            stamps.append(stamp)
        self.control("stop")
        stopped = now_us()
        return stamps, late, started, stopped

    def close(self):
        self.c.loop_stop()
        self.c.disconnect()


# ---- runs -------------------------------------------------------------------------------------

def run_id(cond, load, rep) -> str:
    return f"{cond}-{load}-r{rep}"


def set_ef(broker, on):
    """Marks the broker's packets on the robots' listener DSCP EF, or stops marking them. One
    broker serves all the runs: restarting it per run (as f6.py does for its settings) makes
    the robots reconnect each time, and on this network that took over 90 s now and then."""
    rule = ["POSTROUTING", "-p", "tcp", "--sport", str(f6.HW_PORT), "-j", "DSCP", "--set-dscp-class", "EF"]
    if on and broker.marked() is None:
        broker.netns("iptables", "-t", "mangle", "-A", *rule)
    elif not on:
        while broker.marked() is not None:
            broker.netns("iptables", "-t", "mangle", "-D", *rule)


def broker_alive(broker) -> bool:
    return sh("docker", "inspect", "-f", "{{.State.Running}}", f6.MQ, check=False).strip() == "true" and broker.ip is not None


def robots_ready(broker, timeout=240):
    """Both robots connected with all their subscriptions: f6.py's wait, which reconnects a
    client that EMQX left short of them."""
    return broker.wait_receivers(list(ESP32), timeout)


def run_one(broker, cond_name, load, rep, secs):
    cond = CONDS[cond_name]
    rid_ = run_id(cond_name, load, rep)
    run_dir = DATA / "runs" / rid_
    run_dir.mkdir(parents=True, exist_ok=True)
    if not broker_alive(broker):
        broker.up(None, False)
    set_ef(broker, cond["ef"])
    robots_ready(broker)
    since = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    bus = Bus(broker.ip)
    bulk = None
    try:
        before = {str(r): bus.latest_status(r) for r in ROBOTS}
        for r, s in before.items():
            if not s or (s.get("program") or {}).get("hash") != PROGRAM["hash"]:
                raise RuntimeError(f"robot {r} does not hold the probe: {s and s.get('program')}")
        sync_pre = bus.clock_sync()
        if load == "bulk":
            bulk = Bulk(run_dir)
            bulk.start()
            time.sleep(BULK_LEAD_S)
        m0 = broker.metrics()
        marked0 = broker.marked()
        with bus.lock:
            for r in ROBOTS:
                bus.logs[r].clear()
                bus.status[r].clear()
        stamps, late, started, stopped = bus.stream(secs)
        bulk_mbps = None
        if bulk:
            bulk.stop()
            bulk_mbps = bulk.mbps()
            bulk = None
        time.sleep(5)  # the last logs, and the queues drain
        m1 = broker.metrics()
        marked1 = broker.marked()
        sync_post = bus.clock_sync()
        with bus.lock:
            logs = {str(r): list(v) for r, v in bus.logs.items()}
            status = {str(r): list(v) for r, v in bus.status.items()}
    finally:
        if bulk:
            bulk.stop()
        bus.control("stop")  # again, in case the run failed before the stream's own stop
        bus.close()
    diff = {k: m1[k] - m0.get(k, 0) for k in m1 if isinstance(m1[k], (int, float)) and m1[k] != m0.get(k, 0)}
    run = dict(id=rid_, cond=cond_name, load=load, rep=rep, ef=cond["ef"], secs=secs, senseHz=SENSE_HZ, program=PROGRAM["hash"],
               speeds=list(SPEEDS), stamps=stamps, lateTicksMs=late, startedUs=started, stoppedUs=stopped, logs=logs, status=status,
               syncPre=sync_pre, syncPost=sync_post, metrics=diff, bulkMbps=bulk_mbps,
               markedPackets=None if marked1 is None else marked1[0] - marked0[0], senderNodelay=NODELAY,
               at=time.strftime("%FT%T"))
    (run_dir / "run.json").write_text(json.dumps(run))
    p = subprocess.run(["docker", "logs", "--since", since, f6.MQ], capture_output=True, text=True, timeout=30)
    (run_dir / "broker.log").write_text((p.stdout + p.stderr)[-20000:])
    return run


def setup(broker):
    """Stores the probe on both robots and keeps what they held before (robots.json)."""
    broker.up(None, False)
    robots_ready(broker)
    bus = Bus(broker.ip)
    try:
        before = {str(r): bus.latest_status(r) for r in ROBOTS}
        path = DATA / "robots.json"
        if not path.exists():  # the state before the first upload, kept across restarts
            path.write_text(json.dumps({"before": before, "at": time.strftime("%FT%T")}))
        log("robots before: " + ", ".join(f"{r}: {(s or {}).get('state')} {(s or {}).get('program')}" for r, s in before.items()))
        acks = bus.upload(PROGRAM)
        bad = {r: a for r, a in acks.items() if not a.get("ok") or a.get("hash") != PROGRAM["hash"]}
        if bad:
            raise RuntimeError(f"probe refused: {bad}")
        log(f"probe {PROGRAM['hash']} stored on robots {ROBOTS}")
    finally:
        bus.close()


def run(a):
    global SPEEDS, PROGRAM, NODELAY, DATA
    exp = EXPERIMENTS[a.exp]
    NODELAY = exp["nodelay"]
    DATA = f6.DATA = DATA.parent / a.exp
    if a.serial:
        SPEEDS = STILL
        PROGRAM = change_probe()
    elif a.no_drive:
        SPEEDS = STILL
        PROGRAM = probe_program(STILL)
    DATA.mkdir(parents=True, exist_ok=True)
    rnd = random.Random(exp["seed"])
    only = set(a.only.split(",")) if a.only else None
    jobs = []
    for rep in range(1, a.repeats + 1):
        block = [(c, ld) for c in CONDS for ld in LOADS if not only or f"{c}-{ld}" in only]
        rnd.shuffle(block)
        jobs += [(c, ld, rep) for c, ld in block]
    res_path = DATA / "results.jsonl"
    done = set()
    if res_path.exists():
        done = {json.loads(x)["id"] for x in res_path.read_text().splitlines() if x.strip() and "error" not in json.loads(x)}
    log(f"{len(jobs)} runs, {len([j for j in jobs if run_id(*j) not in done])} to do; stopping {OLD_MQ}")
    broker = f6.Broker()
    sh("docker", "stop", OLD_MQ, check=False)
    try:
        setup(broker)
        for i, (c, ld, rep) in enumerate(jobs, 1):
            rid_ = run_id(c, ld, rep)
            if rid_ in done:
                continue
            if (DATA / "STOP").exists():
                log("STOP")
                break
            t0 = time.monotonic()
            for attempt in (1, 2):
                try:
                    rec = run_one(broker, c, ld, rep, a.secs)
                    s = summary(rec)
                    if a.serial:
                        try:
                            s["serial"] = serial_summaries(rec, captures(a.serial), {})
                        except Exception as e:  # noqa: BLE001  (the run stands; `report --serial` redoes this)
                            s["serial"] = {"error": str(e)[:300]}
                    with open(res_path, "a") as f:
                        f.write(json.dumps({"id": rid_, **s}) + "\n")
                    if a.serial:
                        robots = "  ".join(
                            f"r{r}: " + (v["error"] if "error" in v else
                                         f"age {v['aoiMean']}/{v['aoiP99']} ms (max {v['aoiMax']}), first use {v['firstUseMean']} ms, "
                                         f"used {v['used']}, loop {v['loopMaxGapMs']} ms, dropped {v['droppedTicks']}")
                            for r, v in (s["serial"].items() if "error" not in s["serial"] else [("-", s["serial"])]))
                    else:
                        robots = "  ".join(
                            f"r{r}: age {v.get('ageMean')}/{v.get('ageP99')} ms over {v.get('ticks')} ticks"
                            + (f", wheels {v.get('wheelSpeeds')} m/s" if any(SPEEDS) else "") for r, v in s["robots"].items())
                    log(f"[{i}/{len(jobs)}] {rid_} {time.monotonic() - t0:.0f}s {robots}  bulk {s['bulkMbps']} Mbit/s, "
                        f"EF-marked {s['markedPackets']}")
                    break
                except Exception as e:  # noqa: BLE001
                    log(f"[{i}/{len(jobs)}] {rid_} FAILED (attempt {attempt}): {e}")
                    if attempt == 2:
                        with open(res_path, "a") as f:
                            f.write(json.dumps({"id": rid_, "error": str(e)[:500], "at": time.strftime("%FT%T")}) + "\n")
                    elif str(e).startswith("not connected"):
                        log("restarting the broker")
                        broker.up(None, False)
                    time.sleep(5)
    finally:
        bus = None
        try:
            if not broker_alive(broker):
                broker.up(None, False)
            set_ef(broker, False)
            robots_ready(broker, 120)
            bus = Bus(broker.ip)
            bus.control("stop")
            log("robots stopped")
        except Exception as e:  # noqa: BLE001
            log(f"could not reach the robots at the end: {e}")
        finally:
            if bus:
                bus.close()
            broker.down()
            sh("docker", "start", OLD_MQ, check=False)
            log(f"{OLD_MQ} started again; the probe stays stored on the robots (robots.json has what they held)")


# ---- analysis ---------------------------------------------------------------------------------

def tick_times(logs, rtt_min_us):
    """Program time (s) -> tick time on this host's clock (us): the lower envelope of the log
    messages' arrivals less program time, in 5 s windows, fitted with a line (the robot's clock
    may drift), less half the fastest clock echo for the way from the robot."""
    pts = [(t, a - t * 1e6) for a, _txt, _v, t in logs if t is not None]
    if len(pts) < 20:
        return None
    windows = defaultdict(list)
    for t, d in pts:
        windows[int(t // 5)].append((t, d))
    env = [min(w, key=lambda p: p[1]) for w in windows.values()]
    if len(env) >= 2:
        n = len(env)
        mt, md = sum(p[0] for p in env) / n, sum(p[1] for p in env) / n
        var = sum((p[0] - mt) ** 2 for p in env)
        slope = sum((p[0] - mt) * (p[1] - md) for p in env) / var if var else 0.0
    else:
        mt, md, slope = env[0][0], env[0][1], 0.0
    # the line may cut the envelope: lower it onto the lowest point
    base = min(d - (md + slope * (t - mt)) for t, d in pts)
    # how far the windows' lowest points sit above the line: the mapping's uncertainty
    spread = max(d - (md + slope * (t - mt)) - base for t, d in env)
    return (lambda t: md + slope * (t - mt) + base + t * 1e6 - rtt_min_us / 2), spread


def robot_summary(r, rid):
    logs = r["logs"].get(rid, [])
    sync = r["syncPre"].get(rid, []) + r["syncPost"].get(rid, [])
    rtt = min((b - a for a, _rem, b in sync), default=None)
    if rtt is None or not logs:
        return {"error": "no clock echoes" if rtt is None else "no logs"}
    mapping = tick_times(logs, rtt)
    if mapping is None:
        return {"error": f"{len(logs)} log lines"}
    when, spread = mapping
    first, end_ms = r["stamps"][0], r["stoppedUs"] / 1000.0
    ages, ticks_used, odo = [], {}, {}
    for a, text, value, t in logs:
        if text == "x" and value is not None and value >= first:
            ticks_used[round(t / 0.05)] = (t, value)
        elif text == "o" and value is not None:
            odo[round(t / 0.05)] = (t, value)
    first_use = {}  # tag -> its age at the first tick that used it: its delay, plus up to a tick
    for k, (t, tag) in sorted(ticks_used.items()):
        at_ms = when(t) / 1000.0
        if at_ms <= end_ms:
            ages.append(at_ms - tag)
            first_use.setdefault(tag, at_ms - tag)
    first_ages = list(first_use.values())
    # Of the messages sent from 1 s after the program's start to 3 s before its stop, the share
    # that some tick used: the others were superseded before a tick came
    window = [s for s in r["stamps"] if r["startedUs"] / 1000.0 + 1000 <= s <= end_ms - 3000]
    used = sum(1 for s in window if s in first_use) / len(window) if window else None
    # The wheels: speed over 1 s from the encoder odometer, against what the program asked
    # (known from the tag), once 0.5 s has passed since the program's last switch. Not with the
    # wheels kept still (--no-drive)
    asked_speeds = r.get("speeds", SPEEDS)
    level = {k: math.floor(tag / SWITCH_MS) for k, (_t, tag) in ticks_used.items()}
    speeds = defaultdict(list)
    for k0 in sorted(k for k in odo if k in level and any(asked_speeds)):
        k1, ks = k0 + WHEEL_WINDOW, k0 - SETTLE
        if k1 in odo and k1 in level and ks in level and level[ks] == level[k0] == level[k1]:
            asked = asked_speeds[int(level[k0]) % 2]
            speeds[asked].append((odo[k1][1] - odo[k0][1]) / (odo[k1][0] - odo[k0][0]))
    return {
        "ticks": len(ages), "logLines": len(logs), "rttMinMs": round(rtt / 1000, 2), "envSpreadMs": round(spread / 1000, 1),
        "ageMean": round(sum(ages) / len(ages), 1) if ages else None, "ageP50": round(pct(ages, 50), 1) if ages else None,
        "ageP99": round(pct(ages, 99), 1) if ages else None, "ageMax": round(max(ages), 1) if ages else None,
        "over100": round(sum(x > 100 for x in ages) / len(ages), 4) if ages else None,
        "over1000": round(sum(x > 1000 for x in ages) / len(ages), 4) if ages else None,
        "firstUseMean": round(sum(first_ages) / len(first_ages), 1) if first_ages else None,
        "firstUseP99": round(pct(first_ages, 99), 1) if first_ages else None,
        "used": round(used, 4) if used is not None else None,
        "wheelSpeeds": {f"{v:.2f}": round(sum(s) / len(s), 3) for v, s in sorted(speeds.items()) if s}
        if any(asked_speeds) else None,
    }


def summary(r):
    m = r["metrics"]
    return {"cond": r["cond"], "load": r["load"], "rep": r["rep"], "ef": r["ef"], "speeds": r.get("speeds", list(SPEEDS)),
            "bulkMbps": r["bulkMbps"],
            "markedPackets": r["markedPackets"], "lateTicks": len(r["lateTicksMs"]),
            "qos0Dropped": m.get("delivery.dropped", 0), "robots": {str(rid): robot_summary(r, str(rid)) for rid in ROBOTS}}


# ---- the robots' USB consoles (--serial) --------------------------------------------------------

def read_capture(path) -> dict:
    """A USB console capture (serial_capture.ps1): the robot's id; its clock readings
    [(line, host ms, robot us)]; its program's log lines [(line, host ms, text, value)]; the
    times at which the capture itself sent a request late [host ms]."""
    cap = {"id": None, "clock": [], "logs": [], "late": [], "boots": 0}
    for n, line in enumerate(Path(path).read_text(errors="replace").splitlines()):
        if line.startswith("# late "):
            cap["late"].append(float(line.split()[2]))
            continue
        host, _sp, rest = line.partition(" ")
        if not rest.startswith("@ps "):
            continue
        try:
            h, d = float(host), json.loads(rest[4:])
        except ValueError:
            continue
        ev = d.get("event")
        if ev == "time" and "us" in d:
            cap["clock"].append((n, h, int(d["us"])))
        elif ev == "log":
            cap["logs"].append((n, h, d.get("text"), d.get("value")))
        elif ev == "hello":
            cap["id"] = d.get("id")
        elif ev == "boot":
            cap["boots"] += 1
    return cap


def captures(serial_dir) -> dict:
    """Robot id -> its capture, from the capture files in the folder."""
    out = {}
    for f in sorted(Path(serial_dir).glob("*.txt")):
        cap = read_capture(f)
        if cap["id"] is not None:
            out[str(cap["id"])] = cap
    return out


LONG_BRACKET_MS = 50  # clock readings further apart than this: the robot's loop stalled between them
LOG_LINE_EXTRA_MS = 22 * 0.0868  # a log line has about 22 bytes more than a clock reading, at 115,200 baud


def log_times(cap) -> list:
    """Each program log line's time on the robot's clock. The robot writes its clock readings
    and its log lines from its one loop, in order, so a line was written between the readings
    just before and after it on the console; it is taken halfway between them. That falls a mean
    2 ms after the tick's due time on the robot's 50 ms grid (10th to 90th percentile, -3 to
    +8 ms, in the runs of 25 December 2026). Readings over LONG_BRACKET_MS apart mean the loop
    stalled between them, with the line at one end: then it is placed by when this host read it,
    from the nearer reading. -> [(robot us, the readings' gap us, text, value)]"""
    lines = [n for n, _h, _u in cap["clock"]]
    out = []
    for n, h, text, value in cap["logs"]:
        i = bisect.bisect_left(lines, n)
        if 0 < i < len(lines):
            (_na, ha, lo), (_nb, hb, hi) = cap["clock"][i - 1], cap["clock"][i]
            if hi < lo:  # across a restart
                continue
            if hi - lo <= LONG_BRACKET_MS * 1000:
                u = (lo + hi) / 2
            elif h - ha <= hb - h:
                u = lo + (h - ha - LOG_LINE_EXTRA_MS) * 1000
            else:
                u = hi - (hb - h + LOG_LINE_EXTRA_MS) * 1000
            out.append((min(max(u, lo), hi), hi - lo, text, value))
    return out


def host_clock(r, rid):
    """Robot us -> this host's us, from the clock echoes through the broker before and after the
    run, as f6.py aligns its receivers (the later echoes only if they were not held up)."""
    pre, post = f6.offset(r["syncPre"].get(rid, [])), f6.offset(r["syncPost"].get(rid, []))
    if pre is None:
        return None
    use_post = post is not None and not (post[2] > 20000 and post[2] > 4 * pre[2])
    k = (post[0] - pre[0]) / (post[1] - pre[1]) if use_post and post[1] != pre[1] else 0.0

    def local(remote_us):
        off = pre[0]
        for _ in range(2):
            off = pre[0] + k * (remote_us - off - pre[1])
        return remote_us - off
    return local, pre, post, use_post


def _mean(xs):
    return sum(xs) / len(xs) if xs else None


def _r(x, nd=1):
    return round(x, nd) if x is not None else None


def serial_summary(r, rid, cap, times) -> dict:
    """The age of the sensing a robot acts on, timed on its USB console. The probe logs each
    message at the first tick that uses it; from then on the robot acts on that message until a
    newer one's first use. The age of the message in force is taken every millisecond from 1 s
    after the program's start to its stop (the time average is the age of information at the
    actuator)."""
    m = host_clock(r, rid)
    if m is None:
        return {"error": "no clock echoes"}
    local, pre, post, use_post = m
    stamps = r["stamps"]
    sset = set(stamps)
    first, widths = {}, []
    for u, width, text, value in times:
        if text == "x" and value in sset and value not in first:
            first[value] = local(u) / 1000.0
            widths.append(width / 1000.0)
    if not first:
        return {"error": "none of this run's messages on the console"}
    w0, w1 = r["startedUs"] / 1000.0 + 1000, r["stoppedUs"] / 1000.0
    uses = sorted((t, tag) for tag, t in first.items())
    ages, j, cur = [], 0, None
    for k in range(int(w1 - w0) + 1):
        t = w0 + k
        while j < len(uses) and uses[j][0] <= t:
            cur = uses[j][1] if cur is None else max(cur, uses[j][1])
            j += 1
        if cur is not None:
            ages.append(t - cur)
    if not ages:
        return {"error": "no message in force in the window"}
    sent = [s for s in stamps if w0 <= s <= w1 - 3000]
    first_ages = [first[s] - s for s in sent if s in first]
    # The robot's loop: the longest silence of its console that overlaps the window, unless the
    # capture itself paused then (a late request read within the silence)
    u_lo, u_hi = w0 * 1000 + pre[0] - 10e6, w1 * 1000 + pre[0] + 10e6
    clock = [(local(u) / 1000.0, h) for _n, h, u in cap["clock"] if u_lo <= u <= u_hi]
    late = cap["late"]

    def paused(h0, h1):
        i = bisect.bisect_right(late, h0)
        return i < len(late) and late[i] <= h1 + 1

    gaps = [(b[0] - a[0], paused(a[1], b[1])) for a, b in zip(clock, clock[1:]) if b[0] > w0 and a[0] < w1]
    clock = [(t, h) for t, h in clock if w0 <= t <= w1]
    loop_gaps = [g for g, p in gaps if not p]
    status = [s for _a, s in r["status"].get(rid, [])]
    ups = [s.get("uptime") for s in status if s.get("uptime") is not None]
    drops = [s.get("droppedTicks") for s in status if s.get("droppedTicks") is not None]
    return {
        "uses": len(first), "aoiMean": _r(_mean(ages)), "aoiP50": _r(pct(ages, 50)), "aoiP99": _r(pct(ages, 99)),
        "aoiMax": _r(max(ages)), "over100": round(sum(a > 100 for a in ages) / len(ages), 4),
        "over500": round(sum(a > 500 for a in ages) / len(ages), 4), "over1000": round(sum(a > 1000 for a in ages) / len(ages), 4),
        "firstUseMean": _r(_mean(first_ages)), "firstUseP99": _r(pct(first_ages, 99)),
        "firstUseMin": _r(min(first_ages)) if first_ages else None,
        "used": round(len(first_ages) / len(sent), 4) if sent else None,
        "bracketP50Ms": _r(pct(widths, 50), 2), "bracketP99Ms": _r(pct(widths, 99), 2),
        "rttPreMs": round(pre[2] / 1000, 2), "rttPostMs": round(post[2] / 1000, 2) if post else None, "postUsed": use_post,
        "readings": len(clock), "loopMaxGapMs": _r(max(loop_gaps)) if loop_gaps else None,
        "loopGapsOver100": sum(g > 100 for g in loop_gaps), "capturePauses": sum(p for _g, p in gaps),
        "droppedTicks": drops[-1] if drops else None, "restarted": any(b < a for a, b in zip(ups, ups[1:])),
    }


def serial_summaries(r, caps, cache) -> dict:
    out = {}
    for rid in map(str, ROBOTS):
        if rid not in caps:
            out[rid] = {"error": "no console capture"}
            continue
        if rid not in cache:
            cache[rid] = log_times(caps[rid])
        out[rid] = serial_summary(r, rid, caps[rid], cache[rid])
    return out


T975 = {1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262}


def serial_report(a):
    path = Path(a.data) if a.data else DATA
    probe = change_probe()["hash"]
    caps = captures(a.serial)
    cache, rows, cross = {}, [], defaultdict(list)
    for f in sorted((path / "runs").glob("*/run.json")):
        r = json.loads(f.read_text())
        if r.get("program") != probe:
            continue
        for rid, v in serial_summaries(r, caps, cache).items():
            rows.append({"id": r["id"], "cond": r["cond"], "load": r["load"], "rep": r["rep"], "robot": rid,
                         "bulkMbps": r["bulkMbps"], **v})
            # The same first uses timed the old way, from the log messages' arrivals over MQTT:
            # sound on the quiet network, where the envelope is tight
            m = robot_summary(r, rid)
            if r["load"] == "quiet" and "error" not in v and "error" not in m and m.get("firstUseMean") is not None:
                cross[rid].append((v["firstUseMean"] - m["firstUseMean"], m["envSpreadMs"]))
    (path / "serial.jsonl").write_text("".join(json.dumps(x) + "\n" for x in rows))
    ok = [x for x in rows if "error" not in x]
    print(f"{len({x['id'] for x in rows})} runs; {len(ok)} of {len(rows)} robot-runs analysed "
          f"(console captures of robots {sorted(caps)})\n")
    for x in rows:
        if "error" in x:
            print(f"- {x['id']} robot {x['robot']}: {x['error']}")
    if not ok:
        return
    print("Age: of the sensing message the robot acts on, every millisecond from 1 s after the start to the stop.")
    print("First use: a message's age when the robot first acted on it (its delay, plus the wait for a 50 ms tick).")
    print("Used: the share of the messages sent that the robot acted on. Loop: the longest silence of its USB console.\n")
    print("| Load | Setting | Robot | Runs | Age, mean (ms) | 99th pct. (ms) | Max (ms) | Over 100 ms | Over 1 s "
          "| First use, mean (ms) | Used | Loop silence, max (ms) | Dropped ticks |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    by = defaultdict(list)
    for x in ok:
        by[(x["load"], x["cond"], x["robot"])].append(x)
    for k in sorted(by, key=lambda k: (LOADS.index(k[0]), list(CONDS).index(k[1]), k[2])):
        vs = by[k]

        def mean(f):
            xs = [v[f] for v in vs if v.get(f) is not None]
            return sum(xs) / len(xs) if xs else float("nan")
        am = [v["aoiMean"] for v in vs]
        print(f"| {k[0]} | {k[1]} | {k[2]} | {len(vs)} | {mean('aoiMean'):.0f} ({min(am):.0f}–{max(am):.0f}) "
              f"| {mean('aoiP99'):.0f} | {max(v['aoiMax'] for v in vs):.0f} | {mean('over100'):.3f} | {mean('over1000'):.3f} "
              f"| {mean('firstUseMean'):.0f} | {mean('used'):.3f} | {max((v['loopMaxGapMs'] or 0) for v in vs):.0f} "
              f"| {sum((v['droppedTicks'] or 0) for v in vs)} |")
    print("\nEF less QoS 0, paired by repeat: mean difference [95% t-interval]")
    print("\n| Load | Robot | Pairs | Age, mean (ms) | 99th pct. (ms) | Over 100 ms |")
    print("|---|---|---|---|---|---|")
    for load in LOADS:
        for rid in map(str, ROBOTS):
            q = {v["rep"]: v for v in by.get((load, "q0", rid), [])}
            e = {v["rep"]: v for v in by.get((load, "ef", rid), [])}
            reps = sorted(set(q) & set(e))
            cells = []
            for f, nd in (("aoiMean", 0), ("aoiP99", 0), ("over100", 3)):
                d = [e[k][f] - q[k][f] for k in reps]
                if len(d) < 2:
                    cells.append("")
                    continue
                mu = sum(d) / len(d)
                sd = math.sqrt(sum((x - mu) ** 2 for x in d) / (len(d) - 1))
                h = T975.get(len(d) - 1, 1.96) * sd / math.sqrt(len(d))
                cells.append(f"{mu:+.{nd}f} [{mu - h:+.{nd}f}, {mu + h:+.{nd}f}]")
            print(f"| {load} | {rid} | {len(reps)} | " + " | ".join(cells) + " |")
    print("\nTiming checks: the clock readings around each log line were "
          f"{max((x['bracketP99Ms'] or 0) for x in ok):.1f} ms apart at most (99th percentile per run); "
          f"the fastest clock echo took {min(x['rttPreMs'] for x in ok):.1f}–{max(x['rttPreMs'] for x in ok):.1f} ms; "
          f"the earliest first use came {min((x['firstUseMin'] for x in ok if x['firstUseMin'] is not None), default=float('nan')):.1f} ms "
          f"after its message was sent; the capture paused {sum(x['capturePauses'] for x in ok)} times; "
          f"restarts: {sum(x['restarted'] for x in ok)}.")
    for rid, xs in sorted(cross.items()):
        d = [x for x, _s in xs]
        print(f"On the quiet network, robot {rid}'s first uses timed on its console less the same timed from its "
              f"MQTT log messages (envelope spread {min(s for _x, s in xs):.1f}–{max(s for _x, s in xs):.1f} ms): "
              f"mean {sum(d) / len(d):+.1f} ms over {len(d)} runs (from {min(d):+.1f} to {max(d):+.1f}).")


def report(a):
    if getattr(a, "serial", None):
        return serial_report(a)
    path = Path(a.data) if a.data else DATA
    rows = [json.loads(x) for x in (path / "results.jsonl").read_text().splitlines() if x.strip()]
    ok = [r for r in rows if "error" not in r]
    print(f"{len(ok)} runs ({len(rows) - len(ok)} failed)\n")
    print("Age at actuation: at each tick, its time less the send time of the newest sensing message the robot had.")
    print("At first use: a message's age at the first tick that used it (its delay, plus up to one 50 ms tick).")
    print("Used: the share of the messages sent that some tick used.\n")
    drove = any(any(r.get("speeds", SPEEDS)) for r in ok)
    if not drove:
        print("The robots asked for zero speed (no batteries: USB power cannot run their motors), so the wheels were not measured.\n")
    print("| Load | Setting | Robot | Runs | Age at actuation, mean (ms) | 99th pct. (ms) | Over 100 ms | Over 1 s "
          "| At first use, mean (ms) | Used |" + (" Wheels at 0.05 / 0.10 m/s |" if drove else ""))
    print("|---|---|---|---|---|---|---|---|---|---|" + ("---|" if drove else ""))
    by = defaultdict(list)
    for r in ok:
        for rid, v in r["robots"].items():
            if "error" not in v and v.get("ageMean") is not None:
                by[(r["load"], r["cond"], rid)].append(v)
    for k in sorted(by, key=lambda k: (LOADS.index(k[0]), list(CONDS).index(k[1]), k[2])):
        vs = by[k]
        def mean(f):
            xs = [v[f] for v in vs if v.get(f) is not None]
            return sum(xs) / len(xs) if xs else float("nan")
        wheels = defaultdict(list)
        for v in vs:
            for s, w in (v.get("wheelSpeeds") or {}).items():
                wheels[s].append(w)
        wtxt = " / ".join(f"{sum(w) / len(w):.3f}" for _s, w in sorted(wheels.items()))
        print(f"| {k[0]} | {k[1]} | {k[2]} | {len(vs)} | {mean('ageMean'):.1f} ({min(v['ageMean'] for v in vs):.0f}–"
              f"{max(v['ageMean'] for v in vs):.0f}) | {mean('ageP99'):.1f} | {mean('over100'):.3f} | {mean('over1000'):.3f} "
              f"| {mean('firstUseMean'):.1f} | {mean('used'):.3f} |" + (f" {wtxt} |" if drove else ""))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--exp", choices=EXPERIMENTS, default="f7")
    r.add_argument("--repeats", type=int, default=5)
    r.add_argument("--secs", type=float, default=60)
    r.add_argument("--only", default="")
    r.add_argument("--no-drive", action="store_true", help="ask for zero speed: for robots on USB power, without batteries")
    r.add_argument("--serial", metavar="DIR", help="the probe that logs on change, timed on the robots' USB consoles, "
                   "which serial_capture.ps1 writes to DIR/*.txt meanwhile; the wheels kept still")
    s = sub.add_parser("report")
    s.add_argument("data", nargs="?")
    s.add_argument("--serial", metavar="DIR", help="the USB console captures of a --serial run")
    a = p.parse_args()
    {"run": run, "report": report}[a.cmd](a)


if __name__ == "__main__":
    main()
