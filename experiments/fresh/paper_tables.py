"""The emulation tables of the article's supplementary material, and the article's table of the backlog
(backlog.tex, beside --out), generated from the analysis.

    /root/pxenv/bin/python experiments/fresh/paper_tables.py [--data ~/pxfresh/analysis]
        [--out out/s_emulation.tex]

Reads cells.csv (analyze.py over the main batch and F3) and writes one LaTeX table per measure
and behaviour: link by mechanism, the mean over ten seeds. F3's repeated QoS 0 runs (its platform
check) and the observer runs are left out, as in the article.
"""
import argparse
import os

import pandas as pd

MECHS = ["q0", "q1", "newest", "expire", "fqcodel", "prio", "newest-fqcodel", "newest-prio",
         "sn", "sn-fqcodel", "sn-prio"]
LINKS = [("base", "Unimpaired"), ("bw1", "1\\,Mbit/s"), ("bw05", "512\\,kbit/s"),
         ("bulk2", "2\\,Mbit/s + bulk"), ("bulk10", "10\\,Mbit/s + bulk"),
         ("d100", "100\\,ms delay"), ("l5", "5\\% loss")]
NAMES = {"q0": "QoS 0", "q1": "QoS 1", "newest": "Newest only", "expire": "Expiry", "fqcodel": "fq\\_codel", "prio": "Priority",
         "sn": "MQTT-SN", "sn-fqcodel": "MQTT-SN with fq\\_codel", "sn-prio": "MQTT-SN with priority"}
HEADER = r"""\toprule
& \multicolumn{4}{c}{Broker} & \multicolumn{2}{c}{Network} & \multicolumn{2}{c}{Newest only with} & \multicolumn{3}{c}{MQTT-SN} \\
\cmidrule(lr){2-5}\cmidrule(lr){6-7}\cmidrule(lr){8-9}\cmidrule(l){10-12}
Link & QoS 0 & QoS 1 & Newest only & Expiry & fq\_codel & Priority & fq\_codel & priority & alone & with fq\_codel & with priority \\
\midrule
"""


def age(v):
    """Milliseconds below a second, else seconds with one decimal."""
    if v < 1000:
        return f"{v:,.0f}"
    return f"{v / 1000:.1f}\\,s"


def fixed(d):
    return lambda v: f"{v:,.{d}f}"


def share(v):
    return f"{v:.2f}"


def pm1(v, lo, hi):
    """The mean and the half-width of its 95% interval, one decimal."""
    return f"{v:,.1f}\\,$\\pm$\\,{(hi - lo) / 2:,.1f}"


def pct1(v, lo, hi):
    """The same for a share, in per cent."""
    return pm1(100 * v, 100 * lo, 100 * hi)


def spread(v, lo, hi):
    """The mean and the half-width of its 95% interval, in the units of age()."""
    if v < 1000:
        return f"{v:,.0f}\\,$\\pm$\\,{(hi - lo) / 2:,.0f}"
    return f"{v / 1000:.1f}\\,$\\pm$\\,{(hi - lo) / 2000:.1f}\\,s"


PM = {spread: 2.6, pm1: 2.2, pct1: 2.2}  # with their column gaps, pt
# (column, behaviour, caption, formatter, label)
TABLES = [
    ("aoi_mean", "walk", "Mean command age, random walk, as in Table~\\ref{M-tab:age}, with the half-width of its 95\\% interval over the seeds; in milliseconds unless marked in seconds.", spread, "s-age-walk"),
    ("aoi_mean", "flock", "Mean command age, flocking, in milliseconds unless marked in seconds.", age, "s-age-flock"),
    ("aoi_p99", "walk", "99th percentile of the command age, random walk, in milliseconds unless marked in seconds.", age, "s-p99-walk"),
    ("aoi_p99", "flock", "99th percentile of the command age, flocking, in milliseconds unless marked in seconds.", age, "s-p99-flock"),
    ("aoi_gt100", "walk", "Share of ticks at which the command in force was over 100\\,ms old, random walk.", share, "s-gt100-walk"),
    ("delivery", "walk", "Delivery ratio, random walk: commands received over commands sent, those sent in a run's last 500\\,ms left out. Newest only drops superseded commands and expiry old ones on purpose; they count as not delivered. Of the others, those not delivered under QoS~0, fq\\_codel and priority were still queued when the run ended; under QoS~1 the broker also dropped what its full session queues could not hold, and MQTT-SN's datagrams were dropped by the link's full queue or lost on the lossy link.", share, "s-delivery-walk"),
    ("obstacle_rate", "walk", "Obstacle contacts for each ten robot-minutes in which the robots were free to move, random walk (the arena's edge included), with the half-width of the 95\\% interval over the seeds. A run has ten robot-minutes; the time in which robots waited for their first command or were held still by the watchdog is left out.", pm1, "s-obsrate-walk"),
    ("obstacle_hits", "walk", "Obstacle contacts per run, random walk (the arena's edge included), whatever the time in which the robots stood still.", fixed(1), "s-obstacle-walk"),
    ("coverage", "walk", "Share of the arena that the robots visited in a run (\\%), random walk, with the half-width of the 95\\% interval over the seeds.", pct1, "s-coverage-walk"),
    ("obstacle_rate", "flock", "Obstacle contacts for each ten robot-minutes in which the robots were free to move, flocking.", fixed(1), "s-obsrate-flock"),
    ("robot_rate", "flock", "Contacts between robots for each ten robot-minutes in which the robots were free to move, flocking.", fixed(1), "s-robrate-flock"),
    ("polarization", "flock", "Polarisation of the flock: the length of the mean unit velocity of the robots that moved, averaged over the second half of the run. Ten robots with random headings give 0.28.", fixed(2), "s-polar-flock"),
    ("stale_s", "walk", "Robot time held still by the 500\\,ms receipt watchdog, random walk (seconds, of 600 robot-seconds; the wait for a robot's first command is not counted).", fixed(0), "s-stale-walk"),
    ("stale_s", "flock", "Robot time held still by the 500\\,ms receipt watchdog, flocking (seconds, of 600 robot-seconds; the wait for a robot's first command is not counted).", fixed(0), "s-stale-flock"),
    ("tick_mean", "walk", "The controller's mean tick time, random walk (milliseconds). Every QoS~1 mechanism waits for the broker's acknowledgement of each robot's command in turn.", fixed(2), "s-tick-walk"),
]


