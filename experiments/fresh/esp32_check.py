#!/usr/bin/env python3
"""ESP32 check: does a newest-only session (QoS 1, one message in flight, a queue of one) work
with the robots' firmware 1.0.3? With one message in flight, an acknowledgement that never came
would stall the session.

The two ESP32 robots listen (the firmware's `listen` topic: they subscribe and note when each
message arrives; they do not move) to one 60 Hz command stream each, published here with the
back end's topic and payload shapes, over the home Wi-Fi. The robots connect to port 1883 of
this host, so for each run a broker container (pf-hw-mq, EMQX 5.8.8) is started whose listener
published on host port 1883 has the run's session settings:

  q0       EMQX defaults, QoS 0
  q1       EMQX defaults (32 in flight, a queue of 1000), QoS 1
  newest   one in flight, a queue of one, resent after 1 s (the article's newest only), QoS 1
  newest0  as newest, without resends (EMQX 5.8's default: never), QoS 1

each on the quiet network and behind a bulk download to one Pi (iperf3, as in our earlier study's
E7). px1-mq, our earlier study's broker on host port 1883, is stopped during the check and started
again at the end. The robots' settings (power saving and the rest) are left as they are.

    ~/pxenv/bin/python esp32_check.py run [--repeats 2] [--secs 60] [--only newest-quiet,...]
    ~/pxenv/bin/python esp32_check.py report [<data dir>]

Data: $PXFRESH/esp32 (default ~/pxfresh/esp32): results.jsonl, runs/<run>/run.json.
"""
import argparse
import base64
import json
import math
import os
import random
import secrets
import signal
import subprocess
import threading
import time
import urllib.parse
import urllib.request
from collections import defaultdict
from pathlib import Path

import paho.mqtt.client as mqtt

DATA = Path(os.environ.get("PXFRESH", str(Path.home() / "pxfresh"))) / "esp32"
ROBOTS = {0: "esp0", 2: "esp2"}  # robot id -> name
BG_PI = ("opi21", "192.168.1.21")  # the bulk download's destination (ssh alias, address)
MQ, MQ_IMAGE, NET, MQ_CPUS = "pf-hw-mq", "emqx:5.8.8", "pxnet", "15"
OLD_MQ = "px1-mq"  # our earlier study's broker, which holds host port 1883 otherwise
HOST_PORT, HW_PORT = 1883, 1890  # the robots' broker port on this host; their listener in the container
HZ = 60
SYNC_ROUNDS = 120
BULK_LEAD_S = 10

CONDS = {
    "q0": dict(zone=None, qos=0),
    "q1": dict(zone=None, qos=1),
    "newest": dict(zone="newest", qos=1),
    "newest0": dict(zone="newest0", qos=1),
}
LOADS = ("quiet", "bulk")
ZONES = {
    "EMQX_ZONES__NEWEST__MQTT__MAX_INFLIGHT": "1",
    "EMQX_ZONES__NEWEST__MQTT__MAX_MQUEUE_LEN": "1",
    "EMQX_ZONES__NEWEST__MQTT__RETRY_INTERVAL": "1s",
    "EMQX_ZONES__NEWEST0__MQTT__MAX_INFLIGHT": "1",
    "EMQX_ZONES__NEWEST0__MQTT__MAX_MQUEUE_LEN": "1",
}
CLIENT_FIELDS = ("clientid", "listener", "connected", "inflight_cnt", "inflight_max", "mqueue_len", "mqueue_max",
                 "mqueue_dropped", "send_msg", "recv_msg", "send_msg.qos1", "recv_msg.qos1", "send_msg.dropped",
                 "send_msg.dropped.queue_full", "send_msg.dropped.expired", "subscriptions_cnt", "mailbox_len")


def now_us() -> int:
    return time.clock_gettime_ns(time.CLOCK_MONOTONIC_RAW) // 1000


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def sh(*cmd, check=True, timeout=120) -> str:
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    if check and p.returncode != 0:
        raise RuntimeError(f"{' '.join(cmd)[:120]}: {p.returncode} {p.stderr.strip()[:300]}")
    return p.stdout


# ---- broker -----------------------------------------------------------------------------

