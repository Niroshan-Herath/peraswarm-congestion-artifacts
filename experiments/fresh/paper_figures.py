#!/usr/bin/env python3
"""The article's data figures, from the experiments' records.

    /root/pxenv/bin/python experiments/fresh/paper_figures.py [--data ~/pxfresh] [--out out]

- task_age.pdf    the emulation (F1-F5): the swarm's task against the mean command age, one point per
                  link and mechanism (analyze.py's cells.csv)
- wifi.pdf        the real Wi-Fi (F13, F17, F18): each setting's mean command age as a ratio to
                  unmarked QoS 0 in the same repeat, on the quiet network and behind each load, at the robots and
                  at the computers, these apart by whether they had a Block Ack agreement for the setting's class
- wifi_chain.pdf  why priority cost the computers (F14, F17): its cost by the commands' way out of the laptop, and
                  when the late commands arrived (sniff_holds.py's JSON)
- cfend.pdf       what followed the laptop's CF-Ends (F16, F17): the first frame seen after them and the computers'
                  answers (sniff_cfend.py's JSON), in the supplement
- gaveup.pdf      one run in which two computers' drivers gave their Block Ack agreements up (F17): every command's
                  delay at one receiver of each computer (sniff_gaveup.py's JSON), in the supplement

Two more are of the preliminary Wi-Fi experiments alone, not in the article, and drawn only when --only names them:

- wifi_ratios.pdf the preliminary experiments: each setting's mean command age as a ratio to unmarked QoS 0 in the
                  same repeat, for the robots and the computers (results.jsonl of F6, F8, F8b, F8d, F8e, F9,
                  F11). On the quiet network F11 stands in for F6: F6's sender left Nagle's algorithm on, which
                  held its QoS 0 commands (not its QoS 1 sessions'), so F6's quiet ratios are the sender's
- f10.pdf         F10: EF's cost by the commands' way out of the laptop (f8.py's paired files), and
                  what the capture shows (sniff_holds.py's holds.md)

The style follows our earlier study's figures (experiments/aoi/analysis/report.py): serif type at 8 pt,
its categorical colours in their fixed order, each series with its own marker as well.
"""
import argparse
import json
import math
import re
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

BLUE, ORANGE, AQUA, YELLOW, MAGENTA = "#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac"
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
COL_W, FULL_W = 3.5, 7.16
plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Liberation Serif", "Times New Roman", "Times", "DejaVu Serif"],
    "mathtext.fontset": "stix",
    "font.size": 8.5, "axes.titlesize": 8.5, "axes.labelsize": 8.5, "xtick.labelsize": 8, "ytick.labelsize": 8,
    "legend.fontsize": 8,
    "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2, "text.color": INK,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.5, "axes.axisbelow": True,
    "axes.spines.top": False, "axes.spines.right": False, "lines.linewidth": 1.2, "legend.frameon": False,
    "savefig.bbox": "tight", "savefig.pad_inches": 0.02, "pdf.fonttype": 42,
})


def save(fig, out: Path, name: str):
    fig.savefig(out / f"{name}.pdf")
    plt.close(fig)
    print("wrote", out / f"{name}.pdf")


# ---- Emulation: the task against the age -----------------------------------------------------

LINK_FAMILY = {  # link -> (legend label, colour, marker); the unimpaired link is the neutral reference
    "bw1": ("commands overfill the link", BLUE, "s"),
    "bw05": ("commands overfill the link", BLUE, "s"),
    "bulk2": ("bulk transfer on the link", ORANGE, "^"),
    "bulk10": ("bulk transfer on the link", ORANGE, "^"),
    "d100": ("100 ms delay", AQUA, "D"),
    "l5": ("5% loss", YELLOW, "v"),
    "base": ("unimpaired", INK2, "o"),  # last, so that the other links' marks do not hide it
}
HELD_FRAC = 0.10  # hollow marker: the robots waited for a first command or were held still for at least this share of their time
ROBOT_SECONDS = 10 * 60.0
CHANCE = math.sqrt(math.pi / 10) / 2  # the mean length of the mean of ten unit vectors with random headings


