#!/usr/bin/env python3
"""The numbers in the article's and the supplement's text, each recomputed from the processed data by a rule.

    python3 text_numbers.py [--data DIR] [--rules FILE] [--text DIR] [--show]
    python3 text_numbers.py --eval RULE ...
    python3 text_numbers.py --collect RAW [--logs DIR]      (rarely needed: see below)

The rules file (default: text_numbers.tsv in the data folder or beside it) has one line per number, in the order of the text:
the source file, the rule and the value as the text prints it, in LaTeX (in the paper's own folder also the words around
it). A rule is a name from named() or an expression of the functions below, such as R("ef","quiet",PI), the ratio of EF's
mean age to unmarked QoS 0's at the three single-board computers. Every rule is computed again from the processed data and
compared with its value; --text also looks for each value, with the words around it, in the paper's sources.

Settings: "ef" the repeats in which the computers had a Block Ack agreement for the setting's class, "ef~" those in which
they had declined one, "ef*" both. Loads: "quiet", "bulk" (the download from the laptop), "pibulk" (the transfer between two
computers); BOTH the last two. Devices: PI the computers, ROB the robots, ALL. Several of anything go in parentheses, and
the result is then the range over them. By default the marked settings are pooled over F13, F17 and F18 (EXPS), and what
the capture shows is F17's (MAIN).

Of the emulation, E("aoi_mean","newest","bw1") is a cell's mean of a column of analysis/cells.csv, and ev() the same as a plain number for
further reckoning; RUNS() and rv() average a column of analysis/runs.csv. The names of its links and mechanisms are above those functions.

--collect reads what the processed data do not hold from the raw records (RAW/<experiment>/runs and capture/parts, and
<logs>/<experiment>/adapters.csv, the laptop's own counters) and writes it to <data>/analysis/run_facts.json: per run the
Wi-Fi channel, the devices' signal, the bound of the clocks' error, the broker's retransmissions, the receivers' common
silences and the commands held back at the robots, per capture how much was kept and lost, and the laptop's link rates and
other traffic.
"""
import argparse
import csv
import json
import math
import re
import sys
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from pathlib import Path

import numpy as np

import f6
import robot_stops
import wifi_tables as wt
from sniff_agreements import declined_runs, setting_of

DATA = Path(__file__).resolve().parents[2] / "data"
PI, ROB = ("opi14", "opi20", "opi21"), ("robot 0", "robot 2")
ALL, BOTH = ROB + PI, ("bulk", "pibulk")
ESP = wt.ROBOT_IDS
EXPS, MAIN = ("f13", "f17", "f18"), "f17"
LOADED = ("f13", "f17")  # the experiments with marked settings behind the loads
KEPT = LOADED + ("kept",)  # the same without the runs of a robot whose MQTT library had lost its place (astray())
SECOND = ("f13", "f14", "f15", "f16", "f17", "f18")
CAPTURED = ("f13", "f14", "f16", "f17", "f18")


# ---- numbers as the text prints them --------------------------------------------------------------------
def fnum(x, nd=0):
    """With a thin comma in the thousands and a true minus sign."""
    s = f"{abs(x):,.{nd}f}".replace(",", "{,}")
    return ("$-$" if x < 0 and float(f"{x:.{nd}f}") != 0 else "") + s


def rng(x, nd=0, scale=1.0):
    """The smallest and the largest, or one number if they print the same."""
    lo, hi = fnum(min(x) * scale, nd), fnum(max(x) * scale, nd)
    return lo if lo == hi else f"{lo}--{hi}"


