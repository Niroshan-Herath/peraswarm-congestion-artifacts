#!/usr/bin/env python3
"""F6: the mechanisms on the real Wi-Fi, with the robots only listening.

A 60 Hz command stream for ten robots (the back end's topic and payload shapes, on one
connection, as probe.py and esp32_check.py publish it) goes from this host over the home Wi-Fi
to ten receivers, which note when each command arrives (the robots' `listen` protocol):

  robots 0, 1   the two ESP32 robots (esp0, esp2) on firmware 1.0.3; they listen and stand still
  robots 2-9    receivers on the three Pis (our earlier study's E7 receiver, experiments/hw/tools/
                pxrecv.py): three on opi14, three on opi20, two on opi21. They run from
                ~/pxfresh on each Pi, which `run` creates; our earlier study's ~/pxhw is only read
                (for its paho copy)

The receivers connect to port 1883 of this host, where the robots expect their broker. For each
run a broker container (pf-hw-mq, EMQX 5.8.8) is started whose listener there has the run's
session settings, as in esp32_check.py:

  q0         EMQX defaults, QoS 0
  q1         EMQX defaults, QoS 1
  newest     one in flight, a queue of one, resent after 1 s (stack.sh's port 1885), QoS 1
  expire     QoS 1, queued commands expire after 100 ms (stack.sh's port 1886)
  ef         QoS 0, the listener's packets marked DSCP EF, which the Wi-Fi serves from a higher
             WMM access category (wmm_check.sh)
  newest-ef  newest, marked EF

each on the quiet network and behind a bulk TCP download from this host to opi21 (iperf3, as in
our earlier study's E7), in a new random order per repeat. Power saving and the devices' other
settings stay as they are. px1-mq, our earlier study's broker on host port 1883, is stopped during
the runs and started again at the end.

The publisher is paho-mqtt, which leaves Nagle's algorithm on. In every emulation run the back
end set TCP_NODELAY on its command connections (its channel.tcpNoDelay option; MQTT.js, like
Node.js, leaves the algorithm on). --nodelay sets it on the publisher's socket too (F11), except
in the settings named -nagle, which keep the algorithm on for comparison (they run only when
--only names them):

  q0-nagle   q0 with Nagle's algorithm on
  ef-nagle   ef with Nagle's algorithm on

    ~/pxenv/bin/python f6.py [--exp f6] run [--repeats 5] [--secs 60] [--only q0-bulk,...] [--nodelay]
    ~/pxenv/bin/python f6.py [--exp f6] report [<data dir>]

Data: $PXFRESH/<exp> (default ~/pxfresh/f6): results.jsonl, runs/<run>/run.json. Stop after the
running run: touch $PXFRESH/<exp>/STOP.
"""
import argparse
import base64
import json
import math
import os
import random
import secrets
import signal
import socket
import subprocess
import threading
import time
import urllib.parse
import urllib.request
from collections import defaultdict
from datetime import datetime
from pathlib import Path

import paho.mqtt.client as mqtt

HERE = Path(__file__).resolve().parent
DATA = Path(os.environ.get("PXFRESH", str(Path.home() / "pxfresh"))) / "f6"
HOST_IP = "192.168.1.7"  # this host on the Wi-Fi: the robots' configured broker
PIS = {"opi14": 3, "opi20": 3, "opi21": 2}  # ssh alias -> receivers on it
ESP32 = {"esp0": 0, "esp2": 2}  # receiver name -> the robot's id (its topic prefix)
BG_PI = ("opi21", "192.168.1.21")  # the bulk download's destination (ssh alias, address)
MQ, MQ_IMAGE, NET, MQ_CPUS = "pf-hw-mq", "emqx:5.8.8", "pxnet", "15"
OLD_MQ = "px1-mq"  # our earlier study's broker, which holds host port 1883 otherwise
HOST_PORT, HW_PORT = 1883, 1890  # the receivers' broker port on this host; their listener in the container
SN_PORT = 1888  # EMQX's MQTT-SN gateway (UDP), when the broker has it (F9)
N, HZ = 10, 60
SYNC_ROUNDS = 120
BULK_LEAD_S = 10
PI_DIR = "pxfresh"  # the receivers' folder on the Pis, under the home directory
RECV = f"/home/orangepi/{PI_DIR}/pxrecv.py"
RECV_PATTERN = "[p]ython3 " + RECV  # matches the receivers, not the shell that runs pkill

CONDS = {
    "q0": dict(zone=None, qos=0, ef=False),
    "q1": dict(zone=None, qos=1, ef=False),
    "newest": dict(zone="newest", qos=1, ef=False),
    "expire": dict(zone="expire", qos=1, ef=False),
    "ef": dict(zone=None, qos=0, ef=True),
    "newest-ef": dict(zone="newest", qos=1, ef=True),
}
# Only when --only names them: the publisher keeps Nagle's algorithm on even under --nodelay
NAGLE_CONDS = {
    "q0-nagle": dict(zone=None, qos=0, ef=False, nagle=True),
    "ef-nagle": dict(zone=None, qos=0, ef=True, nagle=True),
}
ALL_CONDS = {**CONDS, **NAGLE_CONDS}
LOADS = ("quiet", "bulk")
ZONES = {
    "EMQX_ZONES__NEWEST__MQTT__MAX_INFLIGHT": "1",
    "EMQX_ZONES__NEWEST__MQTT__MAX_MQUEUE_LEN": "1",
    "EMQX_ZONES__NEWEST__MQTT__RETRY_INTERVAL": "1s",
    "EMQX_ZONES__EXPIRE__MQTT__MESSAGE_EXPIRY_INTERVAL": "100ms",
}
SESSION_FIELDS = ("clientid", "listener", "connected", "inflight_max", "mqueue_max", "subscriptions_cnt")
POLL_FIELDS = ("connected", "inflight_cnt", "mqueue_len", "mqueue_dropped", "mailbox_len", "send_msg", "send_msg.dropped",
               "send_msg.dropped.queue_full", "send_msg.dropped.expired", "recv_msg.qos1")
