#!/usr/bin/env node
// Writes the jobs of one or more of the emulation's experiments as JSON lines (runner.mjs runs them).
//
//   node plan.mjs <experiment>... > plan.jsonl
//
// All runs: 10 virtual robots, 60 s, our earlier study's arena; seeds block the comparisons between
// links and mechanisms. sample: the queues are sampled during the run (sampler.py).
//   pilot     one run of each kind, to check the set-up
//   pilot2    the bulk-transfer links again, after the link was changed to one segment per packet
//   f1        where the age builds up: the baselines (QoS 0 and 1, EMQX defaults, FIFO) on every
//             link, queues sampled
//   f2        broker mechanisms (newest only, expiry) on every link
//   f4        network mechanisms (fq_codel, EF priority) on the rate-limited links
//   f5        the combinations (newest only with fq_codel or EF priority) on every link
//   observer  the sampler's effect: QoS 0 runs with and without it
//   pilot-sn  the MQTT-SN mechanisms once on each kind of link, to check the set-up
//   f3        the transport: the robots on MQTT-SN over UDP (QoS 0) on every link, and with
//             fq_codel or EF priority on the rate-limited links

import { jobId, LINKS } from './design.mjs'

const seeds = (from, count) => Array.from({ length: count }, (_, i) => from + i)
const SEEDS = seeds(5001, 10)
const MOVING = ['walk', 'flock'] // the behaviours our earlier study found harmed
const ALL_LINKS = Object.keys(LINKS)
const RATE_LIMITED = ['bw1', 'bw05', 'bulk2', 'bulk10']

const job = (o) => ({ exp: o.exp, behaviour: o.behaviour, n: o.n ?? 10, link: o.link, mech: o.mech, seed: o.seed, rep: o.rep ?? 1, sample: o.sample ?? true })
const grid = (exp, links, mechs, behaviours = MOVING, seedList = SEEDS, extra = {}) =>
  behaviours.flatMap((behaviour) => links.flatMap((link) => mechs.flatMap((mech) => seedList.map((seed) => job({ exp, behaviour, link, mech, seed, ...extra })))))

const EXPERIMENTS = {
  pilot: () => grid('pilot', ['base', 'bw1', 'bulk2'], ['q0', 'newest', 'fqcodel', 'newest-prio'], ['walk'], [1]),
  // After the emulated link was changed to one segment per packet: the bulk-transfer links again
  pilot2: () => grid('pilot2', ['bulk2', 'bulk10'], ['q0', 'newest', 'fqcodel', 'prio', 'newest-prio'], ['walk'], [1]),
  f1: () => grid('f1', ALL_LINKS, ['q0', 'q1']),
  f2: () => grid('f2', ALL_LINKS, ['newest', 'expire']),
  f4: () => grid('f4', RATE_LIMITED, ['fqcodel', 'prio']),
  f5: () => grid('f5', ALL_LINKS, ['newest-fqcodel', 'newest-prio']),
  observer: () => [true, false].flatMap((sample) => grid('observer', ['bw1', 'bulk2'], ['q0'], ['walk'], seeds(6001, 10), { sample })),
  'pilot-sn': () => [
    ...grid('pilot-sn', ['base', 'bw1', 'bw05', 'bulk2', 'd100', 'l5'], ['sn'], ['walk'], [1]),
    ...grid('pilot-sn', ['bw05', 'bulk2'], ['sn-fqcodel', 'sn-prio'], ['walk'], [1]),
  ],
  // Plus QoS 0 again on three seeds: F3 runs on a newer image and restarted brokers, and pairs
  // with f1's QoS 0, so these show whether the platform moved
  f3: () => [
    ...grid('f3', ALL_LINKS, ['sn']),
    ...grid('f3', RATE_LIMITED, ['sn-fqcodel', 'sn-prio']),
    ...grid('f3', ALL_LINKS, ['q0'], MOVING, seeds(5001, 3)),
  ],
}

const names = process.argv.slice(2)
if (!names.length || names.some((n) => !EXPERIMENTS[n])) {
  console.error(`usage: node plan.mjs <${Object.keys(EXPERIMENTS).join('|')}>...`)
  process.exit(2)
}
const seen = new Set()
for (const name of names) {
  for (const j of EXPERIMENTS[name]()) {
    const id = jobId(j)
    if (seen.has(id)) continue
    seen.add(id)
    process.stdout.write(JSON.stringify(j) + '\n')
  }
}
