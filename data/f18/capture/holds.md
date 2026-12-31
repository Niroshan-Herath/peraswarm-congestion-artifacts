## 1. The access point's RTS and the NAV of its Block Acks to the laptop

The Duration of the access point's Block Acks to the laptop (the NAV they set, us), by TID: how many, the median and the 10th-90th percentiles.

| Setting | TID 0 | TID 5 | TID 6 |
|---|---|---|---|
| q0-quiet | 61506: 0 (0-0) | – | – |
| ef~-quiet | 782: 0 (0-12) | 67550: 2650 (2436-2785) | – |
| cs4-quiet | 806: 0 (0-6) | – | – |
| cs6-quiet | 678: 0 (0-12) | – | 65972: 1161 (970-1282) |
| cs7~-quiet | 768: 0 (0-0) | – | – |

The Duration of the laptop's RTS to the access point (us: the time its TXOP reserves): how many, the median and the 10th-90th percentiles.

| Setting | Laptop's RTS |
|---|---|
| q0-quiet | 94203: 220 (163-372) |
| ef~-quiet | 80894: 2978 (172-2979) |
| cs4-quiet | 98412: 2978 (170-2979) |
| cs6-quiet | 85276: 1474 (170-1475) |
| cs7~-quiet | 77462: 1474 (174-1475) |

Per setting: the share of the access point's RTS to the devices answered with a CTS, for those inside the NAV of the access point's last Block Ack to the laptop and those outside it (in brackets: how many); first attempts (not a retry within 3 ms) and all.

| Setting | Pis, first: inside | outside | Pis, all: inside | outside | Robots, all: inside | outside |
|---|---|---|---|---|---|---|
| q0-quiet | – | 0.945 (93500) | – | 0.942 (97562) | – | 0.854 (3192) |
| ef~-quiet | 0.429 (7) | 0.833 (60) | 0.333 (9) | 0.781 (64) | – | – |
| cs4-quiet | 0.518 (55275) | 0.785 (22665) | 0.351 (126045) | 0.788 (35309) | – | – |
| cs6-quiet | 0.420 (48707) | 0.780 (49093) | 0.325 (111696) | 0.809 (72794) | – | – |
| cs7~-quiet | 0.500 (2) | 0.809 (68) | 0.500 (2) | 0.814 (70) | – | – |

## 2. The frames the access point gave up

Per setting, device kind and TID: frames acknowledged; sequence numbers skipped (never acknowledged though later ones were) per device-minute and per 1,000 frames; of those, moved past by a BAR (median ms from the BAR to the first later frame acknowledged; negative: the BAR came first), or by nothing seen.

| Setting | Devices | TID | Acknowledged | Skipped/min | Skipped per 1,000 | Moved by a BAR | BAR, median (ms) | No BAR seen |
|---|---|---|---|---|---|---|---|---|
| q0-quiet | Pi | 0 | 287215 | 4.2 | 0.4 | 124 | -9.3 | 1 |
| q0-quiet | robot | 0 | 70248 | 35.9 | 10.3 | 721 | -13.1 | 0 |
| ef~-quiet | Pi | 0 | 1497 | 1.3 | 26.1 | 13 | 15239.6 | 26 |
| cs4-quiet | Pi | 0 | 1702 | 0.8 | 14.7 | 12 | 1804.9 | 13 |
| cs4-quiet | Pi | 4 | 228700 | 275.4 | 36.3 | 8293 | -0.8 | 0 |
| cs6-quiet | Pi | 0 | 1573 | 1.3 | 24.2 | 24 | 9335.5 | 14 |
| cs6-quiet | Pi | 6 | 277326 | 93.7 | 10.2 | 2820 | -0.7 | 1 |
| cs7~-quiet | Pi | 0 | 1485 | 1.5 | 30.3 | 27 | 8095.4 | 18 |

The access point's BARs: per setting, device kind and TID, how many; the RTS to the device in the chain just before each (each within 3 ms of the next): the median and the 10th-90th percentiles, and the share of them answered; the BARs' rates (Mbit/s: count).