WIFI_KEYS = ("freq", "signal", "tx bitrate", "rx bitrate", "Power save")  # not the network's name or address


def receivers():
    """In robot order: robot k's commands go to receiver k."""
    out = [dict(name=n, kind="esp32", prefix=f"peraswarm/robot/{rid}/", device=n, cid=f"peraswarm-esp32-{rid}-", subs=10)
           for n, rid in ESP32.items()]
    for host, count in PIS.items():
        for j in range(count):
            name = f"f6-{host[3:]}{chr(97 + j)}"
            out.append(dict(name=name, kind="pi", host=host, prefix=f"pxhw/{name}/", device=host, cid=f"pxrecv-{name}-", subs=3))
    return out


RECEIVERS = receivers()
BY_NAME = {r["name"]: r for r in RECEIVERS}
TOPICS = [f"robot/robot-f6-{k}/VIRTUAL/move" for k in range(N)]
assert len(RECEIVERS) == N


def now_us() -> int:
    return time.clock_gettime_ns(time.CLOCK_MONOTONIC_RAW) // 1000


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def sh(*cmd, check=True, timeout=120) -> str:
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    if check and p.returncode != 0:
        raise RuntimeError(f"{' '.join(cmd)[:120]}: {p.returncode} {p.stderr.strip()[:300]}")
    return p.stdout


def ssh(host, command, timeout=30, check=True) -> str:
    return sh("ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", host, command, timeout=timeout, check=check)


def run_id(cond, load, rep) -> str:
    return f"{cond}-{load}-r{rep}"


# ---- broker -----------------------------------------------------------------------------

class Broker:
    def __init__(self):
        DATA.mkdir(parents=True, exist_ok=True)
        self.key_file = DATA / "emqx-api"  # a random API key, made per broker start; not kept anywhere else
        self.ip = self.base = self.auth = self.pid = None

    def up(self, zone, ef, gateway=False):
        """gateway: also EMQX's MQTT-SN gateway, on UDP port SN_PORT of the container and of this host
        (stack.sh's settings; F9, f8.py --exp f9)."""
        sh("docker", "rm", "-f", MQ, check=False)
        key, secret = "hw", secrets.token_hex(16)
        self.key_file.write_text(f"{key}:{secret}:administrator\n")
        os.chmod(self.key_file, 0o644)
        self.auth = "Basic " + base64.b64encode(f"{key}:{secret}".encode()).decode()
        env = {"EMQX_API_KEY__BOOTSTRAP_FILE": "/opt/emqx/etc/api-bootstrap",
               "EMQX_LISTENERS__TCP__HW__BIND": f"0.0.0.0:{HW_PORT}", **ZONES}
        if zone:
            env["EMQX_LISTENERS__TCP__HW__ZONE"] = zone
        ports = ["-p", f"0.0.0.0:{HOST_PORT}:{HW_PORT}"]
        if gateway:
            env.update({"EMQX_GATEWAY__MQTTSN__GATEWAY_ID": "1", "EMQX_GATEWAY__MQTTSN__MOUNTPOINT": "",
                        "EMQX_GATEWAY__MQTTSN__LISTENERS__UDP__DEFAULT__BIND": f"0.0.0.0:{SN_PORT}"})
            ports += ["-p", f"0.0.0.0:{SN_PORT}:{SN_PORT}/udp"]
        args = ["docker", "run", "-d", "--name", MQ, "--network", NET, "--cpuset-cpus", MQ_CPUS,
                *ports, "-v", f"{self.key_file}:/opt/emqx/etc/api-bootstrap:ro"]
        for k, v in env.items():
            args += ["-e", f"{k}={v}"]
        sh(*args, MQ_IMAGE)
        self.pid = sh("docker", "inspect", "-f", "{{.State.Pid}}", MQ).strip()
        if ef:
            # Marked in the broker's own network namespace: the mark survives the port mapping's NAT
            self.netns("iptables", "-t", "mangle", "-A", "POSTROUTING", "-p", "tcp", "--sport", str(HW_PORT),
                       "-j", "DSCP", "--set-dscp-class", "EF")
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

    def netns(self, *cmd) -> str:
        return sh("nsenter", "-t", self.pid, "-n", *cmd)

    def marked(self):
        """(packets, bytes) the EF rule has marked so far, or None without the rule."""
        for line in self.netns("iptables", "-t", "mangle", "-L", "POSTROUTING", "-v", "-n", "-x").splitlines():
            if "DSCP" in line:
                f = line.split()
                return int(f[0]), int(f[1])
        return None

    def get(self, path):
        req = urllib.request.Request(self.base + path, headers={"Authorization": self.auth})
        with urllib.request.urlopen(req, timeout=5) as r:
            return json.loads(r.read())

    def metrics(self) -> dict:
        m = self.get("/metrics?aggregate=true")
        return m[0] if isinstance(m, list) else m

    def clients(self) -> list:
        return self.get("/clients?limit=1000")["data"]

    def kick(self, clientid):
        req = urllib.request.Request(f"{self.base}/clients/{urllib.parse.quote(clientid, safe='')}", method="DELETE",
                                     headers={"Authorization": self.auth})
        with urllib.request.urlopen(req, timeout=5) as r:
            r.read()

    def wait_receivers(self, names=None, timeout=90) -> dict:
        """Receiver -> its client id, once each is connected on the receivers' listener and has
        subscribed to its control topics. EMQX 5.8.8 now and then keeps only some of the
        subscriptions of clients that connect just after it starts, and the receivers do not
        subscribe again by themselves (the first 13 attempts lost 5 runs to this). One still
        short of them 20 s after connecting is disconnected, so that it reconnects and
        subscribes afresh."""
        want = [BY_NAME[n] for n in (names or BY_NAME)]
        deadline = time.monotonic() + timeout
        found, kicked = {}, {}
        while time.monotonic() < deadline:
            found = {}
            for c in self.clients():
                if not c.get("connected") or c.get("listener") != "tcp:hw":
                    continue
                for r in want:
                    if not c["clientid"].startswith(r["cid"]):
                        continue
                    if (c.get("subscriptions_cnt") or 0) >= r["subs"]:
                        found[r["name"]] = c["clientid"]
                    elif (time.time() - datetime.fromisoformat(c["connected_at"]).timestamp() > 20
                          and time.monotonic() - kicked.get(c["clientid"], -1e9) > 15):
                        log(f"{r['name']}: {c.get('subscriptions_cnt')} of {r['subs']} subscriptions; disconnecting it")
                        kicked[c["clientid"]] = time.monotonic()
                        try:
                            self.kick(c["clientid"])
                        except Exception as e:  # noqa: BLE001
                            log(f"{r['name']}: could not disconnect it: {e}")
            if len(found) == len(want):
                return found
            time.sleep(1)
        raise RuntimeError(f"not connected after {timeout} s: {sorted({r['name'] for r in want} - set(found))}")

    def logs(self) -> str:
        p = subprocess.run(["docker", "logs", MQ], capture_output=True, text=True, timeout=30)
        return (p.stdout + p.stderr)[-20000:]

    def down(self):
        sh("docker", "rm", "-f", MQ, check=False)