class Broker:
    def __init__(self):
        DATA.mkdir(parents=True, exist_ok=True)
        self.key_file = DATA / "emqx-api"  # a random API key, made per broker start; not kept anywhere else
        self.ip = self.base = self.auth = None

    def up(self, zone):
        sh("docker", "rm", "-f", MQ, check=False)
        key, secret = "hw", secrets.token_hex(16)
        self.key_file.write_text(f"{key}:{secret}:administrator\n")
        os.chmod(self.key_file, 0o644)
        self.auth = "Basic " + base64.b64encode(f"{key}:{secret}".encode()).decode()
        env = {"EMQX_API_KEY__BOOTSTRAP_FILE": "/opt/emqx/etc/api-bootstrap",
               "EMQX_LISTENERS__TCP__HW__BIND": f"0.0.0.0:{HW_PORT}", **ZONES}
        if zone:
            env["EMQX_LISTENERS__TCP__HW__ZONE"] = zone
        args = ["docker", "run", "-d", "--name", MQ, "--network", NET, "--cpuset-cpus", MQ_CPUS,
                "-p", f"0.0.0.0:{HOST_PORT}:{HW_PORT}", "-v", f"{self.key_file}:/opt/emqx/etc/api-bootstrap:ro"]
        for k, v in env.items():
            args += ["-e", f"{k}={v}"]
        sh(*args, MQ_IMAGE)
        for _ in range(90):
            if "is started" in sh("docker", "exec", MQ, "emqx", "ctl", "status", check=False):
                break
            time.sleep(1)
        else:
            raise RuntimeError("the broker did not start")
        self.ip = sh("docker", "inspect", "-f", "{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}", MQ).strip()
        self.base = f"http://{self.ip}:18083/api/v5"
        for _ in range(30):
            try:
                self.metrics()
                return
            except Exception:  # noqa: BLE001 - the API key is loaded a moment after the start
                time.sleep(1)
        raise RuntimeError("the broker's API does not answer")

    def get(self, path):
        req = urllib.request.Request(self.base + path, headers={"Authorization": self.auth})
        with urllib.request.urlopen(req, timeout=5) as r:
            return json.loads(r.read())

    def metrics(self) -> dict:
        m = self.get("/metrics?aggregate=true")
        return m[0] if isinstance(m, list) else m

    def robots(self) -> dict:
        return {c["clientid"]: c for c in self.get("/clients?like_clientid=peraswarm-esp32&limit=100")["data"]}

    def wait_robots(self, timeout=60) -> dict:
        """Robot id -> its client id, once both robots are connected on the robots' listener."""
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            found = {}
            for cid, c in self.robots().items():
                for rid in ROBOTS:
                    if cid.startswith(f"peraswarm-esp32-{rid}-") and c.get("connected") and c.get("listener") == "tcp:hw" \
                            and (c.get("subscriptions_cnt") or 0) >= 10:
                        found[rid] = cid
            if len(found) == len(ROBOTS):
                return found
            time.sleep(1)
        raise RuntimeError(f"robots not connected after {timeout} s: {sorted(self.robots())}")

    def client(self, cid) -> dict:
        c = self.get(f"/clients/{urllib.parse.quote(cid, safe='')}")
        return {k: c.get(k) for k in CLIENT_FIELDS}

    def logs(self) -> str:
        p = subprocess.run(["docker", "logs", MQ], capture_output=True, text=True, timeout=30)
        return (p.stdout + p.stderr)[-20000:]

    def down(self):
        sh("docker", "rm", "-f", MQ, check=False)


class Poller:
    """The robots' sessions at the broker, five times a second."""

    def __init__(self, broker: Broker, cids: dict):
        self.broker, self.cids = broker, cids
        self.rows = []
        self.stop_flag = threading.Event()
        self.thread = threading.Thread(target=self.loop, daemon=True)

    def loop(self):
        while not self.stop_flag.is_set():
            t = now_us()
            row = {"t": t}
            for rid, cid in self.cids.items():
                try:
                    row[str(rid)] = self.broker.client(cid)
                except Exception as e:  # noqa: BLE001
                    row[str(rid)] = {"error": str(e)[:100]}
            self.rows.append(row)
            self.stop_flag.wait(max(0.0, 0.2 - (now_us() - t) / 1e6))

    def start(self):
        self.thread.start()
        return self

    def stop(self):
        self.stop_flag.set()
        self.thread.join()
        return self.rows


