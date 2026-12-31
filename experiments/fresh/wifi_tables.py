#!/usr/bin/env python3
"""The paper's tables of the main experiments on the Wi-Fi network (F13-F18), and the numbers its text
quotes, from the experiments' records.

    /root/pxenv/bin/python experiments/fresh/wifi_tables.py [--data data]
        [--out out] [--numbers FILE]
        [--only agreement,f13,f14,f15,f16,f17,f18,prelim,cfend,replay]

A setting's runs in which the computers had declined a Block Ack agreement for its class (sniff_agreements.py's
JSON, capture/agreements.json in each experiment's data) are a setting of their own, its name followed by ~.

Tables (LaTeX):
  agreement.tex  priority on the quiet network by class and agreement, over F13, F17 and F18 together, main text
  s_agreement.tex  the same with every device's ratio and its interval, and on the loaded network
  s_agreed.tex   the classes for which the devices had an agreement, per experiment with a capture
  s_f13.tex, s_f17.tex, s_f18.tex  every mechanism, marking and load of these experiments: the ages, their
             ratios to QoS 0 and the transfers
  f10.tex    the commands' way out of the laptop and the computers' power saving (F14)
  robots.tex  the robots behind the loads (F13 and F17), main text
  s_f14.tex  the paired ratios of F14
  f7.tex     the age at the robots' actuators (F15)
  s_f16.tex  opi14 beside the laptop (F16)
  s_prelim.tex  every ratio of F13, F14, F17 and F18 against the preliminary experiments' (F6-F12)
  s_cfend.tex, s_cfend2.tex  what the access point did at the laptop's CF-Ends, each kind's share of the frames
               given up, and the computers' answers after it (sniff_cfend.py's JSON, capture/cfend.json in each
               experiment's data): F17 and F13; F14 and F16
  s_replay.tex, s_replay2.tex  the computers' late commands against the moments at which their driver passed held frames
               on (F13, F10, F12: sniff_holds.py's JSON, capture/holds.json in each experiment's data)
The numbers go to --numbers as Markdown: per experiment, load and setting, each device's ages, the
share of ticks over 100 ms, the commands delivered, the runs in which the commands stopped for over a
second, the ratios to every control the text compares with, and the transfers' rates.

The statistics are f6.py's (paired_effects): per repeat, the ratio of the mean ages, with a Student-t
95 % interval and test of the log ratio, Holm-corrected over the settings on each load.
"""
import argparse
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

import f6
import f8

sys.path.insert(0, str(f6.HERE.parent / "aoi" / "analysis"))
from stats import holm, paired_effect  # noqa: E402  (our earlier study's statistics)
from sniff_agreements import DECLINED, declined_runs, setting_of  # noqa: E402

DEVS = ("robot 0", "robot 2", "opi14", "opi20", "opi21")
GROUPS = {**f8.GROUPS,
          "robots": lambda v: v["kind"] == "esp32", "computers": lambda v: v["kind"] == "pi"}
HEAD = "Robot 0 & Robot 2 & opi14 & opi20 & opi21"
ROBOT_IDS = {"robot 0": "esp0", "robot 2": "esp2"}  # their names among a run's receivers
COMPUTERS = ("opi14", "opi20", "opi21")
# The settings as the paper names them, in the order of its tables
LABEL = {"q0": "QoS 0, unmarked", "q1": "QoS 1", "newest": "Newest only", "expire": "Expiry",
         "ef": "EF (video)", "ef-r2first": "EF, robot 2 first", "newest-ef": "Newest only, EF", "cs4": "CS4 (video)", "cs6": "CS6 (voice)",
         "cs7": "CS7 (voice)", "cs1": "CS1 (background)", "fqroot": "fq\\_codel, no shaper", "sfifo": "Shaper, FIFO",
         "fq": "Shaper, fq\\_codel", "sn": "MQTT-SN", "snef": "MQTT-SN, EF", "sncs6": "MQTT-SN, CS6",
         "q0-nagle": "QoS 0, Nagle on", "ef-nagle": "EF, Nagle on",
         "q0wired": "QoS 0, by Ethernet", "efwired": "EF, by Ethernet", "psoff": "QoS 0, power saving off",
         "efpsoff": "EF, power saving off"}
MARKED = tuple(c for c in LABEL if f8.CONDS[c]["ef"])  # those that mark the commands; each also as declined (~)
NO_AGREEMENT = "\\quad no agreement"  # their rows in the tables, below the same setting's with one
LABEL = {k: v for c, lab in LABEL.items() for k, v in ([(c, lab)] + [(c + DECLINED, NO_AGREEMENT)] * (c in MARKED))}
LOAD = {"quiet": "the quiet network", "bulk": "the download from the laptop",
        "pibulk": "the transfer between two computers"}
# (setting, control) pairs the text compares directly, besides every setting against q0
PAIRS = {"f13": (("cs6", "ef"), ("cs4", "ef"), ("newest-ef", "ef"), ("fq", "sfifo"), ("snef", "sn"), ("snef", "ef"),
                 ("sncs6", "cs6"), ("ef-nagle", "q0-nagle"), ("ef", "ef-nagle")),
         "f17": (("ef-r2first", "ef"), ("cs6", "ef"), ("cs4", "ef"), ("newest-ef", "ef"), ("snef", "ef"), ("sncs6", "cs6")),
         "f18": (("cs6", "ef"), ("cs4", "ef"), ("cs7", "cs6"), ("cs7", "ef")),
         "f14": (("efwired", "q0wired"), ("efpsoff", "psoff"), ("efpsoff", "ef")), "f16": ()}


def label(cond, conds=()):
    """A setting's name in a table; that of one without an agreement, where the one with it has no row there."""
    base = cond.rstrip(DECLINED)
    return f"{LABEL[base]}, no agreement" if cond != base and base not in conds else LABEL[cond]


def rows_of(path: Path) -> list:
    """An experiment's runs; those whose class the computers had declined with ~ after the setting's name."""
    rows, f = f6.latest_rows(path), path / "capture" / "agreements.json"
    none = declined_runs(f) if f.exists() else set()
    for r in rows:
        if r["id"] in none and r["cond"] in MARKED:
            r["cond"] += DECLINED
    return rows


def pooled(data: Path, exps) -> list:
    """The runs of several experiments together, each repeat still a block of its own: rep is (experiment, repeat)."""
    out = []
    for exp in exps:
        if (data / exp / "results.jsonl").exists():
            for r in rows_of(data / exp):
                out.append({**r, "rep": (exp, r["rep"]), "exp": exp})
    return out


def paired_effects(rows, control="q0", groups=None):
    """f6's, over the settings with three repeats or more; those with two get their ratio, but no part in the
    correction (Holm) for the number of settings."""
    n = defaultdict(set)
    for r in rows:
        n[(r["cond"], r["load"])].add(r["rep"])
    few = lambda r: r["cond"] != control and len(n[(r["cond"], r["load"])]) < 3  # noqa: E731
    out = f6.paired_effects([r for r in rows if not few(r)], control, groups or GROUPS, list(LABEL))
    if any(few(r) for r in rows):
        out += f6.paired_effects([r for r in rows if few(r) or r["cond"] == control], control, groups or GROUPS, list(LABEL))
    return out


def lost_place(r):
    """The robots whose MQTT library had lost its place in the byte stream in a run, and how many of the 3,600 commands each missed: commands
    are missing at it although they went by QoS 0 over TCP, which loses none."""
    out = {}
    for k in ROBOT_IDS.values():
        v = r["receivers"].get(k) or {}
        if r["qos"] == 0 and v.get("delivered") is not None and v["received"] - v["dups"] < 3600:
            out[k] = 3600 - v["received"] + v["dups"]
    return out


def order(conds):
    return sorted(conds, key=lambda c: list(LABEL).index(c) if c in LABEL else 99)


def values(rows, cond, load, group, measure):
    """The group's value in each run of the setting, by repeat."""
    out = {}
    for r in rows:
        if r["cond"] == cond and r["load"] == load:
            v = f6.group_value(r, GROUPS[group], measure)
            if v is not None:
                out[r["rep"]] = v
    return out


def num(x, small=1):
    """An age in ms: one decimal under 100, none from 100 on, with a comma in the thousands."""
    if x is None or not math.isfinite(x):
        return "--"
    return f"{x:.{small}f}" if x < 99.95 else f"{x:,.0f}"


def rat(x):
    return f"{x:.2f}" if x < 9.995 else (f"{x:.1f}" if x < 99.95 else f"{x:,.0f}")


def ratio_cell(e, star="p_log_holm"):
    if e is None or "ratio" not in e:
        return "--"
    if e["n"] < 3:  # two repeats give no useful interval
        return rat(e["ratio"])
    return (f"{rat(e['ratio'])} ({rat(e['ratio_lo'])}--{rat(e['ratio_hi'])})"
            + ("*" if e.get(star, 1) < 0.05 else ""))


