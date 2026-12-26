#!/usr/bin/env node
// Runs a paper-2 plan (plan.mjs) on the stacks started by stack.sh, like the AoI paper's runner
// (experiments/aoi/runner.mjs): one worker per stack takes jobs from a shared queue in a fixed
// random order. For each run it sets the robots' link and the mechanism's queue
// (bottleneck.sh), starts the bulk transfer if the link has one, samples the queues
// (sampler.py) if the job asks for it, runs the simulation test through the real API and
// broker with the mechanism's robot port and QoS, and appends the result to results.jsonl with
// the run's logs and the broker's drop counters. Rerunning resumes: jobs with a result are
// skipped. Touch <data>/STOP to stop after the running jobs. Run as root (nsenter).
//
//   node runner.mjs --plan <plan.jsonl> --stacks 4 [--data ~/pxfresh/<batch>] [--ordered] [--aux-cpus 13-15]

import { execFile, spawn } from 'node:child_process'
import { promisify } from 'node:util'
import { existsSync, mkdirSync, readFileSync, appendFileSync, writeFileSync, renameSync, openSync, closeSync } from 'node:fs'
import { loadavg } from 'node:os'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { ARENA, ROBOT, BEHAVIOURS, LINKS, MECHANISMS, linkSpec, jobId } from './design.mjs'

const run = promisify(execFile)
const HERE = path.dirname(fileURLToPath(import.meta.url))
const args = process.argv.slice(2)
const opt = (name, fallback) => {
  const i = args.indexOf(`--${name}`)
  return i >= 0 && args[i + 1] !== undefined ? args[i + 1] : fallback
}
const PLAN = opt('plan')
const STACKS = Number(opt('stacks', 1))
// Where stack.sh keeps each stack's uploads, set-up and EMQX API key (PXFRESH of stack.sh)
const STACK_DATA = opt('stack-data', process.env.PXFRESH || path.join(process.env.HOME, 'pxfresh'))
const DATA = opt('data', STACK_DATA)
const ORDERED = args.includes('--ordered')
const SHUFFLE_SEED = Number(opt('shuffle-seed', 20261224))
const RESULTS = path.join(DATA, 'results.jsonl')
const RUNS = path.join(DATA, 'runs')
const BULK_PORT = 5201
const BULK_LEAD_MS = 20_000
// CPUs for the bulk transfers and the samplers: none of the stacks' (stack.sh: CPU 0 for the
// database and the runner, then three per stack), so four stacks leave 13-15 to these
const AUX_CPUS = opt('aux-cpus', '13-15')
if (!PLAN) {
  console.error('usage: node runner.mjs --plan plan.jsonl --stacks K [--data DIR]')
  process.exit(2)
}
mkdirSync(RUNS, { recursive: true })

const sleep = (ms) => new Promise((r) => setTimeout(r, ms))
const stamp = () => new Date().toISOString()
const log = (...a) => console.log(stamp().slice(11, 19), ...a)
const inspect = async (container, format) => (await run('docker', ['inspect', '-f', format, container])).stdout.trim()

// ---- Stack ------------------------------------------------------------------------------

class Stack {
  constructor(k) {
    this.k = k
    this.mq = `pf${k}-mq`
    this.rx = `pf${k}-api`
    this.api = `http://127.0.0.1:${3200 + k}`
    this.dir = path.join(STACK_DATA, `stack${k}`)
    this.setupFile = path.join(this.dir, 'setup.json')
  }

  async request(method, url, body, retried = false) {
    const res = await fetch(`${this.api}${url}`, {
      method,
      headers: { 'Content-Type': 'application/json', ...(this.token ? { Authorization: `Bearer ${this.token}` } : {}) },
      body: body === undefined ? undefined : JSON.stringify(body),
    })
    if (res.status === 401 && !retried && this.setup) {
      await this.login()
      return this.request(method, url, body, true)
    }
    const data = await res.json().catch(() => ({}))
    if (!res.ok) throw new Error(`stack ${this.k} ${method} ${url}: ${res.status} ${JSON.stringify(data).slice(0, 300)}`)
    return data
  }

  async login() {
    const { email, password } = this.setup
    const data = await this.request('POST', '/api/auth/login', { email, password }, true)
    this.token = data.token
  }

