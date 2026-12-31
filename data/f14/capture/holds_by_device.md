## 1. The access point's RTS and the NAV of its Block Acks to the laptop

The Duration of the access point's Block Acks to the laptop (the NAV they set, us), by TID: how many, the median and the 10th-90th percentiles.

| Setting | TID 0 | TID 5 | TID 6 |
|---|---|---|---|
| q0-quiet | 58934: 0 (0-12) | – | – |
| ef-quiet | 138: 0 (0-0) | 60473: 2689 (2477-2790) | – |
| psoff-quiet | 58674: 0 (0-0) | – | – |
| efpsoff-quiet | 162: 0 (0-12) | 62412: 2680 (2458-2786) | – |
| q0wired-quiet | 231: 0 (0-0) | – | – |
| efwired-quiet | 222: 0 (0-0) | – | – |

The Duration of the laptop's RTS to the access point (us: the time its TXOP reserves): how many, the median and the 10th-90th percentiles.

| Setting | Laptop's RTS |
|---|---|
| q0-quiet | 89752: 233 (168-372) |
| ef-quiet | 92900: 2978 (1984-2979) |
| psoff-quiet | 87368: 224 (166-372) |
| efpsoff-quiet | 93370: 2978 (1753-2979) |
| q0wired-quiet | 4477: 163 (152-179) |
| efwired-quiet | 3281: 168 (156-184) |

Per setting: the share of the access point's RTS to the devices answered with a CTS, for those inside the NAV of the access point's last Block Ack to the laptop and those outside it (in brackets: how many); first attempts (not a retry within 3 ms) and all.

| Setting | Pis, first: inside | outside | Pis, all: inside | outside | Robots, all: inside | outside |
|---|---|---|---|---|---|---|
| q0-quiet | – | 0.949 (97562) | – | 0.946 (101568) | – | 0.930 (3721) |
| ef-quiet | 0.748 (55425) | 0.908 (22089) | 0.379 (118380) | 0.878 (30235) | 0.892 (604) | 0.791 (340) |
| psoff-quiet | – | 0.941 (96970) | – | 0.939 (101089) | – | 0.830 (4415) |
| efpsoff-quiet | 0.755 (56850) | 0.912 (21793) | 0.394 (118044) | 0.893 (29456) | 0.919 (717) | 0.842 (221) |
| q0wired-quiet | – | 0.941 (101243) | – | 0.938 (105769) | – | 0.916 (3031) |
| efwired-quiet | – | 0.894 (107081) | – | 0.896 (114975) | – | 0.701 (251) |

## 2. The frames the access point gave up

Per setting, device kind and TID: frames acknowledged; sequence numbers skipped (never acknowledged though later ones were) per device-minute and per 1,000 frames; of those, moved past by a BAR (median ms from the BAR to the first later frame acknowledged; negative: the BAR came first), or by nothing seen.

| Setting | Devices | TID | Acknowledged | Skipped/min | Skipped per 1,000 | Moved by a BAR | BAR, median (ms) | No BAR seen |
|---|---|---|---|---|---|---|---|---|
| q0-quiet | esp0 | 0 | 34705 | 56.5 | 16.3 | 567 | 247.3 | 0 |
| q0-quiet | esp2 | 0 | 36145 | 17.0 | 4.7 | 171 | -15.6 | 0 |
| q0-quiet | opi14 | 0 | 108806 | 6.8 | 0.6 | 67 | -15.1 | 1 |
| q0-quiet | opi20 | 0 | 108613 | 1.7 | 0.2 | 17 | -8.1 | 0 |
| q0-quiet | opi21 | 0 | 72338 | 1.6 | 0.2 | 14 | -16.3 | 2 |
| ef-quiet | esp0 | 5 | 30655 | 161.6 | 52.9 | 1621 | -15.8 | 1 |
| ef-quiet | esp2 | 5 | 34877 | 33.9 | 9.7 | 339 | -14.5 | 1 |
| ef-quiet | opi14 | 5 | 73216 | 528.2 | 72.4 | 5302 | -0.8 | 0 |
| ef-quiet | opi20 | 5 | 86408 | 279.7 | 32.5 | 2807 | -0.8 | 0 |
| ef-quiet | opi21 | 5 | 64978 | 139.7 | 21.6 | 1402 | -0.6 | 0 |
| psoff-quiet | esp0 | 0 | 34527 | 113.1 | 32.9 | 1130 | -7.1 | 5 |
| psoff-quiet | esp2 | 0 | 35800 | 22.9 | 6.4 | 230 | -16.1 | 0 |
| psoff-quiet | opi14 | 0 | 108585 | 13.3 | 1.2 | 127 | -14.3 | 7 |
| psoff-quiet | opi20 | 0 | 108482 | 2.7 | 0.2 | 27 | -7.3 | 0 |
| psoff-quiet | opi21 | 0 | 72636 | 2.0 | 0.3 | 20 | -12.6 | 0 |
| efpsoff-quiet | esp0 | 5 | 30544 | 149.6 | 49.2 | 1492 | -15.3 | 10 |
| efpsoff-quiet | esp2 | 5 | 34527 | 34.0 | 9.9 | 341 | -14.8 | 0 |
| efpsoff-quiet | opi14 | 5 | 75558 | 515.4 | 68.5 | 5175 | -0.9 | 0 |
| efpsoff-quiet | opi20 | 5 | 87490 | 272.7 | 31.3 | 2738 | -0.8 | 0 |
| efpsoff-quiet | opi21 | 5 | 65017 | 139.5 | 21.5 | 1401 | -0.6 | 0 |
| q0wired-quiet | esp0 | 0 | 35347 | 43.3 | 12.3 | 433 | -12.3 | 1 |
| q0wired-quiet | esp2 | 0 | 36230 | 18.0 | 5.0 | 181 | -13.6 | 0 |
| q0wired-quiet | opi14 | 0 | 108920 | 9.2 | 0.8 | 92 | -9.2 | 0 |
| q0wired-quiet | opi20 | 0 | 108568 | 2.2 | 0.2 | 21 | -12.3 | 1 |
| q0wired-quiet | opi21 | 0 | 72823 | 0.7 | 0.1 | 7 | -7.2 | 0 |
| efwired-quiet | esp0 | 5 | 31008 | 174.0 | 56.3 | 1733 | -14.2 | 13 |
| efwired-quiet | esp2 | 5 | 35261 | 21.8 | 6.2 | 218 | -15.9 | 1 |
| efwired-quiet | opi14 | 5 | 107783 | 22.5 | 2.1 | 226 | -12.7 | 0 |
| efwired-quiet | opi20 | 5 | 107978 | 1.8 | 0.2 | 18 | -7.8 | 0 |
| efwired-quiet | opi21 | 5 | 72018 | 0.5 | 0.1 | 5 | -9.4 | 0 |