def fig_task_age(data: Path, out: Path):
    c = pd.read_csv(data / "analysis" / "cells.csv")
    # one cell per link and mechanism: F3's repeated QoS 0 runs and the sampler check are left out
    c = c[c.exp.isin(["f1", "f2", "f3", "f4", "f5"]) & ~((c.exp == "f3") & (c.mech == "q0"))]
    fig, axes = plt.subplots(1, 2, figsize=(FULL_W, 2.45), gridspec_kw={"wspace": 0.2})
    panels = (("walk", "obstacle_rate", "(a) Random walk"), ("flock", "polarization", "(b) Flock"))
    for ax, (beh, col, title) in zip(axes, panels):
        d = c[c.behaviour == beh]
        base = d[(d.link == "base") & (d.mech == "q0")][col].iloc[0]
        ax.axhline(base, color=INK2, lw=0.6, ls="--", zorder=1)
        for label in dict.fromkeys(v[0] for v in LINK_FAMILY.values()):
            links = [k for k, v in LINK_FAMILY.items() if v[0] == label]
            g = d[d.link.isin(links)]
            _, colour, marker = LINK_FAMILY[links[0]]
            held = g.stale_s + g.wait_s >= HELD_FRAC * ROBOT_SECONDS
            ax.vlines(g.aoi_mean, g[f"{col}_lo"], g[f"{col}_hi"], color=colour, lw=0.7, alpha=0.5, zorder=2)  # 95% intervals
            ax.scatter(g.aoi_mean[~held], g[col][~held], s=17, marker=marker, color=colour, edgecolor="white",
                       linewidth=0.5, zorder=3, label=label)
            ax.scatter(g.aoi_mean[held], g[col][held], s=17, marker=marker, facecolor="white", edgecolor=colour,
                       linewidth=1.0, zorder=3)
        ax.set_xscale("log")
        ax.set_xlim(12, 3e4)
        ax.set_xticks([20, 50, 100, 200, 500, 1000, 2000, 5000, 10000, 20000])
        ax.set_xticklabels(["0.02", "0.05", "0.1", "0.2", "0.5", "1", "2", "5", "10", "20"])
        ax.minorticks_off()
        ax.set_xlabel("Mean command age (s, log scale)")
        ax.set_title(title, loc="left")
        if beh == "walk":
            ax.set_yscale("log")
            ax.set_ylim(0.9, 260)  # some intervals reach below it, to zero
            ax.set_yticks([1, 2, 5, 10, 20, 50, 100, 200])
            ax.set_yticklabels([1, 2, 5, 10, 20, 50, 100, 200])
            ax.minorticks_off()
            ax.set_ylabel("Obstacle contacts per 10 robot-\nminutes free to move (log scale)")
            ax.text(2.8e4, base * 0.93, f"unimpaired link: {base:.1f}", fontsize=7.5, color=INK2, va="top", ha="right")
            for link, mech, text, xy in (("bulk2", "newest", "newest only, 2 Mbit/s + bulk", (5200, 205)),  # the cells apart from the rest
                                         ("bulk10", "q1", "QoS 1, 10 Mbit/s + bulk", (4600, 118)),
                                         ("bulk2", "expire", "expiry, 2 Mbit/s + bulk", (27000, 5.2))):
                r = d[(d.link == link) & (d.mech == mech)].iloc[0]
                ax.annotate(text, (r.aoi_mean, r[col]), xytext=xy, textcoords="data", fontsize=7.5, color=INK, ha="right", va="center",
                            linespacing=0.95, arrowprops=dict(arrowstyle="-", color=INK2, lw=0.5, shrinkA=1, shrinkB=3))
        else:
            ax.set_ylim(0.15, 0.85)
            ax.set_ylabel("Polarisation")
            ax.text(2.8e4, base + 0.012, f"unimpaired link: {base:.2f}", fontsize=7.5, color=INK2, va="bottom", ha="right")
            ax.axhline(CHANCE, color=INK2, lw=0.6, ls=":", zorder=1)
            ax.text(13, CHANCE - 0.012, f"ten random headings: {CHANCE:.2f}", fontsize=7.5, color=INK2, va="top", ha="left")
    h, l = axes[0].get_legend_handles_labels()
    h, l = h[-1:] + h[:-1], l[-1:] + l[:-1]
    h.append(plt.Line2D([], [], ls="", marker="o", markerfacecolor="white", markeredgecolor=INK2, markersize=4))
    l.append(f"hollow: robots stood still $\\geq${HELD_FRAC:.0%} of the time")
    fig.legend(h, l, loc="upper center", ncol=3, bbox_to_anchor=(0.5, 1.115), handletextpad=0.1, columnspacing=1.6)
    save(fig, out, "task_age")


# ---- Real Wi-Fi: each setting against unmarked QoS 0 -----------------------------------------

def latest_rows(path: Path) -> dict:
    """Run id -> its last record (a run done again replaces the first)."""
    rows = {}
    for line in path.read_text().splitlines():
        if line.strip():
            r = json.loads(line)
            rows[r["id"]] = r
    return rows


def group_mean(run: dict, kind: str):
    xs = [v.get("ageMean") for v in run["receivers"].values() if v.get("kind") == kind]
    xs = [x for x in xs if x is not None]
    return sum(xs) / len(xs) if xs else None


def log_ratio_ci(ratios):
    """Geometric mean of paired ratios with its Student-t 95% interval."""
    x = np.log(np.asarray(ratios, float))
    n = len(x)
    m = x.mean()
    if n < 2:
        return math.exp(m), math.nan, math.nan, n
    h = stats.t.ppf(0.975, n - 1) * x.std(ddof=1) / math.sqrt(n)
    return math.exp(m), math.exp(m - h), math.exp(m + h), n


