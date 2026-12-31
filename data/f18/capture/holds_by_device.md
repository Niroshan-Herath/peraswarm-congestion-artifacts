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
| q0-quiet | esp0 | 0 | 34491 | 57.1 | 16.6 | 573 | -11.8 | 0 |
| q0-quiet | esp2 | 0 | 35757 | 14.7 | 4.1 | 148 | -15.4 | 0 |
| q0-quiet | opi14 | 0 | 108337 | 9.4 | 0.9 | 94 | -9.3 | 0 |
| q0-quiet | opi20 | 0 | 107769 | 1.6 | 0.1 | 16 | -7.6 | 0 |
| q0-quiet | opi21 | 0 | 71109 | 1.5 | 0.2 | 14 | -7.9 | 1 |
| cs4-quiet | opi14 | 4 | 75412 | 446.9 | 59.5 | 4485 | -0.9 | 0 |
| cs4-quiet | opi20 | 4 | 87441 | 255.7 | 29.3 | 2566 | -0.8 | 0 |
| cs4-quiet | opi21 | 4 | 65847 | 123.8 | 18.9 | 1242 | -0.6 | 0 |
| cs6-quiet | opi14 | 6 | 101919 | 160.9 | 15.8 | 1613 | -0.7 | 1 |
| cs6-quiet | opi20 | 6 | 104433 | 82.5 | 7.9 | 828 | -0.7 | 0 |
| cs6-quiet | opi21 | 6 | 70974 | 37.8 | 5.3 | 379 | -0.6 | 0 |

The access point's BARs: per setting, device kind and TID, how many; the RTS to the device in the chain just before each (each within 3 ms of the next): the median and the 10th-90th percentiles, and the share of them answered; the BARs' rates (Mbit/s: count).

| Setting | Devices | TID | BARs | RTS before, median (10th-90th) | Answered | Rates |
|---|---|---|---|---|---|---|
| q0-quiet | esp0 | 0 | 228 | 0 (0-0) | 0.000 | 1: 228 |
| q0-quiet | esp2 | 0 | 147 | 0 (0-0) | 0.000 | 1: 147 |
| q0-quiet | opi14 | 0 | 41 | 0 (0-0) | 0.062 | 1: 41 |
| q0-quiet | opi20 | 0 | 34 | 0 (0-0) | 1.000 | 1: 34 |
| q0-quiet | opi21 | 0 | 34 | 0 (0-0) | 1.000 | 1: 34 |
| ef~-quiet | opi21 | 0 | 30 | 0 (0-0) | 0.000 | 1: 30 |
| cs4-quiet | opi14 | 0 | 24 | 0 (0-2) | 0.667 | 1: 24 |
| cs4-quiet | opi20 | 0 | 21 | 0 (0-2) | 0.700 | 1: 21 |
| cs6-quiet | opi20 | 0 | 26 | 0 (0-2) | 0.727 | 1: 26 |
| cs7~-quiet | opi14 | 0 | 20 | 0 (0-0) | 0.000 | 1: 20 |
| cs7~-quiet | opi21 | 0 | 37 | 0 (0-0) | 0.000 | 1: 37 |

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
| q0-quiet | esp0 | 0 | 3437 | 100.0 | 453 | 214 | 106 | 54 | 70 | 47 | 18 | 42 |
| q0-quiet | esp2 | 0 | 3563 | 16.6 | 65 | 30 | 12 | 9 | 17 | 18 | 10 | 6 |
| q0-quiet | opi14 | 0 | 10795 | 59.6 | 330 | 136 | 69 | 32 | 20 | 10 | 0 | 1 |
| q0-quiet | opi20 | 0 | 10738 | 10.8 | 74 | 19 | 9 | 2 | 3 | 0 | 0 | 1 |
| q0-quiet | opi21 | 0 | 7085 | 13.5 | 94 | 22 | 7 | 1 | 4 | 0 | 0 | 7 |
| ef~-quiet | opi14 | 0 | 73 | 32.2 | 8 | 6 | 4 | 5 | 4 | 5 | 9 | 282 |
| ef~-quiet | opi20 | 0 | 52 | 28.0 | 2 | 3 | 2 | 0 | 0 | 3 | 3 | 268 |
| ef~-quiet | opi21 | 0 | 25 | 11.1 | 0 | 1 | 11 | 0 | 14 | 1 | 0 | 84 |
| cs4-quiet | opi14 | 4 | 7514 | 149.5 | 693 | 444 | 241 | 45 | 54 | 14 | 5 | 4 |
| cs4-quiet | opi20 | 4 | 8713 | 69.3 | 379 | 198 | 93 | 17 | 4 | 2 | 1 | 2 |
| cs4-quiet | opi21 | 4 | 6561 | 36.4 | 208 | 65 | 56 | 16 | 14 | 3 | 1 | 2 |
| cs6-quiet | opi14 | 6 | 10159 | 86.3 | 464 | 205 | 103 | 37 | 31 | 23 | 2 | 1 |
| cs6-quiet | opi20 | 6 | 10409 | 17.7 | 130 | 18 | 20 | 6 | 3 | 0 | 0 | 1 |
| cs6-quiet | opi21 | 6 | 7074 | 14.7 | 125 | 7 | 7 | 4 | 3 | 1 | 0 | 0 |
| cs7~-quiet | opi14 | 0 | 73 | 33.2 | 8 | 3 | 8 | 4 | 12 | 10 | 10 | 278 |
| cs7~-quiet | opi20 | 0 | 51 | 25.1 | 2 | 2 | 4 | 3 | 1 | 1 | 2 | 237 |
| cs7~-quiet | opi21 | 0 | 24 | 10.8 | 0 | 1 | 4 | 3 | 7 | 0 | 1 | 92 |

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