# the backlog of the article's Table 3: (mechanism, its name, [(what, the columns summed, per)])
BACKLOG = [("q0", ("QoS 0", ""), [("TCP unsent (kB)", ("q_notsent_mean",), 1e3), ("TCP in flight (kB)", ("q_unacked_mean",), 1e3), ("Link's queue (kB)", ("q_qdisc_mean",), 1e3)]),
           ("q1", ("QoS 1", ""), [("Sessions (msgs)", ("q_queued_mean",), 1), ("In flight (msgs)", ("q_inflight_mean",), 1), ("Link's queue (kB)", ("q_qdisc_mean",), 1e3)]),
           ("newest", ("Newest", "only"), [("Held (msgs)", ("q_queued_mean", "q_inflight_mean"), 1), ("Link's queue (kB)", ("q_qdisc_mean",), 1e3)]),
           ("sn", ("MQTT-SN", ""), [("Link's queue (kB)", ("q_qdisc_mean",), 1e3)])]


def backlog(c):
    d = c[(c.behaviour == "walk") & c.sampled]
    t = ["% Generated by experiments/fresh/paper_tables.py from cells.csv; do not edit by hand.", "\\begin{table}[!t]",
         "\\caption{Where the backlog waits in emulation: the sampler's mean over the 60\\,s from when the first command was sent, averaged over ten random-walk seeds and summed "
         "over the ten robots; bytes in kB, messages as counts. Data in flight has been sent but not yet acknowledged: it is in the link's queue, on its way or lost. The broker's "
         "connection processes held under one message, and the robots' receive buffers under 60 bytes, in every combination of link and mechanism.}",
         "\\label{tab:backlog}", "\\centering", "\\footnotesize", "\\setlength{\\tabcolsep}{3pt}", "\\begin{tabular}{@{}llrrrr@{}}", "\\toprule",
         "& & & & \\multicolumn{2}{c}{With bulk} \\\\", "\\cmidrule(l){5-6}",
         "Mechanism & Queue & 1\\,Mbit/s & 512\\,kbit/s & 2\\,Mbit/s & 10\\,Mbit/s \\\\", "\\midrule"]
    for i, (mech, names, rows) in enumerate(BACKLOG):
        if i:
            t.append("\\addlinespace")
        for k, (what, cols, per) in enumerate(rows):
            v = [float(d[(d.mech == mech) & (d.link == link)][list(cols)].iloc[0].sum()) / per for link in ("bw1", "bw05", "bulk2", "bulk10")]
            t.append(f"{names[k] if k < len(names) else ''} & {what} & " + " & ".join(f"{x:,.0f}" for x in v) + " \\\\")
    x = d[d.link.isin(("bw1", "bw05", "bulk2", "bulk10"))]
    assert x.q_mailbox_mean.max() < 1 and x.q_unread_mean.max() < 60, (x.q_mailbox_mean.max(), x.q_unread_mean.max())
    return "\n".join(t + ["\\bottomrule", "\\end{tabular}", "\\end{table}"]) + "\n"


