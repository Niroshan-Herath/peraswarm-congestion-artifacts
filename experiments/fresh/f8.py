#!/usr/bin/env python3
"""F8: fq_codel at the laptop, and a transfer that does not pass the laptop, on the real Wi-Fi.

F6 (f6.py) found that behind its download from the laptop to opi21, marking the commands EF kept
them fresh, and none of the broker's mechanisms did. F8 asks two questions F6 leaves open:

  - Does fq_codel, which the emulation found as good as EF, work on the real Wi-Fi? Nothing here
    reaches the queues of the access point or of the laptop's Wi-Fi driver. So the laptop shapes
    its own Wi-Fi traffic below the Wi-Fi's rate, with fq_codel under the shaper, as SQM does on
    a home gateway. The download's queue then builds in that fq_codel, which serves the
    commands' sparse flows first.
  - What if the transfer does not come from the laptop? A transfer between two Pis never passes
    the laptop's queues. It meets the commands only at the access point and on the air. Shaping
    at the laptop cannot help there; EF can, if the access point serves it first.

F6's command stream and receivers (the two ESP32 robots and eight receivers on the Pis, 60 Hz,
QoS 0), under three settings:

  q0   unmarked, the laptop's queues as they are (F6's q0)
  ef   the broker's packets marked DSCP EF (F6's ef)
  fq   unmarked; WSL's Wi-Fi interface shaped by HTB to SHAPE_MBIT, with fq_codel under it
       (target 5 ms, interval 100 ms, a 1000-packet limit, no ECN: bottleneck.sh's settings for
       links over 4 Mbit/s)

each on three loads, five times, in a new random order per repeat:

  quiet   no transfer
  bulk    F6's download from the laptop to opi21 (iperf3)
  pibulk  a transfer from opi20 to opi21 (iperf3 on the Pis)

For every run, WSL's TCP builds one-segment packets (gso_max_segs 1 on the Wi-Fi interface and
in the broker's namespace, as bottleneck.sh does on the emulated link), so the shaper's queue
counts real packets. The interface's setting is restored at the end. Power saving and the devices'
other settings stay as they are. px1-mq is stopped during the runs, as in F6.

F8b (--exp f8b) takes F8's fq result apart, behind the download only. Under the shaper, the
download's TCP kept its data in its own socket (TCP small queues let a socket hold only about a
millisecond of its sending rate in the qdisc), and fq_codel dropped one to three packets a run.
So a FIFO under the same shaper may do as well; and fq_codel without the shaper should do
nothing, the queue then building beyond WSL, in Windows' Wi-Fi driver and the access point. Four
settings, two by two:

  q0      no shaper, the interface's own FIFOs (pfifo_fast)
  fqroot  no shaper, fq_codel (F8's settings) as the interface's root
  sfifo   the shaper, with a 1000-packet FIFO (pfifo) under it
  fq      the shaper, with fq_codel under it (F8's fq)

From F8b on, every run samples the backlog of the interface's root qdisc ten times a second
during the stream, and keeps the transfer's TCP (round-trip time, window, retransmissions) from
iperf3's 1 s intervals.

F8c (--exp f8c) asks whether the Pis' Wi-Fi power saving makes EF commands older on the quiet
network (F6, F8; the robots, whose power saving is off, show no such cost). QoS 0 and EF, each
with the Pis' power saving on (q0, ef) and off (psoff, efpsoff), on the quiet network. Power
saving is switched with iw at run time only (nothing saved; a reboot also restores it), read back
before every run, and set back as found at the end. --pi-ps auto switches it, which needs sudo
without a password for iw on each Pi (the Pis' sudo rules allow it); --pi-ps manual leaves it to the user and stops
at the first run whose setting does not match the Pis' state (run the matching settings with --only).

F8d (--exp f8d) asks where F8c's EF cost comes from. On the quiet network, EF made each Pi's
commands late at all of its receivers at once, at no robot, and mostly for 100-140 ms (twice or
three times that less often): a timer of about 100 ms on each Pi's link, not single TCP
connections. F8d keeps the broker's TCP statistics of every connection over the stream (ss in
its namespace: retransmissions, round trip), so that a hold with lost segments shows. It also
marks the commands with other classes, each of which WMM's usual mappings (the class's top three
bits, or RFC 8325's table) put in the same access category, while EF lands in video or voice by
mapping:

  q0   unmarked (best effort)
  ef   EF (46)
  cs1  CS1 (8): background
  cs4  CS4 (32): video
  cs6  CS6 (48): voice

From F8d on, the report also gives F8c's analysis of the late commands (report_holds) for any
quiet runs: how often a late command at a Pi came with late ones at its other receivers, at the
other Pis and at the robots, and how long the holds lasted.

F8e (--exp f8e) asks whether the voice category keeps EF's gains under load. In F8d, EF crossed
this access point's Wi-Fi as video, like CS4, and the Pis lost about 4% of the broker's segments
in it; CS6, which reached voice, cost nothing on the quiet network. F8e runs q0, ef and cs6 behind
the laptop's download and behind the Pis' transfer, five times; the report also compares cs6
with ef directly.

F9 (--exp f9) moves the Pis' receivers onto MQTT-SN over UDP (F3's transport, which the emulation
found helps where losses or the stream's own load hold TCP back), through EMQX's MQTT-SN gateway on
UDP port 1888 of this host; the broker runs with the gateway in every F9 run. The ESP32 robots stay
on MQTT over TCP: firmware 1.0.3 has no MQTT-SN. The Pis run pxrecv_sn.py (pxrecv.py with the
MQTT-SN option) in every F9 run and keep their MQTT connection for the measurement protocol. A
marking marks the broker's TCP packets (as in F8d) and the gateway's datagrams (UDP source port
1888) alike:

  q0   TCP, unmarked              sn     MQTT-SN, unmarked
  ef   TCP, EF (video here)       snef   MQTT-SN, EF
  cs6  TCP, CS6 (voice)           sncs6  MQTT-SN, CS6

On the quiet network q0, sn, ef and snef: whether EF's holds at the Pis (F8c, F8d) remain without
TCP, as frames held in the Pis' Wi-Fi, or turn into lost commands. Behind the laptop's download and
behind the Pis' transfer q0, sn, cs6, sncs6 and ef: whether MQTT-SN helps on the real Wi-Fi, alone
and with voice marking, and voice against video again (F8e), for the over-the-air capture that runs
alongside (sniff_capture.ps1, PXCAPTURE). Five repeats: 70 runs. The laptop must let inbound UDP
1888 in (Windows' firewall, which WSL's mirrored networking also applies). The report adds the
Pis' missed commands and how they came together (report_losses).

F10 (--exp f10) tests F9's account of EF's holds on the quiet network: the laptop sends each tick's
commands to the access point in the video category, and the access point's Block Ack to it sets a
NAV inside which the Pis may not answer the access point's RTS. With the laptop also wired to the
router, each run picks the way its commands leave WSL (set_path): over the laptop's Wi-Fi, as in
F9 (q0, ef), or over its Ethernet (q0wired, efwired), so that they reach the access point without
crossing the air and the laptop sets no such NAV. The devices still connect to the Wi-Fi address,
so what they send comes back over the air either way; only the commands' way out changes. Five
repeats of the four, in a random order per repeat. The report adds EF's ratio to q0 over the Wi-Fi
against over the Ethernet, paired by repeat (report_paths). The over-the-air capture alongside also
keeps CF-End frames (the sniffer's F10 build), which end a TXOP and its NAV early.

F12 (--exp f12) asks why, in F11, EF made the commands to opi14 and opi20 older still when the
sender turned Nagle's algorithm off. With the algorithm on (f6's publisher, paho, as in F6-F10) a
tick's commands leave in full segments every one or two ticks; with it off (TCP_NODELAY, as F11
and the back end in emulation) every tick's commands leave at once. On the quiet network q0 and ef
with the algorithm off, and q0-nagle and ef-nagle with it on, five times each, in a random order
per repeat, with the over-the-air capture (F10's build) alongside. The report adds EF's ratio to
q0 with the algorithm on and EF with it off against on (EXTRA_PAIRS).

F13 (--exp f13) runs every mechanism and marking of F6, F8, F8b, F8d, F8e, F9 and F12 again in one
experiment, ten times each, so that no comparison crosses experiments run hours apart, no setting
rests on five runs, and the sender is as in emulation (TCP_NODELAY, except in the -nagle settings).
Each repeat holds its 32 settings once, in a random order; 320 runs, about 9.5 hours. The broker
runs with its MQTT-SN gateway throughout, as in F9, and the over-the-air capture alongside. The
shaper's rate (12 Mbit/s) is some 60% of what the download reached without it, as in F8. sniff_split.py splits the
capture into one part per repeat.

F14 (--exp f14) does the same for F10 and F8c: unmarked and EF, out by the laptop's Wi-Fi and by its
Ethernet, and out by the Wi-Fi with the Pis' power saving off.

F16 (--exp f16) is q0 and ef on the quiet network with opi14 moved beside the laptop and the sniffer,
where it must hear the laptop's CF-Ends: whether a Pi misses them or ignores them.

F17 (--exp f17) runs F13's marked settings again under the other set of Block Ack agreements. After
it joins the Wi-Fi, a device accepts an agreement for only the first few traffic identifiers (TIDs)
the access point asks it about, the Pis for four and the robots for two, and declines the rest until
it joins again. Other traffic takes three of the Pis' places and one of the robots', so only one
priority class gets one: the first one used. In F13's first two repeats the Pis had an agreement for
EF (TID 5) and none for voice (TID 6); from the third on, after the devices had joined again, it was
the other way round, and what each class cost on the quiet network had changed places as well. F17
gives EF the place: q0, ef, newest-ef, cs4, cs6 and snef on the quiet network, q0, ef, cs6 and sncs6
under the two loads, ten times each. In F14, F16 and F17 two pings marked EF go to every device before
each run (first), so that a device that has joined again gives EF its place, whatever run comes next.
F17 also has ef-r2first on the quiet network, which publishes robot 2's command first in every tick
(lead) and robot 0's second: in F13 every class in which the laptop reserves the air made the commands of
robot 0, the first of each tick, older, and those of robot 2 not.

F18 (--exp f18) is F17's counterpart on the quiet network: voice (TID 6) has the place, as in F13's
last repeats, and the pings are marked CS6. Each of the two priority categories then has one TID with
an agreement and one without: video CS4 (TID 4) and EF (TID 5), voice CS6 (TID 6) and CS7 (TID 7).

    ~/pxenv/bin/python f8.py run [--exp f8|f8b|f8c|f8d|f8e|f9|f10|f12|f13|f14|f16|f17|f18] [--pi-ps auto|manual] [--repeats 5] [--secs 60] [--only fq-bulk,...] [--receivers esp0,esp2]
    ~/pxenv/bin/python f8.py report [<data dir>]
    ~/pxenv/bin/python f8.py compare <data dir A> <data dir B>   # each setting against q0 in A and in B (F10)
    ~/pxenv/bin/python f8.py resummarise <data dir>   # results.jsonl afresh from the runs (after a change to the summary)

--receivers runs with some receivers only (a check without the Pis). Data: $PXFRESH/<exp>
(default ~/pxfresh/f8): results.jsonl, runs/<run>/run.json. Stop after the running run: touch
$PXFRESH/<exp>/STOP.
"""
import argparse
import json
import os
import random
import signal
import socket
import subprocess
import threading
import time
from collections import defaultdict
from pathlib import Path