def find(effects, load, cond, group, measure="ageMean"):
    return next((e for e in effects if (e["load"], e["cond"], e["group"], e["measure"]) == (load, cond, group, measure)), None)


def rates(rows, load, control="q0"):
    """The transfer's rate of each setting less the control's, paired by repeat, Holm over the settings."""
    from scipy import stats as st
    by = defaultdict(dict)
    for r in rows:
        if r["load"] == load and r.get("bulkMbps"):
            by[r["cond"]][r["rep"]] = r["bulkMbps"]
    fam = []
    for c in sorted(order(c for c in by if c != control), key=lambda c: len(by[c]) < 3):  # those with two repeats last
        reps = sorted(set(by[c]) & set(by.get(control, {})))
        if len(reps) < 2:
            continue
        t, k = np.array([by[c][i] for i in reps]), np.array([by[control][i] for i in reps])
        e = paired_effect(t, k)
        fam.append({"cond": c, **e, "p_t": float(st.ttest_rel(t, k).pvalue) if np.any(t - k != (t - k)[0]) else 1.0,
                    "pct": 100 * (t.mean() / k.mean() - 1)})
    full = [e for e in fam if e["n"] > 2]
    for e, p in zip(full, holm([e["p_t"] for e in full])):
        e["p_t_holm"] = p
    return by, fam


def signed(x, nd=1):
    v = f"{abs(x):.{nd}f}"
    return ("" if float(v) == 0 else "$+$" if x > 0 else "$-$") + v  # no sign on a rounded zero


def stopped(rows, cond, load, group, ms=1000):
    """The runs in which a command stream to the group's receivers stopped for over ms, and the longest."""
    v = values(rows, cond, load, group, "maxGapMs")
    return sum(x > ms for x in v.values()), len(v), max(v.values(), default=float("nan"))


def write(path: Path, text: str):
    path.write_text(text, encoding="utf-8", newline="\n")
    print("wrote", path)


# ---- F13, F17, F18: one experiment's settings on each load ----------------------------------------------

def table_settings(exp, rows, effects, out: Path):
    parts = []
    for load in ("quiet", "bulk", "pibulk"):
        conds = order({r["cond"] for r in rows if r["load"] == load})
        if not conds:
            continue
        loaded = load != "quiet"
        by, fam = rates(rows, load)
        runs = {c: len(values(rows, c, load, "computers", "ageMean")) for c in conds}
        n, split = runs["q0"], any(DECLINED in c for c in conds)
        extra = " & Delivered & Transfer" if loaded else ""
        cols = "@{}lr" + "r" * (5 + (2 if loaded else 0)) + "@{}"
        wide = 7 + (2 if loaded else 0)
        name = lambda c: label(c, conds).replace(", no agreement", "$^\\dagger$")  # noqa: B023, E731
        lost = {(r["cond"], d) for r in rows if r["load"] == load for d in ROBOT_IDS if ROBOT_IDS[d] in lost_place(r)}
        t = ["\\begin{table*}[!t]",
             f"\\caption{{{exp.upper()}, {LOAD[load]}: mean age and, after the slash, 99th percentile in milliseconds (means over "
             + (f"the runs of each setting, of its {n} repeats" if split else f"the {n} runs of each setting")
             + "), and the mean age as a ratio to unmarked QoS~0's in the same repeat (95\\% "
             f"interval; * Holm $p<0.05$ over the {sum(runs[c] > 2 for c in conds) - 1} rows with an interval)."
             + (" No agreement" + (", and $\\dagger$" if any("dagger" in name(c) for c in conds) else "") + ": the repeats in which the "
                "computers had declined a Block Ack agreement for the setting's class; "
                "in the row above, if any, those in which they had one." if split else "")
             + (" $\\ddagger$: with a run or more in which that robot's MQTT library lost its place in the byte stream (Section~\\ref{sec:s-lost})." if lost else "")
             + (" Delivered: the share of the commands that reached the robots, and the computers (\\%). Transfer: its "
                "rate (Mbit/s), and below, its paired difference from unmarked (95\\% interval; * as before)." if loaded else "")
             + "}", f"\\label{{tab:s-{exp}-{load}}}", "\\centering\\footnotesize", "\\setlength{\\tabcolsep}{1.8pt}",
             f"\\begin{{tabular}}{{{cols}}}", "\\toprule", f"Setting & Runs & {HEAD}{extra} \\\\", "\\midrule",
             f"\\multicolumn{{{wide}}}{{@{{}}l}}{{\\emph{{Mean age / 99th percentile (ms)}}}} \\\\"]
        for c in conds:
            cells = []
            for d in DEVS:
                m, p = values(rows, c, load, d, "ageMean"), values(rows, c, load, d, "ageP99")
                cells.append(f"{num(np.mean(list(m.values())))} / {num(np.mean(list(p.values())), 0)}" + "$^\\ddagger$" * ((c, d) in lost) if m else "--")
            if loaded:
                dl = [100 * np.mean(list(values(rows, c, load, g, "delivered").values())) for g in ("robots", "computers")]
                cells.append(", ".join(f"{x:.0f}" if x > 99.95 else f"{x:.1f}" for x in dl))
                cells.append(f"{np.mean(list(by[c].values())):.1f}")
            t.append(f"{name(c)} & {runs[c]} & " + " & ".join(cells) + " \\\\")
        t += ["\\midrule", f"\\multicolumn{{{wide}}}{{@{{}}l}}{{\\emph{{Mean age, ratio to unmarked QoS~0}}}} \\\\"]
        for c in conds:
            if c == "q0":
                continue
            cells = [ratio_cell(find(effects, load, c, d)) for d in DEVS]
            if loaded:
                e = next((x for x in fam if x["cond"] == c), None)
                cells += ["", f"{signed(e['diff'])} ({signed(e['lo'])} to {signed(e['hi'])})"
                              + ("*" if e.get("p_t_holm", 1) < 0.05 else "") if e and e["n"] > 2 else signed(e["diff"]) if e else "--"]
            t.append(f"{name(c)} & {runs[c]} & " + " & ".join(cells) + " \\\\")
        t += ["\\bottomrule", "\\end{tabular}", "\\end{table*}"]
        parts.append("\n".join(t))
    write(out / f"s_{exp}.tex", "\n\n".join(parts) + "\n")


# ---- Priority by class and agreement, F13, F17 and F18 together ------------------------------------------

AGREEMENT_EXPS = ("f13", "f17", "f18")
AGREEMENT_ROWS = ("ef", "cs4", "cs6", "cs7", "snef", "cs1")  # main text, on the quiet network
AGREEMENT_LOADED = ("ef", "cs6", "sncs6")  # and under both loads, in the supplement


def on_air(data: Path, exps):
    """(experiment, repeat, setting) -> what the capture shows of the computers in that run: the commands over
    60 ms late and all of them; the access point's BARs in the commands' class a minute and computer."""
    out = {}
    for exp in exps:
        k = data / exp / "capture"
        if not (k / "agreements.json").exists():
            continue
        none, agr = declined_runs(k / "agreements.json"), json.loads((k / "agreements.json").read_text())["runs"]
        late = json.loads((k / "holds.json").read_text())["runs"] if (k / "holds.json").exists() else {}
        for rid, v in agr.items():
            cond, load, rep = rid.rsplit("-", 2)
            out[(exp, int(rep[1:]), (cond + DECLINED if rid in none and cond in MARKED else cond, load))] = dict(
                bars=float(np.mean([v[d]["bars"] for d in COMPUTERS])), late=late.get(rid, {}).get("late"),
                commands=late.get(rid, {}).get("commands"), agreed={d: x["agreement"] for d, x in v.items()})
    return out


CLASS_NAME = {0: "best effort", 1: "CS1", 4: "CS4", 5: "EF", 6: "CS6", 7: "CS7"}


