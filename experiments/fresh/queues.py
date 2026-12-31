#!/usr/bin/env python3
"""Where a run's command backlog waits (the article's RQ1): summary of a sampler.py file.

For each layer of the path from broker to robots, the mean and the largest backlog over the
run's samples, summed over the ten robots' connections. analyze.py takes the samples of the
command stream alone: behind a bulk transfer the robots' clients need up to 28 s to connect
through its queue, while no commands flow yet. By itself this script takes them all.
  queued     messages in the EMQX sessions' queues (QoS 1 only)
  inflight   QoS 1 messages sent and not yet acknowledged
  mailbox    messages waiting in the EMQX connection processes (not yet handed to TCP)
  notsent    bytes in the broker's TCP send buffers not yet sent
  unacked    bytes sent and not yet acknowledged by the robots' TCP
  sndbuf     MQTT-SN only: buffer memory charged to the gateway's UDP socket, i.e. its
             datagrams still in the link's queues (so it overlaps qdisc). At the socket's
             limit (tb, 212,992 bytes by default) the gateway cannot send to any robot
  qdisc      bytes in the link's queue (the robots' and any bulk transfer's packets)
  unread     bytes the robots' sockets (TCP or UDP) have received and the back end has not
             yet read

For MQTT-SN runs also the broker's UDP counters over the run: datagrams sent (OutDatagrams)
and sends refused for want of buffer (SndbufErrors).

  queues.py <run dir>...
"""
import gzip
import json
import sys


def summary(path, window=None):
    """window: the first and last moment to count, in ns of the monotonic clock the samples carry."""
    rows = [json.loads(line) for line in gzip.open(path, 'rt')]
    if window:
        rows = [r for r in rows if window[0] <= r['t'] <= window[1]]
    layers = {k: [] for k in ('queued', 'inflight', 'mailbox', 'notsent', 'unacked', 'sndbuf', 'qdisc', 'unread')}
    listeners = set()
    for r in rows:
        e = r.get('emqx') or []
        # the gateway's sessions have no listener field: their protocol stands for it
        listeners.update((c.get('listener') or c.get('proto_name'), c.get('inflight_max'), c.get('mqueue_max')) for c in e)
        layers['queued'].append(sum(c.get('mqueue_len') or 0 for c in e))
        layers['inflight'].append(sum(c.get('inflight_cnt') or 0 for c in e))
        layers['mailbox'].append(sum(c.get('mailbox_len') or 0 for c in e))
        layers['notsent'].append(sum(s.get('notsent', 0) for s in r.get('snd', [])))
        layers['unacked'].append(sum(s.get('sq', 0) - s.get('notsent', 0) for s in r.get('snd', [])))
        if 'gw' in r:
            layers['sndbuf'].append((r['gw'] or {}).get('t', 0))
        # 42: is the queue under test (for prio, its backlog includes its two bands')
        layers['qdisc'].append(sum(q.get('backlog') or 0 for q in r.get('tc', []) if q.get('handle') == '42:'))
        layers['unread'].append(sum(s.get('rq', 0) for s in r.get('rcv', [])))
    costs = [r.get('dt', 0) for r in rows]
    out = {k: (round(sum(v) / len(v), 1) if v else None, max(v) if v else None) for k, v in layers.items()}
    udp = [r['udp'] for r in rows if r.get('udp')]
    counters = {k: udp[-1][k] - udp[0][k] for k in udp[0]} if len(udp) > 1 else {}
    return len(rows), sorted(listeners, key=str), out, max(costs) / 1000 if costs else None, counters


def main():
    for d in sys.argv[1:]:
        n, listeners, out, cost, udp = summary(f'{d.rstrip("/")}/queues.jsonl.gz')
        print(d.rstrip('/').split('/')[-1])
        print(f'  {n} samples, slowest {cost:.0f} ms; sessions (listener, inflight max, queue max): {listeners}')
        print('  ' + '  '.join(f'{k} {m}/{x}' for k, (m, x) in out.items() if m is not None) + '   (mean/max)')
        if udp:
            print(f"  UDP: {udp.get('OutDatagrams')} datagrams sent, {udp.get('SndbufErrors')} sends refused")


if __name__ == '__main__':
    main()