import f6
from f6 import BG_PI, ESP32, OLD_MQ, PI_DIR, Broker, Bus, Poller, log, now_us, sh, ssh

DATA = Path(os.environ.get("PXFRESH", str(Path.home() / "pxfresh"))) / "f8"
f6.DATA = DATA  # the broker's API key file stays with this data
SHAPE_MBIT = 20  # under the 24-34 Mbit/s F6's download reached, so that the shaper is the bottleneck
PIBULK = ("opi20", "opi21", "192.168.1.21")  # the Pis' transfer: sender, receiver (ssh aliases), receiver's address
# ef: True marks the broker's packets EF (f6's Broker); a class name ("CS4") marks them with that class
# queue: what Shaper.on() puts at the root of the Wi-Fi interface (None: its own queues)
# pi_ps: the Pis' Wi-Fi power saving, set only in experiments that control it (f8c)
CONDS = {"q0": dict(qos=0, ef=False, queue=None, pi_ps="on"),
         # F6's settings of the broker (f6.CONDS and f6.ZONES), for the experiment that runs them all (F13)
         "q1": dict(qos=1, ef=False, queue=None),
         "newest": dict(qos=1, ef=False, queue=None, zone="newest"),
         "expire": dict(qos=1, ef=False, queue=None, zone="expire"),
         "newest-ef": dict(qos=1, ef=True, queue=None, zone="newest"),
         "ef": dict(qos=0, ef=True, queue=None, pi_ps="on"),
         # lead: the robot (its number in the list) whose command is published first in every tick
         "ef-r2first": dict(qos=0, ef=True, queue=None, lead=1),
         "psoff": dict(qos=0, ef=False, queue=None, pi_ps="off"),
         "efpsoff": dict(qos=0, ef=True, queue=None, pi_ps="off"),
         "cs1": dict(qos=0, ef="CS1", queue=None),
         "cs4": dict(qos=0, ef="CS4", queue=None),
         "cs6": dict(qos=0, ef="CS6", queue=None),
         "cs7": dict(qos=0, ef="CS7", queue=None),
         # sn: the Pis' receivers take the commands over MQTT-SN (F9)
         "sn": dict(qos=0, ef=False, queue=None, sn=True),
         "snef": dict(qos=0, ef=True, queue=None, sn=True),
         "sncs6": dict(qos=0, ef="CS6", queue=None, sn=True),
         # wired: the commands leave the laptop by its Ethernet, not its Wi-Fi (F10, whose other settings
         # take the Wi-Fi)
         "q0wired": dict(qos=0, ef=False, queue=None, path="wired"),
         "efwired": dict(qos=0, ef=True, queue=None, path="wired"),
         # nagle: the publisher keeps Nagle's algorithm on in experiments that turn it off (F12)
         "q0-nagle": dict(qos=0, ef=False, queue=None, nagle=True),
         "ef-nagle": dict(qos=0, ef=True, queue=None, nagle=True),
         "fqroot": dict(qos=0, ef=False, queue="fq_codel"),
         "sfifo": dict(qos=0, ef=False, queue="htb+pfifo"),
         "fq": dict(qos=0, ef=False, queue="htb+fq_codel")}
LOADS = ("quiet", "bulk", "pibulk")
EXPERIMENTS = {"f8": dict(conds=("q0", "ef", "fq"), loads=LOADS, seed=20261227),
               "f8b": dict(conds=("q0", "fqroot", "sfifo", "fq"), loads=("bulk",), seed=20261228),
               "f8c": dict(conds=("q0", "ef", "psoff", "efpsoff"), loads=("quiet",), seed=20261229, pi_ps=True),
               "f8d": dict(conds=("q0", "ef", "cs1", "cs4", "cs6"), loads=("quiet",), seed=20261230),
               "f8e": dict(conds=("q0", "ef", "cs6"), loads=("bulk", "pibulk"), seed=20261231),
               # cells: the (setting, load) pairs run, where not every setting runs on every load
               "f9": dict(cells=[(c, "quiet") for c in ("q0", "sn", "ef", "snef")]
                          + [(c, ld) for ld in ("bulk", "pibulk") for c in ("q0", "sn", "cs6", "sncs6", "ef")],
                          seed=20261232, gateway=True),
               # paths: every run sets the commands' way out of WSL, the Wi-Fi unless its setting says otherwise
               "f10": dict(conds=("q0", "ef", "q0wired", "efwired"), loads=("quiet",), seed=20261233, paths="wifi"),
               # nodelay: TCP_NODELAY on the publisher's socket, except in the settings marked nagle
               "f12": dict(conds=("q0", "ef", "q0-nagle", "ef-nagle"), loads=("quiet",), seed=20261234, nodelay=True),
               # F13: every mechanism, marking and load in one experiment, with the sender as in emulation.
               # shape: the shaper's rate (Mbit/s), under the download's on the day
               "f13": dict(cells=[(c, "quiet") for c in ("q0", "q1", "newest", "expire", "ef", "newest-ef", "fq", "cs1",
                                                         "cs4", "cs6", "sn", "snef", "q0-nagle", "ef-nagle")]
                           + [(c, "bulk") for c in ("q0", "q1", "newest", "expire", "ef", "newest-ef", "fqroot", "sfifo",
                                                    "fq", "cs6", "sn", "sncs6")]
                           + [(c, "pibulk") for c in ("q0", "ef", "fq", "cs6", "sn", "sncs6")],
                           seed=20261235, gateway=True, nodelay=True, shape=12),
               # F14: F10's paths and F8c's power saving in one experiment, with the sender as in emulation
               "f14": dict(conds=("q0", "ef", "q0wired", "efwired", "psoff", "efpsoff"), loads=("quiet",), seed=20261236,
                           paths="wifi", pi_ps=True, nodelay=True, first="EF"),
               # F16: opi14 beside the laptop (moved by hand); otherwise F12's q0 and ef
               "f16": dict(conds=("q0", "ef"), loads=("quiet",), seed=20261238, nodelay=True, first="EF"),
               # F17: F13's marked settings with the Pis' agreement for EF. first: the class every device is sent
               # before each run, so that it takes the place left if the device has joined the Wi-Fi again
               "f17": dict(cells=[(c, "quiet") for c in ("q0", "ef", "ef-r2first", "newest-ef", "cs4", "cs6", "snef")]
                           + [(c, ld) for ld in ("bulk", "pibulk") for c in ("q0", "ef", "cs6", "sncs6")],
                           seed=20261239, gateway=True, nodelay=True, first="EF"),
               # F18: the place for voice; each priority category has a TID with an agreement and one without
               "f18": dict(conds=("q0", "ef", "cs4", "cs6", "cs7"), loads=("quiet",), seed=20261240, gateway=True,
                           nodelay=True, first="CS6")}
# Each pair (setting, control) also gets its own paired comparison in the report
EXTRA_PAIRS = (("sfifo", "fq"), ("efpsoff", "psoff"), ("cs6", "ef"), ("snef", "ef"), ("sncs6", "cs6"),
               ("efwired", "q0wired"), ("ef-nagle", "q0-nagle"), ("ef", "ef-nagle"), ("ef-r2first", "ef"))
GATEWAY = False  # the broker runs with its MQTT-SN gateway (set by run() for experiments with gateway)
PATHS = None  # the path of settings that give none, in experiments that set paths (set by run())
NODELAY = False  # TCP_NODELAY on the publisher's socket (set by run() for experiments with nodelay)
FIRST = None  # the class sent to every device before each run (set by run() for experiments with first)
DSCP = {"EF": 46, "CS1": 8, "CS4": 32, "CS6": 48}
RECV_SN = f"/home/orangepi/{PI_DIR}/pxrecv_sn.py"
RECV_SN_PATTERN = "[p]ython3 " + RECV_SN  # matches the receivers, not the shell that runs pkill
IW = "/usr/sbin/iw"
FQ_CODEL = ("fq_codel", "limit", "1000", "target", "5ms", "interval", "100ms", "quantum", "1514", "noecn")
GROUPS = {"robot 0": lambda v: v["device"] == "esp0",
          "robot 2": lambda v: v["device"] == "esp2",
          "opi14": lambda v: v["device"] == "opi14",
          "opi20": lambda v: v["device"] == "opi20",
          "opi21": lambda v: v["device"] == "opi21"}


def use_data(name):
    """The experiment's data, $PXFRESH/<name>; the broker's API key file goes with it."""
    global DATA
    DATA = Path(os.environ.get("PXFRESH", str(Path.home() / "pxfresh"))) / name
    f6.DATA = DATA


def pi_iw(host, command, check=True, times=3) -> str:
    """A command on a Pi between two runs, tried again when no connection comes about: over the Wi-Fi one can
    time out."""
    for n in range(1, times + 1):
        try:
            text = ssh(host, command, timeout=15, check=check)
            if check or text.strip() or n == times:
                return text
        except Exception as e:  # noqa: BLE001
            if n == times:
                raise
            log(f"{host}: {str(e)[-60:]}; again")
        time.sleep(2)


def pi_ps_get() -> dict:
    """Each Pi's Wi-Fi power saving as iw reports it, "on" or "off" (None if unreadable)."""
    out = {}
    for host in f6.PIS:
        text = pi_iw(host, f"{IW} dev wlan0 get power_save", check=False)
        out[host] = text.split(":", 1)[1].strip() if ":" in text else None
    return out


def pi_ps_can_set(now: dict) -> list:
    """The Pis where iw's power-saving switch runs: sudo without a password, and a driver that
    takes it. Each Pi is set to the state it is in (now), so nothing changes."""
    ok = []
    for host in f6.PIS:
        if now.get(host) in ("on", "off") and ssh(
                host, f"sudo -n {IW} dev wlan0 set power_save {now[host]} && echo yes", timeout=15,
                check=False).strip().endswith("yes"):
            ok.append(host)
    return ok


def pi_ps_set(state):
    """Turns the Pis' Wi-Fi power saving on or off: iw, at run time only, nothing saved. state is
    "on"/"off" for all Pis, or a dict per Pi."""
    for host in f6.PIS:
        s = state[host] if isinstance(state, dict) else state
        if s in ("on", "off"):
            pi_iw(host, f"sudo -n {IW} dev wlan0 set power_save {s}")


def egress_dev() -> str:
    """WSL's interface to the Wi-Fi (eth1 with mirrored networking)."""
    f = sh("ip", "route", "get", BG_PI[1]).split()
    return f[f.index("dev") + 1]