## 8. Per run: the laptop's bursts, CF-Ends, and the frames given up at each device

The laptop's bursts to the access point per second (a new one after 5 ms without a Block Ack to it); per minute, the CF-Ends and the frames given up at each device, in the category that carried its commands.

| Run | Bursts/s | CF-End | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|---|---|
| cs4-quiet-r1 | 63.4 | 10431 | 408 | 355 | 182 | – | – |
| cs4-quiet-r10 | 63.0 | 9379 | 461 | 358 | 163 | – | – |
| cs4-quiet-r2 | 58.7 | 6046 | 308 | 228 | 104 | – | – |
| cs4-quiet-r3 | 60.7 | 6507 | 363 | 212 | 106 | – | – |
| cs4-quiet-r4 | 62.9 | 7039 | 617 | 167 | 73 | – | – |
| cs4-quiet-r5 | 59.6 | 7140 | 415 | 274 | 127 | – | – |
| cs4-quiet-r6 | 62.4 | 8005 | 426 | 242 | 127 | – | – |
| cs4-quiet-r7 | 62.7 | 7192 | 504 | 248 | 123 | – | – |
| cs4-quiet-r8 | 60.7 | 8249 | 528 | 286 | 154 | – | – |
| cs4-quiet-r9 | 61.9 | 7339 | 440 | 186 | 78 | – | – |
| cs6-quiet-r1 | 62.8 | 9205 | 237 | 196 | 83 | – | – |
| cs6-quiet-r10 | 63.0 | 7545 | 204 | 121 | 55 | – | – |
| cs6-quiet-r2 | 58.6 | 7826 | 190 | 161 | 55 | – | – |
| cs6-quiet-r3 | 57.6 | 4957 | 34 | 29 | 13 | – | – |
| cs6-quiet-r4 | 61.2 | 7266 | 200 | 58 | 25 | – | – |
| cs6-quiet-r5 | 59.3 | 5146 | 103 | 37 | 12 | – | – |
| cs6-quiet-r6 | 61.9 | 6948 | 155 | 86 | 50 | – | – |
| cs6-quiet-r7 | 60.8 | 5682 | 140 | 41 | 18 | – | – |
| cs6-quiet-r8 | 61.0 | 6178 | 244 | 49 | 33 | – | – |
| cs6-quiet-r9 | 61.0 | 6611 | 102 | 49 | 35 | – | – |
| cs7-quiet-r1 | 59.9 | 7939 | 0 | 0 | 0 | – | – |
| cs7-quiet-r10 | 60.5 | 6506 | 0 | 0 | 2 | – | – |
| cs7-quiet-r2 | 60.6 | 6063 | 1 | 0 | 2 | – | – |
| cs7-quiet-r3 | 60.2 | 5140 | 1 | 1 | 0 | – | – |
| cs7-quiet-r4 | 59.6 | 6338 | 1 | 0 | 0 | – | – |
| cs7-quiet-r5 | 61.2 | 6148 | 0 | 2 | 0 | – | – |
| cs7-quiet-r6 | 61.7 | 7277 | 0 | 0 | 1 | – | – |
| cs7-quiet-r7 | 57.9 | 4869 | 11 | 4 | 1 | – | – |
| cs7-quiet-r8 | 60.0 | 5499 | 3 | 5 | 1 | – | – |
| cs7-quiet-r9 | 60.2 | 6840 | 6 | 1 | 2 | – | – |
| ef-quiet-r1 | 57.1 | 7749 | 0 | 0 | 0 | – | – |
| ef-quiet-r10 | 60.4 | 6939 | 0 | 2 | 4 | – | – |
| ef-quiet-r2 | 60.0 | 5829 | 0 | 0 | 0 | – | – |
| ef-quiet-r3 | 60.9 | 5453 | 4 | 0 | 0 | – | – |
| ef-quiet-r4 | 60.2 | 5964 | 0 | 0 | 3 | – | – |
| ef-quiet-r5 | 60.6 | 6242 | 1 | 1 | 4 | – | – |
| ef-quiet-r6 | 60.9 | 7163 | 0 | 0 | 1 | – | – |
| ef-quiet-r7 | 60.6 | 6166 | 2 | 0 | 0 | – | – |
| ef-quiet-r8 | 61.7 | 6589 | 4 | 2 | 3 | – | – |
| ef-quiet-r9 | 57.6 | 6876 | 8 | 0 | 0 | – | – |
| q0-quiet-r1 | 60.1 | 3 | 0 | 0 | 0 | 0 | 0 |
| q0-quiet-r10 | 59.5 | 2 | 49 | 4 | 4 | 46 | 18 |
| q0-quiet-r2 | 60.2 | 0 | 0 | 0 | 0 | 4 | 0 |
| q0-quiet-r3 | 60.2 | 0 | 25 | 0 | 1 | 6 | 2 |
| q0-quiet-r4 | 60.2 | 6 | 0 | 0 | 1 | 20 | 11 |
| q0-quiet-r5 | 60.3 | 4 | 4 | 2 | 1 | 11 | 17 |
| q0-quiet-r6 | 60.1 | 2 | 2 | 0 | 2 | 66 | 18 |
| q0-quiet-r7 | 59.0 | 1 | 10 | 4 | 3 | 69 | 39 |
| q0-quiet-r8 | 60.2 | 5 | 1 | 1 | 0 | 279 | 13 |
| q0-quiet-r9 | 60.3 | 2 | 3 | 5 | 3 | 71 | 30 |