def paired_ratio(rows: dict, cond: str, load: str, kind: str, control: str = "q0"):
    ctl = {r["rep"]: group_mean(r, kind) for r in rows.values() if r["cond"] == control and r["load"] == load}
    rat = []
    for r in rows.values():
        if r["cond"] == cond and r["load"] == load and r["rep"] in ctl:
            t, c = group_mean(r, kind), ctl[r["rep"]]
            if t is not None and c:
                rat.append(t / c)
    return log_ratio_ci(rat) if rat else None


# (label, experiment, cond, robots shown): the robots stay on MQTT in F9, so its MQTT-SN rows show the computers only.
# F11's control is QoS 0 with the sender's Nagle's algorithm off, the others' QoS 0 with it on.
WIFI_PANELS = [
    ("Quiet network", "quiet", [
        ("QoS 1", "f11", "q1", True), ("Nagle's algorithm on", "f11", "q0-nagle", True),
        ("Shaper + fq_codel", "f8", "fq", True), ("MQTT-SN, computers", "f9", "sn", False),
        ("CS1: background", "f8d", "cs1", True), ("CS6: voice", "f8d", "cs6", True),
        ("CS4: video", "f8d", "cs4", True), ("EF (video here)", "f8d", "ef", True),
        ("EF (video here)", "f11", "ef", True)]),
    ("Behind the download from the laptop", "bulk", [
        ("QoS 1", "f6", "q1", True), ("Newest only", "f11", "newest", True), ("Expiry, 100 ms", "f11", "expire", True),
        ("Nagle's algorithm on", "f11", "q0-nagle", True),
        ("MQTT-SN, computers", "f9", "sn", False), ("fq_codel, no shaper", "f8b", "fqroot", True),
        ("Shaper + FIFO", "f8b", "sfifo", True), ("Shaper + fq_codel", "f8b", "fq", True),
        ("EF (video here)", "f8e", "ef", True), ("EF (video here)", "f11", "ef", True), ("CS6: voice", "f8e", "cs6", True)]),
    ("Behind a transfer between two computers", "pibulk", [
        ("MQTT-SN, computers", "f9", "sn", False), ("Shaper + fq_codel", "f8", "fq", True),
        ("EF (video here)", "f8e", "ef", True), ("CS6: voice", "f8e", "cs6", True)]),
]


def fig_wifi_ratios(data: Path, out: Path):
    rows = {e: latest_rows(data / e / "results.jsonl") for e in ("f6", "f8", "f8b", "f8d", "f8e", "f9", "f11")}
    sizes = [len(p[2]) for p in WIFI_PANELS]
    fig, axes = plt.subplots(len(WIFI_PANELS), 1, figsize=(COL_W, 0.42 + 0.155 * sum(sizes) + 0.32 * len(sizes)),
                             sharex=True, gridspec_kw={"height_ratios": sizes, "hspace": 0.32})
    table = []
    for ax, (title, load, items) in zip(axes, WIFI_PANELS):
        n = len(items)
        for i, (label, exp, cond, robots) in enumerate(items):
            y = n - 1 - i
            for kind, colour, marker, dy, show in (("esp32", BLUE, "o", 0.17, robots), ("pi", ORANGE, "s", -0.17, True)):
                if not show:
                    continue
                res = paired_ratio(rows[exp], cond, load, kind)
                if res is None:
                    continue
                g, lo, hi, k = res
                table.append((title, label, exp, kind, k, g, lo, hi))
                ax.plot([lo, hi], [y + dy, y + dy], color=colour, lw=0.9, solid_capstyle="butt")
                ax.plot([g], [y + dy], marker=marker, color=colour, ms=3.6, ls="", markeredgecolor="white",
                        markeredgewidth=0.4)
            ax.text(-0.02, y, f"{label} (F{exp[1:]})", ha="right", va="center", fontsize=6.8,
                    transform=ax.get_yaxis_transform())
        ax.axvline(1, color=INK2, lw=0.7)
        ax.set_xscale("log")
        ax.set_xlim(0.03, 60)
        ax.set_ylim(-0.6, n - 0.4)
        ax.set_yticks([])
        ax.grid(axis="y", visible=False)
        ax.set_title(title, loc="left", fontsize=7.5, pad=2)
    axes[-1].set_xticks([0.03, 0.1, 0.3, 1, 3, 10, 30])
    axes[-1].set_xticklabels(["0.03", "0.1", "0.3", "1", "3", "10", "30"])
    axes[-1].minorticks_off()
    axes[-1].set_xlabel("Mean command age, ratio to unmarked QoS 0 (log scale)")
    h = [plt.Line2D([], [], color=BLUE, marker="o", ms=3.6, lw=0.9), plt.Line2D([], [], color=ORANGE, marker="s", ms=3.6, lw=0.9)]
    axes[0].legend(h, ["ESP32 robots (2)", "Computers' receivers (8)"], loc="lower right", bbox_to_anchor=(1.0, 1.22),
                   ncol=2, handlelength=1.6, borderaxespad=0)
    fig.subplots_adjust(left=0.42)
    save(fig, out, "wifi_ratios")
    with open(out / "wifi_ratios.txt", "w") as f:
        f.write("panel\tsetting\texp\tgroup\tn\tratio\tlo\thi\n")
        for t in table:
            f.write("\t".join(str(round(v, 3)) if isinstance(v, float) else str(v) for v in t) + "\n")