def course(c):
    """How the ages went over a run, where they were over 100 ms on the rate-limited links (random walk)."""
    d = c[(c.behaviour == "walk") & c.sampled]
    t = ["\\begin{table*}[!t]", "\\caption{How the commands' age went over a run on the rate-limited links, random walk, for every mechanism with a mean age of over 100\\,ms: how long a robot "
         "waited for its first command, and the mean age in each ten seconds of the run and in all of it, mean over ten seeds; in milliseconds unless marked in seconds. An age counts from a robot's first command on.}",
         "\\label{tab:s-course}", "\\centering\\footnotesize", "\\setlength{\\tabcolsep}{4.2pt}", "\\begin{tabular}{@{}llrrrrrrrr@{}}", "\\toprule",
         "& & First & \\multicolumn{6}{c}{Mean age in each ten seconds} & Mean, \\\\", "\\cmidrule(lr){4-9}",
         "Link & Mechanism & command & 0--10 & 10--20 & 20--30 & 30--40 & 40--50 & 50--60\\,s & whole run \\\\", "\\midrule"]
    for i, (link, name) in enumerate(x for x in LINKS if x[0] in ("bw1", "bw05", "bulk2", "bulk10")):
        rows = [(m, r.iloc[0]) for m in MECHS for r in [d[(d.link == link) & (d.mech == m)]] if len(r) and r.aoi_mean.iloc[0] > 100]
        if i:
            t.append("\\addlinespace")
        for k, (m, r) in enumerate(rows):
            wait = r.wait_s / 10
            t.append(f"{name if not k else ''} & {NAMES[m]} & {f'{wait:.1f}' + chr(92) + ',s' if wait >= 1 else f'{1000 * wait:,.0f}'} & "
                     + " & ".join(age(r[f"aoi_t{x}"]) for x in range(10, 61, 10)) + f" & {age(r.aoi_mean)} \\\\")
    return "\n".join(t + ["\\bottomrule", "\\end{tabular}", "\\end{table*}"]) + "\n\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default=os.path.expanduser("~/pxfresh/analysis"))
    ap.add_argument("--out", default="out/s_emulation.tex")
    a = ap.parse_args()
    c = pd.read_csv(os.path.join(a.data, "cells.csv"))
    c = c[c.exp != "observer"]
    c = c[~((c.exp == "f3") & (c.mech == "q0"))]
    out = ["% Generated by experiments/fresh/paper_tables.py from cells.csv; do not edit by hand.\n"]
    for col, beh, cap, fmt, label in TABLES:
        d = c[c.behaviour == beh]
        p = d.pivot_table(index="link", columns="mech", values=col, aggfunc="first")
        lo, hi = (d.pivot_table(index="link", columns="mech", values=f"{col}_{x}", aggfunc="first") for x in ("lo", "hi"))
        out.append("\\begin{table*}[!t]\n")
        out.append(f"\\caption{{{cap} Mean over ten seeds; a dash: not run.}}\n")
        out.append(f"\\label{{tab:{label}}}\n\\centering\\footnotesize\n\\setlength{{\\tabcolsep}}{{{PM.get(fmt, 4.2)}pt}}\n")
        out.append("\\begin{tabular}{@{}lrrrrrrrrrrr@{}}\n" + HEADER)
        for link, name in LINKS:
            cells = []
            for m in MECHS:
                v = p.loc[link, m] if (link in p.index and m in p.columns) else float("nan")
                cells.append("--" if pd.isna(v) else fmt(v, lo.loc[link, m], hi.loc[link, m]) if fmt in PM else fmt(v))
            out.append(name + " & " + " & ".join(cells) + " \\\\\n")
        out.append("\\bottomrule\n\\end{tabular}\n\\end{table*}\n\n")
        if label == "s-age-flock":
            out.append(course(c))
    # The bulk transfer's throughput, both behaviours pooled, on the two links that carry it
    out.append("\\begin{table*}[!t]\n\\caption{The bulk transfer's throughput while the commands streamed (Mbit/s), mean over both behaviours and ten seeds each.}\n")
    out.append("\\label{tab:s-bulk}\n\\centering\\footnotesize\n\\setlength{\\tabcolsep}{4.2pt}\n")
    out.append("\\begin{tabular}{@{}lrrrrrrrrrrr@{}}\n" + HEADER)
    q = c.groupby(["link", "mech"])["bulk_mbps"].mean()
    for link, name in [("bulk2", "2\\,Mbit/s + bulk"), ("bulk10", "10\\,Mbit/s + bulk")]:
        cells = [f"{q.loc[(link, m)]:.2f}" if (link, m) in q.index and not pd.isna(q.loc[(link, m)]) else "--" for m in MECHS]
        out.append(name + " & " + " & ".join(cells) + " \\\\\n")
    out.append("\\bottomrule\n\\end{tabular}\n\\end{table*}\n")
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, "w") as f:
        f.write("".join(out))
    print("wrote", os.path.abspath(a.out))
    b = os.path.join(os.path.dirname(os.path.abspath(a.out)), "backlog.tex")
    with open(b, "w") as f:
        f.write(backlog(c))
    print("wrote", b)


if __name__ == "__main__":
    main()