# ---- MQTT side: listen, clock alignment, dumps --------------------------------------------

class Bus:
    def __init__(self, host):
        self.lock = threading.Lock()
        self.acks, self.ends, self.data = {}, {}, defaultdict(dict)
        self.sync = defaultdict(list)  # robot id -> [(t_send, remote, t_recv)]
        self.notes = defaultdict(list)
        self.up = threading.Event()
        self.c = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id=f"px-esp32check-{os.getpid()}")
        self.c.max_inflight_messages_set(1000)
        self.c.on_message = self.on_message
        self.c.on_connect = self.on_connect
        self.c.connect(host, 1883, keepalive=30)
        self.c.loop_start()
        if not self.up.wait(15):
            raise RuntimeError("the bus did not connect")

    def on_connect(self, c, *_):
        c.subscribe([(f"peraswarm/robot/+/{s}", 0) for s in ("listen/ack", "listen/data", "tsync/r", "log")])
        self.up.set()

    def on_message(self, _c, _u, msg):
        t = now_us()
        parts = msg.topic.split("/", 3)
        if len(parts) < 4 or not parts[2].isdigit():
            return
        rid, suffix = int(parts[2]), parts[3]
        with self.lock:
            if suffix == "tsync/r":
                f = msg.payload.decode().split()
                if len(f) == 3 and f[0] == "px":
                    self.sync[rid].append((int(f[1]), int(f[2]), t))
            elif suffix == "listen/ack":
                self.acks[rid] = json.loads(msg.payload)
            elif suffix == "listen/data":
                text = msg.payload.decode()
                if text.startswith("E,"):
                    self.ends[rid] = int(text[2:])
                else:
                    self.data[rid][int(text[1:text.index("\n")])] = text
            elif suffix == "log":
                self.notes[rid].append(msg.payload.decode(errors="replace"))

    def listen(self, topics: dict, qos: int, timeout=15.0):
        """topics: robot id -> topic (None: stop listening). Published at QoS 0, so that a stuck
        QoS 1 session cannot hold the request back."""
        with self.lock:
            self.acks.clear()
        for rid, topic in topics.items():
            body = {"topics": [topic] if topic else [], "qos": qos, "max": 8000}
            self.c.publish(f"peraswarm/robot/{rid}/listen", json.dumps(body), qos=0)
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            with self.lock:
                if all(rid in self.acks for rid in topics):
                    return dict(self.acks)
            time.sleep(0.1)
        raise RuntimeError(f"no listen ack from {[r for r in topics if r not in self.acks]}")

    def clock_sync(self, rounds=SYNC_ROUNDS):
        """Echoes through the broker at random gaps (as in our earlier study's E7)."""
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

    def dump(self, timeout=60.0):
        with self.lock:
            self.data.clear()
            self.ends.clear()
        for rid in ROBOTS:
            self.c.publish(f"peraswarm/robot/{rid}/listen/dump", "1", qos=0)
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            with self.lock:
                if all(r in self.ends and len(self.data.get(r, {})) >= self.ends[r] for r in ROBOTS):
                    break
            time.sleep(0.2)
        with self.lock:
            return {str(r): {"end": self.ends.get(r), "messages": [self.data[r][k] for k in sorted(self.data.get(r, {}))]}
                    for r in ROBOTS}

    def stream(self, topics: dict, qos: int, secs: float):
        """The command stream: every tick, one command per robot topic (stamp = send time, ms)."""
        n = int(secs * HZ)
        stamps, late = [], []
        t0 = time.monotonic() + 0.2
        last = 0
        for k in range(n):
            target = t0 + k / HZ
            d = target - time.monotonic()
            if d > 0:
                time.sleep(d)
            else:
                late.append(round(-d * 1000, 2))
            stamp = max(last + 1, now_us() // 1000)
            last = stamp
            vx, vz = 0.1 + 0.05 * math.sin(k / 30), 0.3 * math.cos(k / 45)
            body = json.dumps({"velocity": [round(vx, 6), round(vz, 6)], "timestamp": stamp}, separators=(",", ":"))
            for topic in topics.values():
                self.c.publish(topic, body, qos=qos)
            stamps.append(stamp)
        return stamps, late

    def close(self):
        self.c.loop_stop()
        self.c.disconnect()


# ---- bulk download --------------------------------------------------------------------------

class Bulk:
    def __init__(self, run_dir: Path):
        self.run_dir, self.proc, self.out = run_dir, None, None

    def start(self):
        sh("ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", BG_PI[0],
           "pkill -x iperf3; nohup iperf3 -s -1 >/dev/null 2>&1 & sleep 0.5", timeout=30)
        self.out = open(self.run_dir / "iperf3.json", "w")
        self.proc = subprocess.Popen(["iperf3", "-c", BG_PI[1], "-t", "300", "-J", "-i", "1"],
                                     stdout=self.out, stderr=subprocess.DEVNULL)

    def stop(self):
        if self.proc:
            self.proc.send_signal(signal.SIGINT)  # iperf3 then writes its JSON summary
            try:
                self.proc.wait(10)
            except subprocess.TimeoutExpired:
                self.proc.kill()
            self.out.close()
            self.proc = None
        subprocess.run(["ssh", "-o", "BatchMode=yes", BG_PI[0], "pkill -x iperf3"], capture_output=True, timeout=30)


# ---- runs -----------------------------------------------------------------------------------

def run_one(broker: Broker, cond_name: str, load: str, rep: int, secs: float):
    cond = CONDS[cond_name]
    rid_ = f"{cond_name}-{load}-r{rep}"
    run_dir = DATA / "runs" / rid_
    run_dir.mkdir(parents=True, exist_ok=True)
    broker.up(cond["zone"])
    cids = broker.wait_robots()
    sessions = {str(r): broker.client(c) for r, c in cids.items()}
    bus = Bus(broker.ip)
    bulk = None
    try:
        topics = {rid: f"robot/robot-esp32check-{rid}/VIRTUAL/move" for rid in ROBOTS}
        acks = bus.listen(topics, cond["qos"])
        sync_pre = bus.clock_sync()
        if load == "bulk":
            bulk = Bulk(run_dir)
            bulk.start()
            time.sleep(BULK_LEAD_S)
        m0 = broker.metrics()
        poller = Poller(broker, cids).start()
        t_start = now_us()
        stamps, late = bus.stream(topics, cond["qos"], secs)
        t_end = now_us()
        if bulk:
            bulk.stop()
            bulk = None
        time.sleep(5)  # let the queues drain
        polls = poller.stop()
        m1 = broker.metrics()
        sync_post = bus.clock_sync()
        dumps = bus.dump()
        notes = {str(r): v for r, v in bus.notes.items()}
    finally:
        if bulk:
            bulk.stop()
        bus.close()
    diff = {k: m1[k] - m0.get(k, 0) for k in m1 if isinstance(m1[k], (int, float)) and m1[k] != m0.get(k, 0)}
    run = dict(id=rid_, cond=cond_name, load=load, rep=rep, qos=cond["qos"], zone=cond["zone"], hz=HZ, secs=secs,
               startedUs=t_start, endedUs=t_end, stamps=stamps, lateTicksMs=late, acks={str(k): v for k, v in acks.items()},
               sessions=sessions, syncPre=sync_pre, syncPost=sync_post, dumps=dumps, metrics=diff, polls=polls,
               notes=notes, at=time.strftime("%FT%T"))
    (run_dir / "run.json").write_text(json.dumps(run))
    (run_dir / "broker.log").write_text(broker.logs())
    return run


def run(a):
    jobs = []
    rnd = random.Random(20261225)
    only = set(a.only.split(",")) if a.only else None
    for rep in range(1, a.repeats + 1):
        block = [(c, l) for c in CONDS for l in LOADS if not only or f"{c}-{l}" in only]
        rnd.shuffle(block)
        jobs += [(c, l, rep) for c, l in block]
    done = set()
    res_path = DATA / "results.jsonl"
    if res_path.exists():
        done = {json.loads(x)["id"] for x in res_path.read_text().splitlines() if x.strip() and "error" not in json.loads(x)}
    DATA.mkdir(parents=True, exist_ok=True)
    broker = Broker()
    log(f"{len(jobs)} runs, {len([j for j in jobs if f'{j[0]}-{j[1]}-r{j[2]}' not in done])} to do; stopping {OLD_MQ}")
    sh("docker", "stop", OLD_MQ, check=False)
    try:
        for i, (c, l, rep) in enumerate(jobs, 1):
            rid_ = f"{c}-{l}-r{rep}"
            if rid_ in done:
                continue
            if (DATA / "STOP").exists():
                log("STOP")
                break
            t0 = time.monotonic()
            try:
                r = run_one(broker, c, l, rep, a.secs)
                s = summary(r)
                with open(res_path, "a") as f:
                    f.write(json.dumps({"id": rid_, **{k: v for k, v in s.items() if k != "robots"}, "robots": s["robots"]}) + "\n")
                log(f"[{i}/{len(jobs)}] {rid_} {time.monotonic() - t0:.0f}s " + "  ".join(
                    f"r{k}: age {v['ageMean']}/{v['ageP99']} ms, deliv {v['delivered']}, gap {v['maxGapMs']} ms, dup {v['dups']}"
                    for k, v in s["robots"].items()) + f"  puback.missed {s['pubackMissed']}")
            except Exception as e:  # noqa: BLE001
                log(f"[{i}/{len(jobs)}] {rid_} FAILED: {e}")
                with open(res_path, "a") as f:
                    f.write(json.dumps({"id": rid_, "error": str(e)[:500], "at": time.strftime("%FT%T")}) + "\n")
    finally:
        try:
            bus = None
            broker.up(None)
            bus = Bus(broker.ip)
            broker.wait_robots(30)
            bus.listen({rid: None for rid in ROBOTS}, 0)  # stop listening, free the records
            log("robots no longer listening")
        except Exception as e:  # noqa: BLE001
            log(f"could not stop the robots' listening: {e}")
        finally:
            if bus:
                bus.close()
            broker.down()
            sh("docker", "start", OLD_MQ, check=False)
            log(f"{OLD_MQ} started again")


# ---- analysis -------------------------------------------------------------------------------

def offset(samples):
    """(remote - local offset us, local time us, fastest round trip us) from the three fastest echoes."""
    if not samples:
        return None
    s = sorted(samples, key=lambda x: x[2] - x[0])[:3]
    off = sum(r - (a + b) / 2 for a, r, b in s) / len(s)
    t = sum((a + b) / 2 for a, r, b in s) / len(s)
    return off, t, s[0][2] - s[0][0]


def records(dump):
    """[(remote arrival us, stamp ms)] from a robot's listen dump."""
    out, base_us, base_stamp = [], None, None
    for chunk in dump["messages"]:
        for line in chunk.split("\n")[1:]:
            if not line:
                continue
            f = line.split(",")
            if f[0] == "H":
                base_us, base_stamp = int(f[1]), int(f[2])
            elif base_us is not None:
                out.append((base_us + int(f[1]), base_stamp + int(f[2])))
    return out


def pct(xs, p):
    if not xs:
        return None
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(round(p / 100 * (len(xs) - 1))))]