def gso_max_segs(dev, pid=None) -> int:
    cmd = ["ip", "-d", "link", "show", "dev", dev]
    f = (sh(*cmd) if pid is None else sh("nsenter", "-t", pid, "-n", *cmd)).split()
    return int(f[f.index("gso_max_segs") + 1])


def set_gso_max_segs(dev, n, pid=None):
    cmd = ["ip", "link", "set", "dev", dev, "gso_max_segs", str(n)]
    sh(*cmd) if pid is None else sh("nsenter", "-t", pid, "-n", *cmd)


class Shaper:
    """The queue under test, at the root of the Wi-Fi interface's queues: HTB at SHAPE_MBIT with
    fq_codel (htb+fq_codel) or a FIFO (htb+pfifo) under it, or fq_codel alone (fq_codel). The
    queue under test has handle 10:."""

    def __init__(self, dev):
        self.dev = dev
        # The interface's own queues: mq with one child per hardware queue. Their kind (pfifo_fast in
        # WSL, created before the system's default_qdisc, fq_codel, is set) is put back by off()
        self.child = next((q["kind"] for q in self.queues() if q.get("parent", "").startswith(":")), None)

    def queues(self) -> list:
        return json.loads(sh("tc", "-j", "qdisc", "show", "dev", self.dev))

    def on(self, queue="htb+fq_codel"):
        self.off()
        if queue == "fq_codel":
            sh("tc", "qdisc", "add", "dev", self.dev, "root", "handle", "10:", *FQ_CODEL)
            return
        sh("tc", "qdisc", "add", "dev", self.dev, "root", "handle", "1:", "htb", "default", "1")
        sh("tc", "class", "add", "dev", self.dev, "parent", "1:", "classid", "1:1", "htb", "rate", f"{SHAPE_MBIT}mbit",
           "ceil", f"{SHAPE_MBIT}mbit", "quantum", "1514")
        leaf = {"htb+fq_codel": FQ_CODEL, "htb+pfifo": ("pfifo", "limit", "1000")}[queue]
        sh("tc", "qdisc", "add", "dev", self.dev, "parent", "1:1", "handle", "10:", *leaf)

    def off(self):
        """Back to the interface's own queues. Deleting the root makes the kernel attach mq again, with
        children of the system's default kind, so that default is set for the moment to the kind
        found at the start. (The default root itself, handle 0:, cannot be deleted; it is replaced
        first when only its children differ.)"""
        qs = self.queues()
        default_root = any(q.get("root") and q.get("kind") == "mq" and q.get("handle") == "0:" for q in qs)
        kids = {q["kind"] for q in qs if q.get("parent", "").startswith(":")}
        if default_root and (not self.child or kids <= {self.child}):
            return
        dq = sh("sysctl", "-n", "net.core.default_qdisc").strip()
        try:
            if self.child:
                sh("sysctl", "-qw", f"net.core.default_qdisc={self.child}")
            if default_root:
                sh("tc", "qdisc", "replace", "dev", self.dev, "root", "handle", "1:", "pfifo")
            sh("tc", "qdisc", "del", "dev", self.dev, "root", check=False)
        finally:
            sh("sysctl", "-qw", f"net.core.default_qdisc={dq}")

    def stats(self) -> list:
        try:
            return json.loads(sh("tc", "-s", "-j", "qdisc", "show", "dev", self.dev))
        except Exception as e:  # noqa: BLE001
            return [{"error": str(e)[:200]}]


def qdisc_delta(before, after, stream_us=None) -> dict:
    """What the queue under test (handle 10:) did during the stream: bytes and packets sent and
    dropped, the flows fq_codel counted as new, its backlog at the end, and its sending rate (frames,
    in Mbit/s) over the stream."""
    def find(stats):
        return next((q for q in stats if q.get("handle") == "10:"), None)
    a, b = find(before), find(after)
    if not a or not b:
        return {}
    out = {"kind": b.get("kind"), **{k: b.get(k, 0) - a.get(k, 0) for k in ("bytes", "packets", "drops", "overlimits")}}
    out["newFlows"] = b.get("new_flow_count", 0) - a.get("new_flow_count", 0)
    out["dropOverlimit"] = b.get("drop_overlimit", 0) - a.get("drop_overlimit", 0)
    out["backlogBytesEnd"] = b.get("backlog", 0)
    if stream_us:
        out["mbps"] = round(out["bytes"] * 8 / stream_us, 2)
    return out


class QSampler:
    """The backlog of the Wi-Fi interface's root qdisc (bytes, packets), ten times a second. mq, the
    interface's own root, reports the sum of its children."""

    def __init__(self, dev):
        self.dev, self.rows = dev, []
        self.stop_flag = threading.Event()
        self.thread = threading.Thread(target=self.loop, daemon=True)

    def loop(self):
        while not self.stop_flag.is_set():
            t = now_us()
            try:
                root = next(q for q in json.loads(sh("tc", "-s", "-j", "qdisc", "show", "dev", self.dev)) if q.get("root"))
                self.rows.append([t, root.get("backlog", 0), root.get("qlen", 0)])
            except Exception:  # noqa: BLE001
                pass
            self.stop_flag.wait(max(0.0, 0.1 - (now_us() - t) / 1e6))

    def start(self):
        self.thread.start()
        return self

    def stop(self):
        self.stop_flag.set()
        if self.thread.is_alive():
            self.thread.join()
        return self.rows


def backlog_summary(samples) -> dict:
    """The root qdisc's backlog over the stream: mean, 99th percentile and largest, in bytes, and
    the mean and largest in packets."""
    if not samples:
        return {}
    b = sorted(s[1] for s in samples)
    p = [s[2] for s in samples]
    return {"n": len(b), "meanB": round(sum(b) / len(b)), "p99B": b[min(len(b) - 1, int(0.99 * len(b)))],
            "maxB": b[-1], "meanP": round(sum(p) / len(p), 1), "maxP": max(p)}


def tcp_stats(run_dir: Path) -> dict:
    """The transfer's TCP, as its sender saw it in iperf3's 1 s intervals: the mean smoothed
    round-trip time, the mean window and the retransmissions."""
    try:
        ivs = json.loads((run_dir / "iperf3.json").read_text())["intervals"]
    except Exception:  # noqa: BLE001
        return {}
    ss = [s for i in ivs for s in i.get("streams", []) if "rtt" in s]
    if not ss:
        return {}
    return {"rttMs": round(sum(s["rtt"] for s in ss) / len(ss) / 1000, 1),  # iperf3 gives microseconds
            "cwndKB": round(sum(s.get("snd_cwnd", 0) for s in ss) / len(ss) / 1000),
            "retrans": sum(s.get("retransmits", 0) for s in ss)}


def mark(broker: Broker, dscp_class: str) -> str:
    """Marks the broker's packets on the receivers' listener with a DSCP class, as f6's Broker marks
    EF (in its own namespace, so that the mark survives the port mapping); returns the rule."""
    broker.netns("iptables", "-t", "mangle", "-A", "POSTROUTING", "-p", "tcp", "--sport", str(f6.HW_PORT),
                 "-j", "DSCP", "--set-dscp-class", dscp_class)
    return next((x for x in broker.netns("iptables", "-t", "mangle", "-S", "POSTROUTING").splitlines() if "DSCP" in x), "")


def mark_udp(broker: Broker, dscp_class: str) -> str:
    """Marks the MQTT-SN gateway's datagrams (UDP source port SN_PORT) with a DSCP class, in the
    broker's namespace (F9); returns the rule."""
    broker.netns("iptables", "-t", "mangle", "-A", "POSTROUTING", "-p", "udp", "--sport", str(f6.SN_PORT),
                 "-j", "DSCP", "--set-dscp-class", dscp_class)
    return next((x for x in broker.netns("iptables", "-t", "mangle", "-S", "POSTROUTING").splitlines()
                 if "DSCP" in x and "-p udp" in x), "")


def marked_udp(broker: Broker):
    """(packets, bytes) the UDP rule has marked so far, or None without it."""
    for line in broker.netns("iptables", "-t", "mangle", "-L", "POSTROUTING", "-v", "-n", "-x").splitlines():
        f = line.split()
        if "DSCP" in line and len(f) > 3 and f[3] in ("udp", "17"):
            return int(f[0]), int(f[1])
    return None


GW_FIELDS = ("clientid", "connected", "subscriptions_cnt", "send_msg", "send_pkt", "send_oct", "recv_pkt",
             "mqueue_len", "mqueue_dropped", "send_msg.dropped", "send_msg.dropped.queue_full", "ip_address", "port")


def gateway_clients(broker: Broker) -> list:
    """The MQTT-SN gateway's sessions (EMQX's API), with their counters."""
    try:
        return [{k: c.get(k) for k in GW_FIELDS} for c in broker.get("/gateways/mqttsn/clients?limit=1000")["data"]]
    except Exception as e:  # noqa: BLE001
        return [{"error": str(e)[:200]}]


def udp_counters(broker: Broker) -> dict:
    """The UDP counters of the broker's namespace (/proc/net/snmp): datagrams in and out, errors."""
    try:
        rows = [x.split() for x in broker.netns("cat", "/proc/net/snmp").splitlines() if x.startswith("Udp:")]
        return {k: int(v) for k, v in zip(rows[0][1:], rows[1][1:])}
    except Exception:  # noqa: BLE001
        return {}


class SnBus(Bus):
    """f6's Bus for F9: a listen request can send a Pi's receiver to the MQTT-SN gateway, and the
    receivers' MQTT-SN counters come back after each dump (pxrecv_sn.py's <prefix>/listen/sn)."""

    def __init__(self, host, nodelay=False):
        self.sn_stats = {}
        super().__init__(host, nodelay=nodelay)

    def on_connect(self, c, *a):
        super().on_connect(c, *a)
        c.subscribe([("pxhw/+/listen/sn", 1)])

    def on_message(self, c, u, msg):
        if msg.topic.startswith("pxhw/") and msg.topic.endswith("/listen/sn"):
            with self.lock:
                self.sn_stats[msg.topic[len("pxhw/"):-len("/listen/sn")]] = json.loads(msg.payload)
            return
        super().on_message(c, u, msg)

    def listen(self, plan: dict, qos: int, sn=(), timeout=30.0):
        """f6's Bus.listen; the receivers in sn take their topics through the MQTT-SN gateway, and ack
        once subscribed there."""
        with self.lock:
            self.acks.clear()
        call = time.time_ns()  # this call's id: a resend keeps a receiver's session, a new call starts one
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
                if n in sn and plan[n]:
                    body["sn"] = {"host": f6.HOST_IP, "port": f6.SN_PORT, "call": call}
                self.c.publish(f6.BY_NAME[n]["prefix"] + "listen", json.dumps(body), qos=0)
            wait_until = time.monotonic() + 3
            while time.monotonic() < wait_until:
                with self.lock:
                    if all(n in self.acks for n in plan):
                        break
                time.sleep(0.1)

    def wait_sn_stats(self, names, timeout=5.0) -> dict:
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            with self.lock:
                if all(n in self.sn_stats for n in names):
                    break
            time.sleep(0.2)
        with self.lock:
            return {n: self.sn_stats.get(n) for n in names}


