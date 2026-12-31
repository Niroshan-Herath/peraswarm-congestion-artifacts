# Data

Processed records of the experiments, enough to regenerate the article's data figures, the
tables of the emulation and of the main Wi-Fi experiments (F13 to F18), and the numbers quoted in the text
(see the [top-level README](../README.md)). The raw records are archived separately on Zenodo
([doi:10.5281/zenodo.25648959](https://doi.org/10.5281/zenodo.25648959)).
Times are in milliseconds unless a name says otherwise (`_s`: seconds, `_m`: metres, `Mbps`:
Mbit/s). Every run used EMQX 5.8.8. The files hold no device addresses, network names or keys.

## `text_numbers.tsv`: the results in the text

One line per result that the article or its supplement gives in its text or in a table that is not
generated, in the order of the text: the LaTeX file it stands in, the rule that recomputes it from the
files here, and the value as it is printed. `experiments/fresh/text_numbers.py` explains the rules and
checks them all.

## `analysis/`: the emulation, F1-F5 (1,382 runs)

Written by `experiments/fresh/analyze.py` over the main batch (F1, F2, F4, F5 and the observer
runs) and F3 (MQTT-SN).

| File | What |
|---|---|
| `runs.csv` | One row per run: experiment `exp`, `behaviour`, swarm size `n`, `link` and mechanism `mech` (by the codes below), `seed`, repeat `rep`, the stack and its load; the swarm's task (coverage, distance, obstacle and robot contacts, polarisation, cohesion, ...), the robots' time without a command before their first one (`wait_s`) and held by the receipt watchdog (`stale_s`), summed over the robots, and the contacts for every ten robot-minutes in which the robots were free to move (`obstacle_rate`, `robot_rate`); loop timing (`tick_*`, `ticks_skipped`), and when the first command was sent, in seconds from the run's start (`stream_start_s`); messages sent, received and lost, delivery, and the broker's drops (`dropped_superseded`, `dropped_expired`); latency, gaps and command age (`lat_*`, `gap_*`, `aoi_*`, the share of ticks over 50-500 ms `aoi_gt*`, and the mean age in each ten seconds of the run, `aoi_t10` to `aoi_t60`); slips; the mean and maximum of every sampled queue (`q_*`: session queue, in flight, mailbox, TCP not sent and unacknowledged, send buffer, qdisc backlog, robots' unread bytes); the bulk transfer's rate and retransmissions; MQTT-SN's datagrams (`udp_*`); and `start_incomplete` for a run that started before every robot had connected |
| `cells.csv` | Per experiment, link, mechanism and behaviour: the mean over the seeds, with its 95% confidence interval, of the main measures, and the mean occupancy of each queue |
| `effects.csv` | Each mechanism's paired effect against QoS 0 on the same link, behaviour and seed: the two means, the difference with its Student-*t* 95% interval, the Wilcoxon *p*, the relative change and the Holm-adjusted *p* |
| `summary.md` | The same tables as text, per behaviour and measure |

The links and mechanisms by their codes:

| Code | What |
|---|---|
| `base` | The unimpaired link |
| `bw1`, `bw05` | 1 Mbit/s and 512 kbit/s, which the commands overfill |
| `bulk2`, `bulk10` | 2 and 10 Mbit/s, shared with a bulk transfer |
| `d100`, `l5` | 100 ms of delay; 5% loss |
| `q0`, `q1`, `newest`, `expire` | QoS 0, QoS 1, newest only, expiry |
| `fqcodel`, `prio` | fq_codel or strict priority at the bottleneck, with QoS 0 |
| `newest-fqcodel`, `newest-prio` | Newest only with either of them |
| `sn`, `sn-fqcodel`, `sn-prio` | MQTT-SN, alone and with either of them |

Three more files here are about the main Wi-Fi experiments as a whole:

| File | What |
|---|---|
| `link_rates.md`, `.json` | The rate at which the laptop sent in each run, against the frames that the access point gave up at the computers (`link_rates.py`) |
| `others.md`, `.json` | Other devices' frames on the channel during each run with a capture, and the frames that the sniffer lost (`sniff_others.py`) |
| `run_facts.json` | What the text needs from the raw records (`text_numbers.py --collect`): per run the channel, the access point's signal at each device, the bound of the clocks' error, the segments that the broker sent again, the gaps of about a second at the robots (`secondGaps`), the longest time without a command at any receiver (`silentMs`), the commands held back behind a gap of over a second at a robot (`heldBack`), the acknowledgements that a robot sent for nothing (`strayAcks`) and how often F14's guard repaired a route (`pathFixes`); and per experiment the capture's frames and losses, the Block Acks and acknowledgements per second, and the laptop's link rates and other traffic |

## `f6/` to `f18/`: the real Wi-Fi (1,062 runs)

One folder per experiment of the article's experiments table. The receivers are the two robots
(`esp0`, `esp2`) and eight receivers on the single-board computers opi14 (`*-14a` to `c`), opi20
(`*-20a` to `c`) and opi21 (`*-21a`, `b`).

| File | What |
|---|---|
| `results.jsonl` | One record per run (`id` is setting, load and repeat): QoS, marking, the bulk traffic's rate, the broker's counters, and per receiver the commands delivered and received, duplicates, delay percentiles, mean and 99th-percentile age, the share of ticks over 100 and 500 ms, the longest gap (up to the stream's end) and the gaps over 1 s. Those of F7 and F15 hold the ages at the robots' actuators instead. A record with `error` is an attempt that failed (one in F6, four in F13, 28 in F17); a later record with the same `id` replaces it, so the last one of each `id` counts |
| `set_aside.jsonl` | F13: the 25 finished runs of the two repeats that an outage broke off, which were made again from their start. They are not among the 1,062; the supplement compares them with the runs that replaced them |
| `paired.jsonl` | F10 to F12: each setting against unmarked QoS 0 in the same repeat, per receiver group (`robot 0`, `robot 2`, `opi14`, `opi20`, `opi21`) and measure: the two means, the paired difference with its Student-*t* interval, the paired ratio with its interval, and the *p* values (paired *t*, Wilcoxon, and on the log ratios), Holm-adjusted over the settings |
| `paired_<a>_<b>.jsonl` | The same, setting *a* against setting *b* (for example `paired_efwired_q0wired.jsonl` in F10: EF against unmarked, both with the commands sent out by the laptop's Ethernet) |
| `report.md` | The experiment's report as the harness wrote it: the tables per setting and receiver, the paired comparisons, and the experiment's own checks (F8c: how late commands came together per computer; F9: the commands lost over MQTT-SN; F10: Wi-Fi against Ethernet) |
| `paired_by_device*.md` | F11: the paired comparisons as text, with opi14 and opi20 apart (`paired --by-device`), against unmarked QoS 0 and, in the second file, against EF with the sender's Nagle's algorithm on |
| `capture/agreements.md`, `.json` | Every experiment with a capture (F9, F10, F12-F14, F16-F18): the Block Ack agreements that each device accepted or declined, and per run whether it had one for the setting's class (`sniff_agreements.py`) |
| `capture/holds.md`, `.json` | The same experiments: the reservations, the access point's RTS and Block Ack Requests, the CF-End frames, each device's NAV modelled from the kept frames against its answers, and the late commands against the frames given up and against the computers' driver's logic (`sniff_holds.py`). A setting whose class the computers had declined is listed apart, its name followed by `~` |
| `capture/cfend.md`, `.json` | F10 and F12 to F18, but F15: what the access point did at the moment of each of the laptop's CF-Ends, and the computers' answers after it (`sniff_cfend.py`) |
| `capture/gaveup.md`, `.json` | The same experiments and F9: the agreements that a computer's Wi-Fi driver gave up, with the timeouts before and what followed, and the longest row of timeouts in every setting (`sniff_gaveup.py`) |
| `capture/checks.md`, `.json` | F13, F14 and F16 to F18: checks of what the captures show (`sniff_checks.py`): what had set a computer's modelled NAV when it answered all the same (`nav`), how many of the computers' Block Acks the sniffer saw (`seen`), the late commands that the driver's logic does not explain (`unexplained`), how long the computers announced that they slept (`asleep`, F14), the times in which no receiver got a command behind the transfer (`silent`, F13 and F17), and how many of the download's packets waited at the access point (`held`, F13 and F17) |
| `capture/robot_frames.json` | F13, F14 and F16 to F18: the access point's frames to the robots, those it gave up and how soon (`robot_frames.py`) |
| `robot_stops.json` | F14 (from repeat 6 on), F16 and F17: what stopped each robot's commands, from the headers of its TCP connection (`robot_stops.py`), and for a lost segment when the broker's timer sent it again |
| `capture/holds_by_device.md` | F12 to F18, but F15: `sniff_holds.py` with `--by-device`: the frames given up and the pauses per device, and per run the laptop's bursts, the CF-Ends and the frames given up, with their ratios between settings |
| `capture/runs.md` | F12 to F18, but F15: per run and device, the access point's RTS and the share answered, the Block Acks and the Block Ack Requests (`sniff_runs.py`) |

`f7/` holds F7, the age of the sensing the two robots acted on, timed on the robots' USB
consoles, and `f15/` its repeat among the main experiments; `serial.jsonl` has a record per run and robot:
the ages, how soon messages were first used, and the longest pause of the robot's loop. `f8c/` holds F8c
(the single-board computers' Wi-Fi power saving on and off); its `idle_pings.txt` is what `ps_ping.py`
printed: idle pings to every device with the power saving on, off and on again.

F11 ran F6's main settings ten times with the sender's Nagle's algorithm off (`TCP_NODELAY` on
its socket), except in the settings `q0-nagle` and `ef-nagle`; `paired.md` holds its paired
comparisons as text. F12 ran QoS 0 unmarked and marked EF on the quiet network, each with the
algorithm off (`q0`, `ef`) and on (`q0-nagle`, `ef-nagle`), five times under the over-the-air
capture.

The main experiments (F13 to F18) ran every setting ten times (`snef` in F17 twice), with the algorithm off
except in the `-nagle` settings. Its settings, by the names the records use:

| Setting | What |
|---|---|
| `q0`, `q1`, `newest`, `expire` | Unmarked: QoS 0, QoS 1, newest only, expiry |
| `ef`, `cs1`, `cs4`, `cs6`, `cs7` | QoS 0 marked with that DSCP class |
| `newest-ef` | Newest only, marked EF |
| `sn`, `snef`, `sncs6` | The computers' receivers over MQTT-SN, unmarked, EF or CS6 (the robots over MQTT) |
| `fqroot`, `sfifo`, `fq` | fq_codel without the shaper, the shaper with a FIFO, the shaper with fq_codel |
| `q0-nagle`, `ef-nagle` | With the sender's Nagle's algorithm on |
| `q0wired`, `efwired`, `psoff`, `efpsoff` | F14: out by the laptop's Ethernet, or with the computers' power saving off |
| `ef-r2first` | F17: EF with robot 2's command published first in every tick |

The loads are `quiet`, `bulk` (the download from the laptop) and `pibulk` (the transfer between two
computers).

## `checks-before/`: three checks before the Wi-Fi experiments

These runs are not among the 1,062.

| File | What |
|---|---|
| `esp32.jsonl` | Whether a session that keeps only the newest command, with one message in flight, works with the ESP32 robots (`esp32_check.py`): one record per run for QoS 0 (`q0`), QoS 1 (`q1`), newest only (`newest`) and newest only without resends (`newest0`), each three times on the quiet network and three times behind a download |
| `pings.json` | Whether marking EF gets packets past a download (`wmm_check.sh`): the answers and round trips of pings at 20 Hz to two single-board computers, unmarked and marked side by side |
| `marks.txt` | Whether DSCP marks set on the laptop arrive at a single-board computer over the Wi-Fi: 20 packets for each of four marks, as the receiver counted them |

## `driver-fault/`: why two computers fell silent

MQTT-SN marked EF, with a Block Ack agreement for EF, can take the single-board computers off the network
until their power is cut, through a fault in their Wi-Fi driver (the supplement's section on the agreements).
This is one more run of that setting, on 28 December 2026, made to see the fault; it is not among the 1,062.

| File | What |
|---|---|
| `opi14.txt` | The computer's own record: its kernel's messages when the driver gave the agreement up and when it had no send buffer left, and every 5 s its interface's frame counters |
| `gaveup.md`, `.json` | The same moment in the over-the-air capture (`sniff_gaveup.py`) |
| `results.jsonl` | The run's record, as in the other experiments |

## `nagle-local/`: Nagle's algorithm on the laptop alone

Written by `experiments/fresh/nagle_local.sh`, with the sender, a fresh broker and ten receivers
all on the laptop, so that sending and receiving share one clock.

| File | What |
|---|---|
| `results.jsonl` | F6's stream, QoS 0 with Nagle's algorithm on (`q0`) and off (`q0nd`) and QoS 1 (`q1`), three runs of 30 s each: per receiver, in the order of each tick's commands (`pos`), the median, mean and 99th-percentile delay and the mean age |
| `results-f7.jsonl` | The same for F7's sensing stream (two messages every 100 ms), with the algorithm on and off, three runs of 60 s each |
| `cap-q0.txt`, `cap-q0nd.txt` | The TCP segments between the clients and the broker during a 10 s stream, with the algorithm on and off: time (ns), source and destination port, sequence and acknowledgement numbers, flags and payload length, without addresses |
| `capture.md` | The captures' analysis (`tcpana.py`): the sender's segments, their sizes, how soon the broker acknowledged each, and the acknowledgements that no segment from the sender prompted |

## Licence

Creative Commons Attribution 4.0 International ([`LICENSE.md`](LICENSE.md)).