| Setting | Devices | TID | BARs | RTS before, median (10th-90th) | Answered | Rates |
|---|---|---|---|---|---|---|
| q0-quiet | Pi | 0 | 109 | 0 (0-0) | 0.211 | 1: 109 |
| q0-quiet | robot | 0 | 375 | 0 (0-0) | 0.000 | 1: 375 |
| ef~-quiet | Pi | 0 | 68 | 0 (0-0) | 0.000 | 1: 68 |
| cs4-quiet | Pi | 0 | 57 | 0 (0-2) | 0.692 | 1: 57 |
| cs6-quiet | Pi | 0 | 56 | 0 (0-1) | 0.842 | 1: 56 |
| cs7~-quiet | Pi | 0 | 75 | 0 (0-0) | 0.000 | 1: 75 |

## 3. The Pis' late commands against the skipped frames

The clocks of 50 runs aligned by the capture's own records; the sniffer's drifts 79 to 92 ppm against the host's.

A check, not used for it: in the 20 q0 and ef runs on the quiet network sent by the Wi-Fi, the laptop's first acknowledged uplink came 1.0 to 2.6 ms after a tick's send time (each run's 5th percentile; median 1.5).

Per setting: of the commands over 60 ms late at a Pi's receivers (and of all its commands), the share that arrived 95-125 ms after a frame the access point skipped for that Pi, against the same with the skips moved 25 ms; the share of skips followed 95-125 ms later by a late command at the Pi.

| Setting | Late commands | After a skip | Skips moved | All commands | After a skip | Skips moved | Skips followed by a late command |
|---|---|---|---|---|---|---|---|

The late commands' arrival less every skip on their Pi in the 300 ms before it, in 2 ms bins from 80 ms (count; with the skips moved in brackets):


The driver's logic replayed on the frames each Pi acknowledged (a window of 64 frames, a timeout of 104 ms), in the TID that carried its commands. Of the commands over 60 ms late at the Pis' receivers, the share that arrived -4 to +20 ms from a moment at which it let held frames go, and at a timeout; the same with those moments moved; the range over the runs with 100 late commands or more; how often it let frames go, by the reason; and the timeouts followed by a late command within 20 ms, by their number in a row. Settings with fewer than 100 late commands are left out.

| Setting | Late commands | At a release | At a timeout | Moved 25 ms | Moved 50 ms | Per run | Timeouts | Filled | Window | 1st followed | 2nd | 3rd | later |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q0-quiet | 5263 | 0.120 | 0.097 | 0.018 | 0.010 | 0.044-0.182 (7) | 60 | 632 | 0 | 0.783 (60) | – | – | – |
| ef~-quiet | 4950 | 0.007 | 0.007 | 0.016 | 0.017 | 0.000-0.032 (9) | 19 | 0 | 0 | 0.053 (19) | – | – | – |
| cs4-quiet | 101202 | 0.831 | 0.824 | 0.048 | 0.018 | 0.772-0.954 (10) | 6756 | 389 | 0 | 0.947 (4339) | 0.961 (1604) | 0.918 (551) | 0.927 (262) |
| cs6-quiet | 28717 | 0.815 | 0.813 | 0.023 | 0.012 | 0.607-0.957 (10) | 2186 | 516 | 0 | 0.931 (1887) | 0.931 (260) | 0.970 (33) | 0.833 (6) |
| cs7~-quiet | 8174 | 0.010 | 0.010 | 0.010 | 0.002 | 0.000-0.099 (9) | 25 | 0 | 0 | 0.040 (25) | – | – | – |

The share at a release with the replay's window (frames) or timeout (ms) changed, over the Pis with 100 late commands or more in a run, on the quiet network:

| Setting | Late commands | 16, 104 ms | 32, 104 ms | 48, 104 ms | 96, 104 ms | 128, 104 ms | 64, 96 ms | 64, 100 ms | 64, 108 ms | 64, 112 ms |
|---|---|---|---|---|---|---|---|---|---|---|
| q0-quiet | 4804 | 0.103 | 0.127 | 0.148 | 0.108 | 0.108 | 0.104 | 0.108 | 0.083 | 0.047 |
| ef~-quiet | 4286 | 0.008 | 0.008 | 0.008 | 0.008 | 0.008 | 0.004 | 0.006 | 0.009 | 0.010 |
| cs4-quiet | 101202 | 0.691 | 0.829 | 0.831 | 0.831 | 0.831 | 0.503 | 0.714 | 0.403 | 0.111 |
| cs6-quiet | 28623 | 0.658 | 0.819 | 0.816 | 0.816 | 0.816 | 0.708 | 0.796 | 0.519 | 0.156 |
| cs7~-quiet | 7572 | 0.011 | 0.011 | 0.011 | 0.011 | 0.011 | 0.011 | 0.011 | 0.011 | 0.010 |

## 4. Over the air: pauses in the frames newly acknowledged

Per setting and device kind, in the TID that carried each device's commands: frames newly acknowledged per device-minute; the pauses between them over 60 ms per device-minute; their count by length (ms).

| Setting | Devices | TID | Frames/min | Pauses > 60 ms/min | 60-80 | 80-100 | 100-120 | 120-140 | 140-180 | 180-240 | 240-300 | > 300 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q0-quiet | Pi | 0 | 9539 | 27.9 | 498 | 177 | 85 | 35 | 27 | 10 | 0 | 9 |
| q0-quiet | robot | 0 | 3500 | 58.3 | 518 | 244 | 118 | 63 | 87 | 65 | 28 | 48 |
| ef~-quiet | Pi | 0 | 50 | 23.7 | 10 | 10 | 17 | 5 | 18 | 9 | 12 | 634 |
| cs4-quiet | Pi | 4 | 7596 | 85.1 | 1280 | 707 | 390 | 78 | 72 | 19 | 7 | 8 |
| cs6-quiet | Pi | 6 | 9214 | 39.6 | 719 | 230 | 130 | 47 | 37 | 24 | 2 | 2 |
| cs7~-quiet | Pi | 0 | 49 | 23.0 | 10 | 6 | 16 | 10 | 20 | 11 | 13 | 607 |

## 5. Block Ack agreements the access point tried to set up

Per setting and device, per minute of stream: the access point's ADDBA requests by TID; the device's answers by (TID, status): 0 accepted, 1 unspecified failure, 37 declined; the frames by rate (Mbit/s); and the time these frames and the ACKs that answer them took on the air, in ms per second of stream. Settings with none are left out.

- ef~-quiet, opi14: requests TID 5: 20.0; answers (5, 37): 19.2; by rate request at 1: 20.0, response at 1: 19.2; on the air 0.5 ms/s
- ef~-quiet, opi20: requests TID 5: 19.9; answers (5, 37): 25.2; by rate request at 1: 19.9, response at 1: 25.2; on the air 0.6 ms/s
- ef~-quiet, opi21: requests TID 5: 20.3; answers (5, 37): 27.2; by rate request at 1: 20.3, response at 1: 27.2; on the air 0.6 ms/s
- ef~-quiet, esp0: requests TID 5: 2536.1; answers (5, 1): 2410.5; by rate request at 1: 2536.1, response at 1: 0.2, response at 6: 2410.3; on the air 39.0 ms/s
- ef~-quiet, esp2: requests TID 5: 2758.7; answers (5, 1): 2838.3; by rate request at 1: 2758.7, response at 1: 0.4, response at 6: 2837.9; on the air 42.9 ms/s
- ef~-quiet, all five devices: on the air 83.6 ms/s (8.4% of the time)
- cs4-quiet, esp0: requests TID 4: 2662.4; answers (4, 1): 2625.8; by rate request at 1: 2662.4, response at 1: 0.1, response at 6: 2625.7; on the air 41.2 ms/s
- cs4-quiet, esp2: requests TID 4: 2743.6; answers (4, 1): 2805.1; by rate request at 1: 2743.6, response at 1: 0.1, response at 6: 2805.0; on the air 42.6 ms/s
- cs4-quiet, all five devices: on the air 83.9 ms/s (8.4% of the time)
- cs6-quiet, esp0: requests TID 6: 2430.6; answers (6, 1): 2362.9; by rate request at 1: 2430.6, response at 1: 0.2, response at 6: 2362.7; on the air 37.5 ms/s
- cs6-quiet, esp2: requests TID 6: 2628.8; answers (6, 1): 2711.0; by rate request at 1: 2628.8, response at 1: 0.4, response at 6: 2710.6; on the air 40.9 ms/s
- cs6-quiet, all five devices: on the air 78.4 ms/s (7.8% of the time)
- cs7~-quiet, opi14: requests TID 7: 19.7; answers (7, 37): 19.4; by rate request at 1: 19.7, response at 1: 19.4; on the air 0.5 ms/s
- cs7~-quiet, opi20: requests TID 7: 19.9; answers (7, 37): 25.7; by rate request at 1: 19.9, response at 1: 25.7; on the air 0.6 ms/s
- cs7~-quiet, opi21: requests TID 7: 20.2; answers (7, 37): 25.6; by rate request at 1: 20.2, response at 1: 25.6; on the air 0.6 ms/s
- cs7~-quiet, esp0: requests TID 7: 2307.8; answers (7, 1): 2267.9; by rate request at 1: 2307.8, response at 1: 0.5, response at 6: 2267.4; on the air 35.7 ms/s
- cs7~-quiet, esp2: requests TID 7: 2464.1; answers (7, 1): 2547.0; by rate request at 1: 2464.1, response at 1: 0.3, response at 6: 2546.7; on the air 38.3 ms/s
- cs7~-quiet, all five devices: on the air 75.7 ms/s (7.6% of the time)

## 6. CF-End frames (kept from the F10 capture on)

A CF-End ends a TXOP early and resets the NAV of every station that hears it. Per setting: CF-End and CF-End+CF-Ack frames whose BSSID (TA) is listed, per minute of stream; by that address (a non-AP station that ends its TXOP puts the BSSID there too); how many fell inside the NAV of the access point's last Block Ack to the laptop, and the median time after that Block Ack (ms); their signal (dBm, median) against the laptop's own RTS, and rates; the share of the Block Acks to the laptop with a Duration that a CF-End followed inside their NAV, and the time to the first (us, median and 10th-90th percentiles).

| Setting | Minutes | CF-End | CF-End+Ack | Per minute | By address | Inside the NAV | After the BA, median (ms) | Signal | Laptop's RTS | Rates | Block Acks followed by one | First after the BA (us) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q0-quiet | 10.0 | 25 | 0 | 2.49 | ap: 25 | 0 | 1879.9 | -35 | -35 | 6: 25 | 0.000 of 5368 | – |
| ef~-quiet | 10.0 | 65202 | 0 | 6497.14 | ap: 65202 | 51317 | 0.1 | -35 | -35 | 6: 65202 | 0.985 of 66444 | 58 (57-303) |
| cs4-quiet | 10.0 | 77602 | 0 | 7732.30 | ap: 77602 | 53910 | 0.1 | -35 | -35 | 6: 77602 | 0.987 of 60396 | 58 (57-251) |
| cs6-quiet | 10.0 | 67586 | 0 | 6736.52 | ap: 67586 | 49423 | 0.1 | -35 | -35 | 6: 67586 | 0.984 of 64976 | 58 (57-299) |
| cs7~-quiet | 10.0 | 62823 | 0 | 6261.89 | ap: 62823 | 46950 | 0.1 | -35 | -35 | 6: 62823 | 0.986 of 63351 | 58 (57-305) |

## 7. The devices' NAV, modelled

Per setting and device kind: the share of the access point's RTS answered (in brackets: how many), for first attempts and retries, when the device's NAV as modelled from the kept frames was idle in both models, idle only because a CF-End reset it (freed by a CF-End), and busy in both. Frames the sniffer cannot decode are missing (and the captures of F9-F12 keep CTS and ACK frames without their Duration), so the model sets the NAV less than the devices may.

| Setting | Devices | Attempt | Idle in both | Freed by a CF-End | Busy in both |
|---|---|---|---|---|---|
| q0-quiet | Pi | first | 0.948 (92229) | – | 0.713 (1271) |
| q0-quiet | Pi | retry | 0.891 (3892) | – | 0.624 (170) |
| q0-quiet | robot | first | 0.864 (2894) | – | 0.919 (86) |
| q0-quiet | robot | retry | 0.688 (208) | – | 1.000 (4) |
| ef~-quiet | Pi | first | 0.851 (47) | 0.700 (10) | 0.600 (10) |
| ef~-quiet | Pi | retry | 0.000 (1) | 0.000 (2) | 0.000 (3) |
| ef~-quiet | robot | first | – | – | – |
| ef~-quiet | robot | retry | – | – | – |
| cs4-quiet | Pi | first | 0.804 (16859) | 0.555 (52239) | 0.436 (8842) |
| cs4-quiet | Pi | retry | 0.921 (9757) | 0.227 (69420) | 0.211 (4237) |
| cs4-quiet | robot | first | – | – | – |
| cs4-quiet | robot | retry | – | – | – |
| cs6-quiet | Pi | first | 0.801 (42514) | 0.489 (46293) | 0.235 (8993) |
| cs6-quiet | Pi | retry | 0.938 (21027) | 0.252 (61735) | 0.280 (3928) |
| cs6-quiet | robot | first | – | – | – |
| cs6-quiet | robot | retry | – | – | – |
| cs7~-quiet | Pi | first | 0.803 (61) | 0.500 (2) | 0.857 (7) |
| cs7~-quiet | Pi | retry | 1.000 (2) | – | – |
| cs7~-quiet | robot | first | – | – | – |
| cs7~-quiet | robot | retry | – | – | – |

The Pis' first attempts freed by a CF-End: the share answered by time since the CF-End (us; how many):

- ef~-quiet: 0+: 1.000 (1), 200+: 1.000 (1), 700+: 1.000 (1), 1000+: 1.000 (2), 1500+: 0.333 (3), 2000+: 0.500 (2)
- cs4-quiet: 0+: 0.917 (2700), 100+: 0.393 (3810), 200+: 0.439 (9107), 400+: 0.383 (14460), 700+: 0.659 (9114), 1000+: 0.760 (7884), 1500+: 0.686 (2969), 2000+: 0.669 (2195)
- cs6-quiet: 0+: 0.866 (3247), 100+: 0.126 (4317), 200+: 0.400 (11169), 400+: 0.392 (15321), 700+: 0.698 (9997), 1000+: 0.808 (2242)
- cs7~-quiet: 100+: 1.000 (1), 700+: 0.000 (1)

After a Pi left a first attempt freed by a CF-End unanswered: the Pi's next answer, and the access point's next BAR to it (each within 20 ms), against the end of the NAV that the CF-End should have cleared (model B; us, the share in each band):

- ef~-quiet: 3 first attempts unanswered
  - the next answer (1; median 4315): over 2000: 100%
- cs4-quiet: 23224 first attempts unanswered
  - the next answer (21272; median -840): under -1000: 48%, -1000 to -500: 5%, -500 to -200: 2%, -200 to -100: 1%, -100 to 0: 3%, 0 to 100: 5%, 100 to 200: 3%, 200 to 500: 6%, 500 to 1000: 5%, 1000 to 2000: 4%, over 2000: 18%
  - the next BAR (7233; median -349): under -1000: 3%, -1000 to -500: 34%, -500 to -200: 24%, -200 to -100: 5%, -100 to 0: 3%, 0 to 100: 3%, 100 to 200: 2%, 200 to 500: 3%, 500 to 1000: 1%, 1000 to 2000: 1%, over 2000: 21%
- cs6-quiet: 23668 first attempts unanswered
  - the next answer (22873; median -2): under -1000: 0%, -1000 to -500: 16%, -500 to -200: 16%, -200 to -100: 4%, -100 to 0: 15%, 0 to 100: 18%, 100 to 200: 3%, 200 to 500: 4%, 500 to 1000: 6%, 1000 to 2000: 5%, over 2000: 13%
  - the next BAR (2503; median 395): -200 to -100: 0%, -100 to 0: 0%, 0 to 100: 0%, 100 to 200: 2%, 200 to 500: 67%, 500 to 1000: 5%, 1000 to 2000: 4%, over 2000: 22%
- cs7~-quiet: 1 first attempts unanswered