# ---- Real Wi-Fi, the main experiments (F13, F17, F18): every setting and load ----------------------------

# The settings by where they act; the loads that did not run a setting leave its row empty
WIFI_ROWS = [
    [("q1", "QoS 1"), ("newest", "Newest only"), ("expire", "Expiry, 100 ms"), ("sn", "MQTT-SN to the computers"),
     ("q0-nagle", "QoS 0, Nagle on")],
    [("fqroot", "fq_codel, no shaper"), ("sfifo", "Shaper, FIFO"), ("fq", "Shaper, fq_codel")],
    [("cs1", "CS1: background"), ("ef", "EF: video"), ("cs4", "CS4: video"), ("cs6", "CS6: voice"), ("cs7", "CS7: voice")],
    [("newest-ef", "Newest only, EF"), ("snef", "MQTT-SN, EF"), ("sncs6", "MQTT-SN, CS6"), ("ef-nagle", "EF, Nagle on")],
]
WIFI_LOADS = [("quiet", "(a) Quiet network"), ("bulk", "(b) Behind the download"), ("pibulk", "(c) Behind the transfer")]
# name in the legend, colour, marker, its place in the row; the computers' runs with an agreement, and without
WIFI_KINDS = [("Robots", BLUE, "o", 0.27), ("Computers, with a Block Ack agreement for the class", ORANGE, "s", 0.0),
              ("Computers, without one", AQUA, "D", -0.27)]


def fig_wifi(data: Path, out: Path):
    import f6
    import wifi_tables as wt  # the tables' runs: a ~ after a setting's name where the computers had declined its class
    rows = wt.pooled(data, wt.AGREEMENT_EXPS)
    value = {(r["cond"], r["load"], r["rep"], g): f6.group_value(r, wt.GROUPS[g], "ageMean") for r in rows for g in ("robots", "computers")}
    y, ys = 0.0, {}
    for i, block in enumerate(WIFI_ROWS):
        y -= 0.35 if i else 0
        for cond, _label in block:
            ys[cond] = y
            y -= 1
    seps = [(ys[a[-1][0]] + ys[b[0][0]]) / 2 for a, b in zip(WIFI_ROWS, WIFI_ROWS[1:])]
    # the Holm-corrected p over the settings on each load; the robots' runs whatever the computers' agreements
    effects = {0: wt.paired_effects([{**r, "cond": r["cond"].rstrip(wt.DECLINED)} for r in rows]), 1: wt.paired_effects(rows)}
    points = {}  # (load, setting, kind) -> each repeat's ratio to unmarked QoS 0
    for (cond, load, rep, g), v in value.items():
        base = value.get(("q0", load, rep, g))
        bare = cond.rstrip(wt.DECLINED)
        if bare in ys and v and base:
            points.setdefault((load, bare, 0 if g == "robots" else 2 if cond != bare else 1), []).append(v / base)
    lims = [(min(x) / 1.25, max(x) * 1.25) for x in ([v for k, xs in points.items() if k[0] == load for v in xs] for load, _t in WIFI_LOADS)]
    fig, axes = plt.subplots(1, 3, figsize=(FULL_W, 0.66 + 0.16 * -y), sharey=True, gridspec_kw={
        "width_ratios": [math.log10(b / a) for a, b in lims], "wspace": 0.06})  # one scale (inches a decade) for all three
    for ax, (load, title), lim in zip(axes, WIFI_LOADS, lims):
        for cond, y0 in ys.items():
            for k, (_name, colour, marker, dy) in enumerate(WIFI_KINDS):
                x = np.array(points.get((load, cond, k), []))
                if not len(x):
                    continue
                ax.plot(x, np.full(len(x), y0 + dy), ls="", marker=marker, ms=1.6, color=colour, alpha=0.45, mew=0, zorder=2)
                if len(x) > 2:  # two repeats give no mean worth showing
                    e = wt.find(effects[min(k, 1)], load, cond + (wt.DECLINED if k == 2 else ""), "robots" if k == 0 else "computers")
                    sure = e["p_log_holm"] < 0.05  # filled: significant; hollow: not
                    ax.plot([math.exp(np.log(x).mean())], [y0 + dy], ls="", marker=marker, ms=4.1, color=colour, zorder=3,
                            markerfacecolor=colour if sure else "white", markeredgecolor="white" if sure else colour, mew=0.4 if sure else 0.9)
        ax.axvline(1, color=INK2, lw=0.7, zorder=1)
        ax.set_xscale("log")
        ax.set_xlim(*lim)
        ticks = [v for v in (0.01, 0.03, 0.1, 0.3, 1, 3, 10, 30, 100) if lim[0] <= v <= lim[1]]
        ax.set_xticks(ticks)
        ax.set_xticklabels([f"{v:g}" for v in ticks])
        ax.minorticks_off()
        ax.set_ylim(y + 0.4, 0.6)
        ax.set_title(title, loc="left", pad=3)
        ax.grid(axis="y", visible=False)
        ax.tick_params(axis="y", length=0)
        ax.tick_params(labelsize=8.4)  # the figure is scaled down a little to the text width: 8 pt in print
        for q in seps:
            ax.axhline(q, color=GRID, lw=0.6)
    axes[0].set_yticks(list(ys.values()))
    axes[0].set_yticklabels([label for block in WIFI_ROWS for _c, label in block], color=INK)
    axes[1].set_xlabel("Mean command age, ratio to unmarked QoS 0 in the same repeat (log scale)")
    h = [plt.Line2D([], [], color=c, marker=m, ms=4.1, ls="") for _n, c, m, _d in WIFI_KINDS]
    h.append(plt.Line2D([], [], color=INK2, marker="o", ms=4.1, ls="", markerfacecolor="white", mew=0.9))
    fig.legend(h, [n for n, *_ in WIFI_KINDS] + ["hollow: not significant"], loc="upper center", bbox_to_anchor=(0.46, 1.005), ncol=4,
               handletextpad=0.1, columnspacing=1.2, borderaxespad=0, fontsize=8.4)
    save(fig, out, "wifi")
    with open(out / "wifi.txt", "w") as f:  # the values behind it
        f.write("load\tsetting\tkind\trepeats\tgeometric mean\tleast\tmost\n")
        for (load, cond, k), x in sorted(points.items(), key=lambda v: ([a for a, _t in WIFI_LOADS].index(v[0][0]), list(ys).index(v[0][1]), v[0][2])):
            f.write(f"{load}\t{cond}\t{WIFI_KINDS[k][0]}\t{len(x)}\t{math.exp(np.log(x).mean()):.3f}\t{min(x):.3f}\t{max(x):.3f}\n")