def summary(r):
    out = {"cond": r["cond"], "load": r["load"], "rep": r["rep"], "pubackMissed": r["metrics"].get("packets.puback.missed", 0),
           "qos1Sent": r["metrics"].get("messages.qos1.sent", 0), "queueFull": r["metrics"].get("delivery.dropped.queue_full", 0),
           "lateTicks": len(r["lateTicksMs"]), "robots": {}}
    stamps = r["stamps"]
    for rid in r["dumps"]:
        pre, post = offset(r["syncPre"].get(rid, [])), offset(r["syncPost"].get(rid, []))
        if pre is None:
            out["robots"][rid] = {"error": "no clock echoes"}
            continue
        use_post = post is not None and not (post[2] > 20000 and post[2] > 4 * pre[2])

        def local(remote_us):
            if not use_post:
                return remote_us - pre[0]
            # the offset drifts linearly between the two alignments
            k = (post[0] - pre[0]) / (post[1] - pre[1]) if post[1] != pre[1] else 0.0
            off = pre[0]
            for _ in range(2):
                t = remote_us - off
                off = pre[0] + k * (t - pre[1])
            return remote_us - off

        recs = sorted((local(a) / 1000.0, s) for a, s in records(r["dumps"][rid]))  # (arrival ms local, stamp ms)
        seen, dups, delays = set(), 0, []
        for t, s in recs:
            if s in seen:
                dups += 1
            else:
                seen.add(s)
                delays.append(t - s)
        # age at every tick: the newest command that had arrived by then
        ages, j, newest = [], 0, None
        for tick in stamps:
            while j < len(recs) and recs[j][0] <= tick:
                newest = recs[j][1] if newest is None else max(newest, recs[j][1])
                j += 1
            if newest is not None:
                ages.append(tick - newest)
        arrivals = [t for t, _ in recs]
        gaps = [b - a for a, b in zip(arrivals, arrivals[1:])]
        end_ms = r["endedUs"] / 1000.0
        tail = end_ms - arrivals[-1] if arrivals else None
        out["robots"][rid] = {
            "delivered": round(len(seen) / len(stamps), 4) if stamps else None,
            "received": len(recs), "dups": dups,
            "delayP50": round(pct(delays, 50), 1) if delays else None, "delayP99": round(pct(delays, 99), 1) if delays else None,
            "ageMean": round(sum(ages) / len(ages), 1) if ages else None, "ageP99": round(pct(ages, 99), 1) if ages else None,
            "over100": round(sum(a > 100 for a in ages) / len(ages), 4) if ages else None,
            "maxGapMs": round(max(gaps), 1) if gaps else None, "gapsOver1s": sum(g > 1000 for g in gaps),
            "silentTailMs": round(max(0.0, tail), 1) if tail is not None else None,
            "rttMinMs": round(pre[2] / 1000, 2), "rttMinPostMs": round(post[2] / 1000, 2) if post else None,
            "postAlignmentUsed": use_post,
            "listener": r["sessions"].get(rid, {}).get("listener"),
            "inflightMax": r["sessions"].get(rid, {}).get("inflight_max"), "mqueueMax": r["sessions"].get(rid, {}).get("mqueue_max"),
        }
    return out