  /** Broker-wide EMQX counters (one run at a time per stack, so a run's are the difference). */
  async metrics() {
    const [key, secret] = readFileSync(path.join(this.dir, 'emqx-api'), 'utf8').trim().split(':')
    const ip = await inspect(this.mq, '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}')
    const res = await fetch(`http://${ip}:18083/api/v5/metrics`, {
      headers: { Authorization: `Basic ${Buffer.from(`${key}:${secret}`).toString('base64')}` },
    })
    if (!res.ok) throw new Error(`stack ${this.k} EMQX metrics: ${res.status}`)
    const m = (await res.json())[0]
    const keep = {}
    for (const [k, v] of Object.entries(m)) if (/^(delivery\.|messages\.(dropped|delivered|publish|qos|expired))/.test(k)) keep[k] = v
    return keep
  }

  /** Account, arena, robot design and behaviours on this stack (made once, kept in setup.json). */
  async prepare() {
    const save = () => {
      mkdirSync(this.dir, { recursive: true })
      writeFileSync(this.setupFile, JSON.stringify(this.setup, null, 2))
    }
    if (existsSync(this.setupFile)) {
      this.setup = JSON.parse(readFileSync(this.setupFile, 'utf8'))
    } else {
      const email = `experiments@stack${this.k}.test`
      const password = `pf-${Math.random().toString(36).slice(2)}-${Date.now()}`
      await run('docker', ['exec', 'pf-db', 'psql', '-U', 'pf', '-d', `pf${this.k}`, '-qc', `DELETE FROM "User" WHERE email='${email}'`])
      await this.request('POST', '/api/auth/register', { email, password, name: `Experiments ${this.k}` })
      await run('docker', ['exec', 'pf-db', 'psql', '-U', 'pf', '-d', `pf${this.k}`, '-qc',
        `UPDATE "User" SET status='APPROVED', role='SUPER_ADMIN' WHERE email='${email}'`])
      this.setup = { email, password }
      save()
    }
    await this.login()
    if (!this.setup.arenaId) {
      this.setup.arenaId = (await this.request('POST', '/api/environment', ARENA)).data.id
      save()
    }
    if (!this.setup.categoryId) {
      this.setup.categoryId = (await this.request('POST', '/api/robot-catalog/categories', ROBOT)).data.id
      save()
    }
    this.setup.behaviours ??= {}
    for (const [key, b] of Object.entries(BEHAVIOURS)) {
      if (this.setup.behaviours[key]) continue
      const created = await this.request('POST', '/api/robot-catalog/algorithms', {
        name: b.name,
        runtime: 'blocks',
        parameters: { blockConfig: { loop: true, blocks: b.blocks } },
        targets: ['VIRTUAL'],
      })
      this.setup.behaviours[key] = created.data.id
      save()
    }
  }

  async link(job) {
    const spec = linkSpec(job.link, job.mech)
    const script = path.join(HERE, 'bottleneck.sh')
    if (spec) await run('bash', [script, 'set', this.mq, this.rx, spec])
    else await run('bash', [script, 'clear', this.mq, this.rx])
  }

  async linkStats(job) {
    if (!linkSpec(job.link, job.mech)) return null
    try {
      const { stdout } = await run('bash', [path.join(HERE, 'bottleneck.sh'), 'stats', this.mq, this.rx])
      const s = JSON.parse(stdout)
      const brief = (q) => ({ handle: q.handle, kind: q.kind, bytes: q.bytes, packets: q.packets, drops: q.drops, overlimits: q.overlimits, backlog: q.backlog, qlen: q.qlen })
      // A leaf queue's drops count commands and the bulk transfer's packets together
      return { down: s.down.qdisc.map(brief), up: (s.up?.qdisc ?? []).map(brief) }
    } catch (e) {
      return { error: String(e.message ?? e) }
    }
  }

  /**
   * A bulk TCP transfer from the broker's network namespace to the robots' (iperf3, AUX_CPUS).
   * Each stack's server listens in its own namespace, so the stacks' transfers do not meet;
   * the runner stops only the processes it started (pkill would reach every stack's).
   */
  async bulkStart(dir) {
    const [mqPid, rxPid, rxIp] = await Promise.all([
      inspect(this.mq, '{{.State.Pid}}'), inspect(this.rx, '{{.State.Pid}}'),
      inspect(this.rx, '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}'),
    ])
    const server = spawn('taskset', ['-c', AUX_CPUS, 'nsenter', '-t', rxPid, '-n', 'iperf3', '-s', '-1', '-p', String(BULK_PORT)], { stdio: 'ignore' })
    await sleep(500)
    const out = openSync(path.join(dir, 'iperf3.json'), 'w')
    const err = openSync(path.join(dir, 'iperf3.err'), 'w')
    const client = spawn('taskset', ['-c', AUX_CPUS, 'nsenter', '-t', mqPid, '-n', 'iperf3', '-c', rxIp, '-p', String(BULK_PORT), '-t', '600', '-J', '-i', '1'],
      { stdio: ['ignore', out, err] })
    closeSync(out)
    closeSync(err)
    this.bulk = { server, client }
    // A transfer needs 20-30 s to fill a 1000-packet FIFO at 2 Mbit/s; the run measures the
    // queue as it is on a network where a download has been going on for a while
    await sleep(BULK_LEAD_MS)
    if (client.exitCode !== null) throw new Error(`stack ${this.k}: the bulk transfer did not start (${path.join(dir, 'iperf3.json')})`)
  }