# ---- F10: the path, and the capture ------------------------------------------------------------

DEVICES = ["robot 0", "robot 2", "opi14", "opi20", "opi21"]
DEVICE_LABEL = {"robot 0": "Robot 0", "robot 2": "Robot 2", "opi14": "opi14", "opi20": "opi20", "opi21": "opi21"}


def paired_file(path: Path, cond: str, measure: str = "ageMean") -> dict:
    out = {}
    for line in path.read_text().splitlines():
        r = json.loads(line)
        if r["cond"] == cond and r["measure"] == measure:
            out[r["group"]] = (r["ratio"], r["ratio_lo"], r["ratio_hi"])
    return out


def holds_bins(text: str):
    """The computers' answers to first attempts freed by a CF-End, by time since it; and the late commands'
    delay after a skip, with the control (skips moved 25 ms)."""
    m = re.search(r"by time since the CF-End.*?\n\n- ef-quiet: (.*)\n", text, re.S)
    since = [(int(a), float(b), int(c)) for a, b, c in re.findall(r"(\d+)\+: ([\d.]+) \((\d+)\)", m.group(1))]
    m = re.search(r"in 2 ms bins from 80 ms.*?\n\n- ef-quiet: (.*)\n", text, re.S)
    delay = [(int(a), int(b), int(c)) for a, b, c in re.findall(r"(\d+): (\d+) \((\d+)\)", m.group(1))]
    rows = {}
    for setting, dev, att, idle, freed, busy in re.findall(
            r"\| (\S+) \| (Pi|robot) \| (first|retry) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|", text):
        rows[(setting, dev, att)] = (idle.strip(), freed.strip(), busy.strip())
    return since, delay, rows


def share(cell: str):
    m = re.match(r"([\d.]+) \((\d+)\)", cell)
    return (float(m.group(1)), int(m.group(2))) if m else (None, 0)


