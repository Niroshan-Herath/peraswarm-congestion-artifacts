# Keeping MQTT commands fresh on congested links and Wi-Fi: artifacts

Experiment scripts, analysis code and processed data behind the article *Where Robot Commands
Wait: Keeping MQTT Commands Fresh on Congested Links and Wi-Fi* by Niroshan Herath, Isuru Nawinne
and Roshan G. Ragel (Department of Computer Engineering, University of Peradeniya).

The study asks where the commands to robots wait when their network congests, and which
mechanism keeps them fresh. In emulation (F1-F5: 1,382 runs of 60 s), the controller of the
PeraSwarm testbed commands ten virtual robots at 60 Hz through a real EMQX 5.8.8 broker and TCP
stack, over a robots' link that is rate-limited, delayed, lossy or shared with a bulk TCP
transfer, and every queue on the path is sampled during the run. The mechanisms act at the
broker (QoS 1 sessions that keep only the newest command, message expiry), in the transport
(MQTT-SN over UDP) and in the network (fq_codel or strict priority at the bottleneck). On a home
2.4 GHz Wi-Fi network (1,062 runs), a stream of the same rate goes from the laptop that runs the broker to
two ESP32 robots and eight receivers on three single-board computers, under DSCP markings, a
shaper with fq_codel, or MQTT-SN, while an ESP32 records the frames over the air.

