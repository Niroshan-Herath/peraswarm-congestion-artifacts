#!/usr/bin/env python3
"""Queue occupancy along the robots' command path during a run (the article's RQ1).

Every 1/hz seconds, until SIGINT or SIGTERM, writes one JSON line (gzip) with:
  t      CLOCK_MONOTONIC (ns): the clock of the back end's message log (commMetrics hrNow)
  emqx   each robot session: queued (mqueue_len) and in-flight messages, the connection
         process's mailbox, and the messages and bytes it has sent and dropped
  snd    each robot connection's TCP socket at the broker: bytes not yet sent (notsent),
         sent but unacknowledged (unacked), cwnd, smoothed RTT, retransmissions
  rcv    each robot connection's TCP socket at the robots: bytes not yet read (Recv-Q)
  tc     every qdisc on the broker's interface: backlog (bytes, packets), drops, packets sent

With --gateway (the robots use MQTT-SN over UDP, stack.sh's gateway on port 1888) instead:
  emqx   the gateway's robot sessions (the same fields, where EMQX reports them)
  gw     the gateway's one UDP socket, shared by all its clients (ss -m): t, the bytes of its
         datagrams still below it (in the qdisc), against tb, its send buffer; when t reaches
         tb the gateway cannot send at all
  udp    the broker's UDP counters (/proc/net/snmp): datagrams sent, and send errors
  rcv    the robots' UDP sockets: bytes not yet read (Recv-Q), marked u

  sampler.py --mq pf1-mq --rx pf1-api --key ~/pxfresh/stack1/emqx-api --out queues.jsonl.gz [--gateway]

Run it as root (nsenter into the containers' network namespaces).
"""
import argparse
import base64
import gzip
import json
import re
import signal
import subprocess
import time
import urllib.request

PORTS = '( sport >= :1884 and sport <= :1887 )'
RX_PORTS = '( dport >= :1884 and dport <= :1887 )'
GATEWAY_PORT = 1888
ADDR = re.compile(r'(\S+):(\d+)$')
KV = re.compile(r'\b(notsent|unacked|cwnd|rtt|retrans|bytes_acked|bytes_sent|lost|ssthresh):([\d./]+)')
SKMEM = re.compile(r'skmem:\(([^)]*)\)')
SKMEM_ITEM = re.compile(r'([a-z]+)(\d+)')
UDP_KEEP = ('OutDatagrams', 'SndbufErrors', 'InDatagrams', 'RcvbufErrors')


def pid_of(container):
    return subprocess.check_output(['docker', 'inspect', '-f', '{{.State.Pid}}', container], text=True).strip()


def ip_of(container):
    return subprocess.check_output(
        ['docker', 'inspect', '-f', '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}', container], text=True).strip()


def ns(pid, *cmd):
    return subprocess.run(['nsenter', '-t', pid, '-n', *cmd], capture_output=True, text=True, timeout=5).stdout


def sockets(text, info):
    """ss -tnH[iO] lines: Recv-Q, Send-Q, local and peer ports (and tcp_info fields)."""
    out = []
    for line in text.splitlines():
        parts = line.split()
        addrs = [i for i, p in enumerate(parts) if ADDR.search(p)]
        if len(addrs) < 2:
            continue
        a = addrs[0]
        s = {'rq': int(parts[a - 2]), 'sq': int(parts[a - 1]),
             'l': int(ADDR.search(parts[a]).group(2)), 'p': int(ADDR.search(parts[a + 1]).group(2))}
        if info:
            for k, v in KV.findall(line):
                if k == 'rtt':
                    s[k] = float(v.split('/')[0])
                elif k == 'retrans':
                    s[k] = int(v.split('/')[-1])
                else:
                    s[k] = int(v)
        out.append(s)
    return out


def skmem(text):
    """The skmem fields of the first socket in ss -m output, in bytes: t, its datagrams not yet
    freed (still queued below it) and tb, its send buffer; r and rb the same for receiving."""
    m = SKMEM.search(text)
    return {k: int(v) for k, v in SKMEM_ITEM.findall(m.group(1))} if m else None