The access point's BARs: per setting, device kind and TID, how many; the RTS to the device in the chain just before each (each within 3 ms of the next): the median and the 10th-90th percentiles, and the share of them answered; the BARs' rates (Mbit/s: count).

| Setting | Devices | TID | BARs | RTS before, median (10th-90th) | Answered | Rates |
|---|---|---|---|---|---|---|
| q0-quiet | esp0 | 0 | 220 | 0 (0-0) | 1.000 | 1: 220 |
| q0-quiet | esp2 | 0 | 174 | 0 (0-0) | 0.000 | 1: 174 |
| q0-quiet | opi14 | 0 | 38 | 0 (0-0) | 0.500 | 1: 38 |
| q0-quiet | opi20 | 0 | 28 | 0 (0-0) | 0.000 | 1: 28 |
| q0-quiet | opi21 | 0 | 30 | 0 (0-0) | 0.000 | 1: 30 |
| ef-quiet | esp0 | 5 | 1115 | 0 (0-0) | 0.000 | 1: 1115 |
| ef-quiet | esp2 | 5 | 338 | 0 (0-0) | 0.000 | 1: 338 |
| ef-quiet | opi14 | 0 | 24 | 0 (0-1) | 1.000 | 1: 24 |
| ef-quiet | opi14 | 5 | 3517 | 8 (7-8) | 0.001 | 1: 3517 |
| ef-quiet | opi20 | 5 | 2652 | 8 (7-8) | 0.002 | 1: 2652 |
| ef-quiet | opi21 | 0 | 39 | 0 (0-0) | 1.000 | 1: 39 |
| ef-quiet | opi21 | 5 | 1408 | 8 (8-8) | 0.000 | 1: 1408 |
| psoff-quiet | esp0 | 0 | 346 | 0 (0-0) | 0.000 | 1: 346 |
| psoff-quiet | esp2 | 0 | 228 | 0 (0-0) | 1.000 | 1: 228 |
| psoff-quiet | opi14 | 0 | 57 | 0 (0-0) | 0.500 | 1: 57 |
| psoff-quiet | opi20 | 0 | 40 | 0 (0-0) | 1.000 | 1: 40 |
| psoff-quiet | opi21 | 0 | 26 | 0 (0-0) | 0.000 | 1: 26 |
| efpsoff-quiet | esp0 | 5 | 1085 | 0 (0-0) | 0.000 | 1: 1085 |
| efpsoff-quiet | esp2 | 5 | 339 | 0 (0-0) | 0.000 | 1: 339 |
| efpsoff-quiet | opi14 | 0 | 30 | 0 (0-1) | 1.000 | 1: 30 |
| efpsoff-quiet | opi14 | 5 | 3405 | 8 (7-8) | 0.001 | 1: 3405 |
| efpsoff-quiet | opi20 | 0 | 23 | 0 (0-2) | 1.000 | 1: 23 |
| efpsoff-quiet | opi20 | 5 | 2586 | 8 (7-8) | 0.002 | 1: 2586 |
| efpsoff-quiet | opi21 | 0 | 31 | 0 (0-0) | 1.000 | 1: 31 |
| efpsoff-quiet | opi21 | 5 | 1395 | 8 (8-8) | 0.001 | 1: 1395 |
| q0wired-quiet | esp0 | 0 | 225 | 0 (0-0) | 0.000 | 1: 225 |
| q0wired-quiet | esp2 | 0 | 180 | 0 (0-0) | 0.000 | 1: 180 |
| q0wired-quiet | opi14 | 0 | 31 | 0 (0-0) | 0.500 | 1: 31 |
| q0wired-quiet | opi20 | 0 | 33 | 0 (0-0) | 0.200 | 1: 33 |
| efwired-quiet | esp0 | 5 | 886 | 0 (0-0) | 0.333 | 1: 886 |
| efwired-quiet | esp2 | 5 | 219 | 0 (0-0) | 0.000 | 1: 219 |
| efwired-quiet | opi14 | 0 | 22 | 0 (0-1) | 0.500 | 1: 22 |
| efwired-quiet | opi14 | 5 | 49 | 0 (0-1) | 0.333 | 1: 49 |
| efwired-quiet | opi20 | 0 | 26 | 0 (0-2) | 1.000 | 1: 26 |
| efwired-quiet | opi20 | 5 | 21 | 0 (0-2) | 1.000 | 1: 21 |
| efwired-quiet | opi21 | 0 | 25 | 0 (0-1) | 1.000 | 1: 25 |

