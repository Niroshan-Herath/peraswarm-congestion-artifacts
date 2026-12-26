#!/usr/bin/env python3
"""A minimal capture for nagle_local.sh: TCP segments to or from BROKER_IP:1883 on one interface,
with the kernel's receive timestamps. Writes one line per segment, with no addresses:

    t_ns src_port dst_port seq ack flags payload_len

    tcpcap.py IFACE BROKER_IP SECONDS OUT   (as root)
"""
import socket, struct, sys, time

iface, broker, secs, out = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]
bip = socket.inet_aton(broker)
s = socket.socket(socket.AF_PACKET, socket.SOCK_RAW, socket.htons(0x0003))
s.bind((iface, 0))
SO_TIMESTAMPNS = 35
s.setsockopt(socket.SOL_SOCKET, SO_TIMESTAMPNS, 1)
s.settimeout(0.5)
end = time.monotonic() + secs
rows = []
while time.monotonic() < end:
    try:
        data, anc, _, addr = s.recvmsg(256, socket.CMSG_SPACE(16))
    except socket.timeout:
        continue
    ts = None
    for level, typ, d in anc:
        if level == socket.SOL_SOCKET and typ == SO_TIMESTAMPNS:
            sec, nsec = struct.unpack("qq", d[:16])
            ts = sec * 1_000_000_000 + nsec
    if len(data) < 14 + 20 or struct.unpack("!H", data[12:14])[0] != 0x0800:
        continue
    ip = data[14:]
    ihl = (ip[0] & 15) * 4
    if ip[9] != 6 or (ip[12:16] != bip and ip[16:20] != bip):
        continue
    tot = struct.unpack("!H", ip[2:4])[0]
    tcp = ip[ihl:]
    sp, dp, seq, ack = struct.unpack("!HHII", tcp[:12])
    if 1883 not in (sp, dp):
        continue
    doff = (tcp[12] >> 4) * 4
    flags = tcp[13]
    rows.append(f"{ts} {sp} {dp} {seq} {ack} {flags} {tot - ihl - doff}")
with open(out, "w") as f:
    f.write("\n".join(rows) + "\n")
print(f"{len(rows)} packets")
