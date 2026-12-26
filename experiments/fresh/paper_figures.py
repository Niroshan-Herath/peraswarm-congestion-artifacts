#!/usr/bin/env python3
"""The data figures of paper 2 (paper_aoi_paper_2/figures), from the experiments' records.

    /root/pxenv/bin/python experiments/fresh/paper_figures.py [--data ~/pxfresh] [--out paper_aoi_paper_2/figures]

- task_age.pdf    the emulation (F1-F5): the swarm's task against the mean command age, one point per
                  link and mechanism (analyze.py's cells.csv)
- wifi_ratios.pdf the real Wi-Fi: each setting's mean command age as a ratio to unmarked QoS 0 in the
                  same repeat, for the robots and the computers (results.jsonl of F6, F8, F8b, F8d, F8e, F9,
                  F11). On the quiet network F11 stands in for F6: F6's sender left Nagle's algorithm on, which
                  held its QoS 0 commands (not its QoS 1 sessions'), so F6's quiet ratios are the sender's
- f10.pdf         F10: EF's cost by the commands' way out of the laptop (f8.py's paired files), and
                  what the capture shows (sniff_holds.py's holds.md)

The style follows the AoI paper's figures (experiments/aoi/analysis/report.py): serif type at 8 pt,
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
    "font.size": 8, "axes.titlesize": 8, "axes.labelsize": 8, "xtick.labelsize": 7, "ytick.labelsize": 7,
    "legend.fontsize": 7,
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
    "base": ("unimpaired", INK2, "o"),
    "bw1": ("own stream over capacity", BLUE, "s"),
    "bw05": ("own stream over capacity", BLUE, "s"),
    "bulk2": ("bulk transfer on the link", ORANGE, "^"),
    "bulk10": ("bulk transfer on the link", ORANGE, "^"),
    "d100": ("100 ms delay", AQUA, "D"),
    "l5": ("5% loss", YELLOW, "v"),
}
WATCHDOG_FRAC = 0.10  # hollow marker: the watchdog held the robots still for at least this share of robot time
ROBOT_SECONDS = 10 * 60.0


def fig_task_age(data: Path, out: Path):
    c = pd.read_csv(data / "analysis" / "cells.csv")
    # one cell per link and mechanism: F3's repeated QoS 0 runs and the sampler check are left out
    c = c[c.exp.isin(["f1", "f2", "f3", "f4", "f5"]) & ~((c.exp == "f3") & (c.mech == "q0"))]
    fig, axes = plt.subplots(1, 2, figsize=(FULL_W, 2.25), gridspec_kw={"wspace": 0.22})
    panels = (("walk", "obstacle_hits", "Random walk: obstacle contacts per run"),
              ("flock", "polarization", "Flocking: polarisation"))
    for ax, (beh, col, title) in zip(axes, panels):
        d = c[c.behaviour == beh]
        base = d[(d.link == "base") & (d.mech == "q0")][col].iloc[0]
        ax.axhline(base, color=INK2, lw=0.6, ls="--", zorder=1)
        for label in dict.fromkeys(v[0] for v in LINK_FAMILY.values()):
            links = [k for k, v in LINK_FAMILY.items() if v[0] == label]
            g = d[d.link.isin(links)]
            _, colour, marker = LINK_FAMILY[links[0]]
            held = g.stale_s >= WATCHDOG_FRAC * ROBOT_SECONDS
            ax.scatter(g.aoi_mean[~held], g[col][~held], s=16, marker=marker, color=colour, edgecolor="white",
                       linewidth=0.5, zorder=3, label=label)
            ax.scatter(g.aoi_mean[held], g[col][held], s=16, marker=marker, facecolor="white", edgecolor=colour,
                       linewidth=1.0, zorder=3)
        ax.set_xscale("log")
        ax.set_xlim(12, 3e4)
        ax.set_xticks([20, 50, 100, 200, 500, 1000, 2000, 5000, 10000, 20000])
        ax.set_xticklabels(["0.02", "0.05", "0.1", "0.2", "0.5", "1", "2", "5", "10", "20"])
        ax.minorticks_off()
        ax.set_xlabel("Mean command age (s, log scale)")
        ax.set_title(title, loc="left")
        if beh == "walk":
            ax.set_ylim(0, 100)
            ax.text(2.8e4, base + 1.5, f"unimpaired link: {base:.1f}", fontsize=6.5, color=INK2, va="bottom", ha="right")
            # the two cells far above the rest
            for link, mech, text, xy in (("bulk10", "q1", "QoS 1,\n10 Mbit/s + bulk", (1500, 88)),
                                         ("bulk2", "newest", "newest only,\n2 Mbit/s + bulk", (1500, 62))):
                r = d[(d.link == link) & (d.mech == mech)].iloc[0]
                ax.annotate(text, (r.aoi_mean, r[col]), xytext=xy, textcoords="data", fontsize=6.3, color=INK,
                            ha="right", va="center",
                            arrowprops=dict(arrowstyle="-", color=INK2, lw=0.5, shrinkA=1, shrinkB=3))
        else:
            ax.set_ylim(0.2, 0.8)
            ax.text(2.8e4, base + 0.01, f"unimpaired link: {base:.2f}", fontsize=6.5, color=INK2, va="bottom", ha="right")
    h, l = axes[0].get_legend_handles_labels()
    h.append(plt.Line2D([], [], ls="", marker="o", markerfacecolor="white", markeredgecolor=INK2, markersize=4))
    l.append(f"hollow: watchdog held the robots $\\geq${WATCHDOG_FRAC:.0%} of the time")
    fig.legend(h, l, loc="upper center", ncol=3, bbox_to_anchor=(0.5, 1.13), handletextpad=0.3, columnspacing=1.2)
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


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--data", default=str(Path.home() / "pxfresh"))
    p.add_argument("--out", default=str(Path(__file__).resolve().parents[2] / "paper_aoi_paper_2" / "figures"))
    p.add_argument("--only", default="task_age,wifi_ratios,f10")
    a = p.parse_args()
    data, out = Path(a.data), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    for name in a.only.split(","):
        {"task_age": fig_task_age, "wifi_ratios": fig_wifi_ratios, "f10": fig_f10}[name](data, out)


if __name__ == "__main__":
    main()