def table_agreed(data: Path, out: Path, w):
    """Per experiment and row of repeats alike: the classes for which the computers and the robots had an agreement,
    and those they had declined, of the classes that the runs used."""
    robots, lines = {"esp0": "robot 0", "esp2": "robot 2"}, []
    w("\n# The Block Ack agreements\n")
    for exp in ("f9", "f10", "f12", "f13", "f14", "f16", "f17", "f18"):
        f = data / exp / "capture" / "agreements.json"
        if not f.exists():
            continue
        by = defaultdict(lambda: defaultdict(set))  # repeat -> (kind, class) -> the devices' states
        for rid, v in json.loads(f.read_text())["runs"].items():
            for d, x in v.items():
                by[int(rid.rsplit("-r", 1)[1])][("robots" if d in robots else "computers", x["tid"])].add((robots.get(d, d), x["agreement"]))
        same = []  # [the first repeat, the last, their states]
        for rep in sorted(by):
            known = lambda s: {(k, d): a for k, v in s.items() for d, a in v if a is not None}  # noqa: E731
            old, new = (known(same[-1][2]) if same else {}), known(by[rep])
            if same and same[-1][1] == rep - 1 and set(same[-1][2]) == set(by[rep]) and all(old[k] == new[k] for k in old.keys() & new.keys()):
                same[-1][1] = rep
                same[-1][2] = {k: {(d, a) for d, a in same[-1][2][k] | by[rep][k] if a is not None or (k, d) not in old | new} for k in by[rep]}
            else:
                same.append([rep, rep, by[rep]])

        def names(state, kind, want):
            got = []
            for tid in sorted(CLASS_NAME):
                x = state.get((kind, tid), set())
                have = sorted(d for d, a in x if a is want)
                if have:
                    got.append(CLASS_NAME[tid] + ("" if len(have) == len({d for d, _a in x}) and all(a is want for _d, a in x) else f" ({', '.join(have)})"))
            return ", ".join(got) or "--"

        for i, (a, b, state) in enumerate(same):
            cells = [names(state, k, want) for k in ("computers", "robots") for want in (True, False)]
            lines.append(f"{exp.upper() if i == 0 else ''} & {'all' if len(same) == 1 else a if a == b else f'{a}--{b}'} & " + " & ".join(cells) + " \\\\")
            w(f"- {exp} repeats {a}-{b}: computers {cells[0]}; declined {cells[1]}; robots {cells[2]}; declined {cells[3]}")
    if lines:
        write(out / "s_agreed.tex", """\\begin{table*}[!t]
\\caption{The classes for which the devices had a Block Ack agreement, and those for which they had declined one, in every experiment with a capture, of the classes that its runs used.}
\\label{tab:s-agreed}
\\centering\\footnotesize
\\begin{tabular}{@{}llllll@{}}
\\toprule
& & \\multicolumn{2}{c}{Single-board computers} & \\multicolumn{2}{c}{Robots} \\\\
\\cmidrule(lr){3-4}\\cmidrule(l){5-6}
& Repeats & Agreement & Declined & Agreement & Declined \\\\
\\midrule
""" + "\n".join(lines) + "\n\\bottomrule\n\\end{tabular}\n\\end{table*}\n")


def table_agreement(data: Path, out: Path, w):
    rows = pooled(data, AGREEMENT_EXPS)
    air = on_air(data, AGREEMENT_EXPS)
    effects = paired_effects(rows)
    seen = sorted({r["exp"] for r in rows})
    family = lambda load: len({e["cond"] for e in effects if e["load"] == load and "ratio" in e and e["n"] > 2})  # noqa: E731
    w(f"\n# Priority by class and agreement: {', '.join(x.upper() for x in seen)} together\n")

    def share_late(cond, load):
        v = [x for (_e, _r, k), x in air.items() if k == (cond, load) and x["commands"]]
        return 100 * sum(x["late"] for x in v) / sum(x["commands"] for x in v) if v else math.nan

    def bars(cond, load):
        v = [x["bars"] for (_e, _r, k), x in air.items() if k == (cond, load)]
        return float(np.mean(v)) if v else math.nan

    def by_exp(cond, load):
        n = defaultdict(int)
        for r in rows:
            n[r["exp"]] += r["cond"] == cond and r["load"] == load
        return ", ".join(f"{k.upper()} {v}" for k, v in sorted(n.items()) if v)

    pick = lambda load, conds: [(c, s) for c in conds for s in (c, c + DECLINED)  # noqa: E731
                                if any(r["cond"] == s and r["load"] == load for r in rows)]
    names = " and ".join([", ".join(x.upper() for x in seen[:-1]), seen[-1].upper()] if len(seen) > 1 else [seen[0].upper()])
    t = ["\\begin{table}[!t]",
         "\\caption{Priority on the quiet network, by whether the computers had a Block Ack agreement for the commands' class: the "
         "mean age at each computer (opi14, 20, 21) and robot (R0, R2) as a ratio to unmarked QoS~0's in the same repeat (geometric "
         f"means over $n$ repeats; * Holm $p<0.05$ over the {family('quiet')} settings on this network; intervals in Table~\\ref{{S-tab:s-agreement}}; in the MQTT-SN rows the robots' commands came over MQTT), the commands to "
         "the computers that came over 60\\,ms after they were sent (Late, in \\%), and the Block Ack Requests (BARs) of that class that the access point "
         f"sent, per minute and computer. {names} together; an agreement was set when a device joined the network, so $n$ counts runs, not independent "
         "states (Section~\\ref{sec:threats}). The robots' own agreements differ (Section~\\ref{S-sec:s-agree}).}", "\\label{tab:agreement}",
         "\\centering\\footnotesize", "\\setlength{\\tabcolsep}{2pt}", "\\begin{tabular}{@{}lrrrrrrrr@{}}", "\\toprule",
         "Marking & $n$ & opi14 & opi20 & opi21 & R0 & R2 & Late & BARs \\\\", "\\midrule"]
    star = lambda e: "--" if not e else rat(e["ratio"]) + ("*" if e["n"] > 2 and e.get("p_log_holm", 1) < 0.05 else "")  # noqa: E731
    repeats = lambda c, x=rows: len({r["rep"] for r in x if r["cond"] == c and r["load"] == "quiet"})  # noqa: E731
    line = lambda name, c, n, e, lt, b: (f"{name} & {n} & " + " & ".join(star(find(e, "quiet", c, d)) if e else "1" for d in COMPUTERS + DEVS[:2])  # noqa: E731
                                         + f" & {lt:.{1 if lt >= 1 else 2}f} & {b:.0f} \\\\")
    t.append("\\multicolumn{9}{@{}l}{\\emph{The computers had an agreement for the class}} \\\\")
    t.append(line("Unmarked", "q0", repeats("q0"), None, share_late("q0", "quiet"), bars("q0", "quiet")))
    got = pick("quiet", AGREEMENT_ROWS)
    for c, x in got:
        if DECLINED in x:
            continue
        t.append(line(LABEL[c].replace("background", "backgr."), x, repeats(x), effects, share_late(x, "quiet"), bars(x, "quiet")))
        parts = [e for e in seen if any(r["exp"] == e and r["cond"] == x and r["load"] == "quiet" for r in rows)]
        if c == "cs6" and len(parts) > 1:  # the two experiments disagree on its size: apart as well
            for e in parts:
                own = [r for r in rows if r["exp"] == e]
                v = [y for (k, _r, z), y in air.items() if k == e and z == (x, "quiet")]
                t.append(line(f"\\quad {e.upper()} alone", x, repeats(x, own), paired_effects(own),
                              100 * sum(y["late"] for y in v) / max(sum(y["commands"] for y in v), 1), float(np.mean([y["bars"] for y in v]))))
    if any(DECLINED in x for _c, x in got):
        t += ["\\addlinespace", "\\multicolumn{9}{@{}l}{\\emph{The computers had none for it}} \\\\"]
        t += [line(LABEL[c], x, repeats(x), effects, share_late(x, "quiet"), bars(x, "quiet")) for c, x in got if DECLINED in x]
    t += ["\\bottomrule", "\\end{tabular}", "\\end{table}"]
    write(out / "agreement.tex", "\n".join(t) + "\n")

    t = ["\\begin{table*}[!t]",
         "\\caption{The commands' class by whether the computers had a Block Ack agreement for it, over "
         f"{', '.join(x.upper() for x in seen)} together: the mean age as a ratio to unmarked QoS~0's in the same repeat (geometric "
         "mean, 95\\% interval; * Holm $p<0.05$ over all the settings on each load, "
         f"{family('quiet')} on the quiet network, {family('bulk')} behind the download and {family('pibulk')} behind the transfer), the commands over 60\\,ms late at the computers, and "
         "the access point's BARs of that class, per minute and computer. The robots' own agreements are in "
         "Table~\\ref{tab:s-agreed}.}", "\\label{tab:s-agreement}",
         "\\centering\\footnotesize", "\\setlength{\\tabcolsep}{3pt}", "\\begin{tabular}{@{}lrrrrrrrr@{}}", "\\toprule",
         f"Setting & Repeats & {HEAD} & Late (\\%) & BARs \\\\", "\\midrule"]
    for load, conds in (("quiet", AGREEMENT_ROWS + ("newest-ef", "ef-nagle")), ("bulk", AGREEMENT_LOADED + ("newest-ef",)), ("pibulk", AGREEMENT_LOADED)):
        got = pick(load, conds)
        if not got:
            continue
        t.append(("" if load == "quiet" else "\\addlinespace\n") + f"\\multicolumn{{9}}{{@{{}}l}}{{\\emph{{{LOAD[load][0].upper() + LOAD[load][1:]}}}}} \\\\")
        w(f"\n## {load}\n")
        for c, s in got:
            n, lt = len({r["rep"] for r in rows if r["cond"] == s and r["load"] == load}), share_late(s, load)
            t.append(f"{label(s, [x for _c, x in got])} & {n} & " + " & ".join(ratio_cell(find(effects, load, s, d)) for d in DEVS)
                     + f" & {lt:.{1 if lt >= 1 else 2}f} & {bars(s, load):.0f} \\\\")
            for g in GROUPS:
                e, v = find(effects, load, s, g), values(rows, s, load, g, "ageMean")
                if e and "ratio" in e:
                    w(f"- {s} ({by_exp(s, load)}) {g}: {np.mean(list(v.values())):.1f} ms [{min(v.values()):.1f}-{max(v.values()):.1f}], ratio {e['ratio']:.3f} "
                      f"[{e['ratio_lo']:.3f}, {e['ratio_hi']:.3f}], Holm p {e.get('p_log_holm', float('nan')):.2g}, n {e['n']}")
            w(f"- {s}: late {lt:.3f}%, BARs {bars(s, load):.1f} a minute and computer")
        w(f"- q0: late {share_late('q0', load):.3f}%, BARs {bars('q0', load):.1f}")
    t += ["\\bottomrule", "\\end{tabular}", "\\end{table*}"]
    write(out / "s_agreement.tex", "\n".join(t) + "\n")