def fig_f10(data: Path, out: Path):
    wifi = paired_file(data / "f10" / "paired.jsonl", "ef")
    wired = paired_file(data / "f10" / "paired_efwired_q0wired.jsonl", "efwired")
    since, delay, nav = holds_bins((data / "f10" / "capture" / "holds.md").read_text())
    fig, axes = plt.subplots(1, 3, figsize=(FULL_W, 2.05), gridspec_kw={"wspace": 0.34, "width_ratios": [1, 1.15, 1.15]})

    ax = axes[0]
    x = np.arange(len(DEVICES))
    for path, colour, marker, dx, label in ((wifi, ORANGE, "s", -0.12, "out by the Wi-Fi"),
                                            (wired, BLUE, "o", 0.12, "out by the Ethernet")):
        g = np.array([path[d][0] for d in DEVICES])
        lo = np.array([path[d][1] for d in DEVICES])
        hi = np.array([path[d][2] for d in DEVICES])
        ax.errorbar(x + dx, g, yerr=[g - lo, hi - g], fmt=marker, color=colour, ms=3.8, lw=0.9, capsize=0,
                    markeredgecolor="white", markeredgewidth=0.4, label=label)
    ax.axhline(1, color=INK2, lw=0.7)
    ax.set_xticks(x)
    ax.set_xticklabels([DEVICE_LABEL[d] for d in DEVICES], fontsize=6.5, rotation=30, ha="right", rotation_mode="anchor")
    ax.set_ylim(0.8, 3.6)
    ax.set_ylabel("Mean age, EF to unmarked")
    ax.set_title("(a) EF's cost by the commands' path", loc="left")
    ax.legend(loc="center left", bbox_to_anchor=(0.0, 0.5), handletextpad=0.2, borderaxespad=0.1)  # clear of the points
    ax.grid(axis="x", visible=False)

    ax = axes[1]
    classes = [("nothing\nreserved", 0), ("only a CF-End\nfreed it", 1), ("still\nreserved", 2)]
    xs = np.arange(len(classes))
    w = 0.36
    for att, dx, face, label in (("first", -w / 2, ORANGE, "first RTS"), ("retry", w / 2, "white", "retries")):
        vals = [share(nav[("ef-quiet", "Pi", att)][i])[0] * 100 for _, i in classes]
        counts = [share(nav[("ef-quiet", "Pi", att)][i])[1] for _, i in classes]
        ax.bar(xs + dx, vals, width=w, color=face, edgecolor=ORANGE, linewidth=0.9, label=label)
        for xi, v, k in zip(xs + dx, vals, counts):
            ax.text(xi, v + 1.5, f"{v:.0f}", ha="center", va="bottom", fontsize=6.3, color=INK)
    ax.set_xticks(xs)
    ax.set_xticklabels([c for c, _ in classes], fontsize=6.5)
    ax.set_ylim(0, 112)
    ax.set_yticks([0, 25, 50, 75, 100])
    ax.set_ylabel("RTS answered (%)")
    ax.set_xlabel("The computer's NAV (modelled)")
    ax.set_title("(b) The computers' answers", loc="left")
    ax.legend(loc="upper right", handlelength=1.2, borderaxespad=0.1)
    ax.grid(axis="x", visible=False)

    ax = axes[2]
    b = np.array([d[0] for d in delay]) + 1  # bin centres (2 ms bins)
    ax.axvline(100, color=INK2, lw=0.6, ls=":")
    ax.text(99, max(d[1] for d in delay) * 0.98, "100 ms", ha="right", va="top", fontsize=6.3, color=INK2)
    ax.step(b, [d[1] for d in delay], where="mid", color=ORANGE, lw=1.1)
    ax.set_xlabel("Arrival after a frame given up (ms)")
    ax.set_ylabel("Late commands per 2 ms")
    ax.set_xlim(80, 140)
    ax.set_title("(c) When the late commands arrive", loc="left")
    save(fig, out, "f10")


# ---- The chain behind EF's cost (F14, F16, F17) ----------------------------------------------------------

COMPUTERS = ["opi14", "opi20", "opi21"]


def chain_exp(data: Path) -> str:
    """The experiment that had EF with an agreement on the quiet network."""
    return "f17" if (data / "f17" / "capture" / "cfend.json").exists() else "f13"