def udp_counters(pid):
    """The UDP counters of the process's network namespace (/proc/<pid>/net/snmp)."""
    rows = [line.split() for line in open(f'/proc/{pid}/net/snmp') if line.startswith('Udp:')]
    return {k: int(v) for k, v in zip(rows[0][1:], rows[1][1:]) if k in UDP_KEEP}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--mq', required=True)
    ap.add_argument('--rx', required=True)
    ap.add_argument('--key', required=True, help='file with key:secret[:role] for the EMQX API')
    ap.add_argument('--out', required=True)
    ap.add_argument('--hz', type=float, default=10)
    ap.add_argument('--gateway', action='store_true', help="the robots use the broker's MQTT-SN gateway (UDP)")
    a = ap.parse_args()

    key, secret = open(a.key).read().strip().split(':')[:2]
    auth = 'Basic ' + base64.b64encode(f'{key}:{secret}'.encode()).decode()
    mq_pid, rx_pid, mq_ip = pid_of(a.mq), pid_of(a.rx), ip_of(a.mq)
    # The gateway's clients are not among the broker's MQTT clients; one request either way
    sessions = 'gateways/mqttsn/clients' if a.gateway else 'clients'
    url = f'http://{mq_ip}:18083/api/v5/{sessions}?limit=1000&like_clientid=VIRTUAL-'
    keep = ('clientid', 'listener', 'proto_name', 'inflight_max', 'mqueue_max', 'mqueue_len', 'mqueue_dropped',
            'inflight_cnt', 'mailbox_len', 'send_msg', 'send_oct', 'send_msg.dropped', 'send_msg.dropped.queue_full',
            'send_msg.dropped.expired', 'heap_size')
    gw_port = f'sport = :{GATEWAY_PORT}'
    rx_gw_port = f'dport = :{GATEWAY_PORT}'

    stop = []
    signal.signal(signal.SIGTERM, lambda *_: stop.append(1))
    signal.signal(signal.SIGINT, lambda *_: stop.append(1))
    period = 1 / a.hz
    with gzip.open(a.out, 'wt') as f:
        nxt = time.monotonic()
        while not stop:
            t = time.monotonic_ns()
            rec = {'t': t}
            try:
                req = urllib.request.Request(url, headers={'Authorization': auth})
                data = json.load(urllib.request.urlopen(req, timeout=2))['data']
                rec['emqx'] = [{k: c.get(k) for k in keep} for c in data]
            except Exception as e:  # a failed sample is recorded, not fatal
                rec['emqx_error'] = str(e)[:200]
            try:
                if a.gateway:
                    rec['gw'] = skmem(ns(mq_pid, 'ss', '-uanmH', gw_port))
                    rec['udp'] = udp_counters(mq_pid)
                    rec['rcv'] = [dict(s, u=1) for s in sockets(ns(rx_pid, 'ss', '-unH', 'state', 'established', rx_gw_port), False)]
                else:
                    rec['snd'] = sockets(ns(mq_pid, 'ss', '-tinHO', 'state', 'established', PORTS), True)
                    rec['rcv'] = sockets(ns(rx_pid, 'ss', '-tnH', 'state', 'established', RX_PORTS), False)
                rec['tc'] = [{k: q.get(k) for k in ('handle', 'kind', 'backlog', 'qlen', 'drops', 'packets', 'bytes')}
                             for q in json.loads(ns(mq_pid, 'tc', '-s', '-j', 'qdisc', 'show', 'dev', 'eth0') or '[]')]
            except Exception as e:
                rec['ns_error'] = str(e)[:200]
            rec['dt'] = (time.monotonic_ns() - t) // 1000  # sampling cost, us
            f.write(json.dumps(rec, separators=(',', ':')) + '\n')
            nxt += period
            time.sleep(max(0.0, nxt - time.monotonic()))


if __name__ == '__main__':
    main()