ROBOT_ROWS = (("q0", "Unmarked"), ("ef", "EF"), ("cs6", "CS6"))


def table_robots(data: Path, out: Path, w):
    """The robots behind the loads: the marked settings whatever the agreements, F13 and F17 together."""
    rows = [{**r, "cond": r["cond"].rstrip(DECLINED)} for r in pooled(data, ("f13", "f17"))]
    effects = paired_effects(rows)
    n = len({r["rep"] for r in rows if r["cond"] == "q0" and r["load"] == "bulk"})
    lost = lambda c, load, d: sum(ROBOT_IDS[d] in lost_place(r) for r in rows if r["cond"] == c and r["load"] == load)  # noqa: E731
    shown = [(c, load, d) for load in ("bulk", "pibulk") for c, _n in ROBOT_ROWS for d in DEVS[:2]]
    gone, all_ = sum(lost(*x) for x in shown), sum(len(values(rows, *x, "ageMean")) for x in shown)
    t = ["\\begin{table}[!t]",
         f"\\caption{{The commands at the two robots behind the loads (F13 and F17 together, {n} runs of each setting): the mean and the median of "
         "the runs' mean ages, the ratio of the mean ages to unmarked QoS~0's in the same repeat (geometric mean, 95\\% interval; * Holm $p<0.05$ over the settings on each load), "
         "the runs in which a robot got no command for over a second, and the longest such gap. "
         f"$\\dagger$: includes runs, {gone} of the {all_} in all, in which the robot's own MQTT library lost its place in the byte stream "
         "(Section~\\ref{S-sec:s-lost}). They raise the mean and the longest gap far more than the median.}",
         "\\label{tab:robots}", "\\centering\\footnotesize", "\\setlength{\\tabcolsep}{2pt}", "\\begin{tabular}{@{}llrrlrr@{}}", "\\toprule",
         "& & \\multicolumn{2}{c}{Age (ms)} & & Runs with a & Longest \\\\", "\\cmidrule(lr){3-4}",
         "Marking & Robot & Mean & Median & Ratio & gap $>$\\,1\\,s & gap (s) \\\\", "\\midrule"]
    w("\n# The robots behind the loads\n")
    for load in ("bulk", "pibulk"):
        t.append(("" if load == "bulk" else "\\addlinespace\n") + f"\\multicolumn{{7}}{{@{{}}l}}{{\\emph{{Behind {LOAD[load]}}}}} \\\\")
        for c, name in ROBOT_ROWS:
            for i, d in enumerate(DEVS[:2]):
                v = values(rows, c, load, d, "ageMean")
                if not v:
                    continue
                k, m, longest = stopped(rows, c, load, d)
                e, x, dagger = find(effects, load, c, d), list(v.values()), "$^\\dagger$" * bool(lost(c, load, d))
                t.append(f"{name if not i else ''} & {d[-1]}{dagger} & {np.mean(x):,.0f} & {np.median(x):,.0f} & {'1' if c == 'q0' else ratio_cell(e)} & "
                         f"{k} of {m} & {longest / 1000:.1f} \\\\")
                w(f"- {load} {c} {d}: mean {np.mean(x):.0f} ms, median {np.median(x):.0f} ms, ratio {ratio_cell(e) if c != 'q0' else 1}, "
                  f"over a second in {k} of {m} runs, longest {longest / 1000:.1f} s; its library lost its place in {lost(c, load, d)}")
    t += ["\\bottomrule", "\\end{tabular}", "\\end{table}"]
    write(out / "robots.tex", "\n".join(t) + "\n")


# ---- F14: the commands' way out, and power saving -----------------------------------------------------

F14_ROWS = (("Wi-Fi", "q0", "Unmarked"), ("", "ef", "EF"), ("Wi-Fi, power", "psoff", "Unmarked"),
            ("saving off", "efpsoff", "EF"), ("Ethernet", "q0wired", "Unmarked"), ("", "efwired", "EF"))


def table_f14(rows, out: Path):
    n = max(len(values(rows, c, "quiet", "computers", "ageMean")) for _p, c, _m in F14_ROWS)
    t = ["\\begin{table}[!t]",
         "\\caption{F14, the commands' way out of the laptop on the quiet network: the mean age and the 99th percentile in "
         f"milliseconds, each a mean over the {n} runs of a setting, all made in one sitting. Power saving: the single-board computers'.}}",
         "\\label{tab:f10}", "\\centering", "\\footnotesize", "\\setlength{\\tabcolsep}{1.6pt}",
         "\\begin{tabular}{@{}llrrrrr@{}}", "\\toprule",
         f"Path & Marking & {HEAD} \\\\", "\\midrule"]
    for name, m, nd in (("Mean age", "ageMean", 1), ("99th percentile", "ageP99", 0)):
        t.append(f"\\multicolumn{{7}}{{@{{}}l}}{{\\emph{{{name}}}}} \\\\")
        for path, c, mark in F14_ROWS:
            cells = [num(np.mean(list(values(rows, c, "quiet", d, m).values()) or [math.nan]), nd) for d in DEVS]
            t.append(f"{path} & {mark} & " + " & ".join(cells) + " \\\\")
        if m == "ageMean":
            t.append("\\addlinespace")
    t += ["\\bottomrule", "\\end{tabular}", "\\end{table}"]
    write(out / "f10.tex", "\n".join(t) + "\n")


def path_ratios(rows, measure, a=("ef", "q0"), b=("efwired", "q0wired")):
    """EF's ratio to unmarked on each path, and the ratio of the two, paired by repeat (f8.report_paths)."""
    from scipy import stats as st

    def ci(x):
        h = st.t.ppf(0.975, len(x) - 1) * x.std(ddof=1) / math.sqrt(len(x))
        return math.exp(x.mean()), math.exp(x.mean() - h), math.exp(x.mean() + h)

    out = {}
    for d in DEVS:
        v = {c: values(rows, c, "quiet", d, measure) for c in (*a, *b)}
        reps = sorted(set.intersection(*(set(x) for x in v.values())))
        if len(reps) < 2:
            continue
        x = np.array([math.log(v[a[0]][i] / v[a[1]][i]) for i in reps])
        y = np.array([math.log(v[b[0]][i] / v[b[1]][i]) for i in reps])
        out[d] = dict(a=ci(x), b=ci(y), both=ci(x - y), p=float(st.ttest_1samp(x - y, 0).pvalue), n=len(reps))
    for d, p in zip(out, holm([v["p"] for v in out.values()])):
        out[d]["p_holm"] = p
    return out


def table_f14_ratios(rows, effects, out: Path):
    wired = f6.paired_effects([r for r in rows if r["cond"] in ("q0wired", "efwired")], "q0wired", GROUPS)
    off = f6.paired_effects([r for r in rows if r["cond"] in ("psoff", "efpsoff")], "psoff", GROUPS)
    n = len({r["rep"] for r in rows})
    t = ["\\begin{table*}[!t]",
         f"\\caption{{F14, quiet network: EF's age as a ratio to unmarked on the same path and power saving, and the "
         f"ratio of the two ratios, paired by repeat (geometric means over {n} repeats, 95\\% interval; * $p<0.05$, "
         "uncorrected, but for the ratios of ratios Holm-corrected over the devices).}", "\\label{tab:s-f14}",
         "\\centering\\footnotesize", "\\setlength{\\tabcolsep}{3pt}", "\\begin{tabular}{@{}lrrrrr@{}}", "\\toprule",
         f"Ratio & {HEAD} \\\\", "\\midrule"]
    for name, m in (("Mean age", "ageMean"), ("99th percentile", "ageP99")):
        t.append(f"\\multicolumn{{6}}{{@{{}}l}}{{\\emph{{{name}}}}} \\\\")
        for lab, eff, c in (("EF to unmarked, by Wi-Fi", effects, "ef"), ("\\quad power saving off", off, "efpsoff"),
                            ("EF to unmarked, by Ethernet", wired, "efwired")):
            t.append(f"{lab} & " + " & ".join(ratio_cell(find(eff, "quiet", c, d, m), "p_log") for d in DEVS) + " \\\\")
        pr = path_ratios(rows, m)
        t.append("Wi-Fi's ratio to Ethernet's & " + " & ".join(
            (f"{rat(pr[d]['both'][0])} ({rat(pr[d]['both'][1])}--{rat(pr[d]['both'][2])})"
             + ("*" if pr[d]["p_holm"] < 0.05 else "")) if d in pr else "--" for d in DEVS) + " \\\\")
        if m == "ageMean":
            t.append("\\addlinespace")
    t += ["\\bottomrule", "\\end{tabular}", "\\end{table*}"]
    write(out / "s_f14.tex", "\n".join(t) + "\n")


