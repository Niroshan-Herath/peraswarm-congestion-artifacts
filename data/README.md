# Data

Processed records of the experiments, enough to regenerate the article's data figures, the
supplement's emulation tables and the numbers quoted in the text (see the
[top-level README](../README.md)). The raw records are archived separately on Zenodo
([doi:10.5281/zenodo.XXXXXXXX](https://doi.org/10.5281/zenodo.XXXXXXXX)).
Times are in milliseconds unless a name says otherwise (`_s`: seconds, `_m`: metres, `Mbps`:
Mbit/s). Every run used EMQX 5.8.8. The files hold no device addresses, network names or keys.

## `analysis/`: the emulation, F1-F5 (1,382 runs)

Written by `experiments/fresh/analyze.py` over the main batch (F1, F2, F4, F5 and the observer
runs) and F3 (MQTT-SN).

| File | What |
|---|---|
| `runs.csv` | One row per run: experiment `exp`, `behaviour`, swarm size `n`, `link` and mechanism `mech` (the codes of the article's tables), `seed`, repeat `rep`, the stack and its load; the swarm's task (coverage, distance, obstacle and robot contacts, polarisation, cohesion, ...) and the receipt watchdog's stop time `stale_s`; loop timing (`tick_*`, `ticks_skipped`); messages sent, received and lost, delivery, and the broker's drops (`dropped_superseded`, `dropped_expired`); latency, gaps and command age (`lat_*`, `gap_*`, `aoi_*`, the share of ticks over 50-500 ms `aoi_gt*`); slips; the mean and maximum of every sampled queue (`q_*`: session queue, in flight, mailbox, TCP not sent and unacknowledged, send buffer, qdisc backlog, robots' unread bytes); the bulk transfer's rate and retransmissions; MQTT-SN's datagrams (`udp_*`); and `start_incomplete` for a run that started before every robot had connected |
| `cells.csv` | Per experiment, link, mechanism and behaviour: the mean over the seeds, with its 95% confidence interval, of the main measures, and the mean occupancy of each queue |
| `effects.csv` | Each mechanism's paired effect against QoS 0 on the same link, behaviour and seed: the two means, the difference with its Student-*t* 95% interval, the Wilcoxon *p*, the relative change and the Holm-adjusted *p* |
| `summary.md` | The same tables as text, per behaviour and measure |

## `f6/` to `f10/`: the real Wi-Fi (310 runs)

One folder per experiment of the article's experiments table. The receivers are the two robots
(`esp0`, `esp2`) and eight receivers on the single-board computers opi14 (`*-14a` to `c`), opi20
(`*-20a` to `c`) and opi21 (`*-21a`, `b`).

| File | What |
|---|---|
| `results.jsonl` | F6, F8, F8b, F8d, F8e, F9: one record per run (`id` is setting, load and repeat): QoS, marking, the bulk traffic's rate, the broker's counters, and per receiver the commands delivered and received, duplicates, delay percentiles, mean and 99th-percentile age, the share of ticks over 100 and 500 ms, the longest gap and the gaps over 1 s |
| `paired.jsonl` | Each setting against unmarked QoS 0 in the same repeat, per receiver group (`robot 0`, `robot 2`, `opi14`, `opi20`, `opi21`) and measure: the two means, the paired difference with its Student-*t* interval, the paired ratio with its interval, and the *p* values (paired *t*, Wilcoxon, and on the log ratios), Holm-adjusted over the settings |
| `paired_<a>_<b>.jsonl` | The same, setting *a* against setting *b* (for example `paired_efwired_q0wired.jsonl` in F10: EF against unmarked, both with the commands sent out by the laptop's Ethernet) |
| `report.md` | The experiment's report as the harness wrote it: the tables per setting and receiver, the paired comparisons, and the experiment's own checks (F8c: how late commands came together per computer; F9: the commands lost over MQTT-SN; F10: Wi-Fi against Ethernet) |
| `capture/holds.md` | F9 and F10: the analysis of the over-the-air capture (`sniff_holds.py`): the reservations, the access point's RTS and Block Ack Requests, the CF-End frames, each device's NAV modelled from the kept frames against its answers, and the late commands against the frames given up |

`f7/report.md` holds F7, the age of the sensing the two robots acted on, timed on the robots' USB
consoles, and `f8c/report.md` F8c (the single-board computers' Wi-Fi power saving on and off).
Their per-run records, and those of F10, are among the raw records.

## Licence

Creative Commons Attribution 4.0 International ([`LICENSE.md`](LICENSE.md)).