def sn_receivers_start():
    """f6.pi_receivers_start with pxrecv_sn.py (F9), copied to ~/pxfresh on each Pi and started there."""
    src = Path(__file__).resolve().parent / "pxrecv_sn.py"
    for host in f6.PIS:
        names = " ".join(r["name"] for r in f6.RECEIVERS if r.get("host") == host)
        if not names:
            continue
        ssh(host, f"mkdir -p ~/{PI_DIR} && {{ [ -d ~/{PI_DIR}/lib ] || cp -r ~/pxhw/lib ~/{PI_DIR}/lib; }}")
        sh("scp", "-q", "-o", "BatchMode=yes", str(src), f"{host}:{PI_DIR}/pxrecv_sn.py", timeout=60)
        # $HOME stays unexpanded here, or pkill's pattern would match this very command's shell
        ssh(host, f"pkill -f '{f6.RECV_PATTERN}'; pkill -f '{RECV_SN_PATTERN}'; sleep 0.5; for n in {names}; do "
                  f"PYTHONPATH=$HOME/{PI_DIR}/lib nohup python3 $HOME/{PI_DIR}/pxrecv_sn.py --name $n --broker "
                  f"{f6.HOST_IP} --port {f6.HOST_PORT} > $HOME/{PI_DIR}/recvsn-$n.log 2>&1 < /dev/null & done; sleep 2")
        running = ssh(host, f"pgrep -fc '{RECV_SN_PATTERN}'", check=False).strip()
        log(f"{host}: {running} receivers running (pxrecv_sn.py)")


def sn_receivers_stop():
    for host in f6.PIS:
        try:
            ssh(host, f"pkill -f '{RECV_SN_PATTERN}'", check=False)
        except Exception as e:  # noqa: BLE001
            log(f"{host}: could not stop the receivers: {e}")


CAPTURE = os.environ.get("PXCAPTURE", "")  # host:port of sniff_capture.ps1's markers, while a capture runs
DEVICE_ADDRS = {"opi14": "192.168.1.14", "opi20": "192.168.1.20", "opi21": "192.168.1.21",
                "esp0": "192.168.1.22", "esp2": "192.168.1.23"}
PATH_TABLE = PATH_PRIO = "100"  # F10: the routing table, and its rule, that pick the commands' way out of WSL
PATH_DEVS = {}  # F10: path -> WSL's interface (wifi: the one with f6.HOST_IP; wired: the other one on its /24)


def routes_now() -> dict:
    """WSL's route to each device (interface and source address), as a run found it."""
    out = {}
    for name, addr in DEVICE_ADDRS.items():
        try:
            f = sh("ip", "route", "get", addr).split()
            out[name] = {"dev": f[f.index("dev") + 1], "src": f[f.index("src") + 1] if "src" in f else None}
        except Exception as e:  # noqa: BLE001
            out[name] = {"error": str(e)[:100]}
    return out


def lan_net() -> str:
    return f6.HOST_IP.rsplit(".", 1)[0] + ".0/24"


def lan_devs() -> dict:
    """WSL's interfaces (mirrored networking) on the laptop's Wi-Fi, the one holding f6.HOST_IP, and
    on its Ethernet, the other one on the same /24."""
    prefix = f6.HOST_IP.rsplit(".", 1)[0] + "."
    devs = {}
    for line in sh("ip", "-4", "-o", "addr").splitlines():
        f = line.split()
        addr = f[3].split("/")[0]
        if addr == f6.HOST_IP:
            devs["wifi"] = f[1]
        elif addr.startswith(prefix):
            devs["wired"] = f[1]
    return devs


def set_path(path):
    """F10: every packet from WSL to the laptop's subnet leaves by its Wi-Fi or by its Ethernet. A rule
    sends the subnet to a table of its own, whose one route picks the interface: WSL's mirrored
    networking keeps the main table in step with Windows' (where the Ethernet comes first) and
    removed host routes put there, but leaves this table alone. Packets from the Wi-Fi address leave
    by either interface (checked on the adapters' counters, 25 December 2026). Only connections that
    the devices opened work on the cable's path: what WSL itself opens to a device there (ssh, pings)
    gets no answer (27 December 2026), so all of that goes over the Wi-Fi's, before the path is set."""
    sh("ip", "route", "replace", lan_net(), "dev", PATH_DEVS[path], "src", f6.HOST_IP, "table", PATH_TABLE)
    if f"lookup {PATH_TABLE}" not in sh("ip", "rule", "show"):
        sh("ip", "rule", "add", "to", lan_net(), "lookup", PATH_TABLE, "priority", PATH_PRIO)


def path_dev():
    """The interface the path's table uses now, or None if its rule or route is gone."""
    if f"lookup {PATH_TABLE}" not in sh("ip", "rule", "show"):
        return None
    f = sh("ip", "route", "show", "table", PATH_TABLE).split()
    return f[f.index("dev") + 1] if "dev" in f else None


def clear_path():
    sh("ip", "rule", "del", "priority", PATH_PRIO, check=False)
    sh("ip", "route", "flush", "table", PATH_TABLE, check=False)


class PathGuard:
    """Checks four times a second during a run that its path holds, puts it back if not, and keeps
    the times (WSL cleared the table once, in the minute after the cable went in)."""

    def __init__(self, path):
        self.path, self.fixes, self.halt = path, [], threading.Event()
        self.thread = threading.Thread(target=self.loop, daemon=True)

    def start(self):
        self.thread.start()
        return self

    def loop(self):
        while not self.halt.wait(0.25):
            try:
                if path_dev() != PATH_DEVS[self.path]:
                    self.fixes.append(now_us())
                    set_path(self.path)
            except Exception:  # noqa: BLE001
                pass

    def stop(self) -> list:
        self.halt.set()
        self.thread.join(5)
        return self.fixes


def capture_mark(text: str):
    """A marker in the over-the-air capture (sniff_capture.ps1), if one runs; best effort."""
    if not CAPTURE:
        return
    host, port = CAPTURE.rsplit(":", 1)
    try:
        with socket.create_connection((host, int(port)), timeout=0.3) as s:
            s.sendall((text + "\n").encode())
    except OSError:
        pass


SS_KEYS = ("retrans", "bytes_retrans", "data_segs_out", "segs_out", "lost", "reord_seen", "dsack_dups", "rtt",
           "minrtt", "rto")
TCP_COUNTERS = ("retrans", "bytes_retrans", "data_segs_out", "segs_out", "dsack_dups", "reord_seen")


def broker_tcp(broker: Broker) -> dict:
    """The broker's TCP connections on the receivers' listener, from ss in its namespace: peer
    "address:port" -> retrans (the total), bytes_retrans, data_segs_out, segs_out, lost (now),
    reord_seen, dsack_dups, rtt (smoothed, ms), minrtt (ms), rto (ms)."""
    out, peer = {}, None
    for line in broker.netns("ss", "-tinH", "state", "established", "sport", "=", f":{f6.HW_PORT}").splitlines():
        if not line.strip():
            continue
        if not line[0].isspace():  # Recv-Q Send-Q Local Peer
            f = line.split()
            peer = f[-1] if len(f) >= 4 else None
            continue
        if peer is None:
            continue
        v = {}
        for tok in line.split():
            k, sep, x = tok.partition(":")
            if not sep or k not in SS_KEYS:
                continue
            x = x.split("/")[-1] if k == "retrans" else x.split("/")[0]  # retrans: now/total; rtt: mean/variance
            try:
                v[k] = float(x)
            except ValueError:
                pass
        out[peer] = v
        peer = None
    return out


def tcp_delta(pre: dict, post: dict, peers: dict) -> dict:
    """Receiver -> its connection over the stream: the counters' increase, and the round trip and
    the segments counted lost at its end. peers: "address:port" -> receiver."""
    out = {}
    for key, name in peers.items():
        a, b = pre.get(key), post.get(key)
        if b is None:
            out[name] = {"missing": True}
            continue
        d = {k: b.get(k, 0) - (a or {}).get(k, 0) for k in TCP_COUNTERS}
        d.update(rttMs=b.get("rtt"), minRttMs=b.get("minrtt"), rtoMs=b.get("rto"), lost=b.get("lost", 0),
                 reconnected=a is None)
        out[name] = d
    return out


def tcp_by_device(r) -> dict:
    """Device -> its connections over the stream: how many, the segments retransmitted, the data
    segments sent, their ratio, and the mean round trip at the end."""
    acc = defaultdict(lambda: {"conns": 0, "retrans": 0, "dataSegsOut": 0, "rtt": []})
    for name, d in (r.get("tcp") or {}).items():
        if d.get("missing"):
            continue
        o = acc[r["receivers"][name]["device"]]
        o["conns"] += 1
        o["retrans"] += d["retrans"]
        o["dataSegsOut"] += d["data_segs_out"]
        if d.get("rttMs") is not None:
            o["rtt"].append(d["rttMs"])
    return {dev: {"conns": o["conns"], "retrans": o["retrans"], "dataSegsOut": o["dataSegsOut"],
                  "retransShare": round(o["retrans"] / o["dataSegsOut"], 6) if o["dataSegsOut"] else None,
                  "rttMs": round(sum(o["rtt"]) / len(o["rtt"]), 1) if o["rtt"] else None} for dev, o in acc.items()}


class PiBulk:
    """iperf3 from one Pi to another; its JSON (with the 1 s intervals) is fetched at the stop."""

    def __init__(self, run_dir: Path):
        self.run_dir, self.started = run_dir, False
        self.out = f"$HOME/{PI_DIR}/iperf3-f8.json"

    def start(self):
        src, dst, dst_ip = PIBULK
        if not ssh(src, "command -v iperf3", check=False).strip():
            raise RuntimeError(f"no iperf3 on {src}")
        ssh(dst, "pkill -x iperf3; nohup iperf3 -s -1 >/dev/null 2>&1 & sleep 0.5")
        ssh(src, f"pkill -x iperf3; mkdir -p $HOME/{PI_DIR}; nohup iperf3 -c {dst_ip} -t 300 -J -i 1 > {self.out} "
                 f"2>/dev/null < /dev/null & sleep 0.3")
        self.started = True

    def stop(self):
        if not self.started:
            return
        src, dst, _ = PIBULK
        ssh(src, "pkill -INT -x iperf3; for i in 1 2 3 4 5 6 7 8 9 10; do pgrep -x iperf3 >/dev/null || break; sleep 0.5; "
                 "done; pkill -x iperf3", check=False)  # on SIGINT iperf3 writes its JSON
        (self.run_dir / "iperf3.json").write_text(ssh(src, f"cat {self.out}", check=False))
        ssh(dst, "pkill -x iperf3", check=False)
        self.started = False

    def mbps(self):
        try:
            bps = [i["sum"]["bits_per_second"] for i in json.loads((self.run_dir / "iperf3.json").read_text())["intervals"]]
            return round(sum(bps) / len(bps) / 1e6, 2) if bps else None
        except Exception:  # noqa: BLE001
            return None


