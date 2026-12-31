#!/usr/bin/env python3
"""The Pis' receiver for F9 (f8.py --exp f9): our earlier study's pxrecv.py (experiments/hw/tools), with
the same measurement protocol and bookkeeping (now under a lock, as two threads record), plus one
option. A listen request may ask for the commands over MQTT-SN (UDP), through EMQX's MQTT-SN
gateway, instead of over this receiver's MQTT connection. That connection then carries only the
measurement protocol (listen, dump, tsync).

  <prefix>/listen     {"topics": [...], "qos": 0, "max": N, "sn": {"host": h, "port": p, "call": c}}:
                      as in pxrecv.py, but subscribes to the topics through the gateway at h:p (QoS
                      0, by topic name), and acks once the gateway has acked every subscription; the
                      ack adds "sn", the session's set-up (CONNECT attempts, the CONNACK's round trip
                      in ms, the time to the last SUBACK in ms). A request that repeats the call id c
                      (the harness asking again while unanswered) keeps the session; a new id starts
                      a new one, as the broker, and its gateway, start afresh for every run
  <prefix>/listen/sn  published after each dump of a recording made over MQTT-SN: the session's
                      counters (JSON): datagrams, publishes recorded, publishes on unknown topic ids,
                      REGISTERs, new sessions after the first, DISCONNECTs from the gateway, pings
                      sent, PINGRESPs

Without "sn" a listen request does what it does in pxrecv.py. Over MQTT-SN a lost datagram is not
sent again: the next command replaces it. As in the back end's client (virtualRobotMqttSnClient.ts),
every CONNECT goes out from a new socket, since EMQX 5.8.8's gateway silently ends a session whose
address sends CONNECT again; CONNECT and SUBSCRIBE are repeated while unanswered, after waits that
double. Arrival times are taken as soon as recv returns, on CLOCK_MONOTONIC_RAW (us), as pxrecv.py
takes them first thing in its message callback.

    PYTHONPATH=~/pxfresh/lib python3 pxrecv_sn.py --name f6-14a --broker 192.168.1.7
"""
import argparse
import json
import re
import socket
import struct
import threading
import time

import paho.mqtt.client as mqtt

STAMP = re.compile(rb'"timestamp":\s*(\d+)')
CHUNK = 4000

# MQTT-SN 1.2: the packets a subscriber needs
CONNECT, CONNACK, REGISTER, REGACK, PUBLISH, PUBACK = 0x04, 0x05, 0x0A, 0x0B, 0x0C, 0x0D
SUBSCRIBE, SUBACK, PINGREQ, PINGRESP, DISCONNECT = 0x12, 0x13, 0x16, 0x17, 0x18
KEEPALIVE_S = 60  # the session's duration; a PINGREQ goes every PING_S
PING_S = 15
RETRY_S, RETRY_MAX_S = 1.0, 8.0
SUBSCRIBE_TRIES = 3  # unanswered SUBSCRIBEs after which a new session starts


def now_us() -> int:
    return time.clock_gettime_ns(time.CLOCK_MONOTONIC_RAW) // 1000


def sn_packet(kind: int, body: bytes = b"") -> bytes:
    n = len(body) + 2
    if n < 256:
        return bytes([n, kind]) + body
    return b"\x01" + struct.pack(">H", n + 2) + bytes([kind]) + body


def sn_parse(buf: bytes):
    """(type, body), or None if buf is not a whole MQTT-SN packet."""
    if len(buf) < 2:
        return None
    if buf[0] == 0x01:
        if len(buf) < 4:
            return None
        n = struct.unpack(">H", buf[1:3])[0]
        return (buf[3], buf[4:n]) if 4 <= n <= len(buf) else None
    n = buf[0]
    return (buf[1], buf[2:n]) if 2 <= n <= len(buf) else None


