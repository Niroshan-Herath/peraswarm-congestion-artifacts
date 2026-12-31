#!/usr/bin/env python3
"""The emulation's analysis: the per-run table and the per-cell summary of a batch (runner.mjs).

    analyze.py <batch dir>... <out dir>     (WSL: /root/pxenv/bin/python; PX_JOBS=8 for workers)

Our earlier study's measures come from its own code (../aoi/analysis/collect.py: the age at every
tick from the message log, the flocking measures from the trajectory log), so the two papers'
numbers mean the same. Writes:

  runs.csv     one row per run: the job, those measures, the broker's send and drop counters,
               the bulk transfer's throughput during the run, the backlog of every queue
               on the path (RQ1, from the sampler; queues.py), and the run's course: the wait for
               the first command, the mean age in each ten seconds, and the contacts per time in
               which the robots were free to move
  cells.csv    per cell (experiment, link, mechanism, behaviour): the mean over the seeds, with
               a Student-t 95 % interval for the main measures
  effects.csv  every mechanism against QoS 0 on the same link, behaviour and seed (paired,
               ../aoi/analysis/stats.py: the mean difference with its Student-t 95 % interval,
               and the Wilcoxon p), Holm-corrected over the mechanisms on each link, behaviour
               and measure
  summary.md   the main tables, for reading
"""
from __future__ import annotations

import gzip
import json
import os
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats as st

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "aoi" / "analysis"))
sys.path.insert(0, str(HERE))
from collect import LOOP_PERIOD_MS, comm_features, trajectory_features  # noqa: E402
from queues import summary as queue_summary  # noqa: E402
from stats import holm, paired_effect  # noqa: E402

LINKS = ["base", "bw1", "bw05", "bulk2", "bulk10", "d100", "l5"]
MECHS = ["q0", "q1", "newest", "expire", "fqcodel", "prio", "newest-fqcodel", "newest-prio", "sn", "sn-fqcodel", "sn-prio"]
LAYERS = ("queued", "inflight", "mailbox", "notsent", "unacked", "sndbuf", "qdisc", "unread")
MAIN = ["aoi_mean", "aoi_p99", "aoi_gt100", "delivery", "obstacle_hits", "robot_hits", "stale_s",
        "polarization", "coverage", "tick_mean", "ticks_skipped", "bulk_mbps",
        "wait_s", "obstacle_rate", "robot_rate", *[f"aoi_t{k}" for k in range(10, 61, 10)]]
EFFECTS = ["aoi_mean", "aoi_p99", "aoi_gt100", "obstacle_hits", "robot_hits", "stale_s", "polarization", "coverage", "bulk_mbps",
           "obstacle_rate", "robot_rate", "aoi_t60"]
AGE_ROW = re.compile(rb'"type":"commandAge","robot":"([^"]+)","t":([\d.]+),"age":([\d.]+)')


def stream_window(comm: Path, secs: float) -> tuple | None:
    """When the command stream ran, from the first command's send on: in ns of the monotonic clock (the
    sampler's) and in seconds of the wall clock (iperf3's). A run is longer: behind a bulk transfer the
    robots' clients take up to 28 s to connect."""
    with gzip.open(comm, "rt") as f:
        head = json.loads(next(f))
        for line in f:
            r = json.loads(line)
            if r.get("type") == "command":
                mono = int(head["startedAtMonoNs"]) + r["sent"] * 1e6
                wall = pd.Timestamp(head["startedAt"]).timestamp() + r["sent"] / 1e3
                return mono, mono + secs * 1e9, wall, wall + secs
    return None


def bulk_features(path: Path, started: float, ended: float) -> dict:
    """The bulk transfer's send rate and retransmissions between two moments of the wall clock."""
    try:
        b = json.loads(path.read_text())
    except (OSError, ValueError):
        return {}
    t0 = ((b.get("start") or {}).get("timestamp") or {}).get("timesecs")
    out = {"bulk_mbps_all": ((b.get("end") or {}).get("sum_sent") or {}).get("bits_per_second", np.nan) / 1e6}
    if t0 is None:
        return out
    a, z = started - t0, ended - t0
    sent, secs, retr = 0.0, 0.0, 0
    for iv in b.get("intervals") or []:
        s = iv.get("sum") or {}
        lo, hi = s.get("start", 0.0), s.get("end", 0.0)
        overlap = max(0.0, min(hi, z) - max(lo, a))
        if overlap > 0 and hi > lo:
            sent += s.get("bytes", 0) * overlap / (hi - lo)
            secs += overlap
            retr += s.get("retransmits") or 0
    if secs > 0:
        out.update(bulk_mbps=8 * sent / secs / 1e6, bulk_retransmits=retr)
    return out


