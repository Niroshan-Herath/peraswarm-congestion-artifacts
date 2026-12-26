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
2.4 GHz Wi-Fi network (F6-F12: 430 runs), the same stream goes from the laptop that runs the
broker to two ESP32 robots and eight receivers on three single-board computers, under DSCP
markings, a shaper with fq_codel, or MQTT-SN, while an ESP32 records the frames over the air.
F11 repeats the main Wi-Fi comparisons ten times with the sender's Nagle's algorithm off, as the
controller had it in emulation, and a test on the laptop alone shows how the algorithm held
commands at the sender. F12 records the air again with the algorithm off and on, to show why
EF's cost on the quiet network depends on it.

| Path | What |
|---|---|
| [`experiments/fresh/`](experiments/fresh/README.md) | The harness of both settings, as it ran (*fresh*, the study's working name, also names its data folders, `~/pxfresh`): stack set-up, link emulation, run plans and runner, the queue sampler, the Wi-Fi experiments, the sniffer's firmware and the capture analysis, the analysis, and the scripts that draw the article's data figures and the supplement's emulation tables |
| `experiments/aoi/`, `experiments/hw/tools/` | Files reused unchanged from the artifacts of our earlier study on the same testbed ([peraswarm-aoi-artifacts](https://github.com/Niroshan-Herath/peraswarm-aoi-artifacts)): the arena, robot and behaviours (`design.mjs`), the per-run measures and the statistics (`analysis/collect.py`, `analysis/stats.py`), and the receiver run on the single-board computers (`pxrecv.py`) |
| [`data/`](data/README.md) | Processed records: the emulation's tables per run, per cell and per effect, each Wi-Fi experiment's results per run, paired comparisons, report and capture analysis, and the test of Nagle's algorithm on the laptop alone |

The raw records (every run's message and queue logs, the receivers' arrival records, the robots'
console logs and the over-the-air capture, with every device address replaced by an index) are
archived separately on Zenodo:
[doi:10.5281/zenodo.25648959](https://doi.org/10.5281/zenodo.25648959).

The PeraSwarm testbed itself (back end, robot firmware) is under active development and is not
part of this repository; the experiment scripts drive it through its web API and its MQTT topics.
Its source at the state used in the article is available from the authors on request.

## Reproducing the results

The data figures (Figs. 2, 3 and 5) and the supplement's emulation tables are generated from
`data/`. With Python 3.12 and the packages in [`requirements.txt`](requirements.txt), from the
repository root:

```bash
pip install -r requirements.txt
python experiments/fresh/paper_figures.py --data data --out out
python experiments/fresh/paper_tables.py --data data/analysis --out out/s_emulation.tex
```

Both write into `out/`. The numbers quoted in the text and the article's other tables are taken
from `data/analysis/summary.md`, `cells.csv` and `effects.csv`, from each Wi-Fi experiment's
`report.md`, `paired*.md` and `capture/holds*.md`, and from `data/nagle-local/`. Its capture
analysis is regenerated with

```bash
python experiments/fresh/tcpana.py data/nagle-local/cap-q0.txt
python experiments/fresh/tcpana.py data/nagle-local/cap-q0nd.txt
```

From the raw records on Zenodo, unpacked into `raw/`:

```bash
mkdir raw
tar -xzf peraswarm-congestion-emulation-raw.tar.gz -C raw
tar -xzf peraswarm-congestion-wifi-raw.tar.gz -C raw
# the emulation's tables (runs.csv, cells.csv, effects.csv, summary.md)
python experiments/fresh/analyze.py raw/emulation/main raw/emulation/f3 out/analysis
# a Wi-Fi experiment's report and paired comparisons (f6.py for F6 and F11, f7.py for F7, f8.py for the rest)
python experiments/fresh/f8.py report raw/wifi/f8
python experiments/fresh/f6.py paired raw/wifi/f6
python experiments/fresh/f6.py report raw/wifi/f11
python experiments/fresh/f6.py paired raw/wifi/f11
python experiments/fresh/f6.py paired raw/wifi/f11 --by-device
python experiments/fresh/f7.py report raw/wifi/f7 --serial raw/wifi/f7/serial
# the capture: decode once, then per run, then the holds against the runs
python experiments/fresh/sniff_parse.py raw/wifi/f9/capture/cap_f9 raw/wifi/f9/capture/capture_names.txt --npz
python experiments/fresh/sniff_runs.py raw/wifi/f9/capture/cap_f9 raw/wifi/f9/capture/capture_names.txt
python experiments/fresh/sniff_holds.py raw/wifi/f9/capture/cap_f9 raw/wifi/f9/capture/capture_names.txt raw/wifi/f9
```

The captures of F10 and F12 are analysed the same way (F12's also with `--by-device`, for
`holds_by_device.md`), and `path_check.py raw/wifi/f10 raw/wifi/f10/adapters_traffic.csv`
checks each F10 run's path. Running the experiments
themselves needs the testbed's back end, two ESP32 robots on its firmware 1.0.3, the
single-board computers and a spare ESP32 for the capture; see
[`experiments/fresh/README.md`](experiments/fresh/README.md).

## Licence

The code is released under the MIT licence ([`LICENSE`](LICENSE)); the data in `data/` under
Creative Commons Attribution 4.0 International ([`data/LICENSE.md`](data/LICENSE.md)).

## Citation

If you use these artifacts, please cite the article and this archive
([`CITATION.cff`](CITATION.cff)).