class SnSession:
    """An MQTT-SN subscriber in its own thread: CONNECT, SUBSCRIBE to each topic by name at QoS 0,
    then receive. record(t_us, topic_index, payload) gets every PUBLISH on a subscribed topic;
    ready(setup) is called once, when the first session is subscribed. If the gateway ends the
    session, or is silent for 1.5 times the keepalive, a new session starts."""

    def __init__(self, host, port, client_id, topics, record, ready, call=None):
        self.host, self.port, self.cid, self.topics, self.call = host, int(port), client_id, list(topics), call
        self.record, self.ready_cb = record, ready
        self.stop_flag = threading.Event()
        self.sock = None
        self.ids = {}  # topic id -> topic index
        self.msg_id = 0
        self.last_heard = time.monotonic()
        self.stats = dict(connects=0, connackMs=None, subscribeTries=0, setupMs=None, datagrams=0, publishes=0,
                          unknownTopic=0, registers=0, newSessions=0, disconnects=0, pings=0, pingresps=0)
        self.thread = threading.Thread(target=self.run, daemon=True)
        self.thread.start()

    def same(self, host, port, topics, call) -> bool:
        return ((host, int(port), list(topics), call) == (self.host, self.port, self.topics, self.call)
                and not self.stop_flag.is_set())

    def stop(self):
        self.stop_flag.set()
        try:
            if self.sock:
                self.sock.send(sn_packet(DISCONNECT))
        except OSError:
            pass

    # -- sockets and datagrams
    def open_socket(self):
        if self.sock:
            self.sock.close()
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.sock.connect((self.host, self.port))

    def send(self, data: bytes):
        try:
            self.sock.send(data)
        except OSError:
            pass  # the gateway not there yet, or a datagram bounced: the retries cover it

    def next_id(self) -> int:
        self.msg_id = self.msg_id % 0xFFFF + 1
        return self.msg_id

    def receive_one(self, timeout):
        """One datagram (handled), or None after the timeout: (type, body)."""
        self.sock.settimeout(max(0.001, timeout))
        try:
            data = self.sock.recv(4096)
        except (socket.timeout, OSError):
            return None
        t = now_us()
        self.stats["datagrams"] += 1
        self.last_heard = time.monotonic()
        p = sn_parse(data)
        if p is None:
            return None
        kind, body = p
        if kind == PUBLISH and len(body) >= 5:
            qos, topic_id, msg_id = (body[0] >> 5) & 0x03, struct.unpack(">H", body[1:3])[0], body[3:5]
            if qos == 1:
                self.send(sn_packet(PUBACK, body[1:3] + msg_id + b"\x00"))
            i = self.ids.get(topic_id)
            if i is None:
                self.stats["unknownTopic"] += 1
            else:
                self.stats["publishes"] += 1
                self.record(t, i, body[5:])
        elif kind == REGISTER and len(body) >= 4:
            self.stats["registers"] += 1
            topic_id, name = struct.unpack(">H", body[0:2])[0], body[4:].decode(errors="replace")
            if name in self.topics:
                self.ids[topic_id] = self.topics.index(name)
            self.send(sn_packet(REGACK, body[0:4] + b"\x00"))
        elif kind == PINGRESP:
            self.stats["pingresps"] += 1
        elif kind == DISCONNECT:
            self.stats["disconnects"] += 1
        return kind, body

    def wait_for(self, kind, timeout, check=lambda body: True):
        end = time.monotonic() + timeout
        while not self.stop_flag.is_set():
            left = end - time.monotonic()
            if left <= 0:
                return None
            p = self.receive_one(left)
            if p and p[0] == kind and check(p[1]):
                return p[1]
        return None

    # -- the session
    def setup(self) -> bool:
        """CONNECT and SUBSCRIBE until both are answered; False once stopped."""
        t0 = time.monotonic()
        while not self.stop_flag.is_set():
            wait = RETRY_S
            while not self.stop_flag.is_set():
                self.open_socket()  # every CONNECT from a new source port
                self.stats["connects"] += 1
                sent = time.monotonic()
                self.send(sn_packet(CONNECT, bytes([0x04, 0x01]) + struct.pack(">H", KEEPALIVE_S) + self.cid.encode()))
                body = self.wait_for(CONNACK, wait)
                if body is not None and len(body) >= 1 and body[0] == 0:
                    self.stats["connackMs"] = round((time.monotonic() - sent) * 1000, 1)
                    break
                wait = min(2 * wait, RETRY_MAX_S)
            if self.stop_flag.is_set():
                return False
            self.ids = {}
            ok = True
            for i, topic in enumerate(self.topics):
                mid = self.next_id()
                req = sn_packet(SUBSCRIBE, b"\x00" + struct.pack(">H", mid) + topic.encode())
                wait = RETRY_S
                for _ in range(SUBSCRIBE_TRIES):
                    self.stats["subscribeTries"] += 1
                    self.send(req)
                    body = self.wait_for(SUBACK, wait, lambda b, mid=mid: len(b) >= 6 and struct.unpack(">H", b[3:5])[0] == mid)
                    if body is not None:
                        if body[5] == 0:
                            self.ids[struct.unpack(">H", body[1:3])[0]] = i
                        break
                    wait = min(2 * wait, RETRY_MAX_S)
                if len(self.ids) <= i:
                    ok = False
                    break
            if ok:
                if self.stats["setupMs"] is None:
                    self.stats["setupMs"] = round((time.monotonic() - t0) * 1000, 1)
                return True
            if self.stop_flag.is_set():
                return False
        return False

    def run(self):
        first = True
        while self.setup():
            if first:
                first = False
                self.ready_cb(dict(self.stats))
            next_ping = time.monotonic() + PING_S
            self.last_heard = time.monotonic()
            renew = False
            while not self.stop_flag.is_set():
                p = self.receive_one(min(1.0, max(0.0, next_ping - time.monotonic())))
                if p and p[0] == DISCONNECT:
                    renew = True
                    break
                if time.monotonic() >= next_ping:
                    self.stats["pings"] += 1
                    self.send(sn_packet(PINGREQ))
                    next_ping = time.monotonic() + PING_S
                if time.monotonic() - self.last_heard > 1.5 * KEEPALIVE_S:
                    renew = True
                    break
            if not renew:
                break
            self.stats["newSessions"] += 1
        if self.sock:
            self.sock.close()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", required=True, help="topic prefix pxhw/<name>/ and client id")
    ap.add_argument("--broker", default="192.168.1.7")
    ap.add_argument("--port", type=int, default=1883)
    a = ap.parse_args()
    prefix = f"pxhw/{a.name}/"

    state = {"topics": [], "qos": 0, "max": 0, "idx": [], "us": [], "stamp": [], "dropped": 0, "nostamp": 0}
    lock = threading.Lock()
    sn = {"session": None}  # the MQTT-SN session, while the recording is made over MQTT-SN

    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id=f"pxrecv-{a.name}-{socket.gethostname()}")

    def on_connect(c, _userdata, _flags, reason, _props):
        print(f"connected: {reason}", flush=True)
        c.subscribe([(prefix + "listen", 1), (prefix + "listen/dump", 1), (prefix + "tsync", 0)])
        if state["topics"] and sn["session"] is None:
            c.subscribe([(t, state["qos"]) for t in state["topics"]])

    def record(t, i, payload):
        """One command (pxrecv.py's bookkeeping); t is its arrival time."""
        m = STAMP.search(payload)
        with lock:
            if not m:
                state["nostamp"] += 1
            elif len(state["us"]) >= state["max"]:
                state["dropped"] += 1
            else:
                state["idx"].append(i)
                state["us"].append(t)
                state["stamp"].append(int(m.group(1)))

    def on_message(c, _userdata, msg):
        t = now_us()
        topic = msg.topic
        if sn["session"] is None:
            for i, sub in enumerate(state["topics"]):
                if mqtt.topic_matches_sub(sub, topic):
                    record(t, i, msg.payload)
                    return
        if topic == prefix + "tsync":
            c.publish(prefix + "tsync/r", msg.payload + b" " + str(t).encode(), qos=0)
        elif topic == prefix + "listen":
            listen(c, json.loads(msg.payload))
        elif topic == prefix + "listen/dump":
            dump(c)

    def ack(c, topics, qos, setup=None):
        body = {"topics": topics, "capacity": state["max"], "qos": qos}
        if setup is not None:
            body["sn"] = setup
        c.publish(prefix + "listen/ack", json.dumps(body), qos=1)

    def listen(c, req):
        topics = [str(t) for t in req.get("topics", [])][:64]
        qos = 1 if req.get("qos") == 1 else 0
        target = req.get("sn") if topics else None
        old = sn["session"]
        if target and old is not None and old.same(target["host"], target["port"], topics, target.get("call")):
            # The harness asks again while unanswered (same call): keep the session, forget the recording
            with lock:
                state.update(max=int(req.get("max", 20000)), idx=[], us=[], stamp=[], dropped=0, nostamp=0)
            if old.stats["setupMs"] is not None:
                ack(c, topics, qos, dict(old.stats))
            return
        if old is not None:
            old.stop()
            sn["session"] = None
        elif state["topics"]:
            c.unsubscribe(state["topics"])
        with lock:
            state.update(topics=topics, qos=qos, max=int(req.get("max", 20000)), idx=[], us=[], stamp=[], dropped=0,
                         nostamp=0)
        if target:
            sn["session"] = SnSession(target["host"], target["port"], f"pxsn-{a.name}", topics, record,
                                      lambda setup: ack(c, topics, qos, setup), target.get("call"))
            return
        if topics:
            c.subscribe([(t, qos) for t in topics])
        ack(c, topics, qos)

    def dump(c):
        with lock:
            n = len(state["us"])
            idx, us, stamp = list(state["idx"]), list(state["us"]), list(state["stamp"])
            dropped, nostamp = state["dropped"], state["nostamp"]
        base_us = us[0] if n else 0
        base_stamp = stamp[0] if n else 0
        head = f"H,{base_us},{base_stamp},{n},{dropped},{nostamp}\n"
        messages = 0
        body: list[str] = []
        size = 0

        def flush():
            nonlocal messages, body, size
            c.publish(prefix + "listen/data", f"#{messages}\n{head}" + "".join(body), qos=1)
            messages += 1
            body, size = [], 0

        for i in range(n):
            line = f"{idx[i]},{us[i] - base_us},{stamp[i] - base_stamp}\n"
            body.append(line)
            size += len(line)
            if size >= CHUNK:
                flush()
        if body or messages == 0:
            flush()
        c.publish(prefix + "listen/data", f"E,{messages}", qos=1)
        if sn["session"] is not None:
            c.publish(prefix + "listen/sn", json.dumps(sn["session"].stats), qos=1)

    client.on_connect = on_connect
    client.on_message = on_message
    client.reconnect_delay_set(1, 5)
    client.connect(a.broker, a.port, keepalive=30)
    client.loop_forever(retry_first_connection=True)


if __name__ == "__main__":
    main()