def course_features(path: Path, n: int, secs: float) -> dict:
    """How a run went over its time, in the loop's own seconds: how long its robots waited for their first
    command, summed over them (a robot has no command until then, so no age counts this time), and the mean
    age in each ten seconds of the run (aoi_t10: the first ten, ..., aoi_t60: the last)."""
    with gzip.open(path) as f:
        rows = AGE_ROW.findall(f.read())
    first: dict = {}
    for robot, t, _ in rows:  # in the order of the ticks
        first.setdefault(robot, float(t))
    out = {"wait_s": sum(first.values()) + (n - len(first)) * secs}
    t, age = np.array([float(r[1]) for r in rows]), np.array([float(r[2]) for r in rows])
    for k in range(10, 61, 10):
        now = age[(t > k - 10) & (t <= k)]
        out[f"aoi_t{k}"] = float(now.mean()) if len(now) else np.nan
    return out


def flatten(rec: dict, data: Path) -> dict:
    job, m = rec["job"], rec["metrics"]
    c = (m.get("comm") or {}).get("commands") or {}
    loop = m.get("loop") or {}
    tick = loop.get("tickMs") or {}
    b = rec.get("broker") or {}
    row = {
        "id": rec["id"], "exp": job["exp"], "behaviour": job["behaviour"], "n": job["n"], "link": job["link"],
        "mech": job["mech"], "seed": job["seed"], "rep": job.get("rep", 1), "sampled": bool(job.get("sample", True)),
        "stack": rec["stack"], "wall_s": rec["wallS"], "loadavg1": rec.get("loadavg1"), "started": rec["startedAt"],
        "coverage": m.get("coverage"), "distance_m": (m.get("distanceM") or {}).get("total"),
        "obstacle_hits": m.get("obstacleContacts"), "robot_hits": m.get("robotContacts"), "stale_s": m.get("staleCommandS"),
        "command_path": m.get("commandPath"), "duration_s": m.get("durationS"),
        "tick_mean": tick.get("mean"), "tick_p99": tick.get("p99"), "tick_max": tick.get("max"),
        "ticks": loop.get("ticks"), "ticks_skipped": loop.get("skipped"),
        "sent": c.get("sent"), "received": c.get("received"), "lost": c.get("lost"), "in_flight": c.get("inFlightAtEnd"),
        "duplicates": c.get("duplicates"), "delivery": c.get("deliveryRatio"),
        # A robot left out of the run's start never receives a command. Its final status says
        # nothing: until the back end ignored them, the errors of ending a QoS 1 connection with
        # commands still arriving (write after end) left every such robot in "error"
        "robots_without_commands": sum(1 for p in (m.get("perRobot") or []) if not p.get("commandsReceived")),
        "robots_error_at_end": sum(1 for p in (m.get("perRobot") or []) if p.get("status") == "error"),
        # the broker: commands dropped on purpose (superseded, expired) and QoS 1 sends (with resends)
        "dropped_superseded": b.get("delivery.dropped.queue_full", 0), "dropped_expired": b.get("delivery.dropped.expired", 0),
        "qos1_sent": b.get("messages.qos1.sent", 0), "qos0_sent": b.get("messages.qos0.sent", 0),
    }
    files = rec.get("files") or {}
    win = stream_window(data / files["comm"], m.get("durationS") or 60.0) if files.get("comm") else None
    if win:
        row["stream_start_s"] = round(win[2] - pd.Timestamp(rec["startedAt"]).timestamp(), 2)  # from the run's start
    if files.get("comm"):
        row.update(comm_features(data / files["comm"], LOOP_PERIOD_MS[60]))
        secs = m.get("durationS") or 60.0
        row.update(course_features(data / files["comm"], job["n"], secs))
        # the robots' time free to move: neither waiting for a first command nor held still by the watchdog.
        # The contacts are given for ten robot-minutes of it, which is what ten robots have in a run without stops,
        # to one decimal: runs with as many contacts, but a few ms more or less of waiting, stay tied in the rank test
        free = (job["n"] * secs - row["wait_s"] - (row["stale_s"] or 0.0)) / 600.0
        for k, hits in (("obstacle_rate", row["obstacle_hits"]), ("robot_rate", row["robot_hits"])):
            row[k] = round(hits / free, 1) if hits is not None and free > 0 else np.nan
    if files.get("traj"):
        row.update(trajectory_features(data / files["traj"]))
    if files.get("bulk"):
        row.update(bulk_features(data / files["bulk"], *(win[2:] if win else (pd.Timestamp(rec[k]).timestamp() for k in ("startedAt", "endedAt")))))
    if files.get("queues") and (data / files["queues"]).exists():
        n, _listeners, layers, cost, udp = queue_summary(data / files["queues"], win and win[:2])
        row["queue_samples"], row["sample_cost_max_ms"] = n, cost
        for k, (mean, mx) in layers.items():
            row[f"q_{k}_mean"], row[f"q_{k}_max"] = mean, mx
        if udp:  # MQTT-SN: datagrams the broker sent, and sends refused for want of buffer
            row["udp_sent"], row["udp_send_errors"] = udp.get("OutDatagrams"), udp.get("SndbufErrors")
    return row