def send_first(ips) -> list:
    """Two pings marked with the class FIRST to every device; the addresses that did not answer."""
    return [ip for ip in ips if " 0% packet loss" not in
            sh("ping", "-c", "2", "-i", "0.2", "-W", "1", "-Q", str(DSCP[FIRST] << 2), ip, check=False)]


def run_one(broker: Broker, shaper: Shaper, cond_name: str, load: str, rep: int, secs: float, pi_ps=None):
    """F6's run (f6.run_one), with the shaper, the Pis' transfer and one-segment packets. pi_ps:
    the Pis' power saving as read before the run, kept with it."""
    cond = CONDS[cond_name]
    nodelay = NODELAY and not cond.get("nagle", False)
    rid = f6.run_id(cond_name, load, rep)
    run_dir = DATA / "runs" / rid
    run_dir.mkdir(parents=True, exist_ok=True)
    path = cond.get("path", PATHS) if PATHS else None
    with_pis = any(r["kind"] == "pi" for r in f6.RECEIVERS)
    wifi = None
    if path:
        if with_pis:  # over ssh, so before the path is set
            set_path("wifi")
            wifi = f6.wifi_state()
        set_path(path)
        shaper = Shaper(PATH_DEVS[path])  # its statistics and samples then come from the path's interface
    guard = None
    shaper.off()
    broker.up(cond.get("zone"), cond["ef"] is True, gateway=GATEWAY)
    mark_rule = mark(broker, cond["ef"]) if isinstance(cond["ef"], str) else None
    # With the gateway, a marking marks its datagrams as well (after the TCP rule, which marked() reads)
    udp_rule = mark_udp(broker, "EF" if cond["ef"] is True else cond["ef"]) if GATEWAY and cond["ef"] else None
    set_gso_max_segs("eth0", 1, broker.pid)
    names = [r["name"] for r in f6.RECEIVERS]
    sn_names = [r["name"] for r in f6.RECEIVERS if r["kind"] == "pi"] if cond.get("sn") else []
    bus = bulk = sampler = None
    gw0 = gw1 = udp0 = udp1 = mudp0 = mudp1 = None
    sn_stats = {}
    try:
        if cond["queue"]:
            shaper.on(cond["queue"])
        cids = broker.wait_receivers(names)
        by_cid = {c["clientid"]: c for c in broker.clients()}
        sessions = {n: {k: by_cid.get(cid, {}).get(k) for k in f6.SESSION_FIELDS} for n, cid in cids.items()}
        peers = {f"{by_cid[cid]['ip_address']}:{by_cid[cid]['port']}": n for n, cid in cids.items()
                 if cid in by_cid and by_cid[cid].get("ip_address")}
        bus = (SnBus if GATEWAY else Bus)(broker.ip, nodelay=nodelay)
        order = list(f6.BY_NAME)  # robot k's commands go to receiver k of the full list, as in F6
        plan = {r["name"]: f6.TOPICS[order.index(r["name"])] for r in f6.RECEIVERS}
        acks = bus.listen(plan, cond["qos"], sn=sn_names) if GATEWAY else bus.listen(plan, cond["qos"])
        if wifi is None:
            wifi = f6.wifi_state() if with_pis else {}
        route = routes_now()
        if path:
            guard = PathGuard(path).start()
        sync_pre = bus.clock_sync()
        if load == "bulk":
            bulk = f6.Bulk(run_dir)
        elif load == "pibulk":
            bulk = PiBulk(run_dir)
        if bulk:
            bulk.start()
            time.sleep(f6.BULK_LEAD_S)
        m0, marked0, q0 = broker.metrics(), broker.marked(), shaper.stats()
        tcp0 = broker_tcp(broker)
        if GATEWAY:
            gw0, udp0, mudp0 = gateway_clients(broker), udp_counters(broker), marked_udp(broker)
        poller = Poller(broker, cids).start()
        sampler = QSampler(shaper.dev).start()
        capture_mark(f"start {rid} {now_us()}")
        wall0 = time.time()
        t_start = now_us()
        stamps, late = bus.stream(cond["qos"], secs, cond.get("lead", 0))
        t_end = now_us()
        wall1 = time.time()
        capture_mark(f"end {rid} {t_end}")
        tcp1 = broker_tcp(broker)
        if GATEWAY:
            gw1, udp1 = gateway_clients(broker), udp_counters(broker)
        q1 = shaper.stats()
        q_samples = sampler.stop()
        bulk_mbps, bulk_tcp = None, {}
        if bulk:
            bulk.stop()
            bulk_mbps, bulk_tcp = bulk.mbps(), tcp_stats(run_dir)
            bulk = None
        time.sleep(5)  # let the queues drain
        polls = poller.stop()
        m1, marked1 = broker.metrics(), broker.marked()
        if GATEWAY:
            mudp1 = marked_udp(broker)
        sync_post = bus.clock_sync()
        dumps = bus.dump(list(plan))
        if sn_names:
            sn_stats = bus.wait_sn_stats(sn_names)
        notes = {n: v for n, v in bus.notes.items()}
    finally:
        fixes = guard.stop() if guard else []
        if sampler:
            sampler.stop()
        if bulk:
            bulk.stop()
        if bus:
            bus.close()
        shaper.off()
    incomplete = [n for n, d in dumps.items() if d["end"] is None or len(d["messages"]) < d["end"]]
    if incomplete:
        raise RuntimeError(f"incomplete recordings from {incomplete}")
    diff = {k: m1[k] - m0.get(k, 0) for k in m1 if isinstance(m1[k], (int, float)) and m1[k] != m0.get(k, 0)}
    shape = bool(cond["queue"] and cond["queue"].startswith("htb"))
    run = dict(id=rid, cond=cond_name, load=load, rep=rep, qos=cond["qos"], zone=cond.get("zone"), ef=cond["ef"], shape=shape,
               shapeMbit=SHAPE_MBIT if shape else None, queue=cond["queue"], dev=shaper.dev, hz=f6.HZ, n=len(plan), secs=secs,
               startedUs=t_start, endedUs=t_end, stamps=stamps, lateTicksMs=late, acks=acks, sessions=sessions,
               receivers={r["name"]: {k: v for k, v in r.items() if k != "name"} for r in f6.RECEIVERS},
               syncPre=sync_pre, syncPost=sync_post, dumps=dumps, metrics=diff, polls=polls, wifi=wifi, notes=notes,
               markedPackets=None if marked1 is None else marked1[0] - marked0[0], bulkMbps=bulk_mbps,
               bulkFrom={"bulk": "laptop", "pibulk": PIBULK[0]}.get(load), bulkTcp=bulk_tcp, qdiscPre=q0, qdiscPost=q1,
               qdisc=qdisc_delta(q0, q1, t_end - t_start), qSamples=q_samples, qBacklog=backlog_summary(q_samples),
               piPs=pi_ps, markRule=mark_rule, peers=peers, tcpPre=tcp0, tcpPost=tcp1, tcp=tcp_delta(tcp0, tcp1, peers),
               hostIp=f6.HOST_IP, route=route, path=path, pathDev=PATH_DEVS.get(path), pathFixesUs=fixes,
               senderNodelay=nodelay, firstClass=FIRST, lead=cond.get("lead", 0), wall=[wall0, wall1], at=time.strftime("%FT%T"))
    if GATEWAY:
        run.update(sn=bool(cond.get("sn")), snNames=sn_names, snStats=sn_stats, gwPre=gw0, gwPost=gw1, udpPre=udp0,
                   udpPost=udp1, markRuleUdp=udp_rule,
                   markedUdp=None if mudp0 is None or mudp1 is None else mudp1[0] - mudp0[0])
    (run_dir / "run.json").write_text(json.dumps(run))
    (run_dir / "broker.log").write_text(broker.logs())
    return run


def summary(r):
    out = {**f6.summary(r), "shape": r["shape"], "shapeMbit": r["shapeMbit"], "queue": r["queue"],
           "bulkFrom": r["bulkFrom"], "bulkTcp": r["bulkTcp"], "qdisc": r["qdisc"], "qBacklog": r["qBacklog"],
           "piPs": r["piPs"], "streamUs": r["endedUs"] - r["startedUs"], "markRule": r.get("markRule"),
           "brokerTcp": tcp_by_device(r), "hostIp": r.get("hostIp"), "route": r.get("route"), "path": r.get("path"),
           "pathFixes": len(r.get("pathFixesUs") or []), "wall": r.get("wall"), "senderNodelay": r.get("senderNodelay"),
           "firstClass": r.get("firstClass")}
    if "sn" in r:  # F9
        pre, post = r.get("udpPre") or {}, r.get("udpPost") or {}
        out.update(sn=r["sn"], markRuleUdp=r.get("markRuleUdp"), markedUdp=r.get("markedUdp"), snStats=r.get("snStats"),
                   udp={k: post[k] - pre.get(k, 0) for k in post if post[k] != pre.get(k, 0)})
    return out


def groups(s):
    out = {}
    for g, test in GROUPS.items():
        v = {m: f6.group_value(s, test, m) for m in ("ageMean", "ageP99", "delivered")}
        if v["ageMean"] is not None:
            out[g] = v
    return out


def sn_brief(s) -> str:
    """The MQTT-SN receivers' counters in a few words: sessions renewed, publishes on unknown topic
    ids, the slowest set-up, and the receivers that sent none."""
    st = s.get("snStats") or {}
    have = [v for v in st.values() if v]
    missing = [n for n, v in st.items() if not v]
    setup = [v["setupMs"] for v in have if v.get("setupMs") is not None]
    return (f"SN renewed {sum(v.get('newSessions', 0) for v in have)}, unknown {sum(v.get('unknownTopic', 0) for v in have)}, "
            f"set-up up to {max(setup) if setup else None} ms" + (f", no counters from {missing}" if missing else ""))


