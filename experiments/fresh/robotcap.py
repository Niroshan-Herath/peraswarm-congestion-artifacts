#!/usr/bin/env python3
"""Keeps the TCP headers of the robots' connections to the broker, passively, while a Wi-Fi experiment runs (F17).

    python3 robotcap.py <out prefix> [--iface br-...] [--until FILE=WORD] [--secs N]     (as root)

One packet socket on the bridge of the broker's container, with a filter in the kernel that lets only TCP to and from
the robots through: about 240 packets a second, of which the first 128 bytes are read. Every packet becomes one line of
<out>.tcp, with no address in it:

    time (us, the clock the commands are stamped with), robot (0 or 2), direction (> to the robot, < from it), sequence
    number, acknowledgement number, window, flags, payload bytes, SACK blocks (left-right, comma separated, or -)

--until: stop once FILE holds WORD (the chain's state); --secs: or after that many seconds. The kernel stamps each packet
with the wall clock; a pair of readings of both clocks, taken every second, moves it to the experiments' clock
(CLOCK_MONOTONIC_RAW). What the kernel had to drop is written to <out>.txt.
"""
import argparse
import ctypes
import json
import socket
import struct
import subprocess
import sys
import time
from pathlib import Path

ROBOTS = {0: "esp0", 2: "esp2"}
SO_TIMESTAMPNS, SO_ATTACH_FILTER, SOL_PACKET, PACKET_STATISTICS = 35, 26, 263, 6


def addresses(results: Path) -> dict:
    """The robots' addresses, from the last finished run's own record (they are kept nowhere else)."""
    runs = sorted((results / "runs").glob("*/run.json"), key=lambda p: p.stat().st_mtime)
    for p in reversed(runs):
        peers = json.loads(p.read_text()).get("peers") or {}
        got = {k: addr.rsplit(":", 1)[0] for addr, n in peers.items() for k, v in ROBOTS.items() if v == n}
        if len(got) == len(ROBOTS):
            return got
    sys.exit(f"no run under {results} names the robots' connections")


def packet_filter(addrs):
    """IPv4 TCP from or to one of addrs, else nothing."""
    ips = [struct.unpack("!I", socket.inet_aton(a))[0] for a in addrs]
    n = len(ips)
    prog = [(0x28, 0, 0, 12), (0x15, 0, 2 * n + 5, 0x0800), (0x30, 0, 0, 23), (0x15, 0, 2 * n + 3, 6), (0x20, 0, 0, 26)]
    prog += [(0x15, 2 * n - k, 0, ip) for k, ip in enumerate(ips)]  # from a robot: on to the last line but one
    prog += [(0x20, 0, 0, 30)]
    prog += [(0x15, n - 1 - k, 0, ip) for k, ip in enumerate(ips[:-1])] + [(0x15, 0, 1, ips[-1])]
    prog += [(0x06, 0, 0, 128), (0x06, 0, 0, 0)]
    return b"".join(struct.pack("HBBI", *x) for x in prog), len(prog)


def sacks(opt: bytes) -> str:
    i = 0
    while i < len(opt):
        k = opt[i]
        if k == 0:
            break
        if k == 1:
            i += 1
            continue
        if i + 1 >= len(opt) or opt[i + 1] < 2:
            break
        n = opt[i + 1]
        if k == 5:
            e = struct.unpack(f"!{(n - 2) // 4}I", opt[i + 2:i + n][:(n - 2) // 4 * 4])
            return ",".join(f"{a}-{b}" for a, b in zip(e[::2], e[1::2]))
        i += n
    return "-"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--data", required=True, help="an experiment's data folder, whose last run names the robots' connections")
    ap.add_argument("--iface", default="")
    ap.add_argument("--until", default="")
    ap.add_argument("--secs", type=float, default=0)
    a = ap.parse_args()
    iface = a.iface or "br-" + subprocess.run(["docker", "network", "ls", "-q", "-f", "name=^pxnet$"], capture_output=True,
                                              text=True, check=True).stdout.strip()
    addr = addresses(Path(a.data))
    who = {socket.inet_aton(ip): k for k, ip in addr.items()}
    s = socket.socket(socket.AF_PACKET, socket.SOCK_RAW, 0)  # it hears nothing until it is bound, with the filter on
    code, n = packet_filter(list(addr.values()))
    buf = ctypes.create_string_buffer(code)
    s.setsockopt(socket.SOL_SOCKET, SO_ATTACH_FILTER, struct.pack("HL", n, ctypes.addressof(buf)))
    s.setsockopt(socket.SOL_SOCKET, SO_TIMESTAMPNS, 1)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 4 << 20)
    s.bind((iface, 0x0003))  # every protocol: only then does it see what the host sends as well
    s.settimeout(0.5)
    path, word = a.until.rsplit("=", 1) if a.until else ("", "")
    t0, kept, dropped, shift, next_clock = time.monotonic(), 0, 0, 0, 0.0
    with open(a.out + ".tcp", "a", buffering=1 << 16) as f, open(a.out + ".txt", "a", buffering=1) as notes:
        notes.write(f"{time.strftime('%FT%T')} start\n")
        while True:
            now = time.monotonic()
            if now >= next_clock:
                x = [(time.clock_gettime_ns(time.CLOCK_REALTIME), time.clock_gettime_ns(time.CLOCK_MONOTONIC_RAW),
                      time.clock_gettime_ns(time.CLOCK_REALTIME)) for _ in range(5)]
                b = min(x, key=lambda v: v[2] - v[0])
                shift = b[1] - (b[0] + b[2]) // 2
                next_clock = now + 1.0
                f.flush()
                _got, lost = struct.unpack("II", s.getsockopt(SOL_PACKET, PACKET_STATISTICS, 8))
                if lost:
                    dropped += lost
                    notes.write(f"{time.strftime('%FT%T')} the kernel dropped {lost}\n")
                if (a.secs and now - t0 > a.secs) or (path and Path(path).exists() and Path(path).read_text().strip() == word):
                    break
            try:
                d, anc, _fl, _ad = s.recvmsg(128, 64)
            except socket.timeout:
                continue
            ts = next((struct.unpack("qq", v[:16]) for lv, ty, v in anc if lv == socket.SOL_SOCKET and ty == SO_TIMESTAMPNS), None)
            if ts is None:
                continue
            ip = d[14:]
            h = (ip[0] & 15) * 4
            src, dst = ip[12:16], ip[16:20]
            k, way = (who[dst], ">") if dst in who else (who.get(src), "<")
            t = ip[h:]
            seq, ack, off, fl, win = struct.unpack("!IIBBH", t[4:16])
            o = (off >> 4) * 4
            size = struct.unpack("!H", ip[2:4])[0] - h - o
            f.write(f"{(ts[0] * 1_000_000_000 + ts[1] + shift) // 1000} {k} {way} {seq} {ack} {win} {fl} {size} {sacks(t[20:o])}\n")
            kept += 1
        notes.write(f"{time.strftime('%FT%T')} end: {kept} packets, {dropped} dropped by the kernel\n")


if __name__ == "__main__":
    main()