def fig_wifi_chain(data: Path, out: Path):
    import f6
    import wifi_tables as wt  # the tables' ratios
    paths = f6.latest_rows(data / "f14")
    held = json.loads((data / chain_exp(data) / "capture" / "holds.json").read_text())
    fig, axes = plt.subplots(1, 2, figsize=(FULL_W, 2.05), gridspec_kw={"wspace": 0.2})

    ax = axes[0]
    x = np.arange(len(DEVICES))
    off = wt.path_ratios(paths, "ageMean", b=("efpsoff", "psoff"))
    wired = wt.path_ratios(paths, "ageMean")
    for v, colour, face, marker, dx, label in (
            ({d: wired[d]["a"] for d in DEVICES}, ORANGE, ORANGE, "s", -0.2, "out by the Wi-Fi"),
            ({d: off[d]["b"] for d in DEVICES}, ORANGE, ORANGE, "^", 0.0, "the same, power saving off"),
            ({d: wired[d]["b"] for d in DEVICES}, BLUE, BLUE, "o", 0.2, "out by the Ethernet")):
        g, lo, hi = (np.array([v[d][i] for d in DEVICES]) for i in range(3))
        ax.errorbar(x + dx, g, yerr=[g - lo, hi - g], fmt=marker, color=colour, ms=4.0, lw=0.9, capsize=0,
                    markerfacecolor=face, markeredgewidth=0.8, label=label)
    ax.axhline(1, color=INK2, lw=0.7)
    ax.set_xticks(x)
    ax.set_xticklabels([DEVICE_LABEL[d] for d in DEVICES])
    ax.set_yscale("log")
    ticks = [0.5, 1, 2, 3, 5, 10]
    ax.set_yticks(ticks)
    ax.set_yticklabels([f"{t:g}" for t in ticks])
    ax.minorticks_off()
    ax.set_ylim(0.5, 15)  # room for the legend above the points
    ax.set_ylabel("Mean age, EF to\nunmarked (log scale)")
    ax.set_title("(a) EF's cost by the commands' way out", loc="left")
    ax.legend(loc="upper left", handletextpad=0.2, borderaxespad=0.1, labelspacing=0.3)
    ax.grid(axis="x", visible=False)

    # the late commands against the moments at which the computers' driver let held frames go (sniff_holds.py's
    # replay of its logic): over UDP they come with the frames let go, over TCP once the missing one came again
    ax = axes[1]
    lo = held["about"]["nearMs"][0]
    for s, colour, ls, label in (("ef-quiet", ORANGE, "-", "MQTT, over TCP"), ("snef-quiet", AQUA, (0, (4, 1)), "MQTT-SN, over UDP")):
        v = held["settings"][s]
        y = 100 * np.array(v["since"][:-1], float) / v["late"]  # 2 ms bins; the last one is open
        edges = lo + 2 * np.arange(len(y) + 1)
        ax.stairs(y, edges, color=colour, lw=1.1, ls=ls, label=label)
    ax.axvline(0, color=INK2, lw=0.6, ls=":")
    ax.set_xlabel("Arrival after the driver last let frames go (ms)")
    ax.set_ylabel("Late commands (% per 2 ms)")
    ax.set_xlim(lo, 30)
    ax.set_ylim(0, None)
    ax.legend(loc="upper right", handlelength=1.8, borderaxespad=0.1)
    ax.grid(axis="x", visible=False)
    ax.set_title("(b) When the late commands arrived", loc="left")
    save(fig, out, "wifi_chain")


def fig_cfend(data: Path, out: Path):
    main_exp = chain_exp(data)
    cf = {e: json.loads((data / e / "capture" / "cfend.json").read_text())["settings"]["ef-quiet"] for e in (main_exp, "f16")}
    fig, axes = plt.subplots(1, 2, figsize=(FULL_W, 2.2), gridspec_kw={"wspace": 0.2})

    # the first frame seen after each of the laptop's CF-Ends inside a reservation, per 1 us; and from the access
    # point's CTS to itself, where it was seen, to the Block Ack that ends the exchange
    ax = axes[0]
    v = cf[main_exp]
    us = np.arange(66, 151)
    h = {k: np.array([v[k].get(str(u), 0) for u in us], float) for k in ("cf_ap", "cf_ba", "seen")}
    ends = sum(v["class"].values())  # the CF-Ends: both kinds of frames are shares of them, and the exchanges seen whole are scaled to the Block Acks' sum
    h = {"cf_ap": 100 * h["cf_ap"] / ends, "cf_ba": 100 * h["cf_ba"] / ends, "seen": 100 * h["seen"] / h["seen"].sum() * h["cf_ba"].sum() / ends}
    ax.bar(us, h["cf_ap"], width=1.0, color=ORANGE, linewidth=0, zorder=2, label="the access point's")
    ax.bar(us, h["cf_ba"], width=1.0, color=BLUE, linewidth=0, zorder=2, label="a computer's Block Ack to it")
    ax.step(us, h["seen"], where="mid", color=INK, lw=0.7, ls=(0, (2, 1)), zorder=3,
            label="its shape in exchanges seen from their start")
    ax.set_xlim(66, 151)
    ax.set_ylim(0, max(x.max() for x in h.values()) * 1.6)
    ax.set_xticks(range(70, 151, 10))
    ax.set_xlabel("Time after the CF-End's start (\u00b5s)")
    ax.set_ylabel("Share of the CF-Ends (% per \u00b5s)")
    ax.set_title("(a) The first frame seen after the laptop's CF-End", loc="left")
    hs, ls = ax.get_legend_handles_labels()
    order = sorted(range(len(ls)), key=lambda i: ls[i].startswith("its shape"))
    ax.legend([hs[i] for i in order], [ls[i] for i in order], loc="upper left", handlelength=1.4, borderaxespad=0.1,
              labelspacing=0.3)
    ax.grid(axis="x", visible=False)

    # the answers of the computer that the access point asked first after the CF-End: it had waited, or had started
    # an exchange with it
    ax = axes[1]
    ticks, labels = [], []
    for k, (exp, where) in enumerate(((main_exp, f"at their places ({main_exp.upper()})"), ("f16", "opi14 beside the laptop (F16)"))):
        for i, d in enumerate(COMPUTERS):
            xi = 3.6 * k + i
            y = []
            for cl in ("waited", "hidden exchange"):
                m, a = cf[exp]["answers"].get(cl + ", first asked", {}).get(d, [0, 0])
                y.append(100 * a / m if m else math.nan)
            ax.plot([xi, xi], y, color=GRID, lw=2.2, zorder=1)
            ax.plot([xi], y[:1], ls="", marker="s", ms=4.6, color=ORANGE, mew=0.8, zorder=2, label="the access point waited for it" if not k and not i else None)
            ax.plot([xi], y[1:], ls="", marker="s", ms=4.6, color=ORANGE, mew=0.8, markerfacecolor="white", zorder=2,
                    label="started with it" if not k and not i else None)
            for yy in y:
                if math.isfinite(yy):
                    ax.text(xi + 0.16, yy, f"{yy:.0f}", ha="left", va="center", fontsize=6.5)
            ticks.append(xi)
            labels.append(d)
        ax.text(3.6 * k + 1, -0.17, where, ha="center", va="top", transform=ax.get_xaxis_transform(), fontsize=7)
    ax.set_xlim(-0.6, 6.4)
    ax.set_xticks(ticks)
    ax.set_xticklabels(labels)
    ax.set_ylim(-6, 128)
    ax.set_yticks([0, 25, 50, 75, 100])
    ax.set_ylabel("First RTS answered (%)")
    ax.set_title("(b) The computers' answers after the CF-End", loc="left")
    ax.legend(loc="upper left", ncol=2, handletextpad=0.1, borderaxespad=0.1)
    ax.grid(axis="x", visible=False)

    save(fig, out, "cfend")