  async bulkStop() {
    if (!this.bulk) return null
    const { server, client } = this.bulk
    this.bulk = null
    const ended = new Promise((r) => client.once('exit', r))
    client.kill('SIGINT') // iperf3 writes its JSON summary
    await Promise.race([ended, sleep(5000)])
    client.kill('SIGKILL')
    server.kill('SIGKILL')
  }

  sampleStart(dir, job) {
    const gateway = MECHANISMS[job.mech].protocol === 'mqttsn' ? ['--gateway'] : []
    this.sampler = spawn('taskset', ['-c', AUX_CPUS, '/root/pxenv/bin/python', path.join(HERE, 'sampler.py'),
      '--mq', this.mq, '--rx', this.rx, '--key', path.join(this.dir, 'emqx-api'), '--out', path.join(dir, 'queues.jsonl.gz'), ...gateway],
    { stdio: ['ignore', 'ignore', 'inherit'] })
  }

  async sampleStop() {
    if (!this.sampler) return
    const s = this.sampler
    this.sampler = null
    const ended = new Promise((r) => s.once('exit', r))
    s.kill('SIGTERM')
    await Promise.race([ended, sleep(5000)])
  }
}

// ---- Jobs -------------------------------------------------------------------------------

function submission(stack, job) {
  const s = stack.setup
  const algorithmId = s.behaviours[job.behaviour]
  const m = MECHANISMS[job.mech]
  return {
    testType: 'SIMULATION',
    arenaId: s.arenaId,
    robotType: 'VIRTUAL',
    robotMix: [{ categoryId: s.categoryId, count: job.n, algorithmId }],
    placement: { mode: 'random' },
    algorithmIds: [algorithmId],
    algorithmAllocations: [{ id: algorithmId, count: job.n }],
    seed: job.seed,
    measureCommunication: true,
    recordTrajectory: true,
    // tcpNoDelay also applies to the back end's own (publishing) connection, so it stays on
    // when the robots use MQTT-SN
    channel: { path: 'mqtt', qos: m.qos, tcpNoDelay: true, robotPort: m.port, ...(m.protocol ? { robotProtocol: m.protocol } : {}) },
    actuation: { ageAware: false, localReflex: false },
  }
}

function moveLog(stack, kind, name, dest) {
  if (typeof name !== 'string') return null
  const src = path.join(stack.dir, 'uploads', kind, name)
  if (!existsSync(src)) return null
  renameSync(src, dest)
  return path.relative(DATA, dest)
}

const diff = (after, before) => Object.fromEntries(Object.keys(after).map((k) => [k, after[k] - (before[k] ?? 0)]))