def run(a):
    global GATEWAY, PATHS, NODELAY, FIRST, SHAPE_MBIT
    exp = EXPERIMENTS[a.exp]
    GATEWAY = bool(exp.get("gateway"))
    PATHS = exp.get("paths")
    NODELAY = bool(exp.get("nodelay"))
    FIRST = exp.get("first")
    SHAPE_MBIT = exp.get("shape", SHAPE_MBIT)
    use_data(a.exp)
    DATA.mkdir(parents=True, exist_ok=True)
    if a.receivers:
        keep = set(a.receivers.split(","))
        f6.RECEIVERS = [r for r in f6.RECEIVERS if r["name"] in keep]
    with_pis = any(r["kind"] == "pi" for r in f6.RECEIVERS)
    if PATHS:
        PATH_DEVS.clear()
        PATH_DEVS.update(lan_devs())
        if set(PATH_DEVS) != {"wifi", "wired"}:
            log(f"{a.exp} needs the laptop on its Wi-Fi and its Ethernet at once; WSL has {PATH_DEVS}: nothing run")
            return
        log(f"paths: {PATH_DEVS}; WSL's routes before: {routes_now()}")
    rnd = random.Random(exp["seed"])
    only = set(a.only.split(",")) if a.only else None
    # An experiment gives its settings and loads, every setting under every load, or its cells (F9)
    cells = exp.get("cells") or [(c, ld) for c in exp["conds"] for ld in exp["loads"]]
    conds = list(dict.fromkeys(c for c, _ in cells))
    jobs = []
    for rep in range(1, a.repeats + 1):
        block = [(c, ld) for c, ld in cells if not only or f"{c}-{ld}" in only]
        rnd.shuffle(block)
        jobs += [(c, ld, rep) for c, ld in block]
    res_path = DATA / "results.jsonl"
    done = set()
    if res_path.exists():
        done = {json.loads(x)["id"] for x in res_path.read_text().splitlines() if x.strip() and "error" not in json.loads(x)}
    todo = [j for j in jobs if f6.run_id(*j) not in done]
    dev = egress_dev()
    shaper = Shaper(dev)
    gso0 = {d: gso_max_segs(d) for d in dict.fromkeys([dev, *PATH_DEVS.values()])}  # F10: both interfaces
    queues = ", ".join(f"{c} {CONDS[c]['queue']}" for c in conds if CONDS[c]["queue"])
    log(f"{a.exp}: {len(jobs)} runs, {len(todo)} to do; receivers {[r['name'] for r in f6.RECEIVERS]}; queues on {dev}: "
        f"{queues} (shaper {SHAPE_MBIT} Mbit/s); gso_max_segs {gso0} -> 1; stopping {OLD_MQ}"
        + (f"; the broker with its MQTT-SN gateway (UDP {f6.SN_PORT}), the Pis' receivers pxrecv_sn.py" if GATEWAY else "")
        + ("; the publisher with TCP_NODELAY, except in the -nagle settings" if NODELAY else ""))
    ps0 = None
    if exp.get("pi_ps"):
        ps0 = pi_ps_get()
        log(f"the Pis' power saving at the start: {ps0} ({a.pi_ps})")
        if a.pi_ps == "auto":
            missing = sorted(set(f6.PIS) - set(pi_ps_can_set(ps0)))
            if missing:
                log(f"power saving cannot be switched on {missing} (sudo asks for a password, or the driver "
                    f"refuses): nothing run (--pi-ps manual runs the settings that match the Pis' state)")
                return
    broker = Broker()
    sh("docker", "stop", OLD_MQ, check=False)
    for d in gso0:
        set_gso_max_segs(d, 1)
    try:
        broker.up(None, False, gateway=GATEWAY)
        if with_pis:
            (sn_receivers_start if GATEWAY else f6.pi_receivers_start)()
        ips = []
        if FIRST:
            cids = broker.wait_receivers([r["name"] for r in f6.RECEIVERS])
            ips = sorted({c["ip_address"] for c in broker.clients() if c["clientid"] in cids.values()})
            log(f"{FIRST} goes first: two pings marked with it to each of {len(ips)} devices before every run")
        for i, (c, ld, rep) in enumerate(jobs, 1):
            rid = f6.run_id(c, ld, rep)
            if rid in done:
                continue
            if (DATA / "STOP").exists():
                log("STOP")
                break
            if PATHS:
                set_path("wifi")  # for the power saving's ssh and the pings, whatever path the last run took
            ps = None
            want = CONDS[c].get("pi_ps", "on") if exp.get("pi_ps") else None
            if want:
                if a.pi_ps == "auto":
                    pi_ps_set(want)
                    time.sleep(2)
                ps = pi_ps_get()
                if any(v != want for v in ps.values()):
                    log(f"[{i}/{len(jobs)}] {rid}: the Pis' power saving is {ps}, not {want}; stopping")
                    break
            if ips:
                quiet = send_first(ips)
                if quiet:
                    log(f"[{i}/{len(jobs)}] {rid}: {len(quiet)} devices did not answer both pings")
            t0 = time.monotonic()
            for attempt in (1, 2):
                try:
                    s = summary(run_one(broker, shaper, c, ld, rep, a.secs, ps))
                    with open(res_path, "a") as f:
                        f.write(json.dumps({"id": rid, **s}) + "\n")
                    log(f"[{i}/{len(jobs)}] {rid} {time.monotonic() - t0:.0f}s " + "  ".join(
                        f"{k}: {v['ageMean']:.0f}/{v['ageP99']:.0f} ms, {v['delivered']:.3f}" for k, v in groups(s).items())
                        + f"  bulk {s['bulkMbps']} Mbit/s {s['bulkTcp']}, EF {s['markedPackets']}, queue {s['qdisc']}, "
                          f"backlog {s['qBacklog']}, TCP retransmissions "
                          + str({d: v["retrans"] for d, v in s["brokerTcp"].items()})
                        + (f", UDP marked {s.get('markedUdp')}, {sn_brief(s)}" if s.get("sn") else "")
                        + (f", path {s['path']} ({PATH_DEVS[s['path']]}), put back {s['pathFixes']} times"
                           if s.get("path") else ""))
                    break
                except Exception as e:  # noqa: BLE001
                    log(f"[{i}/{len(jobs)}] {rid} FAILED (attempt {attempt}): {e}")
                    if attempt == 2:
                        with open(res_path, "a") as f:
                            f.write(json.dumps({"id": rid, "error": str(e)[:500], "at": time.strftime("%FT%T")}) + "\n")
                    time.sleep(5)
    finally:
        if PATHS:
            clear_path()
            log(f"paths cleared; WSL's routes now: {routes_now()}")
        if ps0 and a.pi_ps == "auto":
            try:
                pi_ps_set(ps0)
                log(f"the Pis' power saving set back: {pi_ps_get()}")
            except Exception as e:  # noqa: BLE001
                log(f"COULD NOT SET BACK the Pis' power saving to {ps0}: {e}")
        elif ps0:
            log(f"the Pis' power saving now: {pi_ps_get()} (manual: switch it back by hand if needed)")
        shaper.off()
        for d, n in gso0.items():
            set_gso_max_segs(d, n)
        bus = None
        try:
            broker.up(None, False, gateway=GATEWAY)
            esp = [n for n in ESP32 if any(r["name"] == n for r in f6.RECEIVERS)]
            if esp:
                broker.wait_receivers(esp, 60)
                bus = Bus(broker.ip)
                bus.listen({n: None for n in esp}, 0)  # the robots stop listening and free their records
                log("robots no longer listening")
        except Exception as e:  # noqa: BLE001
            log(f"could not stop the robots' listening: {e}")
        finally:
            if bus:
                bus.close()
            if with_pis:
                (sn_receivers_stop if GATEWAY else f6.pi_receivers_stop)()
            broker.down()
            sh("docker", "start", OLD_MQ, check=False)
            log(f"queues and gso_max_segs ({gso0}) of {dev} restored; {OLD_MQ} started again")


def stream_us(path: Path, r) -> int:
    """The stream's length; for runs from before the summaries kept it, from the run's record."""
    if r.get("streamUs"):
        return r["streamUs"]
    run = json.loads((path / "runs" / r["id"] / "run.json").read_text())
    return run["endedUs"] - run["startedUs"]


def queue_mbps(path: Path, r):
    q = r.get("qdisc") or {}
    if not q.get("bytes"):
        return None
    return q.get("mbps") or q["bytes"] * 8 / stream_us(path, r)


def mean_range(xs, nd=1) -> str:
    xs = [x for x in xs if x is not None]
    if not xs:
        return ""
    return f"{sum(xs) / len(xs):.{nd}f} ({min(xs):.{nd}f}–{max(xs):.{nd}f})"


