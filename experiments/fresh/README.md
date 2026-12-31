# Experiments: keeping commands fresh on a congested link

Harness for the article *Where Robot Commands Wait: Keeping MQTT Commands Fresh on Congested
Links and Wi-Fi*. It reuses the platform of our earlier AoI study on the same testbed, with its
arena, robot and behaviours (`experiments/aoi/design.mjs`), and adds the following:

- **Congested links.** The robots' link can be rate-limited, with a choice of queue (tail-drop
  FIFO, fq_codel, strict priority for DSCP EF). A bulk TCP transfer can share it.
- **Mechanisms, chosen per run.** Each one is a broker listener with its own session settings,
  the QoS, and the bottleneck's queue.
- **Queue sampling during a run**, at every layer of the command path.

The stacks here are `pf*`, with their data in `~/pxfresh`; the earlier study's stacks (`px*`)
are left untouched.

## Files

| File | What it does |
|---|---|
| `stack.sh` | Starts stack *k*: broker `pf<k>-mq`, back end `pf<k>-api` (image `peraswarm/backend:fresh`) and database `pf-db`. The broker has three robot listeners: 1884 with EMQX's defaults, 1885 that keeps only the newest command, and 1886 where messages expire after 100 ms. Its MQTT-SN gateway listens on UDP port 1888. A random EMQX API key is written to `~/pxfresh/stack<k>/emqx-api` |
| `bottleneck.sh` | Sets the robots' link of a stack: an HTB class at the link rate, netem delay and loss, then the queue under test. Sources: robot ports 1884–1887 (TCP) and 1888 (UDP, MQTT-SN), and bulk port 5201 |
| `design.mjs` | Links (`LINKS`) and mechanisms (`MECHANISMS`) |
| `plan.mjs` | The experiments as job lists (`pilot`, `f1`, `f2`, `f3`, `f4`, `f5`, `observer`, `pilot-sn`) |
| `runner.mjs` | Runs a plan on the stacks. For each run it records the results, logs, broker drop counters, qdisc statistics, bulk throughput (`iperf3.json`) and queue samples |
| `sampler.py` | Samples every queue about nine times a second during a run (ten are asked for): EMQX sessions (queued, in flight, mailbox), the broker's TCP sockets (not yet sent, unacknowledged), the robots' sockets (not yet read), and the qdisc backlog. With `--gateway` (MQTT-SN runs) it samples the gateway's sessions, its one UDP socket (bytes still below it, against its send buffer) and the broker's UDP counters instead of the TCP sockets |
| `probe.py` | A stand-alone command stream with the back end's topic and payload shapes: N receivers, the age at every tick. Checks mechanisms in seconds, without the simulation |
| `queues.py` | Summarises a run's queue samples over the command stream alone (what the queues hold before it starts and after it ends does not count): mean and maximum per layer, and the sessions' listener and limits |
| `analyze.py` | The measures per run of one or more batches (`runs.csv`), among them the contacts for every ten robot-minutes in which the robots were free to move and the age in each ten seconds of the run, the cell means with 95% confidence intervals (`cells.csv`), and each mechanism's paired effect against QoS 0 on the same link, behaviour and seed, Holm-corrected (`effects.csv`); `summary.md` has the tables |
| `esp32_check.py` | The newest-only mechanism with the two ESP32 robots on the real Wi-Fi, with and without a bulk download through the access point. The robots only listen and stand still |
| `f6.py` | F6, the mechanisms on the real Wi-Fi: a 10-robot, 60 Hz command stream from the laptop to the two ESP32 robots and eight receivers on the Pis (our earlier study's `pxrecv.py`, run from `~/pxfresh` there). Six session and marking settings, on the quiet network and behind a bulk download to a Pi. The robots only listen and stand still. The publisher (paho-mqtt) leaves Nagle's algorithm on; `--nodelay` sets `TCP_NODELAY` on its socket, as the back end set it in emulation, except in the settings `q0-nagle` and `ef-nagle`, which run only when `--only` names them. `--exp f11` keeps the data in `~/pxfresh/f11` (F11: ten repeats, `--nodelay`). `paired --by-device` compares opi14 and opi20 apart, and `--control` against another setting than QoS 0 |
| `f7.py` | F7, robots acting on the sensing stream: the two ESP32 robots run a probe program (stored on them through their `program` topic) on a 10 Hz sensing stream from the laptop. QoS 0 with and without EF marking, on the quiet network and behind a bulk download to a Pi. One broker serves all the runs. By default each tick the program logs the newest sensing message's tag and its odometer, and drives at a speed set by that tag; the ticks are timed from the log messages' arrivals. With `--serial` (the runs of 25 December 2026: no batteries, wheels kept still) it logs a tag only at its first use, and the ticks are timed on the robots' USB consoles, which `serial_capture.ps1` reads meanwhile. `--exp f15` (F15) is the same with `TCP_NODELAY` on the sender |
| `f8.py` | F8, where the commands wait on the Wi-Fi: F6's stream and receivers at QoS 0, unmarked, marked EF, or with the laptop's Wi-Fi traffic shaped by HTB (20 Mbit/s) with fq_codel under it, in WSL. On the quiet network, behind F6's download from the laptop to opi21, and behind a transfer from opi20 to opi21 that never passes the laptop. `--exp f8b`: behind the download only, with and without the shaper, each with a FIFO or fq_codel. `--exp f8c`: on the quiet network, QoS 0 and EF with the Pis' Wi-Fi power saving on and off (switched with `iw` at run time and set back at the end). `--exp f8d`: on the quiet network, unmarked, EF, CS1, CS4 and CS6, keeping the broker's TCP statistics per connection (ss in its namespace). `--exp f8e`: unmarked, EF and CS6 (voice) behind the laptop's download and the Pis' transfer. `--exp f9`: the broker with EMQX's MQTT-SN gateway (UDP 1888, which the laptop's firewall must let in from the Wi-Fi), and the Pis' receivers taking their commands over MQTT-SN or MQTT (`pxrecv_sn.py`); the robots stay on MQTT. Unmarked, MQTT-SN, EF and MQTT-SN with EF on the quiet network; unmarked, MQTT-SN, CS6, MQTT-SN with CS6, and EF behind the download and the transfer. A marking marks the gateway's datagrams too. With `PXCAPTURE` set (host:port of `sniff_capture.ps1`'s marker listener) each run's start and end are marked in the over-the-air capture. The report adds the commands the Pis lost over MQTT-SN, and whether the losses came together. The report also analyses the late commands of quiet runs: whether they come together at a Pi's receivers, and how long the holds last. From F8b on, every run also keeps the transfer's TCP statistics and samples WSL's Wi-Fi queue ten times a second. `--receivers` runs with some receivers only (a check without the Pis). `--exp f10`: unmarked and EF on the quiet network, each with the commands leaving the laptop by its Wi-Fi or by its Ethernet. The laptop is on both at once, and the devices still reach the broker at its Wi-Fi address, so their own traffic crosses the air on either path. A policy rule sends WSL's traffic to the LAN through a table whose one route picks the interface, with the Wi-Fi address kept as the source. WSL's mirrored networking removes routes it did not set, so a guard checks every 0.25 s, puts the route back, and the run records each time it did. The report adds, per receiver group, EF against unmarked on each path and the ratio of the two. `--exp f12`: unmarked and EF on the quiet network, each with the publisher's Nagle's algorithm off (`TCP_NODELAY`) and on, with the capture. `--exp f13` to `f18` are the main experiments, ten repeats each, with `TCP_NODELAY` and the capture. F13: every mechanism, marking and load in one experiment (32 settings), the shaper at 12 Mbit/s. F14: unmarked and EF by the laptop's Wi-Fi, the same with the Pis' power saving off, and by its Ethernet. F16: unmarked and EF with opi14 beside the laptop. F17: F13's marked settings while the Pis have a Block Ack agreement for EF, and EF with robot 2's command published first in every tick (`ef-r2first`). F18: the marked settings on the quiet network while they have one for CS6. F14, F16, F17 and F18 send every device two pings marked with that class before each run (see the notes on the Wi-Fi runs below). `f8.py resummarise <data>` computes `results.jsonl` afresh from the runs' records, after a change to how a run is summarised. `f8.py compare <data A> <data B>` sets two experiments' settings side by side: the levels, and each setting's ratio to unmarked (Welch on logs, Holm over the groups) |
| `pxrecv_sn.py` | F9's receiver on the Pis: our earlier study's `pxrecv.py`, plus an MQTT-SN subscriber. A listen request with `"sn"` has the receiver take its topics through the broker's MQTT-SN gateway (QoS 0, by topic name) and report the session's counters after each dump. `f8.py --exp f9` copies it to `~/pxfresh` on the Pis and starts it there |
| `serial_capture.ps1` | Windows side of `f7.py --serial`: reads one robot's USB console, asking for its clock every 10 ms, and writes every line with the time it was read. DTR and RTS stay off, so the robot is not reset |
| `loop_probe.ps1` | Windows side of the loop check: asks a robot for its clock over USB about 60 times a second and logs each answer's round trip, to show whether its main loop pauses during a run |
| `run-batch.sh`, `hold.sh` | Start a batch detached from the terminal; keep WSL running until it ends |
| `wmm_check.sh` | Checks on the real Wi-Fi whether DSCP EF gets pings past a bulk download (WMM) |
| `ps_ping.py` | F8c's check that the Pis do not doze: idle pings every 0.5 s to the Pis and the robots, with the Pis' Wi-Fi power saving on, off, then on again (set back as found) |
| `sniffer/` | F9's over-the-air capture on a spare ESP32 (PlatformIO; build instructions in `platformio.ini`). The board listens on one channel in promiscuous mode and never transmits. It is given the access point's and the devices' addresses over USB at run time and keeps them in RAM only. It streams the frames to or from those devices, and the access point's beacons, as binary records in which each address is an index into that list. From F10 on it also keeps the CF-End frames whose BSSID is listed |
| `sniff_capture.ps1` | Windows side of the capture: sends the board its channel and addresses, then writes the board's records (`<out>.bin`), this host's clock against the bytes written (`<out>.idx`), and the markers that `f8.py` sends it at each run's start and end (`<out>.mk`, TCP on 127.0.0.1:5578) |
| `sniff_parse.py` | Decodes a capture into frames and summarises it; `--npz` keeps the frames as arrays (`<out>.frames.npz`) and the board's clock records (`<out>.clock.npz`) |
| `sniff_runs.py` | The capture per F9 run and device: how each device answered the access point's RTS, and the gaps in what it acknowledged (frames that came late, frames the access point gave up with a BAR, and gaps passed when the device's reorder timeout let the frames behind them go) |
| `sniff_holds.py` | Why EF made the Pis' commands late on the quiet network: the access point's RTS inside and outside the NAV that its Block Acks to the laptop set, the frames given up and the RTS before each BAR, the late commands against those gaps (on clocks aligned per run), the pauses over the air, and the access point's ADDBA requests with their airtime. From F10 on, also the CF-End frames, and each device's NAV modelled from the kept frames against its answers to the access point's RTS. It also replays the Pis' driver's reordering, as its source gives it (a window of 64 frames and one 100 ms timer), on the frames each Pi acknowledged, and counts the late commands that arrived as the driver let held frames go. `--by-device` gives the frames given up and the pauses per device, and per run the laptop's bursts, the CF-Ends and the frames given up, with their ratios between settings (F12). `--agreements` lists the runs in which the Pis had declined an agreement for the setting's class as a setting of their own (`ef~`); `--json` writes the counts |
| `sniff_cfend.py` | What the access point did at the moment of each of the laptop's CF-Ends: waited for it, or started a frame together with it, which the frames after it show; the Pis' answers to its next RTS in each case; its tries against the time left of the laptop's reservation; the robots' frames that met a CF-End; and for which device the access point had started with a CF-End, and for which after waiting for one, with the strength at which the sniffer hears each. Takes `--agreements` and `--json` too |
| `sniff_agreements.py` | The Block Ack agreements: for which traffic identifiers each device accepted or declined one since it joined the network, and per run whether it had one for the setting's class. Its `--json` file is what the other scripts take with `--agreements` |
| `sniff_gaveup.py` | The agreements that a Pi's Wi-Fi driver gave up again after too many timeouts of its reordering timer in a row: when, what followed, the longest row of timeouts in every setting, how many frames the Pi still sent before it fell silent, and with `--data` the runs in which it happened, by period: each computer's commands and the access point's BARs to it, by its place in the tick |
| `sniff_checks.py` | Checks of what the captures show. On the quiet network, per setting: what had set a Pi's modelled NAV when it answered all the same; after which share of the RTS that a Pi answered the sniffer saw its Block Ack, on which the replay of the Pis' driver rests; with `--data`, how late the commands came that the replay does not explain (most after TCP's retransmission timer); and in F14, for how long each Pi had announced that it slept. Under load: what the laptop got through while no receiver at all got a command, and how many of the download's packets the access point still held when the laptop's last one had come |
| `sniff_others.py` | Other devices' traffic during each run, from the sniffer's own counters: the frames it saw on the channel that were not to or from one of ours, and those the board lost |
| `sniff_split.py` | Splits a long capture into one part per repeat, so that each fits in memory; the analysis scripts take the parts' prefixes with commas between them |
| `adapters_log.ps1` | Windows side of F10's and F14's path check: the Wi-Fi's and the Ethernet's byte counters and link rates every second, until a stop file appears |
| `link_rates.py` | From that record, the rate at which the laptop sent in each run, against the frames that the access point gave up at the Pis (more of them, the faster the laptop's link) |
| `path_check.py` | F10's and F14's path check: per run, what each adapter sent in the stream's median second against the run's path, and the least share of its commands a receiver got |
| `robotcap.py` | F14's and F17's capture of the headers of the robots' TCP connections at the broker (time, direction, sequence numbers, window, flags, SACK blocks; no payload and no addresses). It only listens |
| `robot_stops.py` | What stopped a robot's commands: for each stop in `robotcap.py`'s record, whether a segment was lost and sent again (when, after which waits, and whether the broker's timer sent it), held on the way, or nothing was sent |
| `robot_frames.py` | The access point's frames to the robots in a capture: how many it gave up, how soon, and the state of the robot's link at the time |
| `nagle_local.sh` | Nagle's algorithm at the sender, on the laptop alone (the supplement's section on it): a fresh broker in Docker, F6's stream with the algorithm on and off and at QoS 1, with the broker's TCP counters around each run; a capture of the sender's segments with it on and off; and F7's sensing stream, on and off. Writes to `~/pxfresh/nagle-local` |
| `nagle_probe.py` | `nagle_local.sh`'s stream: F6's publisher and one receiver per topic, each in a process of its own on the laptop, so that sending and receiving share one clock. Per receiver, in the order of each tick's commands, the delay and the age |
| `wifi_tables.py` | The article's and the supplement's tables of the main experiments (F13 to F18), and the numbers the text quotes, from the experiments' records |
| `text_numbers.py` | The results that the article and its supplement give in the text and in their typed tables, recomputed by one rule each (`data/text_numbers.tsv`) from the processed data, and compared with what the text prints. `--collect` first reads what the processed data lack from the raw records (`data/analysis/run_facts.json`) |
| `paper_figures.py`, `paper_tables.py` | The article's and the supplement's data figures; the emulation's tables, in the article (the queues) and the supplement |
| `tcpcap.py`, `tcpana.py` | `nagle_local.sh`'s capture (TCP segments to or from the broker, with the kernel's timestamps and no addresses) and its analysis: the publisher's segments, their sizes, and how soon the broker acknowledged each |

The capture scripts take a list file of `name address role` lines (role 0 the access point, 1 a
device, 2 a device whose own RTS, CTS and ACK are not kept). It holds the devices' real addresses,
so it stays outside the repository and the published data. The scripts read only the names, in
order, so a copy with each address replaced by `-` serves for the analysis
(`capture/capture_names.txt` in the raw records of every experiment with a capture).

## Running

All as root in WSL; the runner needs `nsenter`, `iperf3` and `/root/pxenv` (paho-mqtt, for
`sampler.py`).

```sh
# the back-end image of the PeraSwarm testbed, tagged peraswarm/backend:fresh (its source is not
# part of this repository)
bash experiments/fresh/stack.sh up 4
# detached and resumable; stop after the running jobs with: touch ~/pxfresh/main/STOP
bash experiments/fresh/run-batch.sh main 4 f1 f2 f4 f5 observer
# F3 (MQTT-SN): its pilot first, then the batch
bash experiments/fresh/run-batch.sh pilot-sn 4 pilot-sn
bash experiments/fresh/run-batch.sh f3 4 f3
# the tables, over both batches
/root/pxenv/bin/python experiments/fresh/analyze.py ~/pxfresh/main ~/pxfresh/f3 ~/pxfresh/analysis
# the hardware runs on the home Wi-Fi (the earlier study's broker, `px1-mq`, is stopped meanwhile); resumable
/root/pxenv/bin/python experiments/fresh/f6.py run --repeats 5
/root/pxenv/bin/python experiments/fresh/f7.py run --repeats 5
/root/pxenv/bin/python experiments/fresh/f8.py run --repeats 5
/root/pxenv/bin/python experiments/fresh/f8.py run --exp f8b --repeats 5
/root/pxenv/bin/python experiments/fresh/f8.py run --exp f8c --repeats 5   # switches the Pis' Wi-Fi power saving
/root/pxenv/bin/python experiments/fresh/ps_ping.py   # F8c's ping check; switches the Pis' power saving too
/root/pxenv/bin/python experiments/fresh/f8.py run --exp f8d --repeats 5
/root/pxenv/bin/python experiments/fresh/f8.py run --exp f8e --repeats 5
# F9 (MQTT-SN on the Pis; UDP 1888 let in) with the over-the-air capture: first, on Windows, the
# sniffer board (flashed from sniffer/)
#   powershell -File sniff_capture.ps1 -Port COM6 -Macs <list> -Channel 7 -Out <dir>\cap -StopFlag <dir>\STOP
# then in WSL the runs, which mark the capture (leave PXCAPTURE out to run without one); touch
# <dir>/STOP after them
PXCAPTURE=127.0.0.1:5578 /root/pxenv/bin/python experiments/fresh/f8.py run --exp f9 --repeats 5
# the capture: decode it once, then per run, then EF's holds against the runs
/root/pxenv/bin/python experiments/fresh/sniff_parse.py <dir>/cap <list> --npz > <dir>/summary.txt
/root/pxenv/bin/python experiments/fresh/sniff_runs.py <dir>/cap <list> > <dir>/runs.md
/root/pxenv/bin/python experiments/fresh/sniff_holds.py <dir>/cap <list> ~/pxfresh/f9 > <dir>/holds.md
# F10: the laptop on its Wi-Fi and its Ethernet at once, the capture as for F9, and on Windows the
# adapters' counters meanwhile
#   powershell -File adapters_log.ps1 -Out <dir>\adapters.csv -StopFlag <dir>\adapters.STOP
PXCAPTURE=127.0.0.1:5578 /root/pxenv/bin/python experiments/fresh/f8.py run --exp f10 --repeats 5
/root/pxenv/bin/python experiments/fresh/path_check.py ~/pxfresh/f10 <dir>/adapters.csv
/root/pxenv/bin/python experiments/fresh/sniff_holds.py <dir>/cap <list> ~/pxfresh/f10 > <dir>/holds.md
# two experiments' settings side by side
/root/pxenv/bin/python experiments/fresh/f8.py compare ~/pxfresh/f8c ~/pxfresh/f8d
# each setting against QoS 0, paired by repeat (F6; f8.py report includes it)
/root/pxenv/bin/python experiments/fresh/f6.py paired ~/pxfresh/f6
# F11: F6's main comparisons ten times, the publisher with TCP_NODELAY, two settings without it
/root/pxenv/bin/python experiments/fresh/f6.py --exp f11 run --repeats 10 --nodelay --only \
  q0-quiet,q0-nagle-quiet,q1-quiet,ef-quiet,ef-nagle-quiet,q0-bulk,q0-nagle-bulk,newest-bulk,expire-bulk,ef-bulk
/root/pxenv/bin/python experiments/fresh/f6.py --exp f11 report > ~/pxfresh/f11/report.md
/root/pxenv/bin/python experiments/fresh/f6.py --exp f11 paired > ~/pxfresh/f11/paired.md
/root/pxenv/bin/python experiments/fresh/f6.py --exp f11 paired --by-device > ~/pxfresh/f11/paired_by_device.md
# F12: the capture as for F10, on the network's channel at the time
PXCAPTURE=127.0.0.1:5578 /root/pxenv/bin/python experiments/fresh/f8.py run --exp f12 --repeats 5
/root/pxenv/bin/python experiments/fresh/sniff_holds.py <dir>/cap <list> ~/pxfresh/f12 --by-device > <dir>/holds_by_device.md
# the main experiments (F13 to F18, F15 below): the capture as for F10, for F14 the adapters' counters too
PXCAPTURE=127.0.0.1:5578 /root/pxenv/bin/python experiments/fresh/f8.py run --exp f13 --repeats 10
# its analysis: split and decode it, find the agreements, then the scripts on all the parts at once
P=$(/root/pxenv/bin/python experiments/fresh/sniff_split.py <dir>/cap <dir>/parts/cap)
for p in ${P//,/ }; do /root/pxenv/bin/python experiments/fresh/sniff_parse.py $p <list> --npz; done
/root/pxenv/bin/python experiments/fresh/sniff_agreements.py <dir>/cap <list> --json <dir>/agreements.json
/root/pxenv/bin/python experiments/fresh/sniff_holds.py $P <list> ~/pxfresh/f13 --agreements <dir>/agreements.json --json <dir>/holds.json
/root/pxenv/bin/python experiments/fresh/sniff_cfend.py $P <list> --by-run --agreements <dir>/agreements.json --json <dir>/cfend.json
/root/pxenv/bin/python experiments/fresh/sniff_checks.py $P <list> --agreements <dir>/agreements.json --holds <dir>/holds.json --data ~/pxfresh/f13 --json <dir>/checks.json > <dir>/checks.md
/root/pxenv/bin/python experiments/fresh/sniff_gaveup.py <dir>/cap <list> --data ~/pxfresh/f13 --json <dir>/gaveup.json > <dir>/gaveup.md
# the robots' frames in it; and, for F14 and F17, the headers of their TCP connections, recorded during the runs
/root/pxenv/bin/python experiments/fresh/robot_frames.py ~/pxfresh/f13 --json <dir>/robot_frames.json
python3 experiments/fresh/robotcap.py ~/pxfresh/f17/tcp/robots --data ~/pxfresh/f14   # as root, during the runs; --data: earlier runs, for the robots' addresses
/root/pxenv/bin/python experiments/fresh/robot_stops.py ~/pxfresh/f17 --json ~/pxfresh/f17/tcp/robot_stops.json
# over all experiments: the laptop's link rate (<logs>/<experiment>/adapters.csv), and other devices' traffic
/root/pxenv/bin/python experiments/fresh/link_rates.py data <logs> --json data/analysis/link_rates.json
/root/pxenv/bin/python experiments/fresh/sniff_others.py f13=$P --json data/analysis/others.json   # and f14=..., as many as there are
# the tables, from a folder with each experiment's results.jsonl and capture/*.json
/root/pxenv/bin/python experiments/fresh/wifi_tables.py --data data --out out
/root/pxenv/bin/python experiments/fresh/text_numbers.py --data data --collect ~/pxfresh --logs <logs>   # data/analysis/run_facts.json
/root/pxenv/bin/python experiments/fresh/text_numbers.py --data data   # the results in the text
# Nagle's algorithm on the laptop alone (no Pis or robots needed)
bash experiments/fresh/nagle_local.sh
/root/pxenv/bin/python experiments/fresh/tcpana.py ~/pxfresh/nagle-local/cap-q0.txt
# F7 on USB power: first, on Windows, one capture per robot (robot 0 on COM3, robot 2 on COM4)
#   powershell -File serial_capture.ps1 -Port COM3 -Out <dir>\robot0.txt -StopFlag <dir>\STOP
# then in WSL, with <dir> as /mnt/c/...; touch <dir>/STOP after the runs
/root/pxenv/bin/python experiments/fresh/f7.py run --repeats 5 --serial <dir>
/root/pxenv/bin/python experiments/fresh/f7.py report ~/pxfresh/f7 --serial <dir>
/root/pxenv/bin/python experiments/fresh/f7.py run --exp f15 --repeats 10 --serial <dir>   # F15
```

Four stacks use CPUs 1–12. The bulk transfers and the samplers run on CPUs 13–15
(`--aux-cpus`), and the database and the runner on CPU 0.

WSL stops (and with it the containers) once no `wsl.exe` session is attached. A long batch
therefore needs one kept open on the Windows side: `hold.sh` keeps one open while the batch's
runner runs, and then returns.

```powershell
wsl.exe -d Ubuntu-24.04 -u root -- bash /mnt/c/<repo>/experiments/fresh/hold.sh main
```

A run's robots connect to the broker port of its mechanism, through the back end's
`channel.robotPort` option. Every run uses `TCP_NODELAY` (the back end's `channel.tcpNoDelay`
option), as our earlier study's final runs did; MQTT.js leaves Nagle's algorithm on. On the Wi-Fi,
F6–F10's publisher left it on; F11's to F18's turned it off, except in the `-nagle` settings.
In F3 the robots use MQTT-SN over UDP
instead, through the broker's gateway on port 1888 (`channel.robotProtocol`); the back end still publishes over MQTT.

## Notes on the Wi-Fi runs

- **Set your own addresses.** The scripts for the Wi-Fi hold the addresses that our home network gave the
  devices (`f6.py`, `f8.py`, `esp32_check.py`, `ps_ping.py`, `pxrecv_sn.py`, `wmm_check.sh` and
  `experiments/hw/tools/pxrecv.py`): put those of your computers, robots and broker there.
- **The Block Ack agreements decide what a priority marking costs.** A device accepts an agreement
  for only the first few traffic identifiers the access point asks it about after it has joined
  the network (the Pis four, the robots two), and declines the rest until it joins again. Before F14
  all five devices were therefore restarted, and the Pis again before F16 and during F17 (see the
  next note). In these experiments every device gets two pings marked EF before each run, so that EF
  takes a place before another class does. `sniff_agreements.py` shows which classes have one.
- **MQTT-SN marked EF can take a Pi down where EF has an agreement.** The Pis' Wi-Fi driver gives an agreement
  up after more than 60 timeouts in a row, which only this setting reached, and one to two minutes later
  the Pi answers nothing any more until its power is cut. The cause is a fault in the driver: to end the
  agreement, `send_delba()` queues a record of 9 bytes, which `sprdwl_do_work()` reads as 18 bytes, following
  a pointer that was never set. This stops the queue through which the driver answers the access point and
  takes its 800 send buffers back, and the Pis sent about 800 more frames before they fell silent. A run
  made to see it, with the Pis' kernel logs kept, shows the fault there: a null pointer dereference in
  `find_ba_node()`, called from `sprdwl_do_work()`. F17 therefore leaves the setting out after its second
  repeat (`--only` with all the others).
  `sniff_gaveup.py` finds such cases in a capture.
- **A run is made again only when a device or the router dropped out, or the harness failed**, never
  for its values. A repeat that the router's restart interrupted is made again from its start, as
  the router then chooses its channel afresh.
- **The cable's path carries only connections that the devices opened.** What WSL itself opens to a
  device there (ssh, pings) gets no answer, so `f8.py` does all of that over the Wi-Fi's path.
- The laptop stays on its charger (on battery its Wi-Fi adapter saves power), and the network idle.

## Notes on the emulated link

- **One segment per packet.** While a link is set, the broker's interface gets `gso_max_segs 1`.
  Otherwise TCP hands the queue packets of several segments each: a bulk transfer then filled
  a "1000-packet" FIFO with about 3 MB, twice what 1000 packets on a real link hold.
- **Bulk transfers start 20 s before a run.** A transfer needs 20–30 s to fill the FIFO at
  2 Mbit/s, and the runs measure a network on which a download has been going on for a while.
- **The robots connect in parallel** (back end), with a 60 s timeout. Behind a full FIFO each
  connection needs two crossings of the queue (CONNACK, SUBACK) before its run starts. Connecting
  one robot after another, with the old 15 s timeout, left robots out of the run.
- **The 1 Mbit/s baseline is close to our earlier study's.** Three single runs with QoS 0 (random
  walk, seed 1) gave mean ages of 391–429 ms and 99th percentiles of 762–805 ms. That study
  had 393 and 750 ms over both behaviours, with netem's own rate limit.