# ---- F15: the robots' actuators ----------------------------------------------------------------------

def table_f15(path: Path, out: Path, w):
    rows = [json.loads(x) for x in (path / "serial.jsonl").read_text().splitlines() if x.strip()]
    ok = [r for r in rows if "error" not in r]
    v = defaultdict(dict)
    for r in ok:
        v[(r["load"], r["cond"], r["robot"])][r["rep"]] = r
    n = max(len(x) for x in v.values())
    t = ["\\begin{table}[!t]",
         "\\caption{F15, the age at the robots' actuators: the mean age of the sensing that each robot's program acted on, in "
         f"milliseconds, over {n} runs (range of the run means), and EF's less the unmarked stream's, paired by repeat (95\\% interval). Both at QoS~0.}}",
         "\\label{tab:f7}", "\\centering", "\\footnotesize", "\\setlength{\\tabcolsep}{3pt}",
         "\\begin{tabular}{@{}llrr@{}}", "\\toprule", "Load & Marking & Robot 0 & Robot 2 \\\\", "\\midrule"]
    w("\n## F15: the age at the robots' actuators\n")
    for load, lab in (("quiet", "Quiet"), ("bulk", "Download")):
        for c, name in (("q0", "Unmarked"), ("ef", "EF")):
            cells = []
            for rid in ("0", "2"):
                x = [r["aoiMean"] for r in v[(load, c, rid)].values()]
                cells.append(f"{num(np.mean(x), 0)} ({num(min(x), 0)}--{num(max(x), 0)})" if x else "--")
                rs = list(v[(load, c, rid)].values())
                if rs:
                    w(f"- {load} {c} robot {rid}: mean {np.mean(x):.1f} ({min(x):.1f}-{max(x):.1f}), 99th pct. "
                      f"{np.mean([r['aoiP99'] for r in rs]):.0f}, largest {max(r['aoiMax'] for r in rs):.0f}, over 100 ms "
                      f"{100 * np.mean([r['over100'] for r in rs]):.1f}%, used {100 * np.mean([r['used'] for r in rs]):.1f}%, "
                      f"loop silences over 1 s in {sum((r['loopMaxGapMs'] or 0) > 1000 for r in rs)} runs, the longest "
                      f"{max((r['loopMaxGapMs'] or 0) for r in rs):.0f} ms, download "
                      f"{', '.join(str(r['bulkMbps']) for r in rs)}")
            t.append(f"{lab if c == 'q0' else ''} & {name} & " + " & ".join(cells) + " \\\\")
        cells = []
        for rid in ("0", "2"):
            reps = sorted(set(v[(load, "q0", rid)]) & set(v[(load, "ef", rid)]))
            e = paired_effect([v[(load, "ef", rid)][i]["aoiMean"] for i in reps], [v[(load, "q0", rid)][i]["aoiMean"] for i in reps])
            cells.append(f"{signed(e['diff'], 0)} ({signed(e['lo'], 0)} to {signed(e['hi'], 0)})")
            w(f"- {load} robot {rid}: EF less QoS 0 {e['diff']:+.1f} [{e['lo']:+.1f}, {e['hi']:+.1f}] ms, Wilcoxon p {e['p']:.4f}, "
              f"n {e['n']}")
        t.append(" & Difference & " + " & ".join(cells) + " \\\\")
        if load == "quiet":
            t.append("\\addlinespace")
    t += ["\\bottomrule", "\\end{tabular}", "\\end{table}"]
    write(out / "f7.tex", "\n".join(t) + "\n")


# ---- F16: opi14 beside the laptop -----------------------------------------------------------------------

def table_f16(rows, effects, out: Path):
    n = max(len(values(rows, c, "quiet", "computers", "ageMean")) for c in ("q0", "ef"))
    t = ["\\begin{table}[!t]",
         f"\\caption{{F16, quiet network, opi14 beside the laptop: mean age / 99th percentile in milliseconds over {n} "
         "runs, and EF's ratio to unmarked in the same repeat (95\\% interval; * $p<0.05$).}", "\\label{tab:s-f16}",
         "\\centering\\footnotesize", "\\setlength{\\tabcolsep}{2.5pt}", "\\begin{tabular}{@{}lrrr@{}}", "\\toprule",
         "Device & Unmarked & EF & Ratio of the means \\\\", "\\midrule"]
    for d in DEVS:
        cells = []
        for c in ("q0", "ef"):
            m, p = values(rows, c, "quiet", d, "ageMean"), values(rows, c, "quiet", d, "ageP99")
            cells.append(f"{num(np.mean(list(m.values())))} / {num(np.mean(list(p.values())), 0)}" if m else "--")
        t.append(f"{d.replace('robot', 'Robot')} & " + " & ".join(cells) + f" & {ratio_cell(find(effects, 'quiet', 'ef', d), 'p_log')} \\\\")
    t += ["\\bottomrule", "\\end{tabular}", "\\end{table}"]
    write(out / "s_f16.tex", "\n".join(t) + "\n")


# ---- The preliminary and the main experiments ---------------------------------------------------------------------------------------

FIRST_ROUND = ("f6", "f8", "f8b", "f8c", "f8d", "f8e", "f9", "f10", "f11", "f12")


def table_prelim(data: Path, out: Path, w):
    """Each setting's ratio to unmarked QoS 0 in the same experiment and repeat, in the preliminary experiments and
    in the main ones: the robots' mean ages, and the computers' by whether they had an agreement for its class.
    In the preliminary experiments' captures (F9, F10, F12) they had one for EF and none for voice."""
    groups = {g: GROUPS[g] for g in ("robots", "computers")}
    effect = lambda rows: {(e["load"], e["cond"], e["group"]): e for e in paired_effects(rows, "q0", groups)  # noqa: E731
                           if e["measure"] == "ageMean" and "ratio" in e}
    whole = lambda rows: [{**r, "cond": r["cond"].rstrip(DECLINED)} for r in rows]  # noqa: E731  (the robots': both kinds together)
    first = defaultdict(dict)  # (load, setting, group) -> experiment -> effect
    for exp in FIRST_ROUND:
        if (data / exp / "results.jsonl").exists():
            for k, e in effect(whole(rows_of(data / exp))).items():
                first[k][exp] = e
    rows = pooled(data, AGREEMENT_EXPS)
    split, robots = effect(rows), effect(whole(rows))
    alone = {g: {} for g in ("robot 0", "robot 2")}  # EF on the quiet network at each robot, as only the one served first gets older commands
    for g in alone:
        one = lambda rs: next((e for e in paired_effects(rs, "q0", {g: GROUPS[g]}) if (e["load"], e["cond"], e["measure"]) == ("quiet", "ef", "ageMean") and "ratio" in e), None)  # noqa: E731, B023
        early = [e["ratio"] for exp in FIRST_ROUND if (data / exp / "results.jsonl").exists() and (e := one(whole(rows_of(data / exp))))]
        alone[g] = (f"{rat(min(early))}--{rat(max(early))}" if early else "--", one(whole(rows)))
    f14 = effect(rows_of(data / "f14")) if (data / "f14" / "results.jsonl").exists() else {}
    t = ["\\begin{table*}[!t]",
         "\\caption{The preliminary and the main Wi-Fi experiments: each setting's mean age as a ratio to unmarked QoS~0's in the "
         "same experiment and repeat. Preliminary: the range of the ratios over the experiments named (five repeats each, "
         "F11 ten). Main: F13, F17 and F18 together (F14 where it is named), with the 95\\% interval (* Holm "
         "$p<0.05$ over the settings on each load); for the computers apart by whether they had a Block Ack agreement for "
         "the setting's class. In the preliminary experiments' captures they had one for EF and none for voice. The rows of F14 are "
         "relative to unmarked commands sent by the Wi-Fi with power saving on; Table~\\ref{tab:s-f14} compares within each path.}",
         "\\label{tab:s-prelim}", "\\centering\\footnotesize",
         "\\setlength{\\tabcolsep}{3pt}", "\\begin{tabular}{@{}lrlrlll@{}}", "\\toprule",
         "& \\multicolumn{2}{c}{Robots} & \\multicolumn{3}{c}{Single-board computers} & Preliminary \\\\",
         "\\cmidrule(lr){2-3}\\cmidrule(lr){4-6}",
         "Setting & Preliminary & Main & Preliminary & Main & Main, no agreement & experiments \\\\", "\\midrule"]
    w("\n# The preliminary and the main experiments: ratios to q0 (robots; computers)\n")
    name = lambda k: k.upper().replace("F8B", "F8b").replace("F8C", "F8c").replace("F8D", "F8d").replace("F8E", "F8e")  # noqa: E731
    for load in f8.LOADS:
        conds = order({c for x in (robots, f14) for (ld, c, _g) in x if ld == load and DECLINED not in c})
        if not conds:
            continue
        t.append(f"\\multicolumn{{7}}{{@{{}}l}}{{\\emph{{{LOAD[load][0].upper() + LOAD[load][1:]}}}}} \\\\")
        for c in conds:
            own = (load, c, "robots") not in robots  # F14's cable and power saving
            two = {"robots": [(f14 if own else robots).get((load, c, "robots"))],
                   "computers": [(f14 if own else split).get((load, x, "computers")) for x in (c, c + DECLINED)]}
            cells, exps = [], []
            for g in groups:
                one = first.get((load, c, g), {})
                x = [e["ratio"] for e in one.values()]
                exps = list(one) or exps
                cells.append("--" if not x else rat(x[0]) if len(x) == 1 or rat(min(x)) == rat(max(x)) else f"{rat(min(x))}--{rat(max(x))}")
                cells += [ratio_cell(e) if e else ("" if i else "--") for i, e in enumerate(two[g])]
                w(f"- {load} {c} {g}: " + ", ".join(f"{name(k)} {e['ratio']:.2f} [{e['ratio_lo']:.2f}, {e['ratio_hi']:.2f}]" for k, e in one.items())
                  + " | main " + "; none: ".join(ratio_cell(e) for e in two[g]))
            t.append(f"{LABEL[c]}{' (F14)' if own else ''} & " + " & ".join(cells) + " & " + (", ".join(name(k) for k in exps) or "none") + " \\\\")
            if (load, c) == ("quiet", "ef"):
                t += [f"\\quad at {g} alone & {x} & {ratio_cell(e)} & & & & \\\\" for g, (x, e) in alone.items() if e]
        t.append("\\addlinespace")
    t[-1:] = ["\\bottomrule", "\\end{tabular}", "\\end{table*}"]
    write(out / "s_prelim.tex", "\n".join(t) + "\n")