def ci(x) -> tuple[float, float, float, int]:
    x = np.asarray(x, dtype=float)
    x = x[np.isfinite(x)]
    if len(x) == 0:
        return (np.nan, np.nan, np.nan, 0)
    if len(x) < 2 or x.std(ddof=1) == 0:
        return (float(x.mean()), float(x.mean()), float(x.mean()), len(x))
    h = float(st.t.ppf(0.975, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x)))
    return (float(x.mean()), float(x.mean() - h), float(x.mean() + h), len(x))


def cells(df: pd.DataFrame) -> pd.DataFrame:
    out = []
    layer_cols = [f"q_{k}_mean" for k in LAYERS if f"q_{k}_mean" in df]
    for key, g in df.groupby(["exp", "link", "mech", "behaviour", "sampled"]):
        row = dict(zip(["exp", "link", "mech", "behaviour", "sampled"], key), runs=len(g))
        for col in MAIN:
            if col in g:
                mean, lo, hi, n = ci(g[col])
                row.update({col: mean, f"{col}_lo": lo, f"{col}_hi": hi})
        for col in layer_cols:
            row[col] = float(g[col].mean())
        out.append(row)
    res = pd.DataFrame(out)
    res["link"] = pd.Categorical(res["link"], LINKS, ordered=True)
    res["mech"] = pd.Categorical(res["mech"], MECHS, ordered=True)
    return res.sort_values(["exp", "behaviour", "link", "mech"]).reset_index(drop=True)


def is_platform_check(df: pd.DataFrame) -> pd.Series:
    """F3's QoS 0 runs: f1's QoS 0 again, on F3's image and brokers, to show they did not move."""
    return (df.exp == "f3") & (df.mech.astype(str) == "q0")


def effects(df: pd.DataFrame) -> pd.DataFrame:
    """Each mechanism against QoS 0 (experiment f1) on the same link, behaviour and seed.

    F3's QoS 0 runs are compared with f1's in the same way, as a check of the platform (family
    "platform check", corrected apart from the mechanisms)."""
    main = df[df.exp.isin(["f1", "f2", "f3", "f4", "f5"])]
    is_base = (main.exp == "f1") & (main.mech.astype(str) == "q0")
    base = main[is_base].set_index(["link", "behaviour", "seed"])
    out = []
    for (exp, link, beh, mech), g in main[~is_base].groupby(["exp", "link", "behaviour", "mech"], observed=True):
        g = g.set_index(["link", "behaviour", "seed"])
        both = g.index.intersection(base.index)
        if len(both) < 2:
            continue
        family = "platform check" if exp == "f3" and mech == "q0" else "mechanisms"
        for col in EFFECTS:
            if col not in g or col not in base:
                continue
            e = paired_effect(g.loc[both, col].to_numpy(dtype=float), base.loc[both, col].to_numpy(dtype=float))
            out.append({"exp": exp, "link": link, "behaviour": beh, "mech": mech, "family": family, "measure": col, **e})
    res = pd.DataFrame(out)
    if len(res):
        # Holm over each family of comparisons: the mechanisms against QoS 0 on one link, with one
        # behaviour, for one measure (at most ten tests). Over every link at once a family holds
        # about 60 tests per behaviour, and the Wilcoxon test's smallest p with ten seeds
        # (2/1024) could not pass it, however large the effect
        res["p_holm"] = np.nan
        for _, g in res.groupby(["family", "link", "behaviour", "measure"], observed=True):
            res.loc[g.index, "p_holm"] = holm(g["p"].tolist())
    return res


def fmt_ms(v: float) -> str:
    if not np.isfinite(v):
        return "–"
    return f"{v / 1000:.1f} s" if v >= 10_000 else f"{v:,.0f} ms"


def table(c: pd.DataFrame, exp_set: list[str], beh: str, col: str, fmt) -> list[str]:
    sub = c[c.exp.isin(exp_set) & (c.behaviour == beh) & c.sampled]
    mechs = [m for m in MECHS if m in set(sub.mech.astype(str))]
    lines = ["| Link | " + " | ".join(mechs) + " |", "|---" * (len(mechs) + 1) + "|"]
    for link in LINKS:
        r = sub[sub.link.astype(str) == link]
        if r.empty:
            continue
        vals = []
        for mname in mechs:
            x = r[r.mech.astype(str) == mname]
            vals.append(fmt(float(x[col].iloc[0])) if len(x) and col in x else "")
        lines.append(f"| {link} | " + " | ".join(vals) + " |")
    return lines