WORDS = ("none", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten")
WORD = lambda n: WORDS[int(n)] if int(n) < len(WORDS) else fnum(int(n))  # noqa: E731
tup = lambda x: x if isinstance(x, tuple) else (x,)  # noqa: E731
over_ = lambda f, c, load, devs: [f(a, b, d) for a in tup(c) for b in tup(load) for d in tup(devs)]  # noqa: E731


# ---- the records --------------------------------------------------------------------------------------------
class Rows:
    """The runs of some experiments, with the marked settings apart by agreement, and (*) together."""

    def __init__(self, exps):
        self.exps = [e for e in exps if (DATA / e / "results.jsonl").exists()]
        self.rows = wt.pooled(DATA, self.exps)
        if "kept" in exps:
            gone = astray(tuple(self.exps))
            self.rows = [{**r, "receivers": {k: v for k, v in r["receivers"].items() if (r["exp"], r["id"], k) not in gone}} for r in self.rows]
        self.eff = wt.paired_effects(self.rows)
        self.whole = [{**r, "cond": r["cond"].rstrip(wt.DECLINED)} for r in self.rows]
        self.eff_whole = wt.paired_effects(self.whole)
        self.air = wt.on_air(DATA, self.exps)
        self.rate, self.vs = {}, {}

    def pick(self, c):
        return (self.whole, self.eff_whole, c[:-1]) if c.endswith("*") else (self.rows, self.eff, c)

    def val(self, c, load, dev, m):
        rows, _e, c = self.pick(c)
        v = wt.values(rows, c, load, dev, m)
        if not v:
            raise KeyError(f"no {c}-{load}")
        return v

    def ratio(self, c, load, dev, m="ageMean", against="q0"):
        rows, eff, c = self.pick(c)
        if against != "q0":
            k = (id(rows), c, against)
            if k not in self.vs:
                self.vs[k] = f6.paired_effects([r for r in rows if r["cond"] in (c, against)], against, wt.GROUPS)
            eff = self.vs[k]
        e = wt.find(eff, load, c, dev, m)
        if not e or "ratio" not in e:
            raise KeyError(f"no ratio {c}-{load}")
        return e

    def rates(self, c, load):
        rows, _e, c = self.pick(c)
        if (id(rows), load) not in self.rate:
            self.rate[(id(rows), load)] = wt.rates(rows, load)
        by, fam = self.rate[(id(rows), load)]
        if c not in by:
            raise KeyError(f"no rate {c}-{load}")
        return list(by[c].values()), next((e for e in fam if e["cond"] == c), None)


@lru_cache(None)
def pool(exps):
    return Rows(exps)


of = lambda exps: pool(tup(exps))  # noqa: E731


@lru_cache(None)
def js(path):
    """A JSON file under the data folder."""
    return json.loads((DATA / path).read_text(encoding="utf-8"))


@lru_cache(None)
def text(path):
    return (DATA / path).read_text(encoding="utf-8")


@lru_cache(None)
def lines(path):
    """The records of a JSON-lines file under the data folder."""
    return [json.loads(x) for x in text(path).splitlines() if x.strip()]


def SAYS(path, pattern, i=0, nd=None):
    """What a report says: the i-th match of the pattern's group, as it stands or rounded to nd decimals."""
    x = re.findall(pattern, text(path))[i]
    return x if nd is None else fnum(float(x), nd)


def md_table(t, start):
    """The Markdown table whose header line begins with start: its rows, each a list of its cells."""
    lines = t.splitlines()
    i, rows = next(k for k, ln in enumerate(lines) if ln.startswith(start)), []
    for ln in lines[i + 2:]:
        if not ln.startswith("|"):
            break
        rows.append([c.strip() for c in ln.strip().strip("|").split("|")])
    return rows


def row(rows, *keys):
    r = [x for x in rows if all(x[i] == k for i, k in enumerate(keys))]
    assert len(r) == 1, (keys, len(r))
    return r[0]


def med(cell):
    """'13496: 2678 (2441-2779)' -> 13496, 2678, 2441, 2779"""
    return tuple(int(x.replace(",", "")) for x in re.match(r"([\d,]+): (-?\d+) \((-?\d+)-(-?\d+)\)", cell).groups())


def last_rows(exp):
    """The last good row of each run of an experiment's results."""
    rows = {}
    for r in lines(f"{exp}/results.jsonl"):
        if "error" not in r:
            rows[r["id"]] = r
    return list(rows.values())


@lru_cache(None)
def astray(exps=LOADED):
    """The runs of a robot in which its MQTT library had lost its place in the byte stream (wifi_tables.lost_place()):
    (experiment, run, robot) -> how many of the 3,600 commands are missing."""
    out = {}
    for e in exps:
        for r in last_rows(e):
            out.update({(e, r["id"], d): n for d, n in wt.lost_place(r).items()})
    return out


facts = lambda exp: js("analysis/run_facts.json")["runs"][exp]  # noqa: E731
agreements = lambda exp: js(f"{exp}/capture/agreements.json")  # noqa: E731
holds = lambda exp=None: js(f"{exp or MAIN}/capture/holds.json")  # noqa: E731
cfend = lambda exp=None: js(f"{exp or MAIN}/capture/cfend.json")["settings"]  # noqa: E731
checks = lambda exp=None: js(f"{exp or MAIN}/capture/checks.json")  # noqa: E731


# ---- the emulation (analysis/cells.csv, effects.csv, runs.csv) --------------------------------------------------
# links: base, bw1, bw05 (512 kbit/s), bulk2, bulk10 (2 and 10 Mbit/s with a bulk transfer), d100, l5; behaviours: walk, flock
@lru_cache(None)
def table(name):
    with open(DATA / "analysis" / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


@lru_cache(None)
def cells():
    """The cell means by mechanism, link and behaviour, without the sampler's check and F3's repeat of QoS 0."""
    return {(r["mech"], r["link"], r["behaviour"]): r for r in table("cells.csv") if r["exp"] != "observer" and (r["exp"], r["mech"]) != ("f3", "q0")}


def ev(what, mech, link, beh="walk"):
    """One cell mean, as a number; of several columns, their sum."""
    return sum(float(cells()[(mech, link, beh)][c]) for c in tup(what))


def E(what, mech, link, beh="walk", nd=0, per=1.0, to=None):
    """A measure's cell means, divided by per and rounded to a multiple of to: the range over mechanisms, links and behaviours."""
    x = [ev(what, a, b, c) / per for a in tup(mech) for b in tup(link) for c in tup(beh)]
    return rng([round(v / to) * to for v in x] if to else x, nd)


def BASELINE(what, measure, beh="walk", least=0.0, most=1e9, nd=2):
    """The cells whose commands were least to most ms old on average against the unimpaired link (QoS 0's runs there), paired by seed, by the
    Wilcoxon signed-rank test without a correction: "n" how many cells, "differ" how many of them with a p below 0.05, "low" and "high" the
    smallest and the largest p, "mean" the range of the cells' means, "diff" that of the mean differences."""
    from scipy import stats
    main_ = lambda r: r["exp"] != "observer" and (r["exp"], r["mech"]) != ("f3", "q0") and r["behaviour"] == beh  # noqa: E731
    runs = defaultdict(dict)
    for r in table("runs.csv"):
        if main_(r):
            runs[(r["mech"], r["link"])][r["seed"]] = float(r[measure])
    base, p, d, m = runs[("q0", "base")], [], [], []
    for k, v in runs.items():
        if k != ("q0", "base") and least <= ev("aoi_mean", *k, beh) <= most:
            x = np.array([v[i] - base[i] for i in sorted(v) if i in base])
            p.append(float(stats.wilcoxon(x).pvalue) if np.any(x) else 1.0)
            d.append(float(x.mean()))
            m.append(float(np.mean(list(v.values()))))
    return {"n": lambda: fnum(len(p)), "differ": lambda: WORD(sum(x < 0.05 for x in p)), "low": lambda: fnum(min(p), nd), "high": lambda: fnum(max(p), nd), "mean": lambda: rng(m, nd), "diff": lambda: rng(d, nd)}[what]()


def FOLLOWS(measure, beh="walk"):
    """Spearman's rank correlation of a measure with the mean age over the cells of a behaviour."""
    from scipy import stats
    k = [k for k in cells() if k[2] == beh]
    return fnum(float(stats.spearmanr([ev("aoi_mean", *x) for x in k], [ev(measure, *x) for x in k]).statistic), 2)


def UNDER(bound, what, mech, link, beh="walk", per=1.0):
    """The bound, if all these cell means are below it."""
    x = max(ev(what, a, b, c) / per for a in tup(mech) for b in tup(link) for c in tup(beh))
    return f"{bound:g}" if x < bound else f"not under {bound:g}, but {x:.4g}"


def rv(what, mech, link, beh="walk", exp=None):
    """The mean of a column of runs.csv over a cell's runs, as a number; of several behaviours, over all their runs."""
    main_ = lambda r: r["exp"] != "observer" and (r["exp"], r["mech"]) != ("f3", "q0")  # noqa: E731
    return float(np.mean([float(r[what]) for r in table("runs.csv") if (r["mech"], r["link"]) == (mech, link) and r["behaviour"] in tup(beh) and (r["exp"] == exp if exp else main_(r))]))


def RUNS(what, mech, link, beh="walk", nd=0, per=1.0, exp=None):
    """A column of runs.csv: the range of the cells' means over mechanisms, links and behaviours."""
    return rng([rv(what, a, b, c, exp) / per for a in tup(mech) for b in tup(link) for c in tup(beh)], nd)


def START(what, link, mech=("q0", "q1", "newest", "expire", "sn")):
    """From a run's start to its first command, s, over the runs on a link with these mechanisms (those with a FIFO on the link):
    their "median" or "range"."""
    x = [float(r["stream_start_s"]) for r in table("runs.csv") if r["link"] == link and r["mech"] in tup(mech)]
    return rng(x) if what == "range" else fnum(float(np.median(x)))


def FRESH(what, beh="walk", nd=1, within=27, link=("bw1", "bulk2", "bulk10")):
    """A measure over the mechanisms that kept the commands' mean age within so many ms on these links; "p": the largest
    Holm-corrected p of their differences from QoS 0 in obstacle contacts per free time (walk), polarisation and robot contacts (flock), rounded up."""
    k = [k for k in cells() if k[1] in link and k[2] in tup(beh) and k[0] != "q0" and ev("aoi_mean", *k) <= within]
    if what != "p":
        return rng([ev(what, *x) for x in k], nd)
    ms = {"walk": ("obstacle_rate",), "flock": ("polarization", "robot_hits")}
    p = max(float(r["p_holm"]) for r in table("effects.csv") if (r["mech"], r["link"], r["behaviour"]) in k and r["family"] == "mechanisms" and r["measure"] in ms[r["behaviour"]])
    return fnum(math.ceil(p * 10 ** nd) / 10 ** nd, nd)


def AGED(what, least, nd=0, per=1.0, beh="flock"):
    """A measure over the cells whose commands were at least so many ms old in the mean."""
    return rng([ev(what, *k) / per for k in cells() if k[2] == beh and ev("aoi_mean", *k) >= least], nd)


def WITHIN(*pairs):
    """How far apart the mean ages of two cells of the emulation (mechanism, link) are at most, % of the second, rounded up: of these pairs of
    cells, or, with none named, of the flocks' cell and the random walks' on the same link with the same mechanism."""
    pairs = pairs or [((m, k, "flock"), (m, k, "walk")) for m, k, b in cells() if b == "walk"]
    return fnum(math.ceil(max(100 * abs(ev("aoi_mean", *a) / ev("aoi_mean", *b) - 1) for a, b in pairs)))


def AGES(link):
    """A row of the table of the mean ages (random walk): ms, from a second on seconds; bold up to 38 ms, the ages at which the walk did about as well as on the
    unimpaired link; a dash where nothing ran."""
    out = []
    for m in ("q0", "q1", "newest", "expire", "fqcodel", "prio", "newest-fqcodel", "newest-prio", "sn", "sn-fqcodel", "sn-prio"):
        x = ev("aoi_mean", m, link) if (m, link, "walk") in cells() else None
        out.append("--" if x is None else f"{x / 1000:.1f}\\,s" if x >= 999.5 else f"\\textbf{{{x:.0f}}}" if x < 38.5 else f"{x:.0f}")
    return " & ".join(out)


def sec(x, ms=1000):
    """An age in ms, or from ms on in seconds with one decimal."""
    return f"{fnum(x)}\\,ms" if x < ms else f"{x / 1000:.1f}\\,s"


def qos0(exp, link, beh="walk", sampled="True"):
    """QoS 0's mean ages in one batch, by seed."""
    return {r["seed"]: float(r["aoi_mean"]) for r in table("runs.csv")
            if (r["exp"], r["mech"], r["link"], r["behaviour"], r["sampled"]) == (exp, "q0", link, beh, sampled)}


def PLATFORM(link):
    """A row of the platform check: QoS 0 in F3 and in F1 on F3's seeds, random walk and flocking."""
    out = []
    for b in ("walk", "flock"):
        a, z = qos0("f3", link, b), qos0("f1", link, b)
        out += [np.mean(list(a.values())), np.mean([z[k] for k in a])]
    return " & ".join(sec(x) for x in out)


def OBSERVER(what, link):
    """The sampler's own effect: the mean age with it "off" or "on", the runs' "range" (s), and on less off, paired by seed ("diff", s)."""
    off, on = qos0("observer", link, sampled="False"), qos0("observer", link, sampled="True")
    if what in ("off", "on"):
        return sec(np.mean(list({"off": off, "on": on}[what].values())))
    if what == "range":
        return rng([*off.values(), *on.values()], scale=1e-3)
    k = sorted(set(off) & set(on))
    e = wt.paired_effect(np.array([on[i] for i in k]), np.array([off[i] for i in k]))
    return tuple(f"{e[x] / 1000:+.1f}" for x in ("diff", "lo", "hi"))


def SAMPLED(what):
    """How often a second the sampler read the queues in a run: the median or the range over the runs."""
    x = [float(r["queue_samples"]) / float(r["duration_s"]) for r in table("runs.csv") if r["sampled"] == "True"]
    return fnum(np.median(x), 1) if what == "median" else rng(x, 1)


def COUNT(*exps):
    """The runs of these experiments: of the emulation's batches (emu:f1, or emu for all), or of the Wi-Fi experiments."""
    emu = lambda e: sum(e == "emu" or r["exp"] == e[4:] for r in table("runs.csv"))  # noqa: E731
    return fnum(sum(emu(e) if e.startswith("emu") else len(last_rows(e)) for e in exps))


# ---- the preliminary experiments' tables, the sender on the laptop alone, and the robots' actuators ----------------------------
TICK = ("esp0", "esp2", "f6-14a", "f6-14b", "f6-14c", "f6-20a", "f6-20b", "f6-20c", "f6-21a", "f6-21b")  # a tick's commands in order


def position(exp, c, m="ageMean"):
    """Per run a list over the ten receivers in the tick's order; exp "nagle-local": the laptop alone (c: q0, q0nd, q1), or there
    F7's stream to two receivers (c: f7-q0, f7-q0nd)."""
    if exp == "nagle-local":
        runs = lines(f"nagle-local/results{'-f7' * c.startswith('f7')}.jsonl")
        return [[p[m] for p in r["pos"]] for r in runs if r["tag"].rsplit("-r", 1)[0] == c]
    return [[r["receivers"][k][m] for k in TICK] for r in last_rows(exp) if (r["cond"], r["load"]) == (c, "quiet")]


def POSITIONS(exp, c):
    """A row of the table of the ages by place in the tick."""
    return " & ".join(f"{x:.1f}" for x in np.mean(position(exp, c), axis=0))


def EACH(exp, c, load, dev, m="ageMean"):
    """Every run's mean age at a device, from the smallest on."""
    x = [fnum(v) for v in sorted(of(exp).val(c, load, dev, m).values())]
    return ", ".join(x[:-1]) + " and " + x[-1]


def ECHO(*exps):
    """The fastest clock echo in an experiment's best run and in its median run (ms): the range over the experiments."""
    x = []
    for e in exps:
        fastest = [min(v["rttMinMs"] for v in (r.get("receivers") or r["robots"]).values()) for r in last_rows(e)]
        x.append((min(fastest), float(np.median(fastest))))
    return " & ".join(rng([v[i] for v in x], 1) + "\\,ms" for i in (0, 1))


def SPREAD(exp, c, load, dev, m="ageMean", nd=0, per=1.0):
    """The smallest and the largest of the runs' values at a device."""
    return rng([v / per for v in of(exp).val(c, load, dev, m).values()], nd)


def OLDER(c, exp, devs=ALL, nd=0, load="quiet"):
    """How many ms older a setting's commands were than unmarked QoS 0's, in the means over the runs: the range over the devices."""
    mean = lambda k, d: float(np.mean(list(of(exp).val(k, load, d, "ageMean").values())))  # noqa: E731
    return rng([mean(c, d) - mean("q0", d) for d in tup(devs)], nd)


def LEVELS(c, exp="f12", m="ageMean"):
    """A row per device: the mean over the runs and their range (ages), or the mean alone (99th percentiles)."""
    out = []
    for d in ALL:
        x = list(of(exp).val(c, "quiet", d, m).values())
        one = lambda v: fnum(v, 1 if v < 100 else 0)  # noqa: E731
        out.append(f"{one(np.mean(x))} ({fnum(min(x))}--{fnum(max(x))})" if m == "ageMean" else fnum(np.mean(x)))
    return " & ".join(out)


def cell(r, lo, hi, star):
    """A ratio with its interval: two decimals, from 5 on one."""
    n = lambda x: f"{x:.{1 if r >= 5 else 2}f}"  # noqa: E731
    return f"{n(r)} ({n(lo)}--{n(hi) if hi < 10 else f'{hi:.1f}'})" + "*" * bool(star)


def VERSUS(c, against="q0", exp="f12"):
    """A row per device: the paired ratio of the mean ages with its interval, * if significant (Holm, over the settings compared)."""
    e = [of(exp).ratio(c, "quiet", d, against=against) for d in ALL]
    return " & ".join(cell(x["ratio"], x["ratio_lo"], x["ratio_hi"], x["p_log_holm"] < 0.05) for x in e)


def ONAIR(c, exp="f12", against=None):
    """A row of what the capture counted: the frames given up per minute at each device, the laptop's bursts a second and CF-Ends a
    minute; with against, the ratios to that setting, paired by repeat."""
    t = text(f"{exp}/capture/holds_by_device.md").split("## 8. ")[1]
    cols = ("Bursts/s", "CF-End", "opi14", "opi20", "opi21", "esp0", "esp2")
    if against:
        r = dict(zip(cols, row(md_table(t, "| Load | Ratio |"), "quiet", f"{c} / {against}")[2:]))
        v = {k: [float(y) for y in re.match(r"([\d.]+) \[([\d.]+), ([\d.]+)\], p ([\d.]+)", x).groups()] for k, x in r.items()}
        return " & ".join(cell(*v[k][:3], v[k][3] < 0.05) for k in ("esp0", "esp2", "opi14", "opi20", "opi21", "Bursts/s", "CF-End"))
    r = dict(zip(cols, row(md_table(t, "| Setting | Bursts/s |"), f"{c}-quiet")[1:]))
    v = {k: re.match(r"([\d.]+) \(([\d.]+)–([\d.]+)\)", x).groups() for k, x in r.items()}
    return " & ".join([f"{fnum(float(v[k][0]))} ({v[k][1]}--{v[k][2]})" for k in ("esp0", "esp2", "opi14", "opi20", "opi21")] + [v["Bursts/s"][0], fnum(float(v["CF-End"][0]))])


def ACT(what, load, c, robot, exp="f15"):
    """F15's age at the robots' actuators, a number: the mean over a robot's runs of a column ("aoiMean", "over100", "used"), the least
    ("firstUseMin") or the greatest ("loopMaxGapMs"); "range": the smallest and the largest mean age of a run, over all the robots given."""
    x = [r for r in lines(f"{exp}/serial.jsonl") if "error" not in r and (r["load"], r["cond"]) == (load, c) and r["robot"] in tup(robot)]
    if what == "range":
        return rng([r["aoiMean"] for r in x])
    return float({"firstUseMin": min, "loopMaxGapMs": max}.get(what, np.mean)([r[what] for r in x]))


def F7(load, c, robot, what="age"):
    """F7's mean age at a robot's actuator in ms, or its loop's longest pause ("loop"), from its report: a number."""
    r = row(md_table(text("f7/report.md"), "| Load | Setting | Robot |"), load, c, robot)
    return float(r[4].split()[0] if what == "age" else r[11])


def ACTDIFF(load, robot, nd=0, exp="f15"):
    """EF less QoS 0 at a robot's actuator, paired by repeat: how much younger, and the Wilcoxon p."""
    v = defaultdict(dict)
    for r in lines(f"{exp}/serial.jsonl"):
        if "error" not in r and (r["load"], r["robot"]) == (load, robot):
            v[r["cond"]][r["rep"]] = r["aoiMean"]
    k = sorted(set(v["ef"]) & set(v["q0"]))
    e = wt.paired_effect(np.array([v["ef"][i] for i in k]), np.array([v["q0"][i] for i in k]))
    return fnum(-e["diff"], nd), f"{e['p']:.3f}"


def STALLED(what, exp="f7", load="bulk", least=1000):
    """The robots' runs in which the control loop stopped for at least so many ms (serial.jsonl): their number ("runs"), how many of
    them were under EF ("ef"), and how long the loops stopped, s ("s")."""
    x = [(r["loopMaxGapMs"] / 1000, r["cond"]) for r in lines(f"{exp}/serial.jsonl") if r["load"] == load and r["loopMaxGapMs"] >= least]
    return rng([a for a, _c in x], 1) if what == "s" else fnum(len([c for _a, c in x if what == "runs" or c == what]))


def LISTENING(load, c):
    """A row of the check of newest only on the robots (checks-before/esp32.jsonl): the ranges over its runs and both robots."""
    x = [v for r in lines("checks-before/esp32.jsonl") if (r["load"], r["cond"]) == (load, c) for v in r["robots"].values()]
    g = lambda k: [v[k] + 1e-9 for v in x]  # (half up)  # noqa: E731
    many = lambda k: rng(g(k), 0) + "\\,ms" if min(g(k)) < 1000 and max(g(k)) < 5000 else (lambda a, b: f"{a:.{2 if a < 1 else 1}f}--{b:.1f}\\,s")(min(g(k)) / 1000, max(g(k)) / 1000)  # noqa: E731
    return " & ".join((many("ageMean"), many("ageP99"), rng(g("delivered"), 2), sec(max(g("maxGapMs")))))


def PINGS(what, tos="0xb8", load="bulk"):
    """The pings of the check before the experiments: the computers' median round trips ("rttMedianMs") or losses ("lostPct")."""
    return rng([p[what] for p in js("checks-before/pings.json")["pings"] if (p["tos"], p["load"]) == (tos, load)])


def IDLE(devs):
    """The idle pings of F8c's check (f8c/idle_pings.txt): the range of the devices' median round trips in its three phases, ms."""
    return rng([float(x) for d in tup(devs) for x in re.findall(rf"(?m)^ *{d} .*? median +([\d.]+)", text("f8c/idle_pings.txt"))], 1)


# ---- the commands' ages, delivery and stops, and the transfers -------------------------------------------------
def A(c, load="quiet", devs=PI, nd=0, exps=EXPS, m="ageMean"):
    """Mean ages in ms: the range of the devices' means over the runs."""
    return rng(over_(lambda a, b, d: float(np.mean(list(of(exps).val(a, b, d, m).values()))), c, load, devs), nd)


def As(c, load="bulk", devs=PI, nd=1, exps=EXPS, m="ageMean"):
    """The same in seconds."""
    return rng(over_(lambda a, b, d: float(np.mean(list(of(exps).val(a, b, d, m).values()))) / 1000, c, load, devs), nd)


def Pm(c, load="quiet", devs=PI, nd=0, exps=EXPS):
    """99th percentiles in ms: the range of the devices' medians over the runs."""
    return rng(over_(lambda a, b, d: float(np.median(list(of(exps).val(a, b, d, "ageP99").values()))), c, load, devs), nd)


def Amed(c, load=BOTH, devs=ROB, nd=0, exps=LOADED, per=1.0):
    """The runs' mean ages: the range of the devices' medians over the runs."""
    return rng(over_(lambda a, b, d: float(np.median(list(of(exps).val(a, b, d, "ageMean").values()))) / per, c, load, devs), nd)


def EVERY(what, c=("ef*", "cs6*"), load=BOTH, group="robots", nd=2, exps=LOADED):
    """The ratios of single runs to the unmarked run of their repeat, over settings and loads together: "median", "n", or how many are
    "above" 1."""
    x = [v[k] / u[k] for a in tup(c) for b in tup(load) for v, u in [(of(exps).val(a, b, group, "ageMean"), of(exps).val("q0", b, group, "ageMean"))] for k in v if k in u]
    return {"median": lambda: fnum(float(np.median(x)), nd), "n": lambda: fnum(len(x)), "above": lambda: fnum(sum(v > 1 for v in x))}[what]()


def R(c, load="quiet", devs=PI, nd=2, exps=EXPS, m="ageMean", against="q0"):
    """Ratios to unmarked QoS 0 in the same repeat: the range of the devices' geometric means."""
    return rng(over_(lambda a, b, d: of(exps).ratio(a, b, d, m, against)["ratio"], c, load, devs), nd)


def SIG(c, load="quiet", devs=PI, exps=EXPS, against="q0"):
    """How many of the ratios are significant (Holm)."""
    x = over_(lambda a, b, d: of(exps).ratio(a, b, d, "ageMean", against).get("p_log_holm", 1) < 0.05, c, load, devs)
    return f"{sum(x)} of {len(x)}"


def WITH(c, load, dev, m="ageMean", nd=2, exps=EXPS, part="both"):
    """A marking's ratio to unmarked in the repeats with an agreement for its class, over that in the repeats without one: the
    geometric means, with Welch's 95% interval (they are different repeats)."""
    from scipy import stats
    x = []
    for a in (c, c + "~"):
        v, u = (of(exps).val(k, load, dev, m) for k in (a, "q0"))
        x.append(np.log([v[k] / u[k] for k in v if k in u]))
    a, b = x
    va, vb = a.var(ddof=1) / len(a), b.var(ddof=1) / len(b)
    df = (va + vb) ** 2 / (va ** 2 / (len(a) - 1) + vb ** 2 / (len(b) - 1))
    d, h = a.mean() - b.mean(), stats.t.ppf(0.975, df) * math.sqrt(va + vb)
    ratio, ci = fnum(math.exp(d), nd), f"{fnum(math.exp(d - h), nd)}--{fnum(math.exp(d + h), nd)}"
    return {"both": f"{ratio}, {ci}", "ratio": ratio, "ci": ci}[part]


def AGREED(load, part="ratio", m="ageMean", dev="computers", nd=2, exps=EXPS):
    """What a Block Ack agreement did to the marked commands, within the repeats: EF and CS6 ran in the same repeats, and the computers had an
    agreement for one of the two only. Half the difference between the means of log(EF/CS6) in the repeats in which EF had it and in those in
    which CS6 had it, as a ratio, with Welch's 95% interval ("ci") and p; "n" the repeats of each kind, EF's first."""
    from scipy import stats
    a, b = ([math.log(e[k] / c[k]) for k in e if k in c and e[k] > 0 and c[k] > 0] for e, c in
            ((of(exps).val("ef", load, dev, m), of(exps).val("cs6~", load, dev, m)), (of(exps).val("ef~", load, dev, m), of(exps).val("cs6", load, dev, m))))
    t = stats.ttest_ind(a, b, equal_var=False)
    ci = t.confidence_interval(0.95)
    return {"ratio": lambda: fnum(math.exp((np.mean(a) - np.mean(b)) / 2), nd), "ci": lambda: f"{fnum(math.exp(ci.low / 2), nd)}--{fnum(math.exp(ci.high / 2), nd)}",
            "p": lambda: f"{t.pvalue:.1g}", "n": lambda: f"{len(a)} and {len(b)}"}[part]()


def OVERALL_R(c, devs, load="quiet", part="ratio", nd=2, exps=EXPS):
    """Several settings and devices taken together: per repeat the mean of the log ratios to unmarked, over those the repeat has, and over the
    repeats their geometric mean ("ratio") with a t-interval ("ci"); "older" in how many repeats it is above 1, of how many."""
    from scipy import stats
    x = defaultdict(list)
    for a in tup(c):
        for d in tup(devs):
            v, u = of(exps).val(a, load, d, "ageMean"), of(exps).val("q0", load, d, "ageMean")
            for k in v:
                if k in u:
                    x[k].append(math.log(v[k] / u[k]))
    x = np.array([np.mean(v) for v in x.values()])
    h = stats.t.ppf(0.975, len(x) - 1) * x.std(ddof=1) / math.sqrt(len(x))
    return {"ratio": lambda: fnum(math.exp(x.mean()), nd), "ci": lambda: f"{fnum(math.exp(x.mean() - h), nd)}--{fnum(math.exp(x.mean() + h), nd)}",
            "older": lambda: f"{sum(x > 0)} of {len(x)}"}[part]()


def CI(c, load, dev, nd=2, exps=EXPS, m="ageMean", against="q0"):
    """The 95% interval of a setting's ratio at one device."""
    e = of(exps).ratio(c, load, dev, m, against)
    return f"{fnum(e['ratio_lo'], nd)}--{fnum(e['ratio_hi'], nd)}"


def N(c, load="quiet", exps=EXPS):
    """In how many repeats a setting ran."""
    return str(len(of(exps).val(c, load, "computers", "ageMean")))


def air(c, load, what, exps=EXPS):
    x = [v for (_e, _r, k), v in of(exps).air.items() if k[1] == load and (k[0].rstrip("~") == c[:-1] if c.endswith("*") else k[0] == c)]
    if not x:
        raise KeyError(f"no capture of {c}-{load}")
    if what == "bars":
        return float(np.mean([v["bars"] for v in x]))
    x = [v for v in x if v["commands"]]
    return 100 * sum(v["late"] for v in x) / sum(v["commands"] for v in x)


def LATE(c, load="quiet", nd=0, exps=EXPS):
    """The commands to the computers that came over 60 ms after they were sent, %."""
    return rng([air(a, b, "late", exps) for a in tup(c) for b in tup(load)], nd)


def BARS(c, load="quiet", nd=0, exps=EXPS):
    """The access point's Block Ack Requests of the commands' class, a minute and computer."""
    return rng([air(a, b, "bars", exps) for a in tup(c) for b in tup(load)], nd)


def DL(c, load, group="computers", nd=0, exps=EXPS):
    """Delivered, in %: the range over the settings and the group's devices."""
    devs = {"computers": PI, "robots": ROB}.get(group, group)
    return rng(over_(lambda a, b, d: 100 * float(np.mean(list(of(exps).val(a, b, d, "delivered").values()))), c, load, devs), nd)


def LOST(c, load, group="computers", nd=0, exps=EXPS):
    devs = {"computers": PI, "robots": ROB}.get(group, group)
    return rng(over_(lambda a, b, d: 100 - 100 * float(np.mean(list(of(exps).val(a, b, d, "delivered").values()))), c, load, devs), nd)


def T(c, load, nd=1, exps=EXPS):
    """A setting's transfer, Mbit/s: means over its runs."""
    return rng([float(np.mean(of(exps).rates(a, b)[0])) for a in tup(c) for b in tup(load)], nd)


def TR(c, load, nd=1, exps=EXPS):
    """The range of a setting's transfer over its runs, Mbit/s."""
    return rng([x for a in tup(c) for b in tup(load) for x in of(exps).rates(a, b)[0]], nd)


def COST(c, load, nd=1, exps=EXPS):
    """What the setting took off the transfer's rate, Mbit/s."""
    return rng([-of(exps).rates(a, b)[1]["diff"] for a in tup(c) for b in tup(load)], nd)


def COSTP(c, load, nd=0, exps=EXPS):
    """The same in %."""
    return rng([-of(exps).rates(a, b)[1]["pct"] for a in tup(c) for b in tup(load)], nd)


def STOPS(c, load, devs=ROB, ms=1000, exps=EXPS):
    """Runs in which the commands to any of these devices stopped for over ms, of how many."""
    v = [of(exps).val(c, load, d, "maxGapMs") for d in tup(devs)]
    n = sum(any(x[k] > ms for x in v) for k in v[0])
    return f"all {n}" if n == len(v[0]) else f"{n or 'none'} of the {len(v[0])}"


def STOPSUM(c, load=BOTH, devs=ROB, ms=1000, exps=EXPS):
    """A robot's runs in which its commands stopped for over ms, of how many, over settings, loads and robots together."""
    v = over_(lambda a, b, d: [x > ms for x in of(exps).val(a, b, d, "maxGapMs").values()], c, load, devs)
    n, k = sum(len(x) for x in v), sum(sum(x) for x in v)
    return f"all {n}" if n == k else f"{k} of {n}"


def LONGEST(c, load, devs=ROB, nd=1, exps=EXPS):
    """The longest stop of any run, s."""
    return fnum(max(over_(lambda a, b, d: max(of(exps).val(a, b, d, "maxGapMs").values()), c, load, devs)) / 1000, nd)


def ASTRAY(what, c=None, load=("quiet",) + BOTH, exps=LOADED):
    """The runs of a robot in which its MQTT library lost its place, in these settings: "n" how many, "of" all the runs of a robot by QoS 0,
    "missed" the fewest and the most commands that a robot missed, "all" together."""
    fits = lambda e, i: i.rsplit("-", 2)[1] in tup(load) and (c is None or i.rsplit("-", 2)[0] in tup(c))  # noqa: E731
    x = [n for (e, i, _d), n in astray(tup(exps)).items() if fits(e, i)]
    if what == "of":
        return fnum(sum(len(ESP) for e in tup(exps) for r in last_rows(e) if r["qos"] == 0 and fits(e, r["id"])))
    return rng(x) if what == "missed" else fnum({"n": len, "all": sum}[what](x))


def STRAY(what, exps=LOADED):
    """The runs of a robot in which it acknowledged messages at QoS 0, where there is nothing to acknowledge (run_facts.json, by the broker's log): "lost" how many
    of those in which its library had lost its place, "else" how many others."""
    a, b = {(e, i, d) for e in tup(exps) for i, v in facts(e).items() for d in v.get("strayAcks", {})}, {(e, i, {q: k for k, q in ESP.items()}.get(d, d)) for e, i, d in astray(tup(exps))}
    return fnum(len(a & b)) if what == "lost" else fnum(len(a - b))


def ASIDE(what, nd=2):
    """F13's runs of the repeats that an outage broke off and that were made again from their start (f13/set_aside.jsonl): "n"; "ratio" their mean ages to those of the
    runs that replaced them, per device (geometric means), the range; "cs6" CS6's ratio to unmarked at robot 0 behind the download, over F13 and F17, had they
    been kept, and "age" the mean age, s, in the run that makes the difference."""
    age = lambda r, d: (lambda x: float(np.mean(x)) if x else None)([v["ageMean"] for k, v in r["receivers"].items() if (k == ESP.get(d) or v["device"] == d) and v.get("ageMean") is not None])  # noqa: E731
    old, new = {r["id"]: r for r in lines("f13/set_aside.jsonl")}, {r["id"]: r for r in last_rows("f13")}
    if what == "n":
        return fnum(len(old))
    if what == "ratio":
        return rng([math.exp(np.mean([math.log(age(old[i], d) / age(new[i], d)) for i in old if age(old[i], d)])) for d in ALL], nd)
    if what == "age":
        return fnum(age(old["cs6-bulk-r4"], "robot 0") / 1000, 1)
    x = []
    for e, v in (("f13", {**new, **old}), ("f17", {r["id"]: r for r in last_rows("f17")})):
        x += [math.log(age(v[f"cs6-bulk-r{k}"], "robot 0") / age(v[f"q0-bulk-r{k}"], "robot 0")) for k in range(1, 11)]
    return fnum(math.exp(np.mean(x)), nd)


def APART(what, exp="f17", least=1):
    """An experiment's marked runs made over so many hours from the unmarked run of their own repeat, as an outage lay between: "n" how many, "h" how far apart, h,
    "ratio" the robots' ratios to unmarked behind the loads (EF and CS6, each robot) over F13 and F17 without them, "stars" how many of all the devices' ratios of
    mean ages (F13, F17 and F18) are significant with them but not without."""
    rows = {e: {r["id"]: r for r in last_rows(e)} for e in LOADED}
    base = lambda i: "q0-" + i.split("-", i.count("-") - 1)[-1]  # noqa: E731
    h = {i: abs(r["wall"][0] - rows[exp][base(i)]["wall"][0]) / 3600 for i, r in rows[exp].items() if base(i) != i}
    far = {i: x for i, x in h.items() if x > least}
    if what in ("n", "h"):
        return WORD(len(far)) if what == "n" else rng(far.values(), 1)
    if what == "stars":
        sure = lambda x: {(e["load"], e["cond"], e["group"]) for e in wt.paired_effects(x) if e["measure"] == "ageMean" and e["group"] in ALL and e.get("p_log_holm", 1) < 0.05}  # noqa: E731
        return WORD(len(sure(of(EXPS).rows) - sure([r for r in of(EXPS).rows if not (r["exp"] == exp and r["id"] in far)])))
    x = defaultdict(list)
    for e, v in rows.items():
        for i, r in v.items():
            c, load, _k = i.rsplit("-", 2)
            if c in ("ef", "cs6") and load in BOTH and not (e == exp and i in far):
                for d in ESP.values():
                    x[(c, load, d)].append(math.log(r["receivers"][d]["ageMean"] / v[base(i)]["receivers"][d]["ageMean"]))
    return rng([math.exp(np.mean(y)) for y in x.values()], 2)


def DROPPED(what, c="q1", load="bulk", exp="f13"):
    """The commands that the broker's full session queues dropped in a setting's runs: "n", or the share of those not delivered, % ("pct")."""
    r = [r for r in last_rows(exp) if (r["cond"], r["load"]) == (c, load)]
    n, lost = sum(x["queueFull"] for x in r), sum(3600 - v["received"] + v["dups"] for x in r for v in x["receivers"].values())
    return fnum(n) if what == "n" else fnum(100 * n / lost)


def SILENT(what, load="pibulk", exps=LOADED, least=1000):
    """The runs in which no receiver at all got a command for over a second: "n", "of" how many, how long, s ("s"), or by how many % the access
    point's Block Acks to the laptop fell in that time, against the rest of the run ("laptop")."""
    if what == "laptop":
        return rng([100 * (1 - v[1][0] / v[1][1]) for e in tup(exps) for i, v in checks(e)["silent"].items() if i != "runs"])
    x = [v["silentMs"] for e in tup(exps) for i, v in facts(e).items() if i.rsplit("-", 2)[1] in tup(load)]
    k = [v / 1000 for v in x if v > least]
    return {"n": lambda: WORD(len(k)), "of": lambda: fnum(len(x)), "s": lambda: rng(k, 1)}[what]()


def ATAP(what, c=("q0",), exps=LOADED, nd=0):
    """The download's packets that the access point still held when the laptop's last one had come: their number ("n"), how long they took at the
    rate of the seconds before, ms ("ms"), the share that this is of the download's round trip ("share"), and that round trip, ms ("rtt"):
    medians over the runs; "runs": how many."""
    x = []
    for e in tup(exps):
        held = checks(e)["held"]
        for r in last_rows(e):
            v = held.get(f"{r['cond']}-{r['load']}-r{r['rep']}")
            if r["cond"] in tup(c) and v:
                ms = 1000 * v[0] / v[1]
                x.append(dict(n=v[0], ms=ms, share=ms / r["bulkTcp"]["rttMs"], rtt=r["bulkTcp"]["rttMs"]))
    return fnum(len(x)) if what == "runs" else fnum(float(np.median([q[what] for q in x])), nd)


def HELD(what, c=("q0",), load=BOTH, exps=LOADED, nd=0):
    """After a robot's gaps of over a second under QoS 0: how many commands had been held back ("n"), and until the last of them had come, s
    ("s"): medians over the gaps."""
    x = [h for e in tup(exps) for i, v in facts(e).items() if i.rsplit("-", 2)[1] in tup(load) and i.rsplit("-", 2)[0] in tup(c) for h in v.get("heldBack", [])]
    return fnum(float(np.median([h[0] if what == "n" else h[1] / 1000 for h in x])), nd)


def RESENT(what, stopped=True, c=("q1", "expire"), load="quiet", least=300, exp="f13"):
    """A robot's runs in these settings with a stop of at least so many ms, or without one: their number ("runs"), or of the segments
    that the broker's TCP sent again to that robot in them, where they were counted, the "median" or the "range"; "all": the number of all."""
    x = [(r["receivers"][d]["maxGapMs"] >= least, (r["brokerTcp"].get(d) or {}).get("retrans")) for r in last_rows(exp) if r["cond"] in tup(c) and r["load"] == load for d in ESP.values()]
    y = [n for s, n in x if what == "all" or s == stopped]
    if what in ("all", "runs"):
        return fnum(len(y))
    y = [n for n in y if n is not None]
    return rng(y) if what == "range" else fnum(float(np.median(y)))


def SECONDS(what, c="newest", load="quiet", exp="f13"):
    """The gaps of about a second (0.95 to 1.05 s) at the robots' programs in a setting: "all", or "same": those that ended with the
    command that the robot already had."""
    return fnum(sum(v["secondGaps"][what == "same"] for k, v in facts(exp).items() if k.startswith(f"{c}-{load}-r") and "secondGaps" in v))


def PUTBACK(what, exp="f14"):
    """How many times the guard put the route of the stream back while it ran ("times"), or in how many runs ("runs")."""
    x = [v["pathFixes"] for v in facts(exp).values() if "pathFixes" in v]
    return fnum(sum(x) if what == "times" else len(x))


def WAY(a, b=None, devs=PI, nd=2, m="ageMean"):
    """F14: EF's ratio to unmarked on one path: "ef" by the Wi-Fi, "efpsoff" the same without power saving, "efwired" by the Ethernet."""
    ctl = {"ef": "q0", "efpsoff": "psoff", "efwired": "q0wired"}
    v = wt.path_ratios(wt.rows_of(DATA / "f14"), m, b=(a, ctl[a]) if a != "ef" else ("efwired", "q0wired"))
    return rng([v[d]["a" if a == "ef" else "b"][0] for d in tup(devs)], nd)


def SAVED(a, b, devs=PI, nd=1, exp="f14"):
    """By how many ms the mean age (over the runs) under a is below that under b: the range of the devices."""
    v = lambda c, d: float(np.mean(list(of(exp).val(c, "quiet", d, "ageMean").values())))  # noqa: E731
    return rng([v(b, d) - v(a, d) for d in tup(devs)], nd)


def QUEUE(c, what, load="bulk", nd=None, exp="f13"):
    """The laptop's side of the transfer (report.md). rtt: its mean round trip (ms); kB: the mean backlog of WSL's Wi-Fi queue;
    drops: the most packets it dropped in a run."""
    t = md_table(text(f"{exp}/report.md"), "| Load | Setting | Runs | Transfer")
    cells = [row(t, load, a)[{"rtt": 4, "kB": 9, "drops": 8}[what]] for a in tup(c)]
    if what == "drops":
        return fnum(max(int(x[x.rindex("--" if "--" in x else "–") + 1:-1]) for x in cells))
    return rng([float(x.split()[0]) for x in cells], 0 if nd is None else nd)


def SNROW(c, load=BOTH, exp="f13"):
    """The most MQTT-SN commands lost in a row."""
    t = md_table(text(f"{exp}/report.md"), "| Load | Setting | Lost |")
    return fnum(max(int(row(t, b, c)[8]) for b in tup(load)))


# ---- TCP, between the broker and the devices -------------------------------------------------------------------
def TCPK(what, kind, c="q0", load=BOTH, exps=("f13", "f17"), nd=0):
    """The broker's TCP connections to the robots (one each) or the computers (one per receiver), over the runs: "again" the
    segments it sent again of every 1,000; "seg" the segments it sent for every 1,000 commands; "rtt" the round trip at the
    run's end, ms. The median over runs and devices, per load; the smallest and the largest."""
    out = []
    for b in tup(load):
        x = []
        for e in exps:
            for r in last_rows(e):
                if r.get("load") != b or r.get("cond") not in tup(c):
                    continue
                for d, v in (r.get("brokerTcp") or {}).items():
                    if v and d.startswith("esp") == (kind == "robots") and v.get("dataSegsOut") and v.get("rttMs") is not None:
                        x.append({"again": 1000 * (v.get("retrans") or 0) / v["dataSegsOut"], "seg": v["dataSegsOut"] / v["conns"] / 3.6, "rtt": v["rttMs"]}[what])
        if not x:
            raise KeyError(f"no {what} {kind} {c} {b}")
        out.append(float(np.median(x)))
    return rng(out, nd)


def RETX(c, load="quiet", devs=PI, nd=None, exp=EXPS):
    """The share of the broker's data segments to these devices that its TCP resent, %: means over the runs of these
    experiments, by agreement."""
    out = []
    none = {e: declined_runs(DATA / e / "capture" / "agreements.json") for e in tup(exp)}
    for a in tup(c):
        for b in tup(load):
            for d in tup(devs):
                x = []
                for e in tup(exp):
                    for rid, v in facts(e).items():
                        cond, ld, _r = rid.rsplit("-", 2)
                        if ld != b or cond != a.rstrip("~*") or (not a.endswith("*") and cond in wt.MARKED and (rid in none[e]) != a.endswith("~")):
                            continue
                        if v["sentAgain"].get(d):
                            x.append(100 * v["sentAgain"][d][0] / v["sentAgain"][d][1])
                if not x:
                    raise KeyError(f"no retransmissions {a}-{b} {d}")
                out.append(float(np.mean(x)))
    return rng(out, (1 if min(out) >= 0.1 else 2) if nd is None else nd)


def HEAD(what, cond, load, exp="f17", robots=ROB, nd=0):
    """The robots' TCP connections by their headers (robot_stops.py): "rtt" the median round trip, ms; "full" the segments that
    filled the robot's window, "again" those sent again, both in % of the data segments. The range."""
    d = js(f"{exp}/robot_stops.json")
    x = [d[k] for a in tup(cond) for b in tup(load) for r in tup(robots) if (k := f"{a}-{b} {ESP[r]}") in d]
    if not x:
        raise KeyError(f"no headers of {cond}-{load}")
    return rng([{"rtt": lambda v: v["rttMs"][2], "full": lambda v: 100 * v["windowFull"], "again": lambda v: 100 * v["sentAgain"] / v["segments"]}[what](v) for v in x], nd)


def TIMER(what, load=BOTH, least=1000, exp="f17", nd=1):
    """Of the robots' stops of least ms or more that a lost segment made: "n" those that a copy sent by the broker's timer ended, "since" how long
    after the last acknowledgement that had moved on it was sent, s (median), "heard" in how many of them further segments of the robot had arrived
    since then, and "back" for how long by the time that the copy was sent, s (median), "again" those whose segment was sent more than once again."""
    s = [x for k, y in js(f"{exp}/robot_stops.json").items() if k.split()[0].rsplit("-", 1)[1] in tup(load) for x in y["stops"] if x["ms"] >= least and x["why"] == "lost, sent again"]
    t = [x for x in s if x.get("timer")]
    return {"n": lambda: fnum(len(t)), "since": lambda: fnum(float(np.median([x["since"] for x in t])) / 1000, nd), "heard": lambda: fnum(sum(x["back"] > 0 for x in t)), "back": lambda: fnum(float(np.median([x["back"] for x in t if x["back"] > 0])) / 1000, nd), "again": lambda: fnum(sum(x["copies"] > 1 for x in s))}[what]()


def WHY(what, load=("quiet", "bulk", "pibulk"), cond=None, least=300, exp="f17", nd=0, dev=("esp0", "esp2"), why=("lost, sent again",), most=1e9):
    """The robots' stops of least ms or more (and most at most) against their TCP headers (robot_stops.py): "n" how many; "of"
    those held up as why says; "wait" the longest wait for a copy, s."""
    d = js(f"{exp}/robot_stops.json")
    v = [x for k, x in d.items() if k.split()[1] in tup(dev) and k.split()[0].rsplit("-", 1)[1] in tup(load) and (cond is None or k.split()[0].rsplit("-", 1)[0] in tup(cond))]
    s = [x for y in v for x in y["stops"] if least <= x["ms"] <= most]
    k = [x for x in s if x["why"] in tup(why)]
    return {"n": lambda: fnum(len(s)), "of": lambda: fnum(len(k)), "wait": lambda: fnum(max(x["wait"] for x in k) / 1000, nd)}[what]()


# ---- the devices, the clocks, the laptop's link and others' traffic (run_facts.json) -----------------------------
def SIGNAL(devs=PI, exps=("f13",)):
    """The access point's strength at these devices, dBm: medians over the runs."""
    out = []
    for d in tup(devs):
        x = [y for e in exps for v in facts(e).values() if (y := v["signal"].get(d)) is not None]
        if not x:
            raise KeyError(f"no signal of {d}")
        out.append(float(np.median(x)))
    return rng(out, 0).replace("--", " to ")


def LEFTOUT(exps=SECOND):
    """How many of the three fastest echoes of an alignment were left out, being over 20 ms slower than the fastest."""
    return str(sum(v["leftOut"] for e in exps for v in facts(e).values()))


def CLOCK(kind, q=50, nd=1, exps=SECOND):
    """The bound of a run's clock error at the "computers" or the "robots", ms: the q % quantile over the runs and receivers. The
    bound is the mean of half the round trips of the echoes used, the larger of the two alignments'."""
    return fnum(float(np.percentile([x for e in exps for v in facts(e).values() for x in v["clockMs"].get(kind, [])], q)), nd)


def OTHER(what):
    """The laptop's Wi-Fi in the quiet runs, by its adapter's counters each second: "over", the seconds with over 2 Mbit/s
    either way, of "n"; "most", the highest median of a run, both ways together, Mbit/s."""
    return fnum(js("analysis/run_facts.json")["laptop"][what], 1 if what == "most" else 0)


def LINK(q=50, way="tx", exps=SECOND, load="quiet", nd=0):
    """The laptop's Wi-Fi link rate, Mbit/s, each second of these experiments' runs (load None: all): the q % quantile; way tx:
    sending, rx: receiving."""
    n = defaultdict(int)
    for e in tup(exps):
        for ld, v in js("analysis/run_facts.json")["laptop"]["linkRate"].get(e, {}).items():
            if load in (None, ld):
                for rate, secs in v[way].items():
                    n[float(rate)] += secs
    x = np.repeat(sorted(n), [n[k] for k in sorted(n)])
    return fnum(float(np.percentile(x, q, method="nearest")), nd)


def RATE(what, group="fast", cls="video", exp="all"):
    """link_rates.py's summary: over the runs with a fast or a slow link of the laptop's ("runs" how many) the median of the
    frames given up a minute and computer ("median"), or the rank correlation ("spearman", group None)."""
    v = js("analysis/link_rates.json")["summary"][cls][exp]
    return fnum(v[group][what]) if group else fnum(v[what], 2)


def SLOWRUNS(exp, load="quiet", least=0.1):
    """In how many of an experiment's runs the laptop sent at under 80 Mbit/s for a tenth of the seconds or more, of how many."""
    v = [o for rid, o in js("analysis/link_rates.json")["runs"][exp].items() if rid.rsplit("-", 2)[1] == load]
    return f"{sum(o['slow'] >= least for o in v)} of {len(v)}"


def ALIEN(what, exps=CAPTURED):
    """sniff_others.py: other devices' frames on our channel: "median" a second, over an experiment's runs (the range of the
    experiments); "most" in any run; "share" the most of all the frames that the sniffer saw in a run, %."""
    v = [list(js("analysis/others.json")[e].values()) for e in exps]
    if what == "median":
        return rng([float(np.median([r["others"] for r in x])) for x in v])
    return fnum(max(r["others"] if what == "most" else 100 * r["others"] / r["seen"] for x in v for r in x))


def X(c, load, exps=("f13", "f17"), to=10):
    """The access point's exchanges a second with our devices, to the next ten: the range over settings, loads and experiments."""
    d = js("analysis/run_facts.json")["exchanges"]
    x = [d[e][f"{a}-{b}"] for e in tup(exps) for a in tup(c) for b in tup(load) if f"{a}-{b}" in d[e]]
    return rng([round((v["blockAcks"] + v["acks"]) / to) * to for v in x])


# ---- the Block Ack agreements (sniff_agreements.py, sniff_gaveup.py) ---------------------------------------------
def JOINED(what, exp="f13"):
    """Of the computers' joins that lasted (four agreements): the most seconds until TIDs 1 and 4 had theirs ("quick"), the
    minutes until the fourth ("last"), or how many joins ("n")."""
    x = [j for j in agreements(exp)["joins"] if j["device"] in PI and j["joined"] is not None and len(j["accepted"]) == 4]
    at = [{tid: s for tid, s in j["accepted"]} for j in x]
    if what == "n":
        return str(len(x))
    return fnum(math.ceil(max(max(a[1], a[4]) for a in at))) if what == "quick" else rng([max(a.values()) / 60 for a in at])


def asked_a_minute(c, devs, exp="f13", load="quiet"):
    """Requests a minute for the class a device had declined: per setting and device, the mean over those runs."""
    r, out = agreements(exp)["runs"], []
    for a in tup(c):
        for d in tup(devs):
            x = [v[ESP.get(d, d)]["asked"] for rid, v in r.items() if rid.rsplit("-", 2)[:2] == [a.rstrip("~*"), load] and v[ESP.get(d, d)]["agreement"] is False]
            if x:
                out.append(float(np.mean(x)))
    if not out:
        raise KeyError(f"nobody declined {c}")
    return out


def ASKED(c, devs=ROB, per="min", exp="f13", load="quiet"):
    x = asked_a_minute(c, devs, exp, load)
    return rng([v / 60 for v in x]) if per == "s" else rng([round(v, -2) for v in x])


def ASKEVERY(c, devs=PI, exp="f13", nd=1):
    return rng([60 / v for v in asked_a_minute(c, devs, exp)], nd)


def ASKAIR(c, exp="f13", load="quiet", nd=0):
    """The share of the air (%) that the requests, their answers and the acknowledgements took."""
    a = {s: float(v) for s, v in re.findall(r"^- (\S+), all five devices: on the air ([\d.]+) ms/s", text(f"{exp}/capture/holds.md"), re.M)}
    return rng([a[f"{x}-{load}"] / 10 for x in tup(c)], nd)


def GAVEUP(what, exps=("f9", "f13", "f17"), every=("f9", "f10", "f12", "f13", "f14", "f16", "f17", "f18"), nd=0):
    """The agreements that a computer's driver gave up (sniff_gaveup.py), all over MQTT-SN with EF: "n" how many; "in" in how
    many runs; "runs" of how many with an agreement, the attempts that failed for it included; the ranges of the timeouts in
    a row ("rows"), their length in s ("over"), the requests that followed ("asked"), the time to the computer's last RTS in s
    ("last") and the data frames that it had still sent by then ("sent"); the longest row where the agreement was kept
    ("kept"), in any run over TCP ("tcp"), and over MQTT-SN in other settings ("sn"). From the finished runs, by the periods
    between the moments of giving up: the mean delay in ms of the first computer in the tick with an agreement ("mean:1"), of
    the second and the third, and of those that had given theirs up ("mean:0"; none lost, none late); the BARs a second
    ("bars:1" ...) and the % of a tick's first RTS answered ("answered:1" ...); the next computer in the tick before and after a
    computer gave up ("next0", "next1"); the 99th percentile at the first ("p99:3" for computers with three receivers, "p99:2"
    for the one with two), and what 64 frames take there in ms ("window:3", "window:2")."""
    d = {e: js(f"{e}/capture/gaveup.json") for e in every}
    g = [(e, x) for e in d for x in d[e]["givenUp"] if x["row"] > 0]
    if any(x["answered"] or not x["attempt"].startswith("snef-quiet") for _e, x in g):
        raise KeyError("an agreement given up elsewhere, or a request answered: look")
    gone = {(e, x["attempt"].rsplit("-", 1)[1], x["device"]) for e, x in g}
    whole = {(e, r) for e in exps for _n, _d, r in d[e]["longest"].get("snef-quiet", [])}
    turn = [q for e in d for q in d[e].get("turns", [])]
    if any(q["lost"] or q["late"] for q in turn if q["place"] is None):
        raise KeyError("lost or late commands after an agreement was given up: look")
    if ":" in what:
        k, w = what.split(":")
        w = int(w)
        if k == "window":
            return f"{64000 / (60 * w):.0f}"
        return rng([q[k] for q in turn if (q["place"] == 1 and q["receivers"] == w if k == "p99" else q["place"] == (w or None))], nd)
    if what in ("next0", "next1"):
        v = [(a, b) for a in turn for b in turn if a["run"] == b["run"] and a["device"] == b["device"] and a["end"] == b["start"] and (a["place"] or 0) > 1 and b["place"] == 1]
        return rng([x[what == "next1"]["mean"] for x in v], nd)
    rest = lambda ok: max(n for e in d for s, v in d[e]["longest"].items() if ok(s) for n, dev, r in v if (e, r, dev) not in gone)  # noqa: E731
    return {"n": lambda: str(len(g)), "in": lambda: str(len({(e, r) for e, r, _ in gone})), "runs": lambda: str(len(whole | {(e, r) for e, r, _ in gone})),
            "rows": lambda: rng([x["row"] for _e, x in g]), "over": lambda: rng([x["rowSecs"] for _e, x in g], nd), "asked": lambda: rng([x["asked"] for _e, x in g]),
            "last": lambda: rng([x["lastOwn"] for _e, x in g]), "sent": lambda: rng([x["sent"] for _e, x in g]), "kept": lambda: str(rest(lambda s: s == "snef-quiet")),
            "tcp": lambda: str(rest(lambda s: not s.startswith("sn"))), "sn": lambda: str(rest(lambda s: s.startswith("sn") and s != "snef-quiet"))}[what]()


def ORDER(what, exps=CAPTURED, nd=0):
    """The BARs a minute at each computer, means over the runs in which it had an agreement for the setting's class, on the
    quiet network with the commands out by the Wi-Fi: "n" settings (each experiment's apart; those over MQTT-SN with EF left
    out, where agreements were given up in the runs), "k" of them in the order of the tick (opi14 > opi20 > opi21), or a
    computer's range."""
    rows = {}
    for e in exps:
        for rid, r in agreements(e)["runs"].items():
            cond, load, _rep = rid.rsplit("-", 2)
            if load != "quiet" or cond.startswith("snef") or cond.endswith("wired"):
                continue
            for dev in PI:
                if r[dev]["tid"] >= 4 and r[dev]["agreement"] is True:
                    rows.setdefault((e, cond), {}).setdefault(dev, []).append(r[dev]["bars"])
    m = [[float(np.mean(v[d])) for d in PI] for v in rows.values() if all(d in v for d in PI)]
    return {"n": lambda: str(len(m)), "k": lambda: str(sum(a > b > c for a, b, c in m))}.get(what, lambda: rng([v[PI.index(what)] for v in m], nd))()


# ---- the CF-Ends and the exchanges after them (sniff_cfend.py) ------------------------------------------------------
def ANS(cls, exp=None, setting="ef-quiet", state="first asked", devs=PI, nd=0):
    """The share of the access point's RTS answered after such a CF-End, %."""
    v = cfend(exp)[setting]["answers"]
    n = [sum(v.get(f"{c}, {state}" if state else c, {}).get(d, [0, 0])[i] for c in tup(cls) for d in tup(devs)) for i in (0, 1)]
    if not n[0]:
        raise KeyError(f"no {cls} in {exp or MAIN}")
    return fnum(100 * n[1] / n[0], nd)


def ANSR(cls, exp, settings, nd=0, state="first asked"):
    """The same over several settings: the range."""
    return rng([float(ANS(cls, exp, s, state, nd=3)) for s in tup(settings)], nd)


def WHOSE(what, dev, exp=None, setting="ef-quiet", nd=0):
    """The exchanges begun with a CTS to itself that this device's Block Ack ended: "with" those that had started with a CF-End,
    "after" those that had waited for one, each a minute; "ratio" the first against the second."""
    v = cfend(exp)[setting]
    a, b = v["whose"]["started with a CF-End"][dev], v["whose"]["waited for one"][dev]
    return fnum({"with": 60 * a / v["secs"], "after": 60 * b / v["secs"], "ratio": a / b}[what], nd)


def SNIFF(dev, exp=None, setting="ef-quiet", less=None):
    """The median strength at the sniffer, dBm, or by how many dB it exceeds another's (less)."""
    v = cfend(exp)[setting]["signal"]
    return fnum(v[dev] - (v[less] if less else 0))


def SHARE(cls, exp=None, setting="ef-quiet", nd=0):
    """The share of the CF-Ends inside a reservation that were of these classes, %."""
    v = cfend(exp)[setting]["class"]
    return fnum(100 * sum(v.get(c, 0) for c in tup(cls)) / sum(v.values()), nd)


def CHAINS(cls, exp=None, setting="ef-quiet", nd=0):
    """The share of the failed tries that began after such a CF-End, %."""
    v = cfend(exp)[setting]["chains"]
    return fnum(100 * sum(v.get(c, 0) for c in tup(cls)) / sum(v.values()), nd)


def binned(setting, key, exps):
    """One of the binned counts, over some settings and experiments together: {us: n or [n, given up]}."""
    out = {}
    for e in tup(exps):
        for st in tup(setting):
            for us, n in cfend(e).get(st, {}).get(key, {}).items():
                out[int(us)] = [a + b for a, b in zip(out.get(int(us), [0] * len(n)), n)] if isinstance(n, list) else out.get(int(us), 0) + n
    if not out:
        raise KeyError(f"no {key} of {setting} in {exps}")
    return dict(sorted(out.items()))


def quant(b, q, width):
    """The q % quantile of binned counts: the middle of its bin."""
    n, at = sum(b.values()), 0
    for us, k in b.items():
        at += k
        if at >= q / 100 * n:
            return us + width / 2


def GIVENUP(setting, lo=0, hi=99999, exps=("f13", "f18"), nd=0):
    """Of the tries to the computer asked first after a covered CF-End, whose first RTS stayed unanswered with lo to hi us left of
    the reservation: the share that a BAR ended, %; a range where several settings are given."""
    out = []
    for st in tup(setting):
        b = {us: x for us, x in binned(st, "left_covered", exps).items() if lo <= us < hi}
        n = [sum(x[i] for x in b.values()) for i in (0, 1)]
        if n[0] < 20:
            raise KeyError(f"only {n[0]} chains of {st} at {lo}-{hi}")
        out.append(100 * n[1] / n[0])
    return rng(out, nd)


def LEFTAT(setting, q=50, exps=("f13", "f18"), nd=1):
    """The time left in the reservation at that first RTS, ms (the q % quantile)."""
    return fnum(quant({us: x[0] for us, x in binned(setting, "left_covered", exps).items()}, q, 50) / 1000, nd)


def TRIES(what, setting, q=50, exps=("f13", "f18"), nd=1):
    """Of the tries that a BAR ended, ms from the first RTS to the BAR (to_bar) or to the last try (to_last), or left at the last
    try (last_left)."""
    return fnum(quant(binned(setting, what, exps), q, 10) / 1000, nd)


def ROBOT(what, devs="robot 0", setting="ef-quiet", exps=EXPS, nd=0):
    """The frames given up at a robot, by the BARs that gave one up: "after", those with only a CF-End in the 2 ms before, %;
    "chance", what chance would give, %. Over the experiments together."""
    out, every = [], [cfend(e) for e in tup(exps)]
    for s in tup(setting):
        for dev in tup(devs):
            o = defaultdict(int)
            for x in every:
                for k, n in (x[s]["robots"].get(ESP[dev], {}) if s in x else {}).items():
                    o[k] += n
            secs = sum(x[s]["secs"] for x in every if s in x)
            out.append({"after": lambda: 100 * o["BARs after a CF-End"] / o["BARs"], "chance": lambda: o["us after a CF-End"] / 1e4 / secs}[what]())
    return rng(out, nd)


# ---- the reservations, the frames given up and the driver's replay (sniff_holds.py) -----------------------------------
def RESERVED(setting, exp=None):
    """The laptop's RTS: the median Duration, us."""
    return fnum(med(row(md_table(text(f"{exp or MAIN}/capture/holds.md"), "| Setting | Laptop's RTS |"), setting)[1])[1])


def ENDED(setting, exp=None, nd=1):
    """Of the access point's Block Acks to the laptop that carried a reservation, those followed by a CF-End in it, %."""
    t = md_table(text(f"{exp or MAIN}/capture/holds.md"), "| Setting | Minutes | CF-End |")
    return fnum(100 * float(re.match(r"([\d.]+) of", row(t, setting)[11]).group(1)), nd)


def REST(setting, exp=None):
    """What the access point's Block Acks to the laptop repeated of its reservation: the median Duration, us (the most common TID's)."""
    x = [med(c) for c in row(md_table(text(f"{exp or MAIN}/capture/holds.md"), "| Setting | TID 0 |"), setting)[1:] if ":" in c]
    if max(x)[1] <= 0:
        raise KeyError(f"{setting}: the commands' TID is not in the table")
    return fnum(max(x)[1])


def OVERALL(key, nd=0):
    """The range of one of holds.json's lists over the main experiments' captures ("n": how many values)."""
    x = [v for e in CAPTURED for v in holds(e)[key.removesuffix(" n")]]
    return fnum(len(x)) if key.endswith(" n") else rng(x, nd)


def PM(what, setting="ef-quiet", exp=None, nd=0):
    """Frames a minute: acksToAp, apRtsToPis."""
    return fnum(holds(exp)["perMinute"][setting][what], nd)


def UPK(setting, devs, exp=None, nd=0):
    """The frames of the commands' class that the access point gave up for every 1,000 that a device acknowledged
    (holds_by_device.md: opi14 ..., robot 0 ...; or "computers" together, holds.md)."""
    out = []
    for s in tup(setting):
        for dev in tup(devs):
            t = md_table(text(f"{exp or MAIN}/capture/{'holds' if dev == 'computers' else 'holds_by_device'}.md"), "| Setting | Devices | TID | Acknowledged |")
            x = [r for r in t if r[0] == s and r[1] == {"computers": "Pi"}.get(dev, ESP.get(dev, dev))]
            if not x:
                raise KeyError(f"no {s} {dev}")
            out.append(float(max(x, key=lambda r: int(r[3].replace(",", "")))[5]))
    return rng(out, nd)


def REPLAYR(c, load, exps=("f13", "f17"), nd=0):
    """The late commands that came when the replayed driver let held frames go, %: the range over settings, loads and experiments."""
    v = [holds(e)["settings"].get(f"{a}-{b}", {}) for e in tup(exps) for a in tup(c) for b in tup(load)]
    return rng([100 * x["at"] / x["late"] for x in v if x.get("late", 0) > 100], nd)


def RF(what, robot="robot 0", setting="ef-quiet", exp=None, nd=1):
    """robot_frames.py: a robot's frames in the commands' class. per / strong / weak: given up per 1,000 acknowledged (all; by its
    link's state); for: from the usual start of the first try to the BAR that gave one up, ms (medians); seen: tries the sniffer
    saw before such a BAR; cts: the acknowledged frames before which it saw a CTS, %."""
    out = []
    for e in tup(exp or MAIN):
        x = js(f"{e}/capture/robot_frames.json")["settings"]
        for s in tup(setting):
            for r in tup(robot):
                o = x.get(s, {}).get(ESP[r])
                if not o:
                    continue
                m = lambda k: o[k][2] if o[k] else math.nan  # noqa: E731
                v = {"per": lambda: 1000 * o["given"] / o["acked"], "strong": lambda: 1000 * o["strong"][1] / o["strong"][0], "weak": lambda: 1000 * o["weak"][1] / o["weak"][0],
                     "for": lambda: m("barMs") - m("firstMs"), "seen": lambda: o["tries"] / o["bars"], "cts": lambda: 100 * o["cts"] / o["acked"]}[what]()
                if not math.isnan(v):
                    out.append(v)
    if not out:
        raise KeyError(f"no {what} of {robot} in {setting}, {exp or MAIN}")
    return rng(out, nd)


# ---- the checks of the capture's analysis (sniff_checks.py) ----------------------------------------------------------
def ASLEEP(exp="f14", nd=1):
    """The largest share of a setting's time on the quiet network in which a computer had announced that it slept, with its power saving on or off, %."""
    return fnum(max(100 * x / v["secs"] for v in js(f"{exp}/capture/checks.json")["asleep"].values() for k, x in v.items() if k != "secs"), nd)


def NAVSET(what, setting="ef-quiet", exp=None, nd=0):
    """The access point's first attempts at a computer while its modelled NAV was set in both models: "n" how many, "all" the share
    answered, %; "bar" the share of them after the access point's own BAR to another computer, "own" how many of these were
    answered and "rest" of the others, %."""
    v = checks(exp)["nav"][setting]
    (n, k), (b, bk) = v["all"], v["own BAR to another computer"]
    return fnum({"n": n, "all": 100 * k / n, "bar": 100 * b / n, "own": 100 * bk / b, "rest": 100 * (k - bk) / (n - b)}[what], nd)


def BASEEN(settings, exps, nd=0):
    """Of the RTS that a computer answered, those after which the sniffer saw its Block Ack, %: the range over settings and experiments."""
    v = [checks(e)["seen"].get(f"{a}-quiet") for e in tup(exps) for a in tup(settings)]
    return rng([100 * x["seen"] / x["answered"] for x in v if x], nd)


def UNEXPL(what, setting, exp=None, nd=0):
    """The late commands that the replay does not explain: "timer" those of them that came 200 to 250 ms after they were sent, %."""
    v = checks(exp)["unexplained"][setting]
    return fnum(100 * (v["timer"] / v["unexplained"] if what == "timer" else v["unexplained"] / v["late"]), nd)


FUNCTIONS = (E, UNDER, RUNS, FRESH, AGED, WITHIN, AGES, PLATFORM, OBSERVER, SAMPLED, START, COUNT, SAYS, POSITIONS, EACH, ECHO, SPREAD, OLDER, LEVELS, VERSUS, ONAIR, ACT, F7, ACTDIFF, STALLED, LISTENING, PINGS, IDLE, A, As, Pm, R, SIG, WITH, N, LATE, BARS, DL, LOST, T, TR, COST, COSTP, STOPS, STOPSUM, LONGEST, RESENT, SECONDS, PUTBACK, WAY, SAVED, QUEUE, SNROW, TCPK, RETX, HEAD, WHY,
             SIGNAL, LEFTOUT, CLOCK, OTHER, LINK, RATE, SLOWRUNS, ALIEN, X, JOINED, ASKED, ASKEVERY, ASKAIR, GAVEUP, ORDER, ANS, ANSR, WHOSE, SNIFF, SHARE,
             CHAINS, GIVENUP, LEFTAT, TRIES, ROBOT, RESERVED, ENDED, REST, OVERALL, PM, UPK, REPLAYR, RF, NAVSET, BASEEN, UNEXPL,
             BASELINE, FOLLOWS, Amed, EVERY, AGREED, OVERALL_R, CI, ASTRAY, DROPPED, SILENT, HELD, TIMER, STRAY, ASIDE, APART, ASLEEP, ATAP)
NAMES = {**{f.__name__: f for f in FUNCTIONS}, "WORD": WORD, "fnum": fnum, "rng": rng, "ev": ev, "rv": rv, "js": js, "lines": lines, "table": table, "position": position, "of": of, "float": float, "sum": sum, "len": len, "zip": zip, "max": max, "min": min, "PI": PI, "ROB": ROB, "ALL": ALL, "BOTH": BOTH, "LOADED": LOADED, "KEPT": KEPT, "EXPS": EXPS, "__builtins__": {}}


# ---- the named numbers ---------------------------------------------------------------------------------------------------
@lru_cache(None)
def named():
    """The numbers with a name: F17's, on the quiet network under EF, unless the name says otherwise."""
    v, t, j, n = {}, text(f"{MAIN}/capture/holds.md"), holds(), js("analysis/run_facts.json")["captures"]
    # the captures together, and the echoes through the broker
    v["FRAMES"], v["DROPS"] = fnum(sum(x["frames"] for x in n.values()) / 1e6), fnum(sum(x["dropped"] for x in n.values()))
    v["HOURS"] = fnum(sum(x["hours"] for x in n.values()))
    v["UNDECODED-PCT"] = fnum(100 * sum(x["undecoded"] for x in n.values()) / sum(x["frames"] for x in n.values()))
    for e in CAPTURED:
        x = [min(q["rttMinMs"] for q in r["receivers"].values()) for r in f6.latest_rows(DATA / e)]
        v[f"ECHO-BEST-{e.upper()}"], v[f"ECHO-MED-{e.upper()}"] = fnum(min(x), 1), fnum(float(np.median(x)), 1)
    # the reservations: the laptop's RTS and what the access point's Block Acks repeat of them, the CF-Ends
    rts, ba, cf = (md_table(t, f"| Setting | {h} |") for h in ("Laptop's RTS", "TID 0", "Minutes | CF-End"))
    for name, cell in (("RTS-DUR", row(rts, "ef-quiet")[1]), ("RTS-DUR-Q0", row(rts, "q0-quiet")[1]), ("BA-DUR", row(ba, "ef-quiet")[2])):
        _n, m, lo, hi = med(cell)
        v[name], v[f"{name}-P"] = fnum(m), f"{fnum(lo)}--{fnum(hi)}"
    r = row(cf, "ef-quiet")
    v["CFE-RSSI"], v["RTS-RSSI"], v["AP-RSSI"] = fnum(float(r[8])), fnum(float(r[9])), fnum(j["signalDbm"]["ef-quiet"]["apRts"])
    v["BA-CFE"] = fnum(100 * float(re.match(r"([\d.]+) of", r[11]).group(1)), 1)
    # the frames given up, per 1,000 acknowledged and per computer and minute
    up = md_table(t, "| Setting | Devices | TID | Acknowledged |")
    for name, s in (("UP-EF", "ef-quiet"), ("UP-SNEF", "snef-quiet")):
        r = row(up, s, "Pi", "5")
        v[name], v[f"{name}-MIN"] = fnum(float(r[5]), 1), fnum(float(r[4]))
    v["UP-PER-1000"], v["UP-PER-MIN"] = fnum(float(row(up, "ef-quiet", "Pi", "5")[5])), v["UP-EF-MIN"]
    v["UP-BE"] = v["UP-REST"] = rng([float(x[5]) for x in up if x[1:3] == ["Pi", "0"] and x[0].endswith("-quiet")], 1)
    v["UP-LOAD"] = rng([float(x[5]) for x in up if x[1:3] == ["Pi", "5"] and not x[0].endswith("-quiet")], 1)
    r = row(md_table(t, "| Setting | Devices | TID | BARs |"), "ef-quiet", "Pi", "5")
    v["N-BARS"], v["N-RTS"], v["BAR-RTS-ANS"] = fnum(int(r[3])), re.match(r"\d+", r[4]).group(0), fnum(100 * float(r[5]), 1)
    v["MQTT-PAUSES"] = fnum(float(row(md_table(t, "| Setting | Devices | TID | Frames/min |"), "ef-quiet", "Pi")[4]))
    # the answers to the access point's RTS against each device's modelled NAV
    nav = md_table(t, "| Setting | Devices | Attempt | Idle in both |")
    share = lambda c: (float(m.group(1)), int(m.group(2))) if (m := re.match(r"([\d.]+) \((\d+)\)", c)) else (0.0, 0)  # noqa: E731  (a dash: no RTS)
    for k, a in ((1, "first"), (2, "retry")):
        for i, name in ((3, "IDLE"), (4, "FREED"), (5, "BUSY")):
            s, m = share(row(nav, "ef-quiet", "Pi", a)[i])
            v[f"NAV-{name}-{k}"] = f"{100 * s:.1f}\\% ({fnum(m)})"
    x = [share(c) for a in ("first", "retry") for c in row(nav, "ef-quiet", "robot", a)[3:6]]
    v["ANS-ROBOTS"] = fnum(100 * sum(s * m for s, m in x) / sum(m for _s, m in x))
    m = re.search(r"- ef-quiet: (\d+) first attempts unanswered\n  - the next answer \((\d+); median (-?\d+)\).*\n  - the next BAR \((\d+); median (-?\d+)\)", t)
    v["N-MISSED"], v["NEXT-ANSWER"], v["BAR-BEFORE"] = fnum(int(m.group(1))), fnum(int(m.group(3))), fnum(-int(m.group(5)) / 1000, 1)
    # the late commands against the replay of the driver, and the replay with another window or timeout
    s, sn = j["settings"]["ef-quiet"], j["settings"]["snef-quiet"]
    v["LATE-AT"], v["LATE-MOVED"], v["LATE-AT-SN"] = fnum(100 * s["at"] / s["late"]), fnum(100 * s["moved"][0] / s["late"]), fnum(100 * sn["at"] / sn["late"])
    v["SN-WINDOW"] = fnum(100 * (sn["at"] - sn["atTimeout"]) / sn["late"])
    for k in "123":
        v[f"FOLLOWED-{k}"] = fnum(100 * s["rows"][k][1] / s["rows"][k][0])
    fits = {tuple(f): i for i, f in enumerate(j["about"]["fits"])}
    fit = lambda b, frames, ms: 100 * b["fits"][fits[(frames, ms)]] / b["fitLate"]  # noqa: E731
    video = [b for c in ("ef", "cs4", "ef-nagle", "ef-r2first", "snef") if (b := j["settings"].get(f"{c}-quiet", {})).get("fitLate", 0) >= 1000]
    v["FIT-104"], v["FIT-100"], v["FIT-108"] = rng([100 * b["at"] / b["late"] for b in video]), *(rng([fit(b, 64, ms) for b in video]) for ms in (100.0, 108.0))
    v["FIT-SN-32"], v["FIT-SN-128"] = (fnum(fit(sn, frames, 104.0)) for frames in (32, 128))
    # what the access point did at the CF-Ends
    c = cfend()["ef-quiet"]
    v["WAITED"], v["HIDDEN"] = (fnum(100 * c["class"][k] / sum(c["class"].values())) for k in ("waited", "hidden exchange"))
    v["ANS-WAITED"], v["ANS-HIDDEN"] = ANS("waited"), ANS("hidden exchange", nd=1)
    v["CHAIN-WAITED"] = fnum(100 * c["chains"].get("waited", 0) / sum(c["chains"].values()), 1)
    return v


def sorted_stamps(r, k):
    """The send stamps of the commands that a robot received, in the order of their arrival (robot_stops.arrivals() gives the times)."""
    return [b for _a, b in sorted(f6.records(r["dumps"][k]))]


# ---- what the raw records add ------------------------------------------------------------------------------------------------
STRAY_ACK = re.compile(r"clientid: peraswarm-esp32-(\d)-\w+, msg: puback_packetId_not_found")  # the broker's log of a robot's acknowledgement of nothing it had sent


def of_run(path):
    """One run's own file: see --collect."""
    r = json.loads(Path(path).read_text())
    wifi, sig = r.get("wifi") or {}, {}
    for h, v in wifi.items():
        if v.get("signal"):
            sig[h] = int(v["signal"].split()[0])
    for k, v in (r["status"] if isinstance(r.get("status"), dict) else {}).items():
        x = [q[1]["rssi"] for q in v or [] if q[1].get("rssi") is not None]
        if x:
            sig[f"robot {k}"] = float(np.median(x))
    left, clock = 0, defaultdict(list)
    for dev, pre in (r.get("syncPre") or {}).items():
        a, b = f6.offset(pre), f6.offset((r.get("syncPost") or {}).get(dev, []))
        both = a and b and not (b[2] > 20000 and b[2] > 4 * a[2])  # as f6.receiver_summary() uses them
        bound = []
        for echoes in [pre] + ([r["syncPost"][dev]] if both else []):
            if not echoes:
                continue
            trip = sorted(z[2] - z[0] for z in echoes)[:3]
            kept = [x for x in trip if x - trip[0] <= f6.SLOW_ECHO_US]
            left += len(trip) - len(kept)
            bound.append(sum(kept) / len(kept) / 2000)
        if a:
            clock["computers" if dev in PI else "robots"].append(round(max(bound), 3))
    again, tcp = {}, r.get("tcp") or {}
    for d in ALL:
        x = [q for k, q in tcp.items() if k == ESP.get(d) or k.startswith("f6-" + d[3:])]
        if x and all("retrans" in q for q in x):
            again[d] = [int(sum(q[k] for q in x)) for k in ("retrans", "data_segs_out")]
    out = dict(channelsMHz=sorted({round(float(v["freq"])) for v in wifi.values() if v.get("freq")}), signal=sig, leftOut=left, clockMs=clock, sentAgain=again)
    dumps, second = r.get("dumps") or {}, []
    for k in ESP.values():
        x = f6.records(dumps[k]) if k in dumps else []
        second += [b[1] == a[1] for a, b in zip(x, x[1:]) if 950_000 <= b[0] - a[0] < 1_050_000]
    if second:
        out["secondGaps"] = [len(second), sum(second)]
    if dumps and r.get("stamps"):
        a, b = robot_stops.silence(r)
        out["silentMs"] = round((b - a) / 1000, 1)
        came = {k: robot_stops.arrivals(r, k, r["receivers"][k]["device"]) for k in dumps}
        held = []
        for k in ESP.values() if r.get("qos") == 0 else ():
            x = np.array(sorted((float(a), b) for a, b in zip(came.get(k, []), sorted_stamps(r, k)))) if len(came.get(k, [])) > 1 else np.zeros((0, 2))
            for i in np.flatnonzero(np.diff(x[:, 0]) > 1_000_000):
                back = x[(x[:, 0] >= x[i + 1, 0]) & (1000 * x[:, 1] <= x[i + 1, 0]), 0]
                held.append([len(back), round((back[-1] - x[i + 1, 0]) / 1000, 1)] if len(back) else [0, 0.0])
        if held:
            out["heldBack"] = held
    stray = Counter(STRAY_ACK.findall((Path(path).parent / "broker.log").read_text(errors="replace"))) if r.get("qos") == 0 and (Path(path).parent / "broker.log").exists() else {}
    if stray:
        out["strayAcks"] = {f"robot {k}": stray[k] for k in sorted(stray)}
    back = sum(r["startedUs"] <= t <= r["endedUs"] for t in r.get("pathFixesUs") or [])
    if back:
        out["pathFixes"] = back
    return out


def of_capture(d):
    """The board's own counters over a capture's parts, and the frames decoded (sniff_parse.py's report and .clock.npz)."""
    n = dict(frames=0, dropped=0, undecoded=0, hours=0.0)
    for p in sorted((d / "capture" / "parts").glob("*.txt")):
        t = p.read_text()
        s = np.load(p.with_suffix(".clock.npz"))["stats"]
        lo, hi = int(s[0, 2]), int(s[-1, 2])
        n["frames"] += int(re.search(r"([\d,]+) frames, ", t).group(1).replace(",", ""))
        n["dropped"] += hi - lo if hi >= lo else hi  # the board's counter runs on; it starts again if the board does
        n["hours"] += float(re.search(r"^span ([\d.]+) s", t, re.M).group(1)) / 3600
        m = re.search(r"^\s*(\d+)\s+undecoded", t, re.M)
        n["undecoded"] += int(m.group(1)) if m else 0
    return {**n, "hours": round(n["hours"], 3)}


def of_exchanges(e):
    """The access point's exchanges a second with our devices, per setting (by the computers' agreement): their Block Acks (runs.md)
    and the acknowledgements of single frames (holds.json)."""
    none, runs, n = declined_runs(DATA / e / "capture" / "agreements.json"), {r["id"] for r in f6.latest_rows(DATA / e)}, defaultdict(lambda: defaultdict(int))
    for line in text(f"{e}/capture/runs.md").splitlines():
        f = [x.strip() for x in line.split("|")]
        if len(f) > 7 and f[1] in runs:
            n[setting_of(f[1], none)][f[1]] += sum(int(x) for x in re.findall(r"(\d+) \(\d+\)", f[6]))
    acks = holds(e)["perMinute"]
    return {s: dict(blockAcks=round(float(np.mean(list(v.values()))), 1), acks=round(acks[s]["acksToAp"] / 60, 1)) for s, v in n.items() if s in acks}


def of_laptop(logs):
    """The laptop's own Wi-Fi counters each second (adapters_log.ps1): its link rate during the runs, in seconds per rate, and in
    the quiet runs the traffic beside the commands."""
    over = n = 0
    med_, rates = [], {}
    for e in SECOND:
        f = logs / e / "adapters.csv"
        if not f.exists():
            continue
        x = [c for c in (ln.split(",") for ln in f.read_text().splitlines()) if c[1] == "Wi-Fi" and c[2].isdigit()]
        b = np.array([[int(v) for v in (c[0], c[2], c[3])] for c in x], dtype=float)
        t, r, w = b[1:, 0] / 1000, *(np.diff(b[:, 1:], axis=0) * 8e-6 / (np.diff(b[:, :1], axis=0) / 1000)).T
        link = np.array([[float(c[0]) / 1000, float(c[4]), float(c[5])] for c in x if c[4] and c[5]])
        by = rates.setdefault(e, {})
        for q in f6.latest_rows(DATA / e):
            if not q.get("wall"):
                continue
            o = by.setdefault(q["load"], dict(rx=defaultdict(int), tx=defaultdict(int)))
            for _t, rx, tx in link[(link[:, 0] > q["wall"][0]) & (link[:, 0] < q["wall"][1])]:
                o["rx"][f"{rx:g}"] += 1
                o["tx"][f"{tx:g}"] += 1
            if q["load"] == "quiet":
                m = (t > q["wall"][0] + 1) & (t < q["wall"][1] - 1)
                over, n = over + int((m & ((r > 2) | (w > 2))).sum()), n + int(m.sum())
                med_ += [float(np.median(r[m] + w[m]))] if m.any() else []
    return dict(over=over, n=n, most=round(max(med_), 4), linkRate=rates)


def collect(raw, logs):
    runs = {}
    with ProcessPoolExecutor(4) as ex:
        for e in SECOND:
            ids = [r["id"] for r in f6.latest_rows(DATA / e)]
            runs[e] = dict(zip(ids, ex.map(of_run, [str(raw / e / "runs" / i / "run.json") for i in ids], chunksize=8)))
    out = dict(about="From the raw records of the main experiments (F13-F18), by text_numbers.py --collect. runs: the Wi-Fi channel (MHz), the access point's signal at each "
               "device (dBm), the echoes left out of the clocks' alignment, the bound of each receiver's clock error (ms), and per device the TCP segments "
               "that the broker sent again and all that it sent; where there were any, the gaps of about a second (0.95 to 1.05 s) at the robots' "
               "programs and how many of them ended with the command they already had (secondGaps), the longest time in which no receiver at all got a "
               "command (silentMs), after each gap of over a second at a robot under QoS 0 how many commands had been held back and how many ms later the "
               "last of them came (heldBack), in the runs at QoS 0 how many acknowledgements a robot sent although nothing was to be acknowledged (strayAcks, by the "
               "broker's log, which ends after about 100 of them), and how often the guard put the stream's route back while it ran (pathFixes). captures: the frames the sniffer kept, lost and could not decode. exchanges: the access "
               "point's with our devices, a second. laptop: its Wi-Fi link rate during the runs (seconds at each rate, Mbit/s), and in the quiet runs the "
               "seconds with over 2 Mbit/s either way (over, of n) and the highest median of a run (most, Mbit/s).",
               runs=runs, captures={e: of_capture(raw / e) for e in CAPTURED}, exchanges={e: of_exchanges(e) for e in CAPTURED}, laptop=of_laptop(logs))
    s = json.dumps(out)
    s = re.sub(r'(\}, |: \{)(?="[\w~-]+-(?:quiet|bulk|pibulk)-r\d+": )', lambda m: m.group(1).rstrip() + "\n", s)  # a line per run
    p = DATA / "analysis" / "run_facts.json"
    p.write_text(s + "\n", encoding="utf-8", newline="\n")
    print(f"wrote {p} ({p.stat().st_size / 1e3:.0f} kB): " + ", ".join(f"{e} {len(v)} runs" for e, v in runs.items()))


# ---- the check -------------------------------------------------------------------------------------------------------------------
def value(rule):
    """A rule's number, as the text prints it. The rules are this project's own; they may use nothing but the names above."""
    return str(eval(rule, NAMES)) if "(" in rule else named()[rule]  # noqa: S307


def main():
    global DATA
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--data", type=Path, help="the processed data (default: the data folder beside --text's sources, or the repository's)")
    p.add_argument("--rules", type=Path)
    p.add_argument("--text", type=Path, help="the paper's folder")
    p.add_argument("--show", action="store_true", help="print every rule and its value")
    p.add_argument("--eval", nargs="+", metavar="RULE")
    p.add_argument("--collect", type=Path, metavar="RAW")
    p.add_argument("--logs", type=Path, help="with --collect: the folder of <experiment>/adapters.csv (default: RAW)")
    a = p.parse_args()
    DATA = (a.data or (a.text / "data" if a.text and (a.text / "data").is_dir() else DATA)).resolve()
    if a.collect:
        return collect(a.collect, a.logs or a.collect)
    if a.eval:
        for x in a.eval:
            print(f"{x}  ->  {value(x)}")
        return None
    f = a.rules or next((q for q in (DATA / "text_numbers.tsv", DATA.parent / "text_numbers.tsv") if q.exists()), None)
    if not f:
        sys.exit("no text_numbers.tsv")
    rows = [ln.split("\t") for ln in f.read_text(encoding="utf-8").splitlines()[1:]]
    flat, bad, absent = lambda s: re.sub(r"\s+", " ", s), 0, 0  # noqa: E731
    src = {n: flat((a.text / n).read_text(encoding="utf-8")) for n in {r[0] for r in rows}} if a.text else {}
    for r in rows:
        try:
            v = value(r[1])
        except Exception as e:  # noqa: BLE001  (the other rules still count)
            v = f"{type(e).__name__}: {e}"
        if v.replace("{,}", ",") != r[2].replace("{,}", ","):
            bad += 1
            print(f"{r[0]}: {r[1]} is {v}, not {r[2]}")
        elif a.show:
            print(f"{r[0]}: {r[1]}  ->  {v}")
        if a.text and (len(r) < 4 or r[3] not in src[r[0]]):
            absent += 1
            print(f"{r[0]}: not in the text: {r[3] if len(r) > 3 else '(the rules file has no words beside the values)'}")
    print(f"{len(rows)} numbers: {len(rows) - bad} as in {f.name}, {bad} different" + (f"; {len(rows) - absent} found in the text, {absent} not" if a.text else ""))
    sys.exit(bool(bad or absent))


if __name__ == "__main__":
    main()
