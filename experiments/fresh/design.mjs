// Design of the emulation's runs, shared by plan.mjs (which runs to make) and runner.mjs (how to
// make one). The arena, robot and behaviours are our earlier study's (experiments/aoi/design.mjs),
// unchanged; the links and the mechanisms are new.

export { ARENA, ROBOT, BEHAVIOURS } from '../aoi/design.mjs'

/**
 * Links: the robots' access link of a stack (bottleneck.sh), both directions. rate: the
 * bottleneck; delay and loss: netem; bulk: a bulk TCP transfer (iperf3) from the broker's side
 * to the robots' side shares the bottleneck for the whole run. No rate: no emulation at all.
 * Links without a bottleneck of their own get a 1 Gbit/s one, which never queues.
 */
export const LINKS = {
  base: { label: 'Broker, no emulation' },
  // 10 robots at 60 Hz need about 0.96 Mbit/s towards the robots (204 B per command on the wire)
  bw1: { rate: '1mbit', delay: '5ms', label: '1 Mbit/s' },
  bw05: { rate: '512kbit', delay: '5ms', label: '512 kbit/s' },
  bulk2: { rate: '2mbit', delay: '5ms', bulk: true, label: '2 Mbit/s with a bulk transfer' },
  bulk10: { rate: '10mbit', delay: '5ms', bulk: true, label: '10 Mbit/s with a bulk transfer' },
  d100: { rate: '1000mbit', delay: '100ms', label: 'Delay 100 ms' },
  l5: { rate: '1000mbit', delay: '5ms', loss: '5%', label: 'Loss 5 %' },
}

/**
 * Mechanisms: the robots' broker port (stack.sh: 1884 EMQX's defaults, 1885 newest command
 * only, 1886 expiry after 100 ms, 1888 the MQTT-SN gateway over UDP), the robots' protocol
 * (MQTT over TCP unless protocol says mqttsn), the QoS of publish and subscription, and the
 * bottleneck's queue (fifo, fqcodel, prio) with DSCP EF marking of the robots' traffic for prio.
 * The back end publishes over MQTT in every case; only the robots' side changes.
 */
export const MECHANISMS = {
  q0: { port: 1884, qos: 0, queue: 'fifo', label: 'QoS 0 (EMQX defaults)' },
  q1: { port: 1884, qos: 1, queue: 'fifo', label: 'QoS 1 (EMQX defaults)' },
  newest: { port: 1885, qos: 1, queue: 'fifo', label: 'Newest only (QoS 1, 1 in flight, queue of 1)' },
  expire: { port: 1886, qos: 1, queue: 'fifo', label: 'QoS 1, expiry 100 ms' },
  fqcodel: { port: 1884, qos: 0, queue: 'fqcodel', label: 'QoS 0, fq_codel' },
  prio: { port: 1884, qos: 0, queue: 'prio', mark: 'ef', label: 'QoS 0, EF priority' },
  'newest-fqcodel': { port: 1885, qos: 1, queue: 'fqcodel', label: 'Newest only + fq_codel' },
  'newest-prio': { port: 1885, qos: 1, queue: 'prio', mark: 'ef', label: 'Newest only + EF priority' },
  sn: { port: 1888, qos: 0, protocol: 'mqttsn', queue: 'fifo', label: 'MQTT-SN over UDP (QoS 0)' },
  'sn-fqcodel': { port: 1888, qos: 0, protocol: 'mqttsn', queue: 'fqcodel', label: 'MQTT-SN + fq_codel' },
  'sn-prio': { port: 1888, qos: 0, protocol: 'mqttsn', queue: 'prio', mark: 'ef', label: 'MQTT-SN + EF priority' },
}

/** bottleneck.sh's settings for a link and mechanism (null: no emulation). */
export function linkSpec(link, mech) {
  const l = LINKS[link]
  const m = MECHANISMS[mech]
  if (!l.rate) return null
  return [`rate=${l.rate}`, `delay=${l.delay ?? '0ms'}`, `loss=${l.loss ?? '0%'}`, `queue=${m.queue}`, ...(m.mark ? [`mark=${m.mark}`] : [])].join(' ')
}

export const jobId = (j) =>
  [j.exp, j.behaviour, `n${j.n}`, j.link, j.mech, `s${j.seed}`, `r${j.rep}`, `q${j.sample ? 1 : 0}`].join(':')