## 3. The Pis' late commands against the skipped frames

The clocks of 60 runs aligned by the capture's own records; the sniffer's drifts 81 to 92 ppm against the host's.

A check, not used for it: in the 20 q0 and ef runs on the quiet network sent by the Wi-Fi, the laptop's first acknowledged uplink came 0.7 to 1.4 ms after a tick's send time (each run's 5th percentile; median 1.2).

Per setting: of the commands over 60 ms late at a Pi's receivers (and of all its commands), the share that arrived 95-125 ms after a frame the access point skipped for that Pi, against the same with the skips moved 25 ms; the share of skips followed 95-125 ms later by a late command at the Pi.

| Setting | Late commands | After a skip | Skips moved | All commands | After a skip | Skips moved | Skips followed by a late command |
|---|---|---|---|---|---|---|---|
| ef-quiet | 107613 | 0.377 | 0.047 | 288000 | 0.237 | 0.058 | 0.660 (7478) |
| efpsoff-quiet | 104318 | 0.382 | 0.051 | 288000 | 0.233 | 0.058 | 0.666 (7292) |
| efwired-quiet | 894 | 0.526 | 0.082 | 147600 | 0.006 | 0.002 | 0.691 (55) |

The late commands' arrival less every skip on their Pi in the 300 ms before it, in 2 ms bins from 80 ms (count; with the skips moved in brackets):

- ef-quiet: 80: 329 (10168), 82: 370 (5317), 84: 623 (2975), 86: 835 (1438), 88: 705 (991), 90: 660 (718), 92: 604 (611), 94: 536 (465), 96: 404 (380), 98: 410 (368), 100: 1431 (357), 102: 8788 (346), 104: 12025 (330), 106: 7151 (245), 108: 4214 (223), 110: 1940 (241), 112: 1203 (292), 114: 828 (399), 116: 640 (487), 118: 558 (459), 120: 396 (326), 122: 376 (281), 124: 359 (230), 126: 364 (217), 128: 344 (280), 130: 276 (532), 132: 239 (971), 134: 225 (1077), 136: 260 (929), 138: 343 (730)
- efpsoff-quiet: 80: 319 (10074), 82: 284 (5215), 84: 552 (3078), 86: 761 (1567), 88: 774 (1053), 90: 698 (764), 92: 626 (575), 94: 511 (469), 96: 383 (465), 98: 328 (447), 100: 1175 (445), 102: 8372 (369), 104: 11629 (299), 106: 7218 (254), 108: 4116 (249), 110: 2115 (213), 112: 1285 (236), 114: 883 (403), 116: 678 (508), 118: 492 (477), 120: 476 (326), 122: 450 (266), 124: 434 (270), 126: 427 (260), 128: 326 (276), 130: 275 (498), 132: 255 (946), 134: 220 (1087), 136: 213 (941), 138: 303 (879)
- efwired-quiet: 80: 4 (90), 82: 0 (51), 84: 6 (51), 86: 7 (33), 88: 9 (13), 90: 0 (13), 92: 3 (18), 94: 9 (18), 96: 7 (4), 98: 16 (3), 100: 21 (3), 102: 69 (7), 104: 106 (7), 106: 70 (5), 108: 48 (4), 110: 50 (15), 112: 18 (11), 114: 13 (6), 116: 14 (2), 118: 20 (0), 120: 8 (0), 122: 3 (0), 124: 3 (0), 126: 5 (0), 128: 8 (0), 130: 6 (0), 132: 4 (0), 134: 10 (0), 136: 14 (0), 138: 6 (0)

The driver's logic replayed on the frames each Pi acknowledged (a window of 64 frames, a timeout of 104 ms), in the TID that carried its commands. Of the commands over 60 ms late at the Pis' receivers, the share that arrived -4 to +20 ms from a moment at which it let held frames go, and at a timeout; the same with those moments moved; the range over the runs with 100 late commands or more; how often it let frames go, by the reason; and the timeouts followed by a late command within 20 ms, by their number in a row. Settings with fewer than 100 late commands are left out.

| Setting | Late commands | At a release | At a timeout | Moved 25 ms | Moved 50 ms | Per run | Timeouts | Filled | Window | 1st followed | 2nd | 3rd | later |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q0-quiet | 3632 | 0.190 | 0.155 | 0.031 | 0.029 | 0.037-0.448 (9) | 58 | 688 | 1 | 0.862 (58) | – | – | – |
| ef-quiet | 107613 | 0.862 | 0.860 | 0.043 | 0.013 | 0.709-0.976 (10) | 7460 | 278 | 0 | 0.958 (4774) | 0.951 (1825) | 0.929 (578) | 0.855 (283) |
| psoff-quiet | 4326 | 0.217 | 0.188 | 0.028 | 0.020 | 0.134-0.525 (8) | 88 | 786 | 2 | 0.871 (85) | 0.667 (3) | – | – |
| efpsoff-quiet | 104318 | 0.872 | 0.871 | 0.043 | 0.012 | 0.735-0.925 (10) | 7266 | 169 | 0 | 0.963 (4686) | 0.964 (1771) | 0.945 (564) | 0.906 (245) |
| q0wired-quiet | 1104 | 0.409 | 0.382 | 0.012 | 0.003 | 0.231-0.606 (5) | 46 | 845 | 0 | 0.870 (46) | – | – | – |
| efwired-quiet | 1016 | 0.429 | 0.429 | 0.059 | 0.000 | 0.192-0.630 (5) | 55 | 315 | 0 | 0.673 (52) | 0.333 (3) | – | – |

The share at a release with the replay's window (frames) or timeout (ms) changed, over the Pis with 100 late commands or more in a run, on the quiet network:

| Setting | Late commands | 16, 104 ms | 32, 104 ms | 48, 104 ms | 96, 104 ms | 128, 104 ms | 64, 96 ms | 64, 100 ms | 64, 108 ms | 64, 112 ms |
|---|---|---|---|---|---|---|---|---|---|---|
| q0-quiet | 2881 | 0.079 | 0.181 | 0.183 | 0.181 | 0.181 | 0.184 | 0.183 | 0.149 | 0.074 |
| ef-quiet | 107613 | 0.743 | 0.856 | 0.861 | 0.862 | 0.862 | 0.513 | 0.742 | 0.441 | 0.109 |
| psoff-quiet | 3419 | 0.077 | 0.182 | 0.183 | 0.183 | 0.183 | 0.189 | 0.192 | 0.146 | 0.073 |
| efpsoff-quiet | 104318 | 0.724 | 0.864 | 0.872 | 0.872 | 0.872 | 0.510 | 0.743 | 0.462 | 0.115 |

## 4. Over the air: pauses in the frames newly acknowledged

Per setting and device kind, in the TID that carried each device's commands: frames newly acknowledged per device-minute; the pauses between them over 60 ms per device-minute; their count by length (ms).

| Setting | Devices | TID | Frames/min | Pauses > 60 ms/min | 60-80 | 80-100 | 100-120 | 120-140 | 140-180 | 180-240 | 240-300 | > 300 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q0-quiet | esp0 | 0 | 3458 | 53.4 | 234 | 106 | 60 | 24 | 29 | 32 | 13 | 38 |
| q0-quiet | esp2 | 0 | 3602 | 19.5 | 116 | 21 | 7 | 11 | 13 | 18 | 7 | 3 |
| q0-quiet | opi14 | 0 | 10843 | 62.3 | 335 | 145 | 68 | 31 | 28 | 15 | 2 | 1 |
| q0-quiet | opi20 | 0 | 10823 | 13.0 | 92 | 21 | 3 | 6 | 7 | 0 | 1 | 0 |
| q0-quiet | opi21 | 0 | 7209 | 17.3 | 123 | 24 | 6 | 10 | 5 | 1 | 1 | 4 |
| ef-quiet | esp0 | 5 | 3054 | 86.0 | 205 | 126 | 89 | 53 | 94 | 195 | 61 | 40 |
| ef-quiet | esp2 | 5 | 3475 | 23.0 | 75 | 28 | 20 | 12 | 29 | 48 | 13 | 6 |
| ef-quiet | opi14 | 5 | 7294 | 184.2 | 841 | 529 | 301 | 73 | 65 | 38 | 2 | 0 |
| ef-quiet | opi20 | 5 | 8609 | 64.3 | 347 | 169 | 113 | 10 | 3 | 2 | 0 | 1 |
| ef-quiet | opi21 | 5 | 6474 | 37.1 | 164 | 75 | 77 | 39 | 15 | 1 | 0 | 1 |
| psoff-quiet | esp0 | 0 | 3440 | 119.7 | 388 | 207 | 148 | 92 | 127 | 112 | 44 | 84 |
| psoff-quiet | esp2 | 0 | 3566 | 20.4 | 90 | 25 | 10 | 22 | 30 | 18 | 6 | 4 |
| psoff-quiet | opi14 | 0 | 10817 | 74.4 | 378 | 174 | 87 | 37 | 46 | 16 | 4 | 5 |
| psoff-quiet | opi20 | 0 | 10807 | 12.6 | 81 | 11 | 4 | 8 | 20 | 2 | 0 | 0 |
| psoff-quiet | opi21 | 0 | 7236 | 15.8 | 103 | 16 | 7 | 12 | 19 | 2 | 0 | 0 |
| efpsoff-quiet | esp0 | 5 | 3042 | 92.2 | 300 | 134 | 89 | 47 | 94 | 163 | 53 | 46 |
| efpsoff-quiet | esp2 | 5 | 3439 | 26.9 | 118 | 18 | 14 | 17 | 20 | 61 | 9 | 13 |
| efpsoff-quiet | opi14 | 5 | 7525 | 161.9 | 752 | 474 | 223 | 84 | 60 | 29 | 2 | 2 |
| efpsoff-quiet | opi20 | 5 | 8714 | 60.6 | 350 | 157 | 83 | 12 | 4 | 0 | 1 | 1 |
| efpsoff-quiet | opi21 | 5 | 6476 | 40.0 | 204 | 68 | 77 | 36 | 14 | 2 | 0 | 1 |
| q0wired-quiet | esp0 | 0 | 3523 | 52.4 | 233 | 116 | 50 | 28 | 26 | 29 | 19 | 25 |
| q0wired-quiet | esp2 | 0 | 3611 | 8.6 | 37 | 12 | 6 | 4 | 7 | 14 | 6 | 0 |
| q0wired-quiet | opi14 | 0 | 10856 | 65.0 | 371 | 168 | 71 | 27 | 11 | 2 | 2 | 0 |
| q0wired-quiet | opi20 | 0 | 10821 | 3.5 | 24 | 5 | 6 | 0 | 0 | 0 | 0 | 0 |
| q0wired-quiet | opi21 | 0 | 7258 | 5.4 | 44 | 7 | 2 | 0 | 1 | 0 | 0 | 0 |
| efwired-quiet | esp0 | 5 | 3089 | 85.6 | 201 | 157 | 103 | 54 | 80 | 124 | 45 | 95 |
| efwired-quiet | esp2 | 5 | 3513 | 13.1 | 14 | 15 | 11 | 15 | 17 | 43 | 5 | 11 |
| efwired-quiet | opi14 | 5 | 10739 | 130.4 | 527 | 377 | 189 | 84 | 78 | 48 | 6 | 0 |
| efwired-quiet | opi20 | 5 | 10758 | 0.5 | 4 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| efwired-quiet | opi21 | 5 | 7175 | 0.0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## 5. Block Ack agreements the access point tried to set up

Per setting and device, per minute of stream: the access point's ADDBA requests by TID; the device's answers by (TID, status): 0 accepted, 1 unspecified failure, 37 declined; the frames by rate (Mbit/s); and the time these frames and the ACKs that answer them took on the air, in ms per second of stream. Settings with none are left out.

- efpsoff-quiet, opi14: requests TID 1: 0.1; answers (1, 0): 0.1; by rate request at 1: 0.1, response at 1: 0.1; on the air 0.0 ms/s
- efpsoff-quiet, all five devices: on the air 0.0 ms/s (0.0% of the time)

## 6. CF-End frames (kept from the F10 capture on)

A CF-End ends a TXOP early and resets the NAV of every station that hears it. Per setting: CF-End and CF-End+CF-Ack frames whose BSSID (TA) is listed, per minute of stream; by that address (a non-AP station that ends its TXOP puts the BSSID there too); how many fell inside the NAV of the access point's last Block Ack to the laptop, and the median time after that Block Ack (ms); their signal (dBm, median) against the laptop's own RTS, and rates; the share of the Block Acks to the laptop with a Duration that a CF-End followed inside their NAV, and the time to the first (us, median and 10th-90th percentiles).

| Setting | Minutes | CF-End | CF-End+Ack | Per minute | By address | Inside the NAV | After the BA, median (ms) | Signal | Laptop's RTS | Rates | Block Acks followed by one | First after the BA (us) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q0-quiet | 10.0 | 3 | 0 | 0.30 | ap: 3 | 0 | 18189.5 | -41 | -40 | 6: 3 | 0.000 of 9599 | – |
| ef-quiet | 10.0 | 79493 | 0 | 7919.59 | ap: 79493 | 53064 | 0.1 | -41 | -40 | 6: 79493 | 0.995 of 59150 | 58 (57-242) |
| psoff-quiet | 10.0 | 4 | 0 | 0.40 | ap: 4 | 0 | 1394.1 | -42 | -40 | 6: 4 | 0.000 of 5198 | – |
| efpsoff-quiet | 10.0 | 80337 | 0 | 8001.44 | ap: 80337 | 53177 | 0.1 | -41 | -40 | 6: 80337 | 0.995 of 61065 | 58 (57-255) |
| q0wired-quiet | 10.0 | 0 | 0 | 0.00 | – | 0 | – | – | -40 | – | – | – |
| efwired-quiet | 10.0 | 0 | 0 | 0.00 | – | 0 | – | – | -40 | – | 0.000 of 6 | – |

## 7. The devices' NAV, modelled

Per setting and device kind: the share of the access point's RTS answered (in brackets: how many), for first attempts and retries, when the device's NAV as modelled from the kept frames was idle in both models, idle only because a CF-End reset it (freed by a CF-End), and busy in both. Frames the sniffer cannot decode are missing (and the captures of F9-F12 keep CTS and ACK frames without their Duration), so the model sets the NAV less than the devices may.

| Setting | Devices | Attempt | Idle in both | Freed by a CF-End | Busy in both |
|---|---|---|---|---|---|
| q0-quiet | Pi | first | 0.951 (96404) | – | 0.798 (1158) |
| q0-quiet | Pi | retry | 0.880 (3875) | – | 0.725 (131) |
| q0-quiet | robot | first | 0.932 (3378) | – | 0.979 (96) |
| q0-quiet | robot | retry | 0.886 (246) | – | 1.000 (1) |
| ef-quiet | Pi | first | 0.911 (16645) | 0.757 (55384) | 0.803 (5485) |
| ef-quiet | Pi | retry | 0.916 (6845) | 0.055 (61808) | 0.086 (2448) |
| ef-quiet | robot | first | 0.810 (289) | 0.886 (588) | 0.920 (25) |
| ef-quiet | robot | retry | 0.625 (24) | 0.812 (16) | 1.000 (2) |
| psoff-quiet | Pi | first | 0.944 (95793) | – | 0.766 (1177) |
| psoff-quiet | Pi | retry | 0.889 (4000) | – | 0.639 (119) |
| psoff-quiet | robot | first | 0.835 (3959) | – | 0.921 (89) |
| psoff-quiet | robot | retry | 0.757 (362) | – | 0.800 (5) |
| efpsoff-quiet | Pi | first | 0.916 (16354) | 0.764 (56993) | 0.814 (5296) |
| efpsoff-quiet | Pi | retry | 0.942 (6603) | 0.058 (60076) | 0.103 (2178) |
| efpsoff-quiet | robot | first | 0.867 (158) | 0.916 (705) | 0.850 (40) |
| efpsoff-quiet | robot | retry | 0.769 (13) | 0.842 (19) | 0.667 (3) |
| q0wired-quiet | Pi | first | 0.943 (100242) | – | 0.768 (1001) |
| q0wired-quiet | Pi | retry | 0.875 (4389) | – | 0.577 (137) |
| q0wired-quiet | robot | first | 0.915 (2745) | – | 0.954 (65) |
| q0wired-quiet | robot | retry | 0.914 (221) | – | – |
| efwired-quiet | Pi | first | 0.900 (105078) | – | 0.587 (2003) |
| efwired-quiet | Pi | retry | 0.923 (7653) | – | 0.685 (241) |
| efwired-quiet | robot | first | 0.705 (220) | – | 0.889 (9) |
| efwired-quiet | robot | retry | 0.591 (22) | – | – |

The Pis' first attempts freed by a CF-End: the share answered by time since the CF-End (us; how many):

- ef-quiet: 0+: 0.955 (3545), 100+: 0.438 (4891), 200+: 0.661 (10564), 400+: 0.760 (15028), 700+: 0.872 (11030), 1000+: 0.859 (6015), 1500+: 0.749 (2360), 2000+: 0.742 (1951)
- efpsoff-quiet: 0+: 0.947 (3464), 100+: 0.444 (5120), 200+: 0.686 (10753), 400+: 0.760 (15332), 700+: 0.884 (11213), 1000+: 0.843 (6141), 1500+: 0.774 (2696), 2000+: 0.783 (2274)

After a Pi left a first attempt freed by a CF-End unanswered: the Pi's next answer, and the access point's next BAR to it (each within 20 ms), against the end of the NAV that the CF-End should have cleared (model B; us, the share in each band):

- ef-quiet: 13452 first attempts unanswered
  - the next answer (10571; median 415): under -1000: 12%, -1000 to -500: 3%, -500 to -200: 1%, -200 to -100: 0%, -100 to 0: 6%, 0 to 100: 13%, 100 to 200: 7%, 200 to 500: 12%, 500 to 1000: 8%, 1000 to 2000: 5%, over 2000: 35%
  - the next BAR (7624; median -473): under -1000: 4%, -1000 to -500: 44%, -500 to -200: 26%, -200 to -100: 5%, -100 to 0: 4%, 0 to 100: 3%, 100 to 200: 2%, 200 to 500: 3%, 500 to 1000: 1%, 1000 to 2000: 1%, over 2000: 8%
- efpsoff-quiet: 13457 first attempts unanswered
  - the next answer (10643; median 402): under -1000: 12%, -1000 to -500: 3%, -500 to -200: 1%, -200 to -100: 0%, -100 to 0: 6%, 0 to 100: 12%, 100 to 200: 7%, 200 to 500: 11%, 500 to 1000: 7%, 1000 to 2000: 5%, over 2000: 34%
  - the next BAR (7400; median -474): under -1000: 4%, -1000 to -500: 44%, -500 to -200: 26%, -200 to -100: 5%, -100 to 0: 4%, 0 to 100: 3%, 100 to 200: 2%, 200 to 500: 3%, 500 to 1000: 1%, 1000 to 2000: 0%, over 2000: 8%

## 8. Per run: the laptop's bursts, CF-Ends, and the frames given up at each device

The laptop's bursts to the access point per second (a new one after 5 ms without a Block Ack to it); per minute, the CF-Ends and the frames given up at each device, in the category that carried its commands.

| Run | Bursts/s | CF-End | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|---|---|
| ef-quiet-r1 | 63.7 | 9996 | 496 | 371 | 201 | 78 | 14 |
| ef-quiet-r10 | 63.2 | 8064 | 642 | 288 | 123 | 101 | 31 |
| ef-quiet-r2 | 62.9 | 9845 | 469 | 365 | 213 | 142 | 5 |
| ef-quiet-r3 | 63.4 | 10081 | 482 | 418 | 236 | 65 | 4 |
| ef-quiet-r4 | 61.9 | 7874 | 511 | 245 | 131 | 122 | 58 |
| ef-quiet-r5 | 62.8 | 7713 | 567 | 244 | 110 | 328 | 70 |
| ef-quiet-r6 | 64.1 | 6866 | 559 | 252 | 126 | 104 | 35 |
| ef-quiet-r7 | 62.3 | 7605 | 451 | 257 | 139 | 296 | 38 |
| ef-quiet-r8 | 58.9 | 5258 | 492 | 184 | 70 | 199 | 35 |
| ef-quiet-r9 | 63.2 | 5894 | 612 | 172 | 49 | 181 | 50 |
| efpsoff-quiet-r1 | 59.3 | 8840 | 489 | 296 | 140 | 163 | 32 |
| efpsoff-quiet-r10 | 63.1 | 7000 | 538 | 266 | 97 | 318 | 45 |
| efpsoff-quiet-r2 | 61.0 | 9240 | 515 | 344 | 203 | 85 | 17 |
| efpsoff-quiet-r3 | 62.4 | 8656 | 526 | 293 | 167 | 174 | 29 |
| efpsoff-quiet-r4 | 61.7 | 8059 | 429 | 233 | 104 | 92 | 47 |
| efpsoff-quiet-r5 | 62.8 | 7697 | 470 | 265 | 139 | 99 | 28 |
| efpsoff-quiet-r6 | 62.2 | 7841 | 507 | 264 | 138 | 182 | 31 |
| efpsoff-quiet-r7 | 64.5 | 8519 | 530 | 314 | 185 | 176 | 33 |
| efpsoff-quiet-r8 | 62.5 | 7252 | 500 | 292 | 151 | 52 | 37 |
| efpsoff-quiet-r9 | 62.4 | 6915 | 649 | 160 | 71 | 155 | 42 |
| efwired-quiet-r1 | 0.5 | 0 | 4 | 0 | 0 | 9 | 7 |
| efwired-quiet-r10 | 0.2 | 0 | 24 | 0 | 1 | 89 | 25 |
| efwired-quiet-r2 | 0.2 | 0 | 3 | 0 | 1 | 381 | 13 |
| efwired-quiet-r3 | 0.2 | 0 | 0 | 0 | 0 | 13 | 0 |
| efwired-quiet-r4 | 0.4 | 0 | 22 | 0 | 2 | 169 | 18 |
| efwired-quiet-r5 | 0.3 | 0 | 42 | 0 | 0 | 43 | 9 |
| efwired-quiet-r6 | 0.3 | 0 | 0 | 1 | 0 | 198 | 24 |
| efwired-quiet-r7 | 0.5 | 0 | 86 | 15 | 0 | 212 | 21 |
| efwired-quiet-r8 | 0.4 | 0 | 9 | 2 | 1 | 82 | 31 |
| efwired-quiet-r9 | 0.3 | 0 | 36 | 0 | 0 | 543 | 71 |
| psoff-quiet-r1 | 60.0 | 0 | 6 | 0 | 0 | 16 | 3 |
| psoff-quiet-r10 | 56.6 | 1 | 28 | 4 | 8 | 57 | 49 |
| psoff-quiet-r2 | 59.0 | 0 | 0 | 0 | 0 | 0 | 0 |
| psoff-quiet-r3 | 59.3 | 0 | 3 | 4 | 0 | 39 | 16 |
| psoff-quiet-r4 | 60.0 | 1 | 5 | 0 | 0 | 104 | 18 |
| psoff-quiet-r5 | 59.2 | 0 | 0 | 3 | 2 | 161 | 11 |
| psoff-quiet-r6 | 60.2 | 0 | 29 | 5 | 5 | 362 | 34 |
| psoff-quiet-r7 | 56.4 | 2 | 22 | 5 | 4 | 218 | 32 |
| psoff-quiet-r8 | 60.4 | 0 | 8 | 3 | 0 | 56 | 26 |
| psoff-quiet-r9 | 60.0 | 0 | 33 | 3 | 1 | 118 | 41 |
| q0-quiet-r1 | 59.7 | 1 | 1 | 0 | 0 | 206 | 3 |
| q0-quiet-r10 | 59.5 | 2 | 11 | 3 | 5 | 127 | 22 |
| q0-quiet-r2 | 59.8 | 0 | 10 | 0 | 1 | 14 | 17 |
| q0-quiet-r3 | 58.8 | 0 | 1 | 0 | 1 | 5 | 10 |
| q0-quiet-r4 | 59.5 | 0 | 0 | 0 | 1 | 22 | 17 |
| q0-quiet-r5 | 57.4 | 0 | 2 | 1 | 0 | 39 | 13 |
| q0-quiet-r6 | 59.4 | 0 | 12 | 5 | 0 | 80 | 29 |
| q0-quiet-r7 | 58.4 | 0 | 5 | 3 | 4 | 22 | 15 |
| q0-quiet-r8 | 59.0 | 0 | 17 | 2 | 2 | 8 | 11 |
| q0-quiet-r9 | 60.0 | 0 | 9 | 3 | 2 | 42 | 34 |
| q0wired-quiet-r1 | 0.2 | 0 | 0 | 1 | 0 | 4 | 5 |
| q0wired-quiet-r10 | 0.4 | 0 | 53 | 3 | 1 | 206 | 23 |
| q0wired-quiet-r2 | 0.3 | 0 | 5 | 5 | 0 | 11 | 8 |
| q0wired-quiet-r3 | 0.7 | 0 | 0 | 0 | 0 | 13 | 9 |
| q0wired-quiet-r4 | 0.0 | 0 | 0 | 0 | 1 | 98 | 15 |
| q0wired-quiet-r5 | 0.2 | 0 | 8 | 2 | 1 | 32 | 14 |
| q0wired-quiet-r6 | 0.3 | 0 | 1 | 2 | 0 | 10 | 13 |
| q0wired-quiet-r7 | 0.4 | 0 | 14 | 2 | 2 | 16 | 30 |
| q0wired-quiet-r8 | 0.3 | 0 | 8 | 5 | 1 | 28 | 30 |
| q0wired-quiet-r9 | 0.4 | 0 | 3 | 2 | 1 | 15 | 34 |

Per setting, the mean over its runs (and the range).

| Setting | Bursts/s | CF-End | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|---|---|
| q0-quiet | 59.1 (57.4–60.0) | 0.3 (0–2) | 6.8 (0–17) | 1.7 (0–5) | 1.6 (0–5) | 56.5 (5–206) | 17.0 (3–34) |
| ef-quiet | 62.6 (58.9–64.1) | 7919.6 (5258–10081) | 528.2 (451–642) | 279.7 (172–418) | 139.7 (49–236) | 161.6 (65–328) | 33.9 (4–70) |
| psoff-quiet | 59.1 (56.4–60.4) | 0.4 (0–2) | 13.3 (0–33) | 2.7 (0–5) | 2.0 (0–8) | 113.1 (0–362) | 22.9 (0–49) |
| efpsoff-quiet | 62.2 (59.3–64.5) | 8001.8 (6915–9240) | 515.4 (429–649) | 272.7 (160–344) | 139.5 (71–203) | 149.6 (52–318) | 34.0 (17–47) |
| q0wired-quiet | 0.3 (0.0–0.7) | 0.0 (0–0) | 9.2 (0–53) | 2.2 (0–5) | 0.7 (0–2) | 43.2 (4–206) | 18.0 (5–34) |
| efwired-quiet | 0.3 (0.2–0.5) | 0.0 (0–0) | 22.5 (0–86) | 1.8 (0–15) | 0.5 (0–2) | 174.0 (9–543) | 21.8 (0–71) |

The ratio of two settings, paired by repeat: the geometric mean [95% t-interval of the log ratio], and the p of the t-test of the log ratio; – where a run counts none.

| Load | Ratio | Bursts/s | CF-End | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|---|---|---|
| quiet | ef / q0 | 1.06 [1.04, 1.08], p 0.0000 | – | – | – | – | 4.52 [1.68, 12.11], p 0.0072 | 1.70 [0.84, 3.44], p 0.1223 |
| quiet | efpsoff / psoff | 1.05 [1.02, 1.08], p 0.0042 | – | – | – | – | – | – |
| quiet | efwired / q0wired | 1.08 [0.52, 2.24], p 0.8204 | – | – | – | – | 4.31 [1.38, 13.43], p 0.0174 | – |