# ---- The access point at the laptop's CF-Ends ----------------------------------------------------------------

# (experiment, setting, its heading in the table); F14 and F16 in a table of their own, F16's computers apart, as only opi14 moved
CFEND = (("f17", "ef-quiet", "EF, F17"), ("f13", "cs4-quiet", "CS4, F13"), ("f13", "cs6-quiet", "CS6, F13"))
CFEND2 = (("f14", "ef-quiet", "EF, F14"), ("f17", "ef-quiet", "EF, F17"), ("f16", "ef-quiet", "EF, F16"))
CFEND2_COLUMNS = {"f14": (("Share", None), ("Answered", None)), "f17": (("opi14", ("opi14",)),),
                  "f16": (("Share", None), ("opi14", ("opi14",)), ("opi20 and opi21", ("opi20", "opi21")))}
KINDS_CF = (("Its next frame waited for the CF-End", "waited"), ("An exchange started with it", "hidden exchange"),
            ("An RTS to a computer started with it", "hidden first try"), ("A frame to a robot started with it", "hidden try to a robot"),
            ("A frame to a robot followed late", "late first try"), ("Another frame followed late, undecided", "late"),
            ("None within 400\\,\\textmu s", "idle"), ("In a failing series of RTS, or unclear", "in a chain+unclear"))


def answered(v, keys, devs):
    """The access point's first RTS to these computers after such CF-Ends, and how many they answered."""
    return [sum(v["answers"].get(k, {}).get(d, [0, 0])[i] for k in keys for d in devs) for i in (0, 1)]


def cfend_of(data: Path, which):
    out = []
    for exp, setting, head in which:
        f = data / exp / "capture" / "cfend.json"
        v = json.loads(f.read_text())["settings"].get(setting) if f.exists() else None
        if v and v["class"]:
            out.append((exp, head, v))
    return out


FIRST, AFTER = ", first asked", ", after another's unanswered RTS"
IN_TIME = ", in time another's answer reserved"
COVERED_CF = ("hidden exchange", "hidden first try", "hidden try to a robot")
asked = lambda n: f"{100 * n[1] / n[0]:.1f}\\% ({n[0]:,})" if n[0] else "--"  # noqa: E731


def table_cfend(data: Path, out: Path, w):
    have = cfend_of(data, CFEND)
    if have:
        k = len(have)
        t = ["\\begin{table*}[!t]",
             "\\caption{What the access point did at the laptop's CF-Ends that ended a reservation with over 1\\,ms of it left (quiet network, classes "
             "for which the computers had a Block Ack agreement; Section~\\ref{sec:s-capture} explains the rows). CF-Ends: the share of them. Given up: "
             "the share of the BARs to the computers, by the last CF-End before the first RTS that failed. Answered: the share of the access point's "
             "next RTS, in the rest of that reservation, that the computer it asked first answered (their number in parentheses).}", "\\label{tab:s-cfend}",
             "\\centering\\footnotesize", "\\setlength{\\tabcolsep}{2.9pt}", "\\begin{tabular}{@{}l" + "rrr" * k + "@{}}", "\\toprule",
             "At the CF-End & " + " & ".join(f"\\multicolumn{{3}}{{c}}{{{head}}}" for _e, head, _v in have) + " \\\\",
             "".join(f"\\cmidrule(lr){{{2 + 3 * i}-{4 + 3 * i}}}" for i in range(k)), " & " + " & ".join(["CF-Ends & Given up & Answered"] * k) + " \\\\", "\\midrule"]
        share = lambda c, keys: 100 * sum(c.get(x, 0) for x in keys) / max(sum(c.values()), 1)  # noqa: E731
        for label, cl in KINDS_CF:
            keys = cl.split("+")
            t.append(label + "".join(f" & {share(v['class'], keys):.1f}\\% & {share(v['chains'], keys):.1f}\\% & "
                                     + ("" if len(keys) > 1 else asked(answered(v, (cl + FIRST,), COMPUTERS))) for _e, _h, v in have) + " \\\\")
        t.append("No CF-End in the 3\\,ms before" + "".join(f" &  & {share(v['chains'], ('no CF-End in the 3 ms before',)):.1f}\\% & " for _e, _h, v in have) + " \\\\")
        t.append("\\addlinespace")
        for label, keys in (("\\emph{Asked after another's unanswered RTS}", tuple(c + AFTER for c in COVERED_CF)),
                            ("\\emph{Asked in time that an acknowledgement had reserved}", tuple(c + IN_TIME for _l, c in KINDS_CF[:7]))):
            t.append(f"\\multicolumn{{3}}{{@{{}}l}}{{{label}}}" + " &  & ".join(f" & {asked(answered(v, keys, COMPUTERS))}" for _e, _h, v in have) + " \\\\")
        t += ["\\midrule", "Their number per minute (CF-Ends; BARs)" + "".join(
            f" & {60 * sum(v['class'].values()) / v['secs']:,.0f} & {60 * sum(v['chains'].values()) / v['secs']:,.0f} & " for _e, _h, v in have) + " \\\\",
            "Runs" + "".join(f" & \\multicolumn{{3}}{{c}}{{{v['runs']}}}" for _e, _h, v in have) + " \\\\",
            "\\bottomrule", "\\end{tabular}", "\\end{table*}"]
        write(out / "s_cfend.tex", "\n".join(t) + "\n")
    else:
        print("cfend: no capture/cfend.json in the data")
    two = cfend_of(data, CFEND2)
    if two:
        cols = [(exp, head, v, name, g) for exp, head, v in two for name, g in CFEND2_COLUMNS[exp]]
        t = ["\\begin{table*}[!t]", "\\caption{As Table~\\ref{tab:s-cfend}, for EF by the Wi-Fi in F14 and in F16, where opi14 lay beside the laptop, and for "
             "opi14 at its old place (F17): the share of the CF-Ends, and the RTS answered.}", "\\label{tab:s-cfend2}", "\\centering\\footnotesize",
             "\\setlength{\\tabcolsep}{5pt}", "\\begin{tabular}{@{}l" + "r" * len(cols) + "@{}}", "\\toprule",
             "At the CF-End & " + " & ".join(f"\\multicolumn{{{len(CFEND2_COLUMNS[exp])}}}{{c}}{{{head}}}" for exp, head, _v in two) + " \\\\"]
        c, rules = 2, []
        for exp, _h, _v in two:
            rules.append(f"\\cmidrule(lr){{{c}-{c + len(CFEND2_COLUMNS[exp]) - 1}}}")
            c += len(CFEND2_COLUMNS[exp])
        t += ["".join(rules), " & " + " & ".join(name for _e, _h, _v, name, _g in cols) + " \\\\", "\\midrule"]
        for label, cl in KINDS_CF[:7]:
            t.append(label + "".join(
                f" & {100 * v['class'].get(cl, 0) / sum(v['class'].values()):.1f}\\%" if name == "Share" else f" & {asked(answered(v, (cl + FIRST,), g or COMPUTERS))}"
                for _e, _h, v, name, g in cols) + " \\\\")
        t += ["\\bottomrule", "\\end{tabular}", "\\end{table*}"]
        write(out / "s_cfend2.tex", "\n".join(t) + "\n")
    w("\n# The access point at the laptop's CF-Ends that ended a reservation\n")
    for exp, head, v in have + [x for x in two if x not in have]:
        n, mins = sum(v["class"].values()), v["secs"] / 60
        w(f"\n## {head} ({v['runs']} runs)\n")
        w(f"- CF-Ends in a reservation: {n:,}, {n / mins:,.0f} a minute; " + ", ".join(
            f"{k} {100 * c / n:.1f}%" for k, c in sorted(v["class"].items(), key=lambda x: -x[1])))
        w(f"- the access point had started with it: {100 * sum(v['class'].get(c, 0) for c in COVERED_CF) / n:.1f}% of the CF-Ends, "
          f"{100 * sum(v['chains'].get(c, 0) for c in COVERED_CF) / max(sum(v['chains'].values()), 1):.1f}% of the BARs")
        for cl in [c for _l, c in KINDS_CF[:7]]:
            for state in (FIRST, AFTER, ", after others' answered RTS", IN_TIME):
                w(f"- answered, {cl}{state}: " + ", ".join(
                    f"{d} {100 * a / m:.1f}% ({m:,})" for d in COMPUTERS for m, a in [v["answers"].get(cl + state, {}).get(d, [0, 0])] if m)
                  + "; all " + asked(answered(v, (cl + state,), COMPUTERS)).replace("\\", ""))
        for rate_, tries in (("24", 8), ("6", 7)):
            x = {int(k.split(", ")[1]): c for k, c in v["tries"].items() if k.startswith(rate_ + " Mbit/s")}
            if x:
                w(f"- failures whose first RTS seen went at {rate_} Mbit/s: {sum(x.values()):,}, with {tries} seen "
                  f"{100 * x.get(tries, 0) / sum(x.values()):.1f}%")
        c = v["chains"]
        if c:
            w(f"- failures: {sum(c.values()):,}, {sum(c.values()) / mins:.0f} a minute; by the last CF-End before them: " + ", ".join(
                f"{k} {100 * x / sum(c.values()):.1f}%" for k, x in sorted(c.items(), key=lambda x: -x[1])))