class Poller:
    """The receivers' sessions at the broker, five times a second (one request for all)."""

    def __init__(self, broker: Broker, cids: dict):
        self.broker = broker
        self.names = {cid: name for name, cid in cids.items()}
        self.rows = []
        self.stop_flag = threading.Event()
        self.thread = threading.Thread(target=self.loop, daemon=True)

    def loop(self):
        while not self.stop_flag.is_set():
            t = now_us()
            row = {"t": t}
            try:
                for c in self.broker.clients():
                    name = self.names.get(c["clientid"])
                    if name:
                        row[name] = {k: c.get(k) for k in POLL_FIELDS}
            except Exception as e:  # noqa: BLE001
                row["error"] = str(e)[:100]
            self.rows.append(row)
            self.stop_flag.wait(max(0.0, 0.2 - (now_us() - t) / 1e6))

    def start(self):
        self.thread.start()
        return self

    def stop(self):
        self.stop_flag.set()
        self.thread.join()
        return self.rows


# ---- MQTT side: listen, clock alignment, dumps, the stream ---------------------------------

class Bus:
    def __init__(self, host, nodelay=False):
        """nodelay: TCP_NODELAY on the connection, as the back end set it in emulation (paho does not)."""
        self.nodelay = nodelay
        self.lock = threading.Lock()
        self.acks, self.ends, self.data = {}, {}, defaultdict(dict)
        self.sync = defaultdict(list)  # device -> [(t_send, remote, t_recv)]
        self.notes = defaultdict(list)
        self.by_prefix = {r["prefix"]: r for r in RECEIVERS}
        self.up = threading.Event()
        self.c = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id=f"px-f6-{os.getpid()}")
        self.c.max_inflight_messages_set(1000)
        self.c.on_message = self.on_message
        self.c.on_connect = self.on_connect
        self.c.connect(host, 1883, keepalive=30)
        self.c.loop_start()
        if not self.up.wait(15):
            raise RuntimeError("the bus did not connect")

    def on_connect(self, c, *_):
        if self.nodelay:  # set on every connection, before the first publish (which waits for self.up)
            c.socket().setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        subs = []
        for p in ("pxhw/+/", "peraswarm/robot/+/"):
            subs += [(p + "listen/ack", 1), (p + "listen/data", 1), (p + "tsync/r", 0)]
        c.subscribe(subs + [("peraswarm/robot/+/log", 0)])
        self.up.set()

    def on_message(self, _c, _u, msg):
        t = now_us()
        for suffix in ("tsync/r", "listen/ack", "listen/data", "log"):
            if msg.topic.endswith("/" + suffix):
                r = self.by_prefix.get(msg.topic[: -len(suffix)])
                break
        else:
            return
        if r is None:
            return
        with self.lock:
            if suffix == "tsync/r":
                f = msg.payload.decode().split()
                if len(f) == 3 and f[0] == "px":
                    self.sync[r["device"]].append((int(f[1]), int(f[2]), t))
            elif suffix == "listen/ack":
                self.acks[r["name"]] = json.loads(msg.payload)
            elif suffix == "listen/data":
                text = msg.payload.decode()
                if text.startswith("E,"):
                    self.ends[r["name"]] = int(text[2:])
                else:
                    self.data[r["name"]][int(text[1:text.index("\n")])] = text
            elif suffix == "log":
                self.notes[r["name"]].append(msg.payload.decode(errors="replace"))

    def listen(self, plan: dict, qos: int, timeout=20.0):
        """plan: receiver -> topic (None: stop listening). The requests go at QoS 0, so that a
        stuck QoS 1 session cannot hold them back, and again every 3 s to those that have not
        answered."""
        with self.lock:
            self.acks.clear()
        deadline = time.monotonic() + timeout
        while True:
            with self.lock:
                missing = [n for n in plan if n not in self.acks]
                if not missing:
                    return dict(self.acks)
            if time.monotonic() > deadline:
                raise RuntimeError(f"no listen ack from {missing}")
            for n in missing:
                body = {"topics": [plan[n]] if plan[n] else [], "qos": qos, "max": 8000}
                self.c.publish(BY_NAME[n]["prefix"] + "listen", json.dumps(body), qos=0)
            wait_until = time.monotonic() + 3
            while time.monotonic() < wait_until:
                with self.lock:
                    if all(n in self.acks for n in plan):
                        break
                time.sleep(0.1)

    def clock_sync(self, rounds=SYNC_ROUNDS, min_samples=SYNC_ROUNDS // 2, tries=6):
        """Echoes through the broker to one receiver per device, at random gaps (as in the AoI
        paper's E7). A device that answered fewer than min_samples (its queue at the access point
        still draining after a download) is asked again after a pause."""
        devices = {}
        for r in RECEIVERS:
            devices.setdefault(r["device"], r)
        with self.lock:
            self.sync.clear()
        rnd = random.Random()
        todo = list(devices.values())
        for _ in range(tries):
            for _ in range(rounds):
                for r in todo:
                    self.c.publish(r["prefix"] + "tsync", f"px {now_us()}", qos=0)
                    time.sleep(rnd.uniform(0.001, 0.004))
                time.sleep(rnd.uniform(0.010, 0.040))
            time.sleep(1.0)
            with self.lock:
                todo = [r for r in todo if len(self.sync.get(r["device"], [])) < min_samples]
            if not todo:
                break
            log(f"clock alignment: few answers from {[r['device'] for r in todo]}, again in 5 s")
            time.sleep(5)
        with self.lock:
            return {d: list(v) for d, v in self.sync.items()}

    def dump(self, names, timeout=90.0):
        """Each receiver's recording; asked again (at QoS 0, as listen) after 20 s without the end."""
        with self.lock:
            for n in names:
                self.data.pop(n, None)
                self.ends.pop(n, None)
        asked = {}
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            with self.lock:
                left = [n for n in names if not (n in self.ends and len(self.data.get(n, {})) >= self.ends[n])]
            if not left:
                break
            for n in left:
                if time.monotonic() - asked.get(n, -1e9) > 20:
                    self.c.publish(BY_NAME[n]["prefix"] + "listen/dump", "1", qos=0)
                    asked[n] = time.monotonic()
            time.sleep(0.2)
        with self.lock:
            return {n: {"end": self.ends.get(n), "messages": [self.data[n][k] for k in sorted(self.data.get(n, {}))]} for n in names}

    def stream(self, qos: int, secs: float, lead: int = 0):
        """The command stream: every tick, one command per robot (stamp = send time, ms, the same
        for all robots of a tick), in the robots' order, robot `lead`'s before the others'."""
        n = int(secs * HZ)
        order = [lead] + [i for i in range(len(TOPICS)) if i != lead]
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
            for i in order:
                vx, vz = 0.1 + 0.05 * math.sin((k + 7 * i) / 30), 0.3 * math.cos((k + 7 * i) / 45)
                body = json.dumps({"velocity": [round(vx, 6), round(vz, 6)], "timestamp": stamp}, separators=(",", ":"))
                self.c.publish(TOPICS[i], body, qos=qos)
            stamps.append(stamp)
        return stamps, late

    def close(self):
        self.c.loop_stop()
        self.c.disconnect()


# ---- devices ----------------------------------------------------------------------------

def pi_receivers_start():
    """Copies our earlier study's receiver to ~/pxfresh on each Pi (with a copy of ~/pxhw's paho) and
    starts this study's receivers there; the broker must be up (they connect once at start)."""
    src = HERE.parent / "hw" / "tools" / "pxrecv.py"
    for host in PIS:
        names = " ".join(r["name"] for r in RECEIVERS if r.get("host") == host)
        ssh(host, f"mkdir -p ~/{PI_DIR} && {{ [ -d ~/{PI_DIR}/lib ] || cp -r ~/pxhw/lib ~/{PI_DIR}/lib; }}")
        sh("scp", "-q", "-o", "BatchMode=yes", str(src), f"{host}:{PI_DIR}/pxrecv.py", timeout=60)
        # $HOME stays unexpanded here, or pkill's pattern would match this very command's shell
        ssh(host, f"pkill -f '{RECV_PATTERN}'; sleep 0.5; for n in {names}; do PYTHONPATH=$HOME/{PI_DIR}/lib "
                  f"nohup python3 $HOME/{PI_DIR}/pxrecv.py --name $n --broker {HOST_IP} --port {HOST_PORT} "
                  f"> $HOME/{PI_DIR}/recv-$n.log 2>&1 < /dev/null & done; sleep 2")
        running = ssh(host, f"pgrep -fc '{RECV_PATTERN}'", check=False).strip()
        log(f"{host}: {running} receivers running")


def pi_receivers_stop():
    for host in PIS:
        try:
            ssh(host, f"pkill -f '{RECV_PATTERN}'", check=False)
        except Exception as e:  # noqa: BLE001
            log(f"{host}: could not stop the receivers: {e}")


def wifi_state():
    """The Pis' link (frequency, signal, bit rates, power saving) and load, without the network's
    name or the access point's address."""
    out = {}
    for host in PIS:
        try:
            text = ssh(host, "iw dev wlan0 link; iw dev wlan0 get power_save; cat /proc/loadavg", timeout=15)
            keep = {}
            for line in text.splitlines():
                line = line.strip()
                for key in WIFI_KEYS:
                    if line.startswith(key + ":"):
                        keep[key] = line.split(":", 1)[1].strip()
            keep["loadavg"] = text.strip().splitlines()[-1] if text.strip() else None
            out[host] = keep
        except Exception as e:  # noqa: BLE001
            out[host] = {"error": str(e)[:200]}
    return out


class Bulk:
    def __init__(self, run_dir: Path):
        self.run_dir, self.proc, self.out = run_dir, None, None

    def start(self):
        ssh(BG_PI[0], "pkill -x iperf3; nohup iperf3 -s -1 >/dev/null 2>&1 & sleep 0.5")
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
        ssh(BG_PI[0], "pkill -x iperf3", check=False)

    def mbps(self):
        """The download's mean rate over its 1 s intervals. Stopped early, iperf3 gets no total from
        the receiving side (its sum_received is 0)."""
        try:
            bps = [i["sum"]["bits_per_second"] for i in json.loads((self.run_dir / "iperf3.json").read_text())["intervals"]]
            return round(sum(bps) / len(bps) / 1e6, 2) if bps else None
        except Exception:  # noqa: BLE001
            return None


# ---- runs -----------------------------------------------------------------------------------

def run_one(broker: Broker, cond_name: str, load: str, rep: int, secs: float, nodelay=False):
    cond = ALL_CONDS[cond_name]
    nodelay = nodelay and not cond.get("nagle", False)
    rid = run_id(cond_name, load, rep)
    run_dir = DATA / "runs" / rid
    run_dir.mkdir(parents=True, exist_ok=True)
    broker.up(cond["zone"], cond["ef"])
    cids = broker.wait_receivers()
    by_cid = {c["clientid"]: c for c in broker.clients()}
    sessions = {n: {k: by_cid.get(cid, {}).get(k) for k in SESSION_FIELDS} for n, cid in cids.items()}
    bus = Bus(broker.ip, nodelay=nodelay)
    bulk = None
    try:
        plan = {r["name"]: TOPICS[k] for k, r in enumerate(RECEIVERS)}
        acks = bus.listen(plan, cond["qos"])
        wifi = wifi_state()
        sync_pre = bus.clock_sync()
        if load == "bulk":
            bulk = Bulk(run_dir)
            bulk.start()
            time.sleep(BULK_LEAD_S)
        m0 = broker.metrics()
        marked0 = broker.marked()
        poller = Poller(broker, cids).start()
        t_start = now_us()
        stamps, late = bus.stream(cond["qos"], secs)
        t_end = now_us()
        bulk_mbps = None
        if bulk:
            bulk.stop()
            bulk_mbps = bulk.mbps()
            bulk = None
        time.sleep(5)  # let the queues drain
        polls = poller.stop()
        m1 = broker.metrics()
        marked1 = broker.marked()
        sync_post = bus.clock_sync()
        dumps = bus.dump(list(plan))
        notes = {n: v for n, v in bus.notes.items()}
    finally:
        if bulk:
            bulk.stop()
        bus.close()
    incomplete = [n for n, d in dumps.items() if d["end"] is None or len(d["messages"]) < d["end"]]
    if incomplete:
        raise RuntimeError(f"incomplete recordings from {incomplete}")
    diff = {k: m1[k] - m0.get(k, 0) for k in m1 if isinstance(m1[k], (int, float)) and m1[k] != m0.get(k, 0)}
    run = dict(id=rid, cond=cond_name, load=load, rep=rep, qos=cond["qos"], zone=cond["zone"], ef=cond["ef"], hz=HZ, n=N,
               senderNodelay=nodelay, secs=secs, startedUs=t_start, endedUs=t_end, stamps=stamps, lateTicksMs=late,
               acks=acks, sessions=sessions,
               receivers={r["name"]: {k: v for k, v in r.items() if k != "name"} for r in RECEIVERS},
               syncPre=sync_pre, syncPost=sync_post, dumps=dumps, metrics=diff, polls=polls, wifi=wifi, notes=notes,
               markedPackets=None if marked1 is None else marked1[0] - marked0[0], bulkMbps=bulk_mbps,
               at=time.strftime("%FT%T"))
    (run_dir / "run.json").write_text(json.dumps(run))
    (run_dir / "broker.log").write_text(broker.logs())
    return run


def run(a):
    DATA.mkdir(parents=True, exist_ok=True)
    rnd = random.Random(20261226)
    only = set(a.only.split(",")) if a.only else None
    jobs = []
    for rep in range(1, a.repeats + 1):
        block = [(c, ld) for c in (ALL_CONDS if only else CONDS) for ld in LOADS if not only or f"{c}-{ld}" in only]
        rnd.shuffle(block)
        jobs += [(c, ld, rep) for c, ld in block]
    res_path = DATA / "results.jsonl"
    done = set()
    if res_path.exists():
        done = {json.loads(x)["id"] for x in res_path.read_text().splitlines() if x.strip() and "error" not in json.loads(x)}
    todo = [j for j in jobs if run_id(*j) not in done]
    log(f"{len(jobs)} runs, {len(todo)} to do; publisher TCP_NODELAY {'on (but not in -nagle)' if a.nodelay else 'off'}; "
        f"stopping {OLD_MQ}")
    broker = Broker()
    sh("docker", "stop", OLD_MQ, check=False)
    try:
        broker.up(None, False)
        pi_receivers_start()
        for i, (c, ld, rep) in enumerate(jobs, 1):
            rid = run_id(c, ld, rep)
            if rid in done:
                continue
            if (DATA / "STOP").exists():
                log("STOP")
                break
            t0 = time.monotonic()
            for attempt in (1, 2):
                try:
                    s = summary(run_one(broker, c, ld, rep, a.secs, a.nodelay))
                    with open(res_path, "a") as f:
                        f.write(json.dumps({"id": rid, **s}) + "\n")
                    g = groups(s)
                    log(f"[{i}/{len(jobs)}] {rid} {time.monotonic() - t0:.0f}s " + "  ".join(
                        f"{k}: age {v['ageMean']}/{v['ageP99']} ms, deliv {v['delivered']}" for k, v in g.items())
                        + f"  bulk {s['bulkMbps']} Mbit/s, EF-marked {s['markedPackets']}")
                    break
                except Exception as e:  # noqa: BLE001
                    log(f"[{i}/{len(jobs)}] {rid} FAILED (attempt {attempt}): {e}")
                    if attempt == 2:
                        with open(res_path, "a") as f:
                            f.write(json.dumps({"id": rid, "error": str(e)[:500], "at": time.strftime("%FT%T")}) + "\n")
                    time.sleep(5)
    finally:
        bus = None
        try:
            broker.up(None, False)
            broker.wait_receivers(list(ESP32), 60)
            bus = Bus(broker.ip)
            bus.listen({n: None for n in ESP32}, 0)  # the robots stop listening and free their records
            log("robots no longer listening")
        except Exception as e:  # noqa: BLE001
            log(f"could not stop the robots' listening: {e}")
        finally:
            if bus:
                bus.close()
            pi_receivers_stop()
            broker.down()
            sh("docker", "start", OLD_MQ, check=False)
            log(f"Pi receivers stopped, {OLD_MQ} started again")


# ---- analysis -------------------------------------------------------------------------------

SLOW_ECHO_US = 20000  # an echo that took this much longer than the fastest tells nothing more of the offset


def offset(samples):
    """(remote - local offset us, local time us, fastest round trip us) from the three fastest echoes, less
    any over SLOW_ECHO_US slower than the fastest: when a robot's link stalls during the echoes, one may come
    back fast and the rest seconds later, each with an error of up to half its round trip (one run of F12)."""
    if not samples:
        return None
    s = sorted(samples, key=lambda x: x[2] - x[0])[:3]
    s = [x for x in s if x[2] - x[0] <= s[0][2] - s[0][0] + SLOW_ECHO_US]
    off = sum(r - (a + b) / 2 for a, r, b in s) / len(s)
    t = sum((a + b) / 2 for a, r, b in s) / len(s)
    return off, t, s[0][2] - s[0][0]


def records(dump):
    """[(remote arrival us, stamp ms)] from a receiver's listen dump."""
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


def receiver_summary(r, name):
    dev = r["receivers"][name]["device"]
    pre, post = offset(r["syncPre"].get(dev, [])), offset(r["syncPost"].get(dev, []))
    if pre is None:
        return {"error": "no clock echoes"}
    # After a download the access point may still hold old echoes: then only the first alignment counts
    use_post = post is not None and not (post[2] > 20000 and post[2] > 4 * pre[2])

    def local(remote_us):
        if not use_post:
            return remote_us - pre[0]
        k = (post[0] - pre[0]) / (post[1] - pre[1]) if post[1] != pre[1] else 0.0  # the offset drifts linearly
        off = pre[0]
        for _ in range(2):
            off = pre[0] + k * (remote_us - off - pre[1])
        return remote_us - off

    stamps = r["stamps"]
    recs = sorted((local(a) / 1000.0, s) for a, s in records(r["dumps"][name]))  # (arrival ms here, stamp ms)
    seen, dups, delays = set(), 0, []
    for t, s in recs:
        if s in seen:
            dups += 1
        else:
            seen.add(s)
            delays.append(t - s)
    ages, j, newest = [], 0, None  # the age at every tick: the newest command that had arrived by then
    for tick in stamps:
        while j < len(recs) and recs[j][0] <= tick:
            newest = recs[j][1] if newest is None else max(newest, recs[j][1])
            j += 1
        if newest is not None:
            ages.append(tick - newest)
    arrivals = [t for t, _ in recs]
    # the times without a command, the last one to the stream's end if no command came again
    gaps = [b - a for a, b in zip(arrivals, arrivals[1:] + [max(stamps[-1], arrivals[-1])])] if arrivals else []
    s = r["sessions"].get(name, {})
    return {
        "device": dev, "kind": r["receivers"][name]["kind"],
        "delivered": round(len(seen) / len(stamps), 4) if stamps else None, "received": len(recs), "dups": dups,
        "delayP50": round(pct(delays, 50), 1) if delays else None, "delayP99": round(pct(delays, 99), 1) if delays else None,
        "ageMean": round(sum(ages) / len(ages), 1) if ages else None, "ageP99": round(pct(ages, 99), 1) if ages else None,
        "over100": round(sum(a > 100 for a in ages) / len(ages), 4) if ages else None,
        "over500": round(sum(a > 500 for a in ages) / len(ages), 4) if ages else None,
        "maxGapMs": round(max(gaps), 1) if gaps else None, "gapsOver1s": sum(g > 1000 for g in gaps),
        "rttMinMs": round(pre[2] / 1000, 2), "rttMinPostMs": round(post[2] / 1000, 2) if post else None,
        "postAlignmentUsed": use_post, "listener": s.get("listener"), "inflightMax": s.get("inflight_max"),
        "mqueueMax": s.get("mqueue_max"),
    }


def summary(r):
    m = r["metrics"]
    return {"cond": r["cond"], "load": r["load"], "rep": r["rep"], "qos": r["qos"], "ef": r["ef"],
            "senderNodelay": r.get("senderNodelay", False),
            "pubackMissed": m.get("packets.puback.missed", 0), "qos1Sent": m.get("messages.qos1.sent", 0),
            "queueFull": m.get("delivery.dropped.queue_full", 0), "expired": m.get("delivery.dropped.expired", 0),
            "lateTicks": len(r["lateTicksMs"]), "bulkMbps": r["bulkMbps"], "markedPackets": r["markedPackets"],
            "receivers": {n: receiver_summary(r, n) for n in r["dumps"]}}


GROUPS = {"esp32": lambda v: v["kind"] == "esp32",
          "pi": lambda v: v["kind"] == "pi" and v["device"] != BG_PI[0],
          "pi-bulk-station": lambda v: v["device"] == BG_PI[0]}


def groups(s):
    """Per receiver group: the mean of its receivers' values (longest gap: the longest)."""
    out = {}
    for g, test in GROUPS.items():
        vs = [v for v in s["receivers"].values() if "error" not in v and test(v)]
        if not vs:
            continue
        mean = lambda k: round(sum(v[k] for v in vs if v[k] is not None) / max(1, sum(v[k] is not None for v in vs)), 4)  # noqa: E731
        out[g] = {"ageMean": round(mean("ageMean"), 1), "ageP99": round(mean("ageP99"), 1), "over100": mean("over100"),
                  "delivered": mean("delivered"), "maxGapMs": max((v["maxGapMs"] or 0) for v in vs), "receivers": len(vs)}
    return out


def report(a):
    path = Path(a.data) if a.data else DATA
    rows = [json.loads(x) for x in (path / "results.jsonl").read_text().splitlines() if x.strip()]
    ok = [r for r in rows if "error" not in r]
    print(f"{len(ok)} runs ({len(rows) - len(ok)} failed)\n")
    print("Per condition: the mean over runs (and the range) of each receiver group's mean values.\n")
    print("| Load | Condition | Receivers | Runs | Mean age (ms) | 99th pct. (ms) | Over 100 ms | Delivered | Longest gap (ms) | Bulk (Mbit/s) |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    by = defaultdict(list)
    for r in ok:
        for g, v in groups(r).items():
            by[(r["load"], r["cond"], g)].append((v, r.get("bulkMbps")))
    key = lambda k: (LOADS.index(k[0]), list(ALL_CONDS).index(k[1]), list(GROUPS).index(k[2]))  # noqa: E731
    for k in sorted(by, key=key):
        vs = [v for v, _ in by[k]]
        rng = lambda f: f"{sum(v[f] for v in vs) / len(vs):.1f} ({min(v[f] for v in vs):.0f}–{max(v[f] for v in vs):.0f})"  # noqa: E731
        bulk = [b for _, b in by[k] if b]
        bulk_text = f"{sum(bulk) / len(bulk):.1f}" if bulk else ""
        print(f"| {k[0]} | {k[1]} | {k[2]} | {len(vs)} | {rng('ageMean')} | {rng('ageP99')} | "
              f"{sum(v['over100'] for v in vs) / len(vs):.3f} | {sum(v['delivered'] for v in vs) / len(vs):.3f} | "
              f"{max(v['maxGapMs'] for v in vs):.0f} | {bulk_text} |")
    rtts = [v["rttMinMs"] for r in ok for v in r["receivers"].values() if "rttMinMs" in v]
    if rtts:
        print(f"\nFastest clock echo: {min(rtts)} ms; median of the runs' fastest: {pct(rtts, 50)} ms")


# Receivers compared one group at a time: each robot alone (robot 0 stalled where robot 2 did not),
# the Pis apart from the download's destination, and that destination
PAIR_GROUPS = {"robot 0": lambda v: v["device"] == "esp0",
               "robot 2": lambda v: v["device"] == "esp2",
               "Pis": lambda v: v["kind"] == "pi" and v["device"] != BG_PI[0],
               "opi21": lambda v: v["device"] == BG_PI[0]}
DEVICE_GROUPS = {**{k: v for k, v in PAIR_GROUPS.items() if k.startswith("robot")},  # each computer apart
                 **{d: (lambda v, d=d: v["device"] == d) for d in ("opi14", "opi20", "opi21")}}
PAIR_MEASURES = ("ageMean", "ageP99", "over100", "delivered", "maxGapMs")
RATIO_MEASURES = ("ageMean", "ageP99")


def latest_rows(path: Path) -> list:
    """The last good result of each run (a run that failed and was run again counts once)."""
    rows = {}
    for x in (path / "results.jsonl").read_text().splitlines():
        if x.strip():
            r = json.loads(x)
            if "error" not in r:
                rows[r["id"]] = r
    return list(rows.values())


def group_value(s, test, measure):
    """The mean over a group's receivers (the longest gap: the longest), or None."""
    vs = [v[measure] for v in s["receivers"].values() if "error" not in v and test(v) and v.get(measure) is not None]
    if not vs:
        return None
    return max(vs) if measure == "maxGapMs" else sum(vs) / len(vs)


def paired_effects(rows, control="q0", groups=None, order=None):
    """Every setting against the control on the same load and repeat (the repeats are blocks: each
    holds every cell once, in a random order), per receiver group and measure: the mean paired
    difference with its Student-t 95 % interval (primary, as in our earlier study), the paired t-test
    p, Holm-adjusted over the settings on each load, group and measure, and the Wilcoxon p
    (secondary; with five pairs it cannot fall below 0.0625). The ages also get the paired ratio."""
    import sys

    import numpy as np
    from scipy import stats as st
    shared = str(HERE.parent / "aoi" / "analysis")  # our earlier study's statistics (stats.py)
    if shared not in sys.path:
        sys.path.insert(0, shared)
    from stats import holm, paired_effect

    groups = groups or PAIR_GROUPS
    order = order or list(ALL_CONDS)
    by = {(r["cond"], r["load"], r["rep"]): r for r in rows}
    conds = [c for c in dict.fromkeys(r["cond"] for r in rows) if c != control]
    conds.sort(key=lambda c: order.index(c) if c in order else len(order))
    loads = list(dict.fromkeys(r["load"] for r in rows))
    out = []
    for load in loads:
        reps = sorted({k[2] for k in by if k[1] == load})
        for g, test in groups.items():
            for m in PAIR_MEASURES:
                fam = []
                for c in conds:
                    pairs = [(group_value(by[(c, load, rep)], test, m), group_value(by[(control, load, rep)], test, m))
                             for rep in reps if (c, load, rep) in by and (control, load, rep) in by]
                    pairs = [(t, k) for t, k in pairs if t is not None and k is not None]
                    if len(pairs) < 2:
                        continue
                    t, k = np.array([p[0] for p in pairs]), np.array([p[1] for p in pairs])
                    e = paired_effect(t, k)
                    d = t - k
                    e["p_t"] = float(st.ttest_rel(t, k).pvalue) if np.any(d != d[0]) else (0.0 if d[0] != 0 else 1.0)
                    if m in RATIO_MEASURES and np.all(t > 0) and np.all(k > 0):
                        # The ages spread over orders of magnitude from run to run behind the download, so
                        # the paired ratio (a t-interval of the log ratio) is given as well
                        lr = np.log(t / k)
                        sd = lr.std(ddof=1)
                        half = float(st.t.ppf(0.975, len(lr) - 1) * sd / np.sqrt(len(lr))) if sd > 0 else 0.0
                        e.update(ratio=float(np.exp(lr.mean())), ratio_lo=float(np.exp(lr.mean() - half)),
                                 ratio_hi=float(np.exp(lr.mean() + half)),
                                 p_log=float(st.ttest_1samp(lr, 0).pvalue) if sd > 0 else (0.0 if lr[0] != 0 else 1.0))
                    fam.append({"load": load, "group": g, "measure": m, "cond": c, **e})
                for e, ph in zip(fam, holm([e["p_t"] for e in fam])):
                    e["p_t_holm"] = ph
                if all("p_log" in e for e in fam):
                    for e, ph in zip(fam, holm([e["p_log"] for e in fam])):
                        e["p_log_holm"] = ph
                out += fam
    return out


def print_paired(effects, groups, control):
    """The paired effects as Markdown tables: the differences, then the ratios of the ages."""
    print(f"Each setting less {control}, paired by repeat: the mean difference [Student-t 95 % interval]; * where "
          f"the paired t-test's Holm-adjusted p (over the settings on each load, group and measure) is below 0.05.")
    fmt = {"ageMean": lambda x: f"{x:+.0f}", "ageP99": lambda x: f"{x:+.0f}", "over100": lambda x: f"{x:+.3f}",
           "delivered": lambda x: f"{x:+.3f}", "maxGapMs": lambda x: f"{x:+.0f}"}

    def find(load, c, g, m):
        return next((e for e in effects if (e["load"], e["cond"], e["group"], e["measure"]) == (load, c, g, m)), None)

    def table(m, cell):
        print("| Load | Setting | " + " | ".join(groups) + " |")
        print("|---|---|" + "---|" * len(groups))
        for load in dict.fromkeys(e["load"] for e in effects):
            for c in dict.fromkeys(e["cond"] for e in effects):
                print(f"| {load} | {c} | " + " | ".join(cell(find(load, c, g, m)) for g in groups) + " |")

    for m in PAIR_MEASURES:
        print(f"\n{m} ({'ms' if m in ('ageMean', 'ageP99', 'maxGapMs') else 'share'})\n")
        f = fmt[m]
        table(m, lambda e: "" if e is None else
              f"{f(e['diff'])} [{f(e['lo'])}, {f(e['hi'])}]" + ("*" if e["p_t_holm"] < 0.05 else ""))
    for m in RATIO_MEASURES:
        print(f"\n{m}: the paired ratio to {control} [95 % interval]; * where the log ratio's Holm-adjusted p is "
              f"below 0.05\n")
        table(m, lambda e: "" if e is None or "ratio" not in e else
              f"{e['ratio']:.2f} [{e['ratio_lo']:.2f}, {e['ratio_hi']:.2f}]" + ("*" if e.get("p_log_holm", 1) < 0.05 else ""))


def paired(a):
    path = Path(a.data) if a.data else DATA
    rows = latest_rows(path)
    groups = DEVICE_GROUPS if a.by_device else PAIR_GROUPS
    effects = paired_effects(rows, a.control, groups)
    out = path / ("paired" + ("_by_device" if a.by_device else "") + (f"_{a.control}" if a.control != "q0" else "") + ".jsonl")
    with open(out, "w") as f:
        for e in effects:
            f.write(json.dumps(e) + "\n")
    print(f"{len(rows)} runs.\n")
    print_paired(effects, groups, a.control)
    print(f"\nWritten: {out}")


def main():
    global DATA
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--exp", default="f6", help="the data folder's name under $PXFRESH (F11: f11)")
    sub = p.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--repeats", type=int, default=5)
    r.add_argument("--secs", type=float, default=60)
    r.add_argument("--only", default="")
    r.add_argument("--nodelay", action="store_true", help="TCP_NODELAY on the publisher's socket, as the back end set it in emulation")
    s = sub.add_parser("report")
    s.add_argument("data", nargs="?")
    q = sub.add_parser("paired")
    q.add_argument("data", nargs="?")
    q.add_argument("--control", default="q0")
    q.add_argument("--by-device", action="store_true", help="opi14 and opi20 apart, not averaged")
    a = p.parse_args()
    DATA = DATA.parent / a.exp
    {"run": run, "report": report, "paired": paired}[a.cmd](a)


if __name__ == "__main__":
    main()