Per setting, the mean over its runs (and the range).

| Setting | Bursts/s | CF-End | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|---|---|
| q0-quiet | 60.0 (59.0–60.3) | 2.5 (0–6) | 9.4 (0–49) | 1.6 (0–5) | 1.5 (0–4) | 57.1 (0–279) | 14.7 (0–39) |
| ef~-quiet | 60.0 (57.1–61.7) | 6497.1 (5453–7749) | 1.9 (0–8) | 0.5 (0–2) | 1.5 (0–4) | 0.0 (0–0) | 0.0 (0–0) |
| cs4-quiet | 61.6 (58.7–63.4) | 7732.5 (6046–10431) | 446.9 (308–617) | 255.7 (167–358) | 123.8 (73–182) | 0.0 (0–0) | 0.0 (0–0) |
| cs6-quiet | 60.7 (57.6–63.0) | 6736.5 (4957–9205) | 160.9 (34–244) | 82.5 (29–196) | 37.8 (12–83) | 0.0 (0–0) | 0.0 (0–0) |
| cs7~-quiet | 60.2 (57.9–61.7) | 6261.8 (4869–7939) | 2.3 (0–11) | 1.3 (0–5) | 0.9 (0–2) | 0.0 (0–0) | 0.0 (0–0) |

The ratio of two settings, paired by repeat: the geometric mean [95% t-interval of the log ratio], and the p of the t-test of the log ratio; – where a run counts none.

| Load | Ratio | Bursts/s | CF-End | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|---|---|---|
| quiet | ef~ / q0 | 1.00 [0.98, 1.02], p 0.9545 | – | – | – | – | – | – |
| quiet | cs6 / ef~ | 1.01 [0.98, 1.04], p 0.4190 | 1.02 [0.92, 1.14], p 0.6311 | – | – | – | – | – |