def write_summary(c: pd.DataFrame, df: pd.DataFrame, out: Path):
    exps = ["f1", "f2", "f3", "f4", "f5"]
    md = [f"# The emulation: {len(df)} runs", ""]
    check = c[is_platform_check(c)]
    c = c[~is_platform_check(c)]  # one QoS 0 column in the tables: f1's
    for beh in sorted(set(c.behaviour)):
        for title, col, fmt in [("Mean command age", "aoi_mean", fmt_ms), ("99th percentile of the age", "aoi_p99", fmt_ms),
                                ("Share of ticks with a command over 100 ms old", "aoi_gt100", lambda v: f"{v:.2f}"),
                                ("Obstacle contacts", "obstacle_hits", lambda v: f"{v:.1f}"),
                                ("Robot time stopped by the watchdog (s, of 600)", "stale_s", lambda v: f"{v:.0f}")]:
            md += [f"## {beh}: {title}", ""] + table(c, exps, beh, col, fmt) + [""]
    if "bulk_mbps" in c:
        md += ["## Bulk throughput during the run (Mbit/s), both behaviours", ""]
        md += table(c.groupby(["exp", "link", "mech", "sampled"], observed=True, as_index=False)
                    .agg(bulk_mbps=("bulk_mbps", "mean")).assign(behaviour="all"), exps, "all", "bulk_mbps",
                    lambda v: f"{v:.2f}" if np.isfinite(v) else "") + [""]
    obs = c[c.exp == "observer"]
    if len(obs):
        md += ["## The sampler's own effect (observer)", "", "| Behaviour | Link | Mechanism | Sampler | Runs | Mean age |", "|---|---|---|---|---|---|"]
        for _, r in obs.iterrows():
            md.append(f"| {r.behaviour} | {r.link} | {r.mech} | {'on' if r.sampled else 'off'} | {r.runs} | {fmt_ms(r.aoi_mean)} |")
        md.append("")
    if len(check):
        md += ["## Platform check: QoS 0 in F3 (its image and brokers) and in F1, same seeds", "",
               "| Behaviour | Link | Runs | Mean age, F3 | Mean age, F1 |", "|---|---|---|---|---|"]
        f1 = c[(c.exp == "f1") & (c.mech.astype(str) == "q0") & c.sampled]
        for _, r in check.iterrows():
            ref = f1[(f1.link == r.link) & (f1.behaviour == r.behaviour)]
            # F1's cell has all ten seeds; effects.csv pairs the seeds the check repeated
            md.append(f"| {r.behaviour} | {r.link} | {r.runs} | {fmt_ms(r.aoi_mean)} | {fmt_ms(float(ref.aoi_mean.iloc[0])) if len(ref) else '–'} |")
        md.append("")
    (out / "summary.md").write_text("\n".join(md) + "\n", encoding="utf-8")


def flatten_in(item: tuple[dict, Path]) -> dict:
    """flatten() for a run of the given batch; the row notes the batch."""
    rec, data = item
    return {**flatten(rec, data), "batch": data.name}


def main():
    if len(sys.argv) < 3:
        sys.exit("usage: analyze.py <batch dir>... <out dir>")
    *datas, out = [Path(a) for a in sys.argv[1:]]
    out.mkdir(parents=True, exist_ok=True)
    # Several batches are read together, e.g. F3's with the main batch whose QoS 0 runs it pairs with
    recs = [(json.loads(x), d) for d in datas for x in (d / "results.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
    ok = [(r, d) for r, d in recs if not r.get("error")]
    failed = [r for r, _ in recs if r.get("error")]
    jobs = int(os.environ.get("PX_JOBS", "1"))
    if jobs > 1:
        from multiprocessing import Pool
        with Pool(jobs) as pool:
            rows = list(pool.imap(flatten_in, ok, chunksize=8))
    else:
        rows = [flatten_in(x) for x in ok]
    df = pd.DataFrame(rows).drop_duplicates("id", keep="last")
    # A run some robots could not join (the back end runs on without them) is not comparable
    df["start_incomplete"] = df.command_path.eq("mixed") | (df.robots_without_commands > 0)
    bad = df[df.start_incomplete]
    if len(bad):
        print(f"{len(bad)} runs started without every robot: {', '.join(bad.id)}", file=sys.stderr)
    df.to_csv(out / "runs.csv", index=False)
    good = df[~df.start_incomplete]
    c = cells(good)
    c.to_csv(out / "cells.csv", index=False)
    e = effects(good)
    e.to_csv(out / "effects.csv", index=False)
    write_summary(c, good, out)
    if failed:
        pd.DataFrame([{"id": r["id"], "error": r["error"]} for r in failed]).to_csv(out / "failed.csv", index=False)
    print(f"{len(df)} runs ({len(failed)} failed attempts, {len(bad)} incomplete starts) -> {out}")


if __name__ == "__main__":
    main()