# ---- The numbers ------------------------------------------------------------------------------------------

def table_replay(data: Path, out: Path, w):
    """The late commands against sniff_holds.py's replay of the driver: per setting with a hundred of them a run
    or more (and beside it the same marking where the computers had no agreement), the share at a moment at which held
    frames went on, by run, and with the moments moved; and the timeouts, by whether a late command followed and by their
    number in a row."""
    tables = {False: [], True: []}  # the main experiments' quiet network; the loads and the preliminary experiments
    w("\n## The late commands against the driver's logic\n")
    for exp, name in (("f13", "F13"), ("f14", "F14"), ("f16", "F16"), ("f17", "F17"), ("f18", "F18"), ("f9", "F9, preliminary"), ("f10", "F10, preliminary"),
                      ("f12", "F12, preliminary")):
        p = data / exp / "capture" / "holds.json"
        if not p.exists():
            print(f"replay: no {p}")
            continue
        d = json.loads(p.read_text())
        near, moved, runs = d["about"]["nearMs"], d["about"]["movedMs"], defaultdict(list)
        f = p.with_name("agreements.json")
        none = declined_runs(f) if f.exists() else ()
        f = p.with_name("checks.json")  # sniff_checks.py's
        seen = json.loads(f.read_text())["seen"] if f.exists() else {}
        for rid, x in d["runs"].items():
            if "at" in x:  # a run whose frames were replayed
                runs[setting_of(rid, none)].append((x.get("replayed", x["late"]), x["at"]))
        w(f"{exp}: a window of {d['about']['windowFrames']} frames, a timeout of {d['about']['timeoutMs']:.0f} ms; at a release: {near[0]:+.0f} to "
          f"{near[1]:+.0f} ms; the check of the clocks, the laptop's first uplink after each tick: {min(d['firstUplinkMs']):.1f} to "
          f"{max(d['firstUplinkMs']):.1f} ms in {len(d['firstUplinkMs'])} runs; the sniffer's drift {min(d['driftPpm']):.0f} to {max(d['driftPpm']):.0f} ppm")
        for load in ("quiet", "bulk", "pibulk"):
            rows, other = [], load != "quiet" or "preliminary" in name
            many = lambda c: (b := d["settings"].get(f"{c}-{load}")) and b["late"] >= 100 * len(runs[f"{c}-{load}"])  # noqa: E731
            for cond in LABEL:
                b = d["settings"].get(f"{cond}-{load}")
                if not b or not b["late"] or not (many(cond) or cond.endswith(DECLINED) and many(cond[:-1])):
                    continue
                n, per = b["late"], [at / late for late, at in runs[f"{cond}-{load}"] if late >= 100]
                tm, tf = (sum(v[i] for v in b["rows"].values()) for i in (0, 1))
                again = sum(v[0] for k, v in b["rows"].items() if int(k) > 1)
                pc = lambda x, m=n: f"{100 * x / m:.1f}" if m else "--"  # noqa: E731
                acks = seen.get(f"{cond}-{load}")
                rows.append(f"{label(cond)} & {n:,} & " + ("" if other else (f"{100 * acks['seen'] / acks['answered']:.0f}" if acks else "") + " & ")
                            + pc(b["at"]) + (f" ({100 * min(per):.0f}--{100 * max(per):.0f})" if per else "") + " & "
                            + " & ".join(pc(x) for x in b["moved"]) + f" & {tm:,} & {pc(tf, tm)} & {pc(again, tm)} \\\\")
                since, lo = b["since"], near[0]
                to = lambda ms: 100 * sum(since[:round((ms - lo) / 2)]) / n  # noqa: E731
                w(f"- {exp} {cond}-{load}: {n} late commands in {len(runs[f'{cond}-{load}'])} runs; at a release {pc(b['at'])} % (per run "
                  + (f"{100 * min(per):.1f}-{100 * max(per):.1f}" if per else "none with 100") + f"), at a timeout {pc(b['atTimeout'])} %; moved by {moved[0]:.0f} ms {pc(b['moved'][0])} %, by "
                  f"{moved[1]:.0f} ms {pc(b['moved'][1])} %; within 4 ms {to(4):.1f} %, 10 ms {to(10):.1f} %; releases {b['releases']}; timeouts followed, by "
                  "their number in a row: " + ", ".join(f"{k}{'+' if k == '4' else ''}: {pc(v[1], v[0])} % of {v[0]}" for k, v in b["rows"].items()))
            if rows:
                body = tables[other]
                body += (["\\addlinespace"] if body else []) + [f"\\multicolumn{{{8 if other else 9}}}{{@{{}}l}}{{\\emph{{{name}: {LOAD[load]}}}}} \\\\"] + rows
    if tables[False]:
        write(out / "s_replay.tex", """\\begin{table*}[!t]
\\caption{The computers' commands over 60\\,ms late on the quiet network in the main experiments, against their driver's logic, replayed on the frames each computer acknowledged: the share that arrived from 4\\,ms before to 20\\,ms after a moment at which the driver passed held frames on (in parentheses, the range over the runs with 100 such commands or more), and the same with those moments moved. The driver's timeouts: their number, the share followed by a late command within 20\\,ms, and the share that were a second or later one in a row. Block Acks: of the access point's RTS that a computer answered, the share after which the sniffer saw that computer's Block Ack, on which the replay rests (marked settings with an agreement). Settings with fewer than 100 late commands a run are left out, unless the same marking with an agreement is shown.}
\\label{tab:s-replay}
\\centering\\footnotesize
\\begin{tabular}{@{}lrrrrrrrr@{}}
\\toprule
& Late & Block Acks & \\multicolumn{3}{c}{Arrived at such a moment (\\%)} & \\multicolumn{3}{c}{Timeouts} \\\\
\\cmidrule(lr){4-6}\\cmidrule(l){7-9}
Setting & commands & seen (\\%) & as replayed & moved 25\\,ms & moved 50\\,ms & number & followed (\\%) & in a row (\\%) \\\\
\\midrule
""" + "\n".join(tables[False]) + "\n\\bottomrule\n\\end{tabular}\n\\end{table*}\n")
    if tables[True]:
        write(out / "s_replay2.tex", """\\begin{table*}[!t]
\\caption{As Table~\\ref{tab:s-replay}, behind the loads and in the preliminary experiments.}
\\label{tab:s-replay2}
\\centering\\footnotesize
\\begin{tabular}{@{}lrrrrrrr@{}}
\\toprule
& Late & \\multicolumn{3}{c}{Arrived at such a moment (\\%)} & \\multicolumn{3}{c}{Timeouts} \\\\
\\cmidrule(lr){3-5}\\cmidrule(l){6-8}
Setting & commands & as replayed & moved 25\\,ms & moved 50\\,ms & number & followed (\\%) & in a row (\\%) \\\\
\\midrule
""" + "\n".join(tables[True]) + "\n\\bottomrule\n\\end{tabular}\n\\end{table*}\n")