def fig_gaveup(data: Path, out: Path, run: str = "snef-quiet-r2"):
    d = json.loads((data / "f17" / "capture" / "gaveup.json").read_text())
    traces, rows = d["trace"][run], [q for q in d["turns"] if q["run"] == run]
    order = list(dict.fromkeys(q["device"] for q in rows))
    fig, axes = plt.subplots(len(order), 1, figsize=(COL_W, 3.1), sharex=True, sharey=True, gridspec_kw={"hspace": 0.32})
    for ax, dev, (_receiver, delays), place in zip(axes, order, traces.items(), ("first", "second", "last")):
        y = np.array([np.nan if v is None else v for v in delays])
        x = np.arange(len(y)) / 60  # the stream's 60 ticks a second
        mine = [q for q in rows if q["device"] == dev]
        gave = next((q["start"] for q in mine if q["place"] is None), None)
        kept = x < (np.inf if gave is None else gave)
        for m, colour in ((kept, BLUE), (~kept, ORANGE)):
            ax.plot(x[m], y[m], ".", ms=1.6, mew=0, color=colour, rasterized=True)
        window = 64000 / (60 * mine[0]["receivers"])  # the driver lets the held frames go after 64 newer ones, or by its timer
        for level, label, at, side in ((window, f"64 frames, {window:.0f} ms", 0.6, "left"), (100, "timer", 59.6, "right")):
            ax.axhline(level, color=INK2, lw=0.7, ls=(0, (4, 3)), zorder=1)
            ax.annotate(label, (at, level), (0, 1.5), textcoords="offset points", ha=side, va="bottom", fontsize=6.5, color=INK2)
        if gave is not None:
            ax.axvline(gave, color=INK, lw=0.7)
            left = gave > 40
            ax.annotate("agreement ended", (gave, 660), (-3 if left else 3, 0), textcoords="offset points", ha="right" if left else "left",
                        va="top", fontsize=6.5)
        ax.set_title(f"{dev}, {place} in the tick", loc="left", pad=3)
        ax.set_ylim(-20, 670)
        ax.set_yticks([0, 200, 400, 600])
        ax.grid(axis="x", visible=False)
    axes[1].set_ylabel("Delay (ms)")
    axes[-1].set_xlim(0, 60)
    axes[-1].set_xlabel("Time in the stream (s)")
    fig.savefig(out / "gaveup.pdf", dpi=600)
    plt.close(fig)
    print("wrote", out / "gaveup.pdf")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--data", default=str(Path.home() / "pxfresh"))
    p.add_argument("--out", default="out")
    p.add_argument("--only", default="task_age,wifi,wifi_chain,cfend,gaveup")
    a = p.parse_args()
    data, out = Path(a.data), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    for name in a.only.split(","):
        {"task_age": fig_task_age, "wifi": fig_wifi, "wifi_chain": fig_wifi_chain, "cfend": fig_cfend, "wifi_ratios": fig_wifi_ratios,
         "f10": fig_f10, "gaveup": fig_gaveup}[name](data, out)


if __name__ == "__main__":
    main()