The Wi-Fi experiments are of two kinds. The preliminary ones (F6-F12, 430 runs) came first and tried the
mechanisms a few at a time, in eleven experiments of five repeats (F11 ten), with the sender's Nagle's
algorithm on until F11; a test on the laptop alone shows how that algorithm held commands at the sender.
The main ones (F13-F18, 632 runs), which the article reports, have the algorithm off, as the controller
had it in emulation, and run every setting ten times (one of F17's twice). F13 holds every mechanism,
marking and load in one experiment. F14 sends the commands out by the laptop's Wi-Fi or its Ethernet, and
switches the single-board computers' power saving. F15 measures at the robots' actuators. F16 puts
one computer beside the laptop. F17 and F18 run the marked settings with a chosen class holding the
computers' last Block Ack agreement, which turned out to decide what a priority marking costs on a
quiet network.

| Path | What |
|---|---|
| [`experiments/fresh/`](experiments/fresh/README.md) | The harness of both settings, as it ran (*fresh*, the study's working name, also names its data folders, `~/pxfresh`): stack set-up, link emulation, run plans and runner, the queue sampler, the Wi-Fi experiments, the sniffer's firmware and the capture analysis, the analysis, and the scripts that draw the article's data figures and the supplement's tables |
| `experiments/aoi/`, `experiments/hw/tools/` | Files reused unchanged from the artifacts of our earlier study on the same testbed ([peraswarm-aoi-artifacts](https://github.com/Niroshan-Herath/peraswarm-aoi-artifacts)): the arena, robot and behaviours (`design.mjs`), the per-run measures and the statistics (`analysis/collect.py`, `analysis/stats.py`), and the receiver run on the single-board computers (`pxrecv.py`) |
| [`data/`](data/README.md) | Processed records: the emulation's tables per run, per cell and per effect, each Wi-Fi experiment's results per run, paired comparisons, report and capture analysis, the test of Nagle's algorithm on the laptop alone, and the record of a fault in the single-board computers' Wi-Fi driver |

The raw records (every run's message and queue logs, the receivers' arrival records, the robots'
console logs and the over-the-air captures, with every device address replaced by an index) are
archived separately on Zenodo:
[doi:10.5281/zenodo.25648959](https://doi.org/10.5281/zenodo.25648959).

The PeraSwarm testbed itself (back end, robot firmware) is under active development and is not
part of this repository; the experiment scripts drive it through its web API and its MQTT topics.
Its source at the state used in the article is available from the authors on request.

## Reproducing the results

The data figures (Figs. 2, 3, 5, S1 and S2), the emulation's tables (but the two of mean ages and of the
findings, which are typed) and those of the main Wi-Fi experiments are generated from `data/`. With Python 3.12 and the packages in
[`requirements.txt`](requirements.txt), from the repository root:

```bash
pip install -r requirements.txt
python experiments/fresh/paper_figures.py --data data --out out
python experiments/fresh/paper_tables.py --data data/analysis --out out/s_emulation.tex
python experiments/fresh/wifi_tables.py --data data --out out --numbers out/numbers.md
python experiments/fresh/text_numbers.py --data data
```

The first three scripts write into `out/`, where `numbers.md` sums up the main Wi-Fi experiments. The last one is
for the results that the article and its supplement give in the text and in the tables that are not
generated: [`data/text_numbers.tsv`](data/text_numbers.tsv) has a rule for each of them, and the
script recomputes every rule from `data/` and compares it with the printed value. A few results of
the supplement stand only in the raw records (F14's path check, the length of the frames that took
the computers' first agreements, F6's repeat and its loop check, and an earlier attempt at F7). The
capture analysis in `data/nagle-local/` is regenerated with

```bash
python experiments/fresh/tcpana.py data/nagle-local/cap-q0.txt
python experiments/fresh/tcpana.py data/nagle-local/cap-q0nd.txt
```

From the raw records on Zenodo, unpacked into `raw/`, these commands make the rest of `data/` again.
They write into `out/` in the same layout, so that `diff -r data out` compares the two (the paired
comparisons are written beside the runs, in `raw/wifi/`):

```bash
mkdir -p raw out/analysis
tar -xf peraswarm-congestion-emulation-raw.tar.gz -C raw
tar -xf peraswarm-congestion-wifi-raw.tar.xz -C raw

# the emulation's tables (runs.csv, cells.csv, effects.csv, summary.md)
python experiments/fresh/analyze.py raw/emulation/main raw/emulation/f3 out/analysis

# the Wi-Fi experiments' reports and paired comparisons
for e in f6 f7 f8 f8b f8c f8d f8e f9 f10 f11 f12 f13 f14 f15 f16 f17 f18; do
  mkdir -p out/$e
  case $e in
    f6|f11) python experiments/fresh/f6.py report raw/wifi/$e > out/$e/report.md ;;
    f7|f15) python experiments/fresh/f7.py report raw/wifi/$e --serial raw/wifi/$e/serial > out/$e/report.md ;;
    *)      python experiments/fresh/f8.py report raw/wifi/$e > out/$e/report.md ;;
  esac
done
python experiments/fresh/f6.py paired raw/wifi/f11 > out/f11/paired.md
python experiments/fresh/f6.py paired raw/wifi/f11 --by-device > out/f11/paired_by_device.md
python experiments/fresh/f6.py paired raw/wifi/f11 --by-device --control ef-nagle > out/f11/paired_by_device_ef-nagle.md

# the over-the-air captures: the agreements and the ones given up; then the capture decoded (those of F9, F10 and F12 come
# decoded, the others are first split into one part per repeat) and its analyses over all parts at once
for e in f9 f10 f12 f13 f14 f16 f17 f18; do
  C=raw/wifi/$e/capture; N=$C/capture_names.txt; O=out/$e/capture; A=$O/agreements.json; mkdir -p $O $C/parts
  python experiments/fresh/sniff_agreements.py $C/cap_$e $N --json $A > $O/agreements.md
  python experiments/fresh/sniff_gaveup.py $C/cap_$e $N --data raw/wifi/$e --json $O/gaveup.json > $O/gaveup.md
  P=$C/cap_$e
  case $e in f13|f14|f16|f17|f18)
    P=$(python experiments/fresh/sniff_split.py $C/cap_$e $C/parts/cap)
    for p in ${P//,/ }; do python experiments/fresh/sniff_parse.py $p $N --npz > $p.txt; done ;;
  esac
  python experiments/fresh/sniff_runs.py $P $N > $O/runs.md
  python experiments/fresh/sniff_holds.py $P $N raw/wifi/$e --agreements $A --json $O/holds.json > $O/holds.md
  python experiments/fresh/sniff_holds.py $P $N raw/wifi/$e --agreements $A --by-device > $O/holds_by_device.md
  case $e in f9) continue ;; esac   # its capture has no CF-End frames
  python experiments/fresh/sniff_cfend.py $P $N --by-run --agreements $A --json $O/cfend.json > $O/cfend.md
  case $e in f13|f14|f16|f17|f18)
    python experiments/fresh/sniff_checks.py $P $N --agreements $A --holds $O/holds.json --data raw/wifi/$e --json $O/checks.json > $O/checks.md
    python experiments/fresh/robot_frames.py raw/wifi/$e --json $O/robot_frames.json ;;
  esac
done
for e in f14 f16 f17; do python experiments/fresh/robot_stops.py raw/wifi/$e --json out/$e/robot_stops.json; done

# over all experiments: other devices' frames, and the laptop's link rate against the frames given up
parts() { ls raw/wifi/$1/capture/parts/cap-r*.clock.npz | sed 's/\.clock\.npz$//' | sort -V | paste -sd,; }
python experiments/fresh/sniff_others.py $(for e in f9 f10 f12; do echo $e=raw/wifi/$e/capture/cap_$e; done) \
  $(for e in f13 f14 f16 f17 f18; do echo $e=$(parts $e); done) --json out/analysis/others.json > out/analysis/others.md
python experiments/fresh/link_rates.py data raw/wifi --json out/analysis/link_rates.json > out/analysis/link_rates.md
# what the text needs from the raw records (this one writes data/analysis/run_facts.json itself)
python experiments/fresh/text_numbers.py --data data --collect raw/wifi --logs raw/wifi

# the run that shows the fault in the computers' Wi-Fi driver
C=raw/wifi/driver-fault/capture; mkdir -p out/driver-fault
python experiments/fresh/sniff_gaveup.py $C/cap_hang $C/capture_names.txt --data raw/wifi/driver-fault --json out/driver-fault/gaveup.json > out/driver-fault/gaveup.md

# F10's and F14's path check: which adapter carried each run
python experiments/fresh/path_check.py raw/wifi/f10 raw/wifi/f10/adapters_traffic.csv
python experiments/fresh/path_check.py raw/wifi/f14 raw/wifi/f14/adapters.csv
```

The captures took about 35 minutes on our laptop, one after the other, and F13's needs
under 4.5 GB of memory; the emulation's tables take a few minutes and the reports one. Running the experiments
themselves needs the testbed's back end, two ESP32 robots on its firmware 1.0.3, the
single-board computers and a spare ESP32 for the capture; see
[`experiments/fresh/README.md`](experiments/fresh/README.md).

## Licence

The code is released under the MIT licence ([`LICENSE`](LICENSE)); the data in `data/` under
Creative Commons Attribution 4.0 International ([`data/LICENSE.md`](data/LICENSE.md)).

## Citation

If you use these artifacts, please cite the article and this archive
([`CITATION.cff`](CITATION.cff)).