async function runJob(stack, job) {
  const id = jobId(job)
  const dir = path.join(RUNS, id.replace(/:/g, '_'))
  mkdirSync(dir, { recursive: true })
  await stack.link(job)
  if (LINKS[job.link].bulk) await stack.bulkStart(dir)
  else await sleep(500)
  const before = await stack.metrics()
  if (job.sample) stack.sampleStart(dir, job)
  const startedAt = stamp()
  const load = loadavg()[0]
  const t0 = Date.now()
  let test = null
  let testId = null
  try {
    const { data } = await stack.request('POST', '/api/testing/submit', submission(stack, job))
    testId = data.id
    await stack.request('POST', '/api/simulation/start', { testId })
    const deadline = Date.now() + 300_000
    while (Date.now() < deadline) {
      await sleep(2000)
      const res = await stack.request('GET', `/api/testing/${testId}`)
      if (res.data.status === 'COMPLETED' && res.data.report?.metrics) {
        test = res.data
        break
      }
      if (res.data.status === 'FAILED') throw new Error(`run ${testId} failed`)
    }
    if (!test) throw new Error(`run ${testId} did not finish in time`)
  } finally {
    await stack.sampleStop()
    await stack.bulkStop()
  }
  const wallS = (Date.now() - t0) / 1000
  const broker = diff(await stack.metrics(), before)
  const tc = await stack.linkStats(job)
  const m = test.report.metrics
  const files = {
    comm: moveLog(stack, 'comm', m.comm?.log, path.join(dir, 'comm.jsonl.gz')),
    traj: moveLog(stack, 'traj', m.trajectory?.log, path.join(dir, 'traj.jsonl.gz')),
    queues: job.sample && existsSync(path.join(dir, 'queues.jsonl.gz')) ? path.relative(DATA, path.join(dir, 'queues.jsonl.gz')) : null,
    bulk: LINKS[job.link].bulk ? path.relative(DATA, path.join(dir, 'iperf3.json')) : null,
  }
  await stack.request('DELETE', `/api/testing/${testId}`).catch(() => {})
  return { id, job, stack: stack.k, testId, startedAt, endedAt: stamp(), wallS, loadavg1: load, broker, tc, files, metrics: m }
}

// ---- Main -------------------------------------------------------------------------------

function mulberry32(seed) {
  let a = seed >>> 0
  return () => {
    a = (a + 0x6d2b79f5) | 0
    let t = Math.imul(a ^ (a >>> 15), a | 1)
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61)
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296
  }
}

const plan = readFileSync(PLAN, 'utf8').split('\n').filter(Boolean).map((l) => JSON.parse(l))
const done = new Set(
  existsSync(RESULTS)
    ? readFileSync(RESULTS, 'utf8').split('\n').filter(Boolean).map((l) => JSON.parse(l)).filter((r) => !r.error).map((r) => r.id)
    : []
)
const INVALID = path.join(DATA, 'invalid.txt')
if (existsSync(INVALID)) for (const id of readFileSync(INVALID, 'utf8').split('\n').filter(Boolean)) done.delete(id)
const queue = plan.filter((j) => !done.has(jobId(j)))
if (!ORDERED) {
  const random = mulberry32(SHUFFLE_SEED)
  for (let i = queue.length - 1; i > 0; i -= 1) {
    const j = Math.floor(random() * (i + 1))
    ;[queue[i], queue[j]] = [queue[j], queue[i]]
  }
}
const total = queue.length
log(`${plan.length} jobs in the plan, ${done.size} done, ${total} to run on ${STACKS} stacks`)

const stacks = Array.from({ length: STACKS }, (_, i) => new Stack(i + 1))
for (const s of stacks) await s.prepare()
log('stacks ready')

let finished = 0
let failed = 0
const attempts = new Map()
async function worker(stack) {
  while (queue.length) {
    if (existsSync(path.join(DATA, 'STOP'))) return
    const job = queue.shift()
    const id = jobId(job)
    try {
      const result = await runJob(stack, job)
      appendFileSync(RESULTS, JSON.stringify(result) + '\n')
      finished += 1
      const c = result.metrics.comm?.commands
      const b = result.broker
      log(`[${finished + failed}/${total}] s${stack.k} ${id} hits=${result.metrics.obstacleContacts}/${result.metrics.robotContacts} ` +
        `aoi=${c?.ageMs?.mean ?? '-'} p99=${c?.ageMs?.p99 ?? '-'} deliv=${c?.deliveryRatio ?? '-'} ` +
        `dropQ=${b['delivery.dropped.queue_full'] ?? 0} dropX=${b['delivery.dropped.expired'] ?? 0} skip=${result.metrics.loop?.skipped} ${result.wallS.toFixed(0)}s`)
    } catch (e) {
      const n = (attempts.get(id) ?? 0) + 1
      attempts.set(id, n)
      log(`s${stack.k} ${id} FAILED (attempt ${n}): ${e.message}`)
      if (n < 2) queue.push(job)
      else {
        failed += 1
        appendFileSync(RESULTS, JSON.stringify({ id, job, stack: stack.k, error: String(e.message), at: stamp() }) + '\n')
      }
      await sleep(5000)
      await stack.login().catch(() => {})
    }
  }
}
await Promise.all(stacks.map(worker))
for (const s of stacks) await run('bash', [path.join(HERE, 'bottleneck.sh'), 'clear', s.mq, s.rx]).catch(() => {})
log(`finished: ${finished} ok, ${failed} failed`)