def report_transfers(path: Path, rows):
    """The transfers' TCP and the laptop's queue, per load and setting."""
    loaded = [r for r in rows if r.get("bulkMbps")]
    if not loaded:
        return
    print("\nThe transfer and the laptop's queue: the mean over runs (and the range). TCP: the transfer's sender, from "
          "iperf3's 1 s intervals. Queue: the queue under test (handle 10:), the frames it sent per second over the "
          "stream (the commands' included) and its drops per run. Backlog: the root qdisc of WSL's Wi-Fi interface, "
          "sampled ten times a second (from F8b on).\n")
    print("| Load | Setting | Runs | Transfer (Mbit/s) | TCP RTT (ms) | TCP window (kB) | Retransmissions | "
          "Queue sent (Mbit/s) | Queue drops | Backlog, mean (kB) | Backlog, 99th pct. (kB) |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    by = defaultdict(list)
    for r in loaded:
        by[(r["load"], r["cond"])].append(r)
    for load, cond in sorted(by, key=lambda k: (LOADS.index(k[0]), list(CONDS).index(k[1]))):
        rs = by[(load, cond)]
        tcp = [r.get("bulkTcp") or tcp_stats(path / "runs" / r["id"]) for r in rs]
        qs = [r.get("qdisc") or {} for r in rs]
        bl = [r.get("qBacklog") or {} for r in rs]
        print(f"| {load} | {cond} | {len(rs)} | {mean_range([r['bulkMbps'] for r in rs])} | "
              f"{mean_range([t.get('rttMs') for t in tcp])} | {mean_range([t.get('cwndKB') for t in tcp], 0)} | "
              f"{mean_range([t.get('retrans') for t in tcp], 0)} | {mean_range([queue_mbps(path, r) for r in rs])} | "
              f"{mean_range([q.get('drops') for q in qs], 0)} | "
              f"{mean_range([b['meanB'] / 1000 if 'meanB' in b else None for b in bl])} | "
              f"{mean_range([b['p99B'] / 1000 if 'p99B' in b else None for b in bl])} |")
    shaped = [r for r in loaded if r.get("shape") and r["load"] == "bulk"]
    rates = [x for x in (queue_mbps(path, r) for r in shaped) if x]
    if rates:
        rate = max(r["shapeMbit"] for r in shaped)
        verdict = ("so the shaper was the bottleneck" if min(rates) >= 0.95 * rate else
                   "below its rate in some runs, where the Wi-Fi was the bottleneck instead")
        print(f"\nBehind the laptop's download, the shaper ({rate} Mbit/s) sent {min(rates):.1f}–{max(rates):.1f} "
              f"Mbit/s of frames, the commands included, and the download's TCP payload ran at "
              f"{min(r['bulkMbps'] for r in shaped):.1f}–{max(r['bulkMbps'] for r in shaped):.1f} Mbit/s; {verdict}.")


DEVICES = ("esp0", "esp2", "opi14", "opi20", "opi21")


def report_tcp(rows):
    """The broker's TCP to each device over the stream (from F8d on)."""
    have = [r for r in rows if r.get("brokerTcp")]
    if not have:
        return
    print("\nThe broker's TCP to each device over the stream (ss in its namespace, from F8d on): segments "
          "retransmitted per connection (the mean over runs, and the range); the share of the data segments "
          "retransmitted; the smoothed round trip at the stream's end.\n")
    print("| Load | Setting | Marking | " + " | ".join(DEVICES) + " |")
    print("|---|---|---|" + "---|" * len(DEVICES))
    by = defaultdict(list)
    for r in have:
        by[(r["load"], r["cond"])].append(r)
    for load, cond in sorted(by, key=lambda k: (LOADS.index(k[0]), list(CONDS).index(k[1]))):
        rs, cells = by[(load, cond)], []
        for d in DEVICES:
            v = [r["brokerTcp"][d] for r in rs if r["brokerTcp"].get(d, {}).get("conns")]
            if not v:
                cells.append("")
                continue
            share = [x["retransShare"] for x in v if x["retransShare"] is not None]
            rtt = [x["rttMs"] for x in v if x["rttMs"] is not None]
            cells.append(f"{mean_range([x['retrans'] / x['conns'] for x in v])}; "
                         f"{100 * sum(share) / max(1, len(share)):.2f}%; {sum(rtt) / max(1, len(rtt)):.0f} ms")
        ef = CONDS[cond]["ef"]
        print(f"| {load} | {cond} | {'EF' if ef is True else (ef or 'none')} | " + " | ".join(cells) + " |")


LATE_MS, HOLD_MS = 100.0, 60.0  # a late command; an episode of a hold: commands over HOLD_MS late in a row


def first_delays(run, name) -> dict:
    """Stamp -> the delay (ms) of the command's first arrival at the receiver, on this host's clock
    (f6.receiver_summary's mapping)."""
    dev = run["receivers"][name]["device"]
    pre, post = f6.offset(run["syncPre"].get(dev, [])), f6.offset(run["syncPost"].get(dev, []))
    if pre is None:
        return {}
    use_post = post is not None and not (post[2] > 20000 and post[2] > 4 * pre[2])

    def local(remote_us):
        if not use_post:
            return remote_us - pre[0]
        k = (post[0] - pre[0]) / (post[1] - pre[1]) if post[1] != pre[1] else 0.0
        off = pre[0]
        for _ in range(2):
            off = pre[0] + k * (remote_us - off - pre[1])
        return remote_us - off

    out = {}
    for a, s in f6.records(run["dumps"][name]):
        out.setdefault(s, local(a) / 1000.0 - s)
    return out


def report_holds(path: Path, rows):
    """Late commands at the Pis on the quiet network: does one come with late ones at the Pi's other
    receivers (its link held), at the other Pis, at the robots? And how long are the holds (the
    largest delay in each episode of commands over HOLD_MS late at a receiver)?"""
    quiet = [r for r in rows if r["load"] == "quiet"]
    if not quiet:
        return
    co = defaultdict(lambda: defaultdict(lambda: [0, 0, 0.0, 0]))  # setting -> kind -> both, late, base sum, pairs
    holds = defaultdict(list)
    for r in quiet:
        p = path / "runs" / r["id"] / "run.json"
        if not p.exists():
            continue
        run = json.loads(p.read_text())
        names = sorted(run["dumps"])
        dev = {n: run["receivers"][n]["device"] for n in names}
        delays = {n: first_delays(run, n) for n in names}
        stamps = run["stamps"]
        late = {n: {s for s, x in delays[n].items() if x > LATE_MS} for n in names}
        for i in names:
            if dev[i] not in f6.PIS:
                continue
            for j in names:
                if j == i:
                    continue
                kind = "same Pi" if dev[j] == dev[i] else ("other Pi" if dev[j] in f6.PIS else "robot")
                c = co[r["cond"]][kind]
                c[0] += len(late[i] & late[j])
                c[1] += len(late[i])
                c[2] += len(late[j]) / max(1, len(stamps))
                c[3] += 1
            ep = None
            for s in stamps:
                x = delays[i].get(s)
                if x is not None and x > HOLD_MS:
                    ep = x if ep is None else max(ep, x)
                elif ep is not None:
                    holds[r["cond"]].append(ep)
                    ep = None
    if not co:
        return
    print(f"\nLate commands at the Pis on the quiet network (over {LATE_MS:.0f} ms): of the ticks at which a Pi's "
          f"receiver got its command late, the share at which another receiver got its command late too (on the "
          f"same Pi, another Pi, a robot), against that receiver's own share of late ticks (base). Holds: the "
          f"episodes of commands over {HOLD_MS:.0f} ms late in a row at a Pi's receiver, and the largest delay in "
          f"each.\n")
    print("| Setting | Late ticks | Same Pi | Other Pi | Robot | Base, Pis | Episodes | Median hold (ms) | "
          "Holds 100–140 ms | 180–240 ms | 280–340 ms |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    for cond in sorted(co, key=list(CONDS).index):
        k = co[cond]
        share = lambda kind: f"{k[kind][0] / k[kind][1]:.3f}" if k[kind][1] else ""  # noqa: E731
        base = sum(k[x][2] for x in ("same Pi", "other Pi")) / max(1, sum(k[x][3] for x in ("same Pi", "other Pi")))
        h = sorted(holds[cond])
        frac = lambda lo, hi: f"{sum(lo <= x < hi for x in h) / len(h):.2f}" if h else ""  # noqa: E731
        print(f"| {cond} | {k['same Pi'][1]} | {share('same Pi')} | {share('other Pi')} | {share('robot')} | "
              f"{base:.3f} | {len(h)} | {h[len(h) // 2]:.0f} | {frac(100, 140)} | {frac(180, 240)} | {frac(280, 340)} |"
              if h else f"| {cond} | {k['same Pi'][1]} | {share('same Pi')} | {share('other Pi')} | {share('robot')} | "
              f"{base:.3f} | 0 | | | | |")


def report_losses(path: Path, rows):
    """Commands the Pis lost over MQTT-SN (F9), where a lost datagram is not sent again: the share
    lost; of the ticks at which a Pi's receiver lost its command, the share at which another
    receiver lost its command too (on the same Pi, on another Pi), against that receiver's own share
    (base); and the losses in a row."""
    sn_rows = [r for r in rows if r.get("sn")]
    if not sn_rows:
        return
    lost_share = defaultdict(list)  # (load, cond) -> the share lost, per Pi receiver and run
    co = defaultdict(lambda: defaultdict(lambda: [0, 0, 0.0, 0]))  # (load, cond) -> kind -> both, lost, base sum, pairs
    in_row = defaultdict(list)  # (load, cond) -> the lengths of the episodes of losses in a row
    for r in sn_rows:
        p = path / "runs" / r["id"] / "run.json"
        if not p.exists():
            continue
        run = json.loads(p.read_text())
        stamps = run["stamps"]
        names = sorted(run["dumps"])
        dev = {n: run["receivers"][n]["device"] for n in names}
        lost = {}
        for n in names:
            got = {s for _, s in f6.records(run["dumps"][n])}
            lost[n] = {s for s in stamps if s not in got}
        k = (r["load"], r["cond"])
        for i in run.get("snNames", []):
            if i not in lost:
                continue
            lost_share[k].append(len(lost[i]) / max(1, len(stamps)))
            for j in names:
                if j == i or dev[j] not in f6.PIS:
                    continue
                c = co[k]["same Pi" if dev[j] == dev[i] else "other Pi"]
                c[0] += len(lost[i] & lost[j])
                c[1] += len(lost[i])
                c[2] += len(lost[j]) / max(1, len(stamps))
                c[3] += 1
            n = 0
            for s in stamps:
                if s in lost[i]:
                    n += 1
                elif n:
                    in_row[k].append(n)
                    n = 0
            if n:
                in_row[k].append(n)
    if not lost_share:
        return
    print("\nCommands the Pis lost over MQTT-SN (a lost datagram is not sent again): the share lost (the mean over "
          "the Pis' receivers and runs, and the range); of the ticks at which a Pi's receiver lost its command, the "
          "share at which another receiver lost its command too, on the same Pi or on another Pi, against that "
          "receiver's own share (base); the episodes of losses in a row, the share of single losses, the longest.\n")
    print("| Load | Setting | Lost | Same Pi | Other Pi | Base | Episodes | Single | Longest |")
    print("|---|---|---|---|---|---|---|---|---|")
    for k in sorted(lost_share, key=lambda k: (LOADS.index(k[0]), list(CONDS).index(k[1]))):
        c = co[k]
        share = lambda kind: f"{c[kind][0] / c[kind][1]:.3f}" if c[kind][1] else ""  # noqa: E731
        base = sum(c[x][2] for x in c) / max(1, sum(c[x][3] for x in c))
        e = in_row[k]
        print(f"| {k[0]} | {k[1]} | {100 * sum(lost_share[k]) / len(lost_share[k]):.3f}% "
              f"({100 * min(lost_share[k]):.2f}–{100 * max(lost_share[k]):.2f}%) | {share('same Pi')} | "
              f"{share('other Pi')} | {base:.4f} | {len(e)} | "
              f"{f'{sum(x == 1 for x in e) / len(e):.2f}' if e else ''} | {max(e) if e else ''} |")


def report_paths(rows):
    """F10: EF's ratio to q0 when the laptop's commands cross its Wi-Fi, against the same when they
    leave by its Ethernet, paired by repeat. Per group and measure: the geometric mean of each
    ratio with its Student-t 95 % interval, and the per-repeat difference of the log ratios,
    log(ef / q0) - log(efwired / q0wired), as a ratio of ratios with its interval and the t-test's
    p (Holm over the groups for each measure)."""
    import math
    import sys

    import numpy as np
    from scipy import stats as st
    shared = str(f6.HERE.parent / "aoi" / "analysis")  # our earlier study's statistics (stats.py)
    if shared not in sys.path:
        sys.path.insert(0, shared)
    from stats import holm

    def ci(x):
        half = st.t.ppf(0.975, len(x) - 1) * x.std(ddof=1) / math.sqrt(len(x))
        return math.exp(x.mean()), math.exp(x.mean() - half), math.exp(x.mean() + half)

    by = {(r["cond"], r["rep"]): r for r in rows if r["load"] == "quiet"}
    reps = sorted({k[1] for k in by})
    print("\n## EF's cost over the laptop's Wi-Fi against over its Ethernet (F10)\n")
    print("Per repeat, EF's ratio to q0 on each path; the ratio of the two (Wi-Fi / Ethernet) [Student-t 95 % "
          "interval], * where Holm's p over the groups is below 0.05. Above 1: EF costs more when the laptop's "
          "commands cross the air.")
    for m in ("ageMean", "ageP99"):
        print(f"\n{m}\n")
        print("| Group | Repeats | EF / q0, Wi-Fi | EF / q0, Ethernet | Ratio of ratios | p | p Holm |")
        print("|---|---|---|---|---|---|---|")
        found = []
        for g, test in GROUPS.items():
            wifi, wired = [], []
            for rep in reps:
                v = {c: f6.group_value(by[(c, rep)], test, m) if (c, rep) in by else None
                     for c in ("q0", "ef", "q0wired", "efwired")}
                if all(v.values()):
                    wifi.append(math.log(v["ef"] / v["q0"]))
                    wired.append(math.log(v["efwired"] / v["q0wired"]))
            if len(wifi) < 2:
                continue
            wifi, wired = np.array(wifi), np.array(wired)
            d = wifi - wired
            p = float(st.ttest_1samp(d, 0).pvalue) if d.std(ddof=1) > 0 else (0.0 if d[0] else 1.0)
            found.append((g, wifi, wired, d, p))
        for (g, wifi, wired, d, p), ph in zip(found, holm([f[4] for f in found])):
            fmt = lambda t: f"{t[0]:.2f} [{t[1]:.2f}, {t[2]:.2f}]"  # noqa: E731
            print(f"| {g} | {len(d)} | {fmt(ci(wifi))} | {fmt(ci(wired))} | {fmt(ci(d))}{'*' if ph < 0.05 else ''} | "
                  f"{p:.3g} | {ph:.3g} |")


def resummarise(a):
    """results.jsonl afresh from each run's run.json, after a change to how a run is summarised (F12: the
    clock mapping now leaves out slow echoes). Prints what changed; the lines of failed attempts stay."""
    path = Path(a.data) / "results.jsonl"
    out = []
    for line in path.read_text().splitlines():
        old = json.loads(line) if line.strip() else {"error": None}
        if "error" in old:
            out.append(line)
            continue
        run = json.loads((path.parent / "runs" / old["id"] / "run.json").read_text())
        new = json.loads(json.dumps({"id": old["id"], **summary(run)}))
        for name, was in old["receivers"].items():
            now = new["receivers"][name]
            if now != was:
                print(f"{old['id']} {name}: " + ", ".join(f"{k} {was.get(k)} -> {now[k]}" for k in now if now[k] != was.get(k)))
        print(f"{old['id']}: {'changed' if new != old else 'same'}")
        out.append(json.dumps(new))
    path.write_text("\n".join(out) + "\n")


def report(a):
    path = Path(a.data) if a.data else DATA
    rows = f6.latest_rows(path)
    failed = sum(1 for x in (path / "results.jsonl").read_text().splitlines() if x.strip() and "error" in json.loads(x))
    print(f"{len(rows)} runs ({failed} failed attempts)\n")
    print("Per setting: the mean over runs (and the range) of each receiver group's mean values.\n")
    print("| Load | Setting | Receivers | Runs | Mean age (ms) | 99th pct. (ms) | Over 100 ms | Delivered | "
          "Longest gap (ms) | Transfer (Mbit/s) | Queue drops |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    by = defaultdict(list)
    for r in rows:
        for g, test in GROUPS.items():
            v = {m: f6.group_value(r, test, m) for m in f6.PAIR_MEASURES}
            if v["ageMean"] is not None:
                by[(r["load"], r["cond"], g)].append((v, r))
    key = lambda k: (LOADS.index(k[0]), list(CONDS).index(k[1]), list(GROUPS).index(k[2]))  # noqa: E731
    for k in sorted(by, key=key):
        vs = [v for v, _ in by[k]]
        rs = [r for _, r in by[k]]
        rng = lambda f: f"{sum(v[f] for v in vs) / len(vs):.1f} ({min(v[f] for v in vs):.0f}–{max(v[f] for v in vs):.0f})"  # noqa: E731
        bulk = [r["bulkMbps"] for r in rs if r.get("bulkMbps")]
        drops = [r["qdisc"].get("drops", 0) for r in rs if r.get("qdisc")]
        print(f"| {k[0]} | {k[1]} | {k[2]} | {len(vs)} | {rng('ageMean')} | {rng('ageP99')} | "
              f"{sum(v['over100'] for v in vs) / len(vs):.3f} | {sum(v['delivered'] for v in vs) / len(vs):.3f} | "
              f"{max(v['maxGapMs'] for v in vs):.0f} | {f'{sum(bulk) / len(bulk):.1f}' if bulk else ''} | "
              f"{f'{sum(drops) / len(drops):.0f}' if drops else ''} |")
    rtts = [v["rttMinMs"] for r in rows for v in r["receivers"].values() if "rttMinMs" in v]
    if rtts:
        print(f"\nFastest clock echo: {min(rtts)} ms; median of the runs' fastest: {f6.pct(rtts, 50)} ms")
    report_transfers(path, rows)
    report_tcp(rows)
    report_holds(path, rows)
    report_losses(path, rows)
    conds = {r["cond"] for r in rows}
    if len(conds) > 1:
        effects = f6.paired_effects(rows, "q0", GROUPS, list(CONDS))
        with open(path / "paired.jsonl", "w") as f:
            for e in effects:
                f.write(json.dumps(e) + "\n")
        print()
        f6.print_paired(effects, GROUPS, "q0")
    for cond, control in EXTRA_PAIRS:
        # The FIFO against fq_codel under the same shaper; EF with the Pis' power saving off; voice against EF;
        # MQTT-SN against MQTT with the same marking (F9, where cs6 and ef share no load)
        if {cond, control} <= conds:
            effects = f6.paired_effects([r for r in rows if r["cond"] in (cond, control)], control, GROUPS, [cond])
            if not effects:
                continue
            with open(path / f"paired_{cond}_{control}.jsonl", "w") as f:
                for e in effects:
                    f.write(json.dumps(e) + "\n")
            print(f"\n## {cond} against {control}\n")
            f6.print_paired(effects, GROUPS, control)
    if {"q0", "ef", "q0wired", "efwired"} <= conds:
        report_paths(rows)


def compare(a):
    """Two data sets side by side (F10: wired against Wi-Fi), per receiver group: each setting's
    level in each (the mean of the run means; their ratio and Welch's t on the logs), and each
    setting's ratio to q0 paired by repeat in each (the geometric mean with its Student-t 95 %
    interval), with the ratio of the two ratios (Welch's t on the per-repeat log ratios). Holm
    over the groups for each setting and measure."""
    import math
    import sys

    import numpy as np
    from scipy import stats as st
    shared = str(f6.HERE.parent / "aoi" / "analysis")  # our earlier study's statistics (stats.py)
    if shared not in sys.path:
        sys.path.insert(0, shared)
    from stats import holm

    sets = [(Path(p).name, f6.latest_rows(Path(p))) for p in (a.a, a.b)]
    (na, ra), (nb, rb) = sets
    print(f"{na}: {len(ra)} runs; {nb}: {len(rb)} runs\n")

    def welch(x, y):
        """Welch's difference of means with its 95 % interval, and p."""
        vx, vy = x.var(ddof=1) / len(x), y.var(ddof=1) / len(y)
        se = math.sqrt(vx + vy)
        d = float(x.mean() - y.mean())
        if se == 0:
            return d, d, d, (0.0 if d else 1.0)
        dof = (vx + vy) ** 2 / (vx ** 2 / (len(x) - 1) + vy ** 2 / (len(y) - 1))
        half = st.t.ppf(0.975, dof) * se
        return d, d - half, d + half, float(st.ttest_ind(x, y, equal_var=False).pvalue)

    def gm(x):
        half = st.t.ppf(0.975, len(x) - 1) * x.std(ddof=1) / math.sqrt(len(x)) if len(x) > 1 else 0.0
        return f"{math.exp(x.mean()):.2f} [{math.exp(x.mean() - half):.2f}, {math.exp(x.mean() + half):.2f}]"

    def levels(rows, c, g, m):
        return np.array([v for v in (f6.group_value(r, GROUPS[g], m) for r in rows if r["cond"] == c) if v])

    def log_ratios(rows, c, g, m):
        by = {(r["cond"], r["load"], r["rep"]): r for r in rows}
        out = []
        for (cc, ld, rep), r in by.items():
            if cc == c and ("q0", ld, rep) in by:
                t, k = f6.group_value(r, GROUPS[g], m), f6.group_value(by[("q0", ld, rep)], GROUPS[g], m)
                if t and k:
                    out.append(math.log(t / k))
        return np.array(out)

    conds = [c for c in CONDS if any(r["cond"] == c for r in ra) and any(r["cond"] == c for r in rb)]
    for m in ("ageMean", "ageP99"):
        print(f"\n### {m}: each setting's level (ms), mean of the run means; {na} / {nb} [Welch 95 % interval "
              f"of the log ratio]; * where Holm's p over the groups is below 0.05\n")
        print(f"| Setting | Group | {na} | {nb} | {na} / {nb} | p | p Holm |")
        print("|---|---|---|---|---|---|---|")
        for c in conds:
            rows = []
            for g in GROUPS:
                x, y = levels(ra, c, g, m), levels(rb, c, g, m)
                if len(x) > 1 and len(y) > 1:
                    rows.append((g, x, y, welch(np.log(x), np.log(y))))
            for (g, x, y, (d, lo, hi, p)), ph in zip(rows, holm([w[3][3] for w in rows])):
                print(f"| {c} | {g} | {x.mean():.1f} | {y.mean():.1f} | {math.exp(d):.2f} [{math.exp(lo):.2f}, "
                      f"{math.exp(hi):.2f}]{'*' if ph < 0.05 else ''} | {p:.3g} | {ph:.3g} |")
        print(f"\n### {m}: each setting's ratio to q0, paired by repeat [Student-t 95 % interval]; the ratio of the "
              f"ratios {na} / {nb} [Welch 95 % interval]; * where Holm's p over the groups is below 0.05\n")
        print(f"| Setting | Group | {na} | {nb} | Ratio of ratios | p | p Holm |")
        print("|---|---|---|---|---|---|---|")
        for c in conds:
            if c == "q0":
                continue
            rows = []
            for g in GROUPS:
                x, y = log_ratios(ra, c, g, m), log_ratios(rb, c, g, m)
                if len(x) > 1 and len(y) > 1:
                    rows.append((g, x, y, welch(x, y)))
            for (g, x, y, (d, lo, hi, p)), ph in zip(rows, holm([w[3][3] for w in rows])):
                print(f"| {c} | {g} | {gm(x)} | {gm(y)} | {math.exp(d):.2f} [{math.exp(lo):.2f}, {math.exp(hi):.2f}]"
                      f"{'*' if ph < 0.05 else ''} | {p:.3g} | {ph:.3g} |")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--exp", choices=list(EXPERIMENTS), default="f8")
    r.add_argument("--pi-ps", choices=("auto", "manual"), default="auto")
    r.add_argument("--repeats", type=int, default=5)
    r.add_argument("--secs", type=float, default=60)
    r.add_argument("--only", default="")
    r.add_argument("--receivers", default="")
    s = sub.add_parser("report")
    s.add_argument("data", nargs="?")
    c = sub.add_parser("compare")
    c.add_argument("a")
    c.add_argument("b")
    s = sub.add_parser("resummarise")
    s.add_argument("data")
    a = p.parse_args()
    {"run": run, "report": report, "compare": compare, "resummarise": resummarise}[a.cmd](a)


if __name__ == "__main__":
    main()