def numbers(exp, rows, w):
    w(f"\n# {exp.upper()}: {len(rows)} runs\n")
    loads = [ld for ld in f8.LOADS if any(r["load"] == ld for r in rows)]
    effects = paired_effects(rows)
    for load in loads:
        conds = order({r["cond"] for r in rows if r["load"] == load})
        w(f"\n## {exp.upper()}, {load}\n")
        w("Per setting and device: the mean over the runs of the mean age [the runs' range; median], the 99th percentile; "
          "ticks over 100 ms (%); delivered (%); runs with a stop of over 1 s, the longest stop (ms).\n")
        for c in conds:
            w(f"- **{c}** ({len({r['rep'] for r in rows if r['cond'] == c and r['load'] == load})} runs)")
            for g in GROUPS:
                m = values(rows, c, load, g, "ageMean")
                if not m:
                    continue
                x = list(m.values())
                p99 = np.mean(list(values(rows, c, load, g, "ageP99").values()))
                o = 100 * np.mean(list(values(rows, c, load, g, "over100").values()))
                dl = 100 * np.mean(list(values(rows, c, load, g, "delivered").values()))
                k, n, longest = stopped(rows, c, load, g)
                w(f"  - {g}: {np.mean(x):.1f} [{min(x):.1f}-{max(x):.1f}; {np.median(x):.1f}], {p99:.0f}; {o:.2f}%; {dl:.2f}%; "
                  f"{k} of {n}, {longest:.0f}")
        w("\nRatios to q0 in the same repeat: mean age; 99th percentile (geometric mean [95% interval], Holm p).\n")
        for c in conds:
            if c == "q0":
                continue
            for g in GROUPS:
                a, b = find(effects, load, c, g), find(effects, load, c, g, "ageP99")
                if a and "ratio" in a:
                    w(f"- {c} {g}: {a['ratio']:.3f} [{a['ratio_lo']:.3f}, {a['ratio_hi']:.3f}] p {a.get('p_log_holm', float('nan')):.2g}"
                      + (f"; {b['ratio']:.2f} [{b['ratio_lo']:.2f}, {b['ratio_hi']:.2f}] p {b.get('p_log_holm', float('nan')):.2g}"
                         if b and "ratio" in b else ""))
        for t, k in [(x + a, y + b) for x, y in PAIRS.get(exp, ()) for a in ("", DECLINED) for b in ("", DECLINED)]:
            sub = [r for r in rows if r["load"] == load and r["cond"] in (t, k)]
            if {r["cond"] for r in sub} != {t, k}:
                continue
            w(f"\nRatios of {t} to {k}:\n")
            e2 = f6.paired_effects(sub, k, GROUPS)
            for g in GROUPS:
                a, b = find(e2, load, t, g), find(e2, load, t, g, "ageP99")
                if a and "ratio" in a:
                    w(f"- {t}/{k} {g}: {a['ratio']:.3f} [{a['ratio_lo']:.3f}, {a['ratio_hi']:.3f}] p {a['p_log']:.2g}"
                      + (f"; {b['ratio']:.2f} [{b['ratio_lo']:.2f}, {b['ratio_hi']:.2f}] p {b['p_log']:.2g}" if b and "ratio" in b else "")
                      + f"; difference {a['diff']:+.1f} ms [{a['lo']:+.1f}, {a['hi']:+.1f}]")
        if load != "quiet":
            by, fam = rates(rows, load)
            w("\nThe transfer's rate (Mbit/s): mean [range]; less q0's, paired (95% interval), Holm p; in % of q0's.\n")
            for c in conds:
                x = list(by[c].values())
                e = next((f for f in fam if f["cond"] == c), None)
                w(f"- {c}: {np.mean(x):.2f} [{min(x):.1f}-{max(x):.1f}]" + (
                    f"; {e['diff']:+.2f} [{e['lo']:+.2f}, {e['hi']:+.2f}], p {e.get('p_t_holm', math.nan):.2g}; {e['pct']:+.1f}%" if e else ""))
            for t, k in [(x + a, y + b) for x, y in (("cs6", "ef"), ("fq", "sfifo"), ("sncs6", "cs6"))
                         for a in ("", DECLINED) for b in ("", DECLINED)]:
                _by, f2 = rates([r for r in rows if r["cond"] in (t, k)], load, k)
                for e in f2:
                    w(f"- {t} less {k}: {e['diff']:+.2f} [{e['lo']:+.2f}, {e['hi']:+.2f}], p {e['p_t']:.2g}")
        order_ages(rows, load, conds, w)
        tcp_share(rows, load, conds, w)
    return effects


def order_ages(rows, load, conds, w):
    """The mean age at each receiver, in the order in which each tick's commands were published."""
    if load != "quiet":
        return
    names = [r["name"] for r in f6.RECEIVERS]
    w("\nMean age at each receiver in publishing order (" + ", ".join(names) + "):\n")
    for c in conds:
        rs = [r for r in rows if r["cond"] == c and r["load"] == load]
        w(f"- {c}: " + ", ".join(num(np.mean([r["receivers"][n]["ageMean"] for r in rs if n in r["receivers"]] or [math.nan]))
                                 for n in names))


def tcp_share(rows, load, conds, w):
    """The share of the broker's data segments retransmitted to each device."""
    w("\nThe broker's data segments retransmitted, per device (%; the runs' mean of the shares):\n")
    for c in conds:
        cells = []
        for d in f8.DEVICES:
            x = [r["brokerTcp"][d]["retransShare"] for r in rows if r["cond"] == c and r["load"] == load
                 and r.get("brokerTcp", {}).get(d, {}).get("retransShare") is not None]
            cells.append(f"{d} {100 * np.mean(x):.3f}" if x else f"{d} --")
        w(f"- {c}: " + ", ".join(cells))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--data", default="data")
    p.add_argument("--out", default="out")
    p.add_argument("--numbers", default="")
    p.add_argument("--only", default="agreement,robots,f13,f14,f15,f16,f17,f18,prelim,cfend,replay")
    a = p.parse_args()
    data, out, lines = Path(a.data), Path(a.out), []
    for exp in a.only.split(","):
        d = data / exp
        if exp == "agreement":
            table_agreed(data, out, lines.append)
            table_agreement(data, out, lines.append)
            continue
        if exp == "robots":
            table_robots(data, out, lines.append)
            continue
        if exp == "prelim":
            table_prelim(data, out, lines.append)
            continue
        if exp == "cfend":
            table_cfend(data, out, lines.append)
            continue
        if exp == "replay":
            table_replay(data, out, lines.append)
            continue
        if exp == "f15":
            if (d / "serial.jsonl").exists():
                table_f15(d, out, lines.append)
            continue
        if not (d / "results.jsonl").exists():
            print(f"{exp}: no results in {d}")
            continue
        rows = rows_of(d)
        effects = numbers(exp, rows, lines.append)
        if exp in ("f13", "f17", "f18"):
            table_settings(exp, rows, effects, out)
        elif exp == "f14":
            table_f14(rows, out)
            table_f14_ratios(rows, effects, out)
            for m in ("ageMean", "ageP99"):
                for name, b in (("Ethernet", ("efwired", "q0wired")), ("power saving off", ("efpsoff", "psoff"))):
                    lines.append(f"\nEF's ratio by Wi-Fi, against {name}, and the ratio of the two ({m}):\n")
                    for g, v in path_ratios(rows, m, b=b).items():
                        lines.append(f"- {g}: " + "; ".join(f"{v[k][0]:.3f} [{v[k][1]:.3f}, {v[k][2]:.3f}]" for k in ("a", "b", "both"))
                                     + f"; p {v['p']:.2g}, Holm {v['p_holm']:.2g}")
        elif exp == "f16":
            table_f16(rows, effects, out)
    if a.numbers:
        write(Path(a.numbers), "\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