def report(a):
    path = Path(a.data) if a.data else DATA
    rows = [json.loads(x) for x in (path / "results.jsonl").read_text().splitlines() if x.strip()]
    ok = [r for r in rows if "error" not in r]
    print(f"{len(ok)} runs ({len(rows) - len(ok)} failed)\n")
    print("| Load | Session | Robot | Mean age (ms) | 99th pct. (ms) | Over 100 ms | Delivered | Longest gap (ms) | Gaps > 1 s | Resends seen | PUBACKs for unknown packets |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    key = lambda r: (LOADS.index(r["load"]), list(CONDS).index(r["cond"]), r["rep"])  # noqa: E731
    for r in sorted(ok, key=key):
        for rid, v in sorted(r["robots"].items()):
            if "error" in v:
                continue
            print(f"| {r['load']} | {r['cond']} (r{r['rep']}) | {rid} | {v['ageMean']} | {v['ageP99']} | {v['over100']} | {v['delivered']} | "
                  f"{v['maxGapMs']} | {v['gapsOver1s']} | {v['dups']} | {r['pubackMissed']} |")
    rtts = [v["rttMinMs"] for r in ok for v in r["robots"].values() if "rttMinMs" in v]
    if rtts:
        print(f"\nFastest clock echo (quiet network): {min(rtts)} ms; median of the runs' fastest: {pct(rtts, 50)} ms")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--repeats", type=int, default=2)
    r.add_argument("--secs", type=float, default=60)
    r.add_argument("--only", default="")
    s = sub.add_parser("report")
    s.add_argument("data", nargs="?")
    a = p.parse_args()
    {"run": run, "report": report}[a.cmd](a)


if __name__ == "__main__":
    main()
