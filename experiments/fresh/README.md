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
| `sampler.py` | Samples every queue at 10 Hz during a run: EMQX sessions (queued, in flight, mailbox), the broker's TCP sockets (not yet sent, unacknowledged), the robots' sockets (not yet read), and the qdisc backlog. With `--gateway` (MQTT-SN runs) it samples the gateway's sessions, its one UDP socket (bytes still below it, against its send buffer) and the broker's UDP counters instead of the TCP sockets |
| `probe.py` | A stand-alone command stream with the back end's topic and payload shapes: N receivers, the age at every tick. Checks mechanisms in seconds, without the simulation |
| `queues.py` | Summarises a run's queue samples: mean and maximum per layer, and the sessions' listener and limits |
| `analyze.py` | The measures per run of one or more batches (`runs.csv`), the cell means with 95% confidence intervals (`cells.csv`), and each mechanism's paired effect against QoS 0 on the same link, behaviour and seed, Holm-corrected (`effects.csv`); `summary.md` has the tables |
| `esp32_check.py` | The newest-only mechanism with the two ESP32 robots on the real Wi-Fi, with and without a bulk download through the access point. The robots only listen and stand still |
| `f6.py` | F6, the mechanisms on the real Wi-Fi: a 10-robot, 60 Hz command stream from the laptop to the two ESP32 robots and eight receivers on the Pis (the AoI paper's `pxrecv.py`, run from `~/pxfresh` there). Six session and marking settings, on the quiet network and behind a bulk download to a Pi. The robots only listen and stand still. The publisher (paho-mqtt) leaves Nagle's algorithm on; `--nodelay` sets `TCP_NODELAY` on its socket, as the back end set it in emulation, except in the settings `q0-nagle` and `ef-nagle`, which run only when `--only` names them. `--exp f11` keeps the data in `~/pxfresh/f11` (F11: ten repeats, `--nodelay`). `paired --by-device` compares opi14 and opi20 apart, and `--control` against another setting than QoS 0 |
| `f7.py` | F7, robots acting on the sensing stream: the two ESP32 robots run a probe program (stored on them through their `program` topic) on a 10 Hz sensing stream from the laptop. QoS 0 with and without EF marking, on the quiet network and behind a bulk download to a Pi. One broker serves all the runs. By default each tick the program logs the newest sensing message's tag and its odometer, and drives at a speed set by that tag; the ticks are timed from the log messages' arrivals. With `--serial` (the runs of 25 December 2026: no batteries, wheels kept still) it logs a tag only at its first use, and the ticks are timed on the robots' USB consoles, which `serial_capture.ps1` reads meanwhile |
| `f8.py` | F8, where the commands wait on the Wi-Fi: F6's stream and receivers at QoS 0, unmarked, marked EF, or with the laptop's Wi-Fi traffic shaped by HTB (20 Mbit/s) with fq_codel under it, in WSL. On the quiet network, behind F6's download from the laptop to opi21, and behind a transfer from opi20 to opi21 that never passes the laptop. `--exp f8b`: behind the download only, with and without the shaper, each with a FIFO or fq_codel. `--exp f8c`: on the quiet network, QoS 0 and EF with the Pis' Wi-Fi power saving on and off (switched with `iw` at run time and set back at the end). `--exp f8d`: on the quiet network, unmarked, EF, CS1, CS4 and CS6, keeping the broker's TCP statistics per connection (ss in its namespace). `--exp f8e`: unmarked, EF and CS6 (voice) behind the laptop's download and the Pis' transfer. `--exp f9`: the broker with EMQX's MQTT-SN gateway (UDP 1888, which the laptop's firewall must let in from the Wi-Fi), and the Pis' receivers taking their commands over MQTT-SN or MQTT (`pxrecv_sn.py`); the robots stay on MQTT. Unmarked, MQTT-SN, EF and MQTT-SN with EF on the quiet network; unmarked, MQTT-SN, CS6, MQTT-SN with CS6, and EF behind the download and the transfer. A marking marks the gateway's datagrams too. With `PXCAPTURE` set (host:port of `sniff_capture.ps1`'s marker listener) each run's start and end are marked in the over-the-air capture. The report adds the commands the Pis lost over MQTT-SN, and whether the losses came together. The report also analyses the late commands of quiet runs: whether they come together at a Pi's receivers, and how long the holds last. From F8b on, every run also keeps the transfer's TCP statistics and samples WSL's Wi-Fi queue ten times a second. `--receivers` runs with some receivers only (a check without the Pis). `--exp f10`: unmarked and EF on the quiet network, each with the commands leaving the laptop by its Wi-Fi or by its Ethernet. The laptop is on both at once, and the devices still reach the broker at its Wi-Fi address, so their own traffic crosses the air on either path. A policy rule sends WSL's traffic to the LAN through a table whose one route picks the interface, with the Wi-Fi address kept as the source. WSL's mirrored networking removes routes it did not set, so a guard checks every 0.25 s, puts the route back, and the run records each time it did. The report adds, per receiver group, EF against unmarked on each path and the ratio of the two. `--exp f12`: unmarked and EF on the quiet network, each with the publisher's Nagle's algorithm off (`TCP_NODELAY`) and on, with the capture. `f8.py resummarise <data>` computes `results.jsonl` afresh from the runs' records, after a change to how a run is summarised. `f8.py compare <data A> <data B>` sets two experiments' settings side by side: the levels, and each setting's ratio to unmarked (Welch on logs, Holm over the groups) |
| `pxrecv_sn.py` | F9's receiver on the Pis: the AoI paper's `pxrecv.py`, plus an MQTT-SN subscriber. A listen request with `"sn"` has the receiver take its topics through the broker's MQTT-SN gateway (QoS 0, by topic name) and report the session's counters after each dump. `f8.py --exp f9` copies it to `~/pxfresh` on the Pis and starts it there |
| `serial_capture.ps1` | Windows side of `f7.py --serial`: reads one robot's USB console, asking for its clock every 10 ms, and writes every line with the time it was read. DTR and RTS stay off, so the robot is not reset |
| `loop_probe.ps1` | Windows side of the loop check: asks a robot for its clock over USB about 60 times a second and logs each answer's round trip, to show whether its main loop pauses during a run |
| `run-batch.sh`, `hold.sh` | Start a batch detached from the terminal; keep WSL running until it ends |
| `wmm_check.sh` | Checks on the real Wi-Fi whether DSCP EF gets pings past a bulk download (WMM) |
| `ps_ping.py` | F8c's check that the Pis do not doze: idle pings every 0.5 s to the Pis and the robots, with the Pis' Wi-Fi power saving on, off, then on again (set back as found) |
| `sniffer/` | F9's over-the-air capture on a spare ESP32 (PlatformIO; build instructions in `platformio.ini`). The board listens on one channel in promiscuous mode and never transmits. It is given the access point's and the devices' addresses over USB at run time and keeps them in RAM only. It streams the frames to or from those devices, and the access point's beacons, as binary records in which each address is an index into that list. From F10 on it also keeps the CF-End frames whose BSSID is listed |
| `sniff_capture.ps1` | Windows side of the capture: sends the board its channel and addresses, then writes the board's records (`<out>.bin`), this host's clock against the bytes written (`<out>.idx`), and the markers that `f8.py` sends it at each run's start and end (`<out>.mk`, TCP on 127.0.0.1:5578) |
| `sniff_parse.py` | Decodes a capture into frames and summarises it; `--npz` keeps the frames as arrays (`<out>.frames.npz`) and the board's clock records (`<out>.clock.npz`) |
| `sniff_runs.py` | The capture per F9 run and device: how each device answered the access point's RTS, and the gaps in what it acknowledged (frames that came late, frames the access point gave up with a BAR, and gaps passed when the device's reorder timeout let the frames behind them go) |
| `sniff_holds.py` | Why EF made the Pis' commands late on the quiet network: the access point's RTS inside and outside the NAV that its Block Acks to the laptop set, the frames given up and the RTS before each BAR, the late commands against those gaps (on clocks aligned per run), the pauses over the air, and the access point's ADDBA requests with their airtime. From F10 on, also the CF-End frames, and each device's NAV modelled from the kept frames against its answers to the access point's RTS. `--by-device` gives the frames given up and the pauses per device, and per run the laptop's bursts, the CF-Ends and the frames given up, with their ratios between settings (F12) |
| `adapters_log.ps1` | Windows side of F10's path check: the Wi-Fi's and the Ethernet's byte counters every second, until a stop file appears |
| `path_check.py` | F10's path check: per run, what each adapter sent during the stream against the run's path, and the least share of its commands a receiver got |
| `nagle_local.sh` | Nagle's algorithm at the sender, on the laptop alone (the paper's Section S3): a fresh broker in Docker, F6's stream with the algorithm on and off and at QoS 1, with the broker's TCP counters around each run; a capture of the sender's segments with it on and off; and F7's sensing stream, on and off. Writes to `~/pxfresh/nagle-local` |
| `nagle_probe.py` | `nagle_local.sh`'s stream: F6's publisher and one receiver per topic, each in a process of its own on the laptop, so that sending and receiving share one clock. Per receiver, in the order of each tick's commands, the delay and the age |
| `tcpcap.py`, `tcpana.py` | `nagle_local.sh`'s capture (TCP segments to or from the broker, with the kernel's timestamps and no addresses) and its analysis: the publisher's segments, their sizes, and how soon the broker acknowledged each |

The capture scripts take a list file of `name address role` lines (role 0 the access point, 1 a
device, 2 a device whose own RTS, CTS and ACK are not kept). It holds the devices' real addresses,
so it stays outside the repository and the published data. The scripts read only the names, in
order, so a copy with each address replaced by `-` serves for the analysis
(`capture/capture_names.txt` in the raw records of F9, F10 and F12).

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
# the hardware runs on the home Wi-Fi (px1-mq is stopped meanwhile); resumable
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
# Nagle's algorithm on the laptop alone (no Pis or robots needed)
bash experiments/fresh/nagle_local.sh
/root/pxenv/bin/python experiments/fresh/tcpana.py ~/pxfresh/nagle-local/cap-q0.txt
# F7 on USB power: first, on Windows, one capture per robot (robot 0 on COM3, robot 2 on COM4)
#   powershell -File serial_capture.ps1 -Port COM3 -Out <dir>\robot0.txt -StopFlag <dir>\STOP
# then in WSL, with <dir> as /mnt/c/...; touch <dir>/STOP after the runs
/root/pxenv/bin/python experiments/fresh/f7.py run --repeats 5 --serial <dir>
/root/pxenv/bin/python experiments/fresh/f7.py report ~/pxfresh/f7 --serial <dir>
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
option), as the AoI paper's final runs did; MQTT.js leaves Nagle's algorithm on. On the Wi-Fi,
F6–F10's publisher left it on; F11's and F12's turned it off, except in the `-nagle` settings.
In F3 the robots use MQTT-SN over UDP
instead, through the broker's gateway on port 1888 (`channel.robotProtocol`); the back end still publishes over MQTT.

## Notes on the emulated link

- **One segment per packet.** While a link is set, the broker's interface gets `gso_max_segs 1`.
  Otherwise TCP hands the queue packets of several segments each: a bulk transfer then filled
  a "1000-packet" FIFO with about 3 MB, twice what 1000 packets on a real link hold.
- **Bulk transfers start 20 s before a run.** A transfer needs 20–30 s to fill the FIFO at
  2 Mbit/s, and the runs measure a network on which a download has been going on for a while.
- **The robots connect in parallel** (back end), with a 60 s timeout. Behind a full FIFO each
  connection needs two crossings of the queue (CONNACK, SUBACK) before its run starts. Connecting
  one robot after another, with the old 15 s timeout, left robots out of the run.
- **The 1 Mbit/s baseline is close to the AoI paper's.** Three single runs with QoS 0 (random
  walk, seed 1) gave mean ages of 391–429 ms and 99th percentiles of 762–805 ms. The AoI paper
  had 393 and 750 ms over both behaviours, with netem's own rate limit.
