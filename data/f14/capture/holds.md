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
| q0-quiet | Pi | 0 | 289757 | 3.4 | 0.3 | 98 | -12.6 | 3 |
| q0-quiet | robot | 0 | 70850 | 36.8 | 10.4 | 738 | -7.9 | 0 |
| ef-quiet | Pi | 0 | 1906 | 1.5 | 23.1 | 25 | 7370.3 | 19 |
| ef-quiet | Pi | 5 | 224602 | 315.8 | 42.3 | 9511 | -0.8 | 0 |
| ef-quiet | robot | 5 | 65532 | 97.7 | 29.9 | 1960 | -15.7 | 2 |
| psoff-quiet | Pi | 0 | 289703 | 6.0 | 0.6 | 174 | -10.5 | 7 |
| psoff-quiet | robot | 0 | 70327 | 68.0 | 19.4 | 1360 | -10.7 | 5 |
| efpsoff-quiet | Pi | 0 | 1927 | 1.6 | 25.4 | 26 | 9503.9 | 23 |
| efpsoff-quiet | Pi | 5 | 228065 | 309.2 | 40.8 | 9314 | -0.8 | 0 |
| efpsoff-quiet | robot | 5 | 65071 | 91.8 | 28.3 | 1833 | -15.2 | 10 |
| q0wired-quiet | Pi | 0 | 290311 | 4.0 | 0.4 | 120 | -9.2 | 1 |
| q0wired-quiet | robot | 0 | 71577 | 30.6 | 8.6 | 614 | -13.2 | 1 |
| efwired-quiet | Pi | 0 | 1802 | 1.9 | 32.2 | 31 | 4890.0 | 27 |
| efwired-quiet | Pi | 5 | 287779 | 8.3 | 0.9 | 249 | -12.3 | 0 |
| efwired-quiet | robot | 5 | 66269 | 97.9 | 29.7 | 1951 | -14.7 | 14 |

The access point's BARs: per setting, device kind and TID, how many; the RTS to the device in the chain just before each (each within 3 ms of the next): the median and the 10th-90th percentiles, and the share of them answered; the BARs' rates (Mbit/s: count).

| Setting | Devices | TID | BARs | RTS before, median (10th-90th) | Answered | Rates |
|---|---|---|---|---|---|---|
| q0-quiet | Pi | 0 | 96 | 0 (0-0) | 0.500 | 1: 96 |
| q0-quiet | Pi | 5 | 33 | 0 (0-0) | 0.000 | 1: 33 |
| q0-quiet | robot | 0 | 394 | 0 (0-0) | 1.000 | 1: 394 |
| ef-quiet | Pi | 0 | 82 | 0 (0-1) | 1.000 | 1: 82 |
| ef-quiet | Pi | 5 | 7577 | 8 (7-8) | 0.001 | 1: 7577 |
| ef-quiet | robot | 5 | 1453 | 0 (0-0) | 0.000 | 1: 1453 |
| psoff-quiet | Pi | 0 | 123 | 0 (0-0) | 0.600 | 1: 123 |
| psoff-quiet | Pi | 5 | 33 | 0 (0-0) | 0.500 | 1: 33 |
| psoff-quiet | robot | 0 | 574 | 0 (0-0) | 0.667 | 1: 574 |
| efpsoff-quiet | Pi | 0 | 84 | 0 (0-1) | 1.000 | 1: 84 |
| efpsoff-quiet | Pi | 5 | 7386 | 8 (7-8) | 0.001 | 1: 7386 |
| efpsoff-quiet | robot | 5 | 1424 | 0 (0-0) | 0.000 | 1: 1424 |
| q0wired-quiet | Pi | 0 | 82 | 0 (0-0) | 0.333 | 1: 82 |
| q0wired-quiet | Pi | 5 | 36 | 0 (0-0) | 1.000 | 1: 36 |
| q0wired-quiet | robot | 0 | 405 | 0 (0-0) | 0.000 | 1: 405 |
| efwired-quiet | Pi | 0 | 73 | 0 (0-1) | 0.889 | 1: 73 |
| efwired-quiet | Pi | 5 | 81 | 0 (0-1) | 0.739 | 1: 81 |
| efwired-quiet | robot | 5 | 1105 | 0 (0-0) | 0.333 | 1: 1105 |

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
| q0-quiet | Pi | 0 | 9625 | 30.9 | 550 | 190 | 77 | 47 | 40 | 16 | 4 | 5 |
| q0-quiet | robot | 0 | 3530 | 36.5 | 350 | 127 | 67 | 35 | 42 | 50 | 20 | 41 |
| ef-quiet | Pi | 5 | 7459 | 95.2 | 1352 | 773 | 491 | 122 | 83 | 41 | 2 | 2 |
| ef-quiet | robot | 5 | 3264 | 54.5 | 280 | 154 | 109 | 65 | 123 | 243 | 74 | 46 |
| psoff-quiet | Pi | 0 | 9620 | 34.3 | 562 | 201 | 98 | 57 | 85 | 20 | 4 | 5 |
| psoff-quiet | robot | 0 | 3503 | 70.1 | 478 | 232 | 158 | 114 | 157 | 130 | 50 | 88 |
| efpsoff-quiet | Pi | 5 | 7572 | 87.5 | 1306 | 699 | 383 | 132 | 78 | 31 | 3 | 4 |
| efpsoff-quiet | robot | 5 | 3240 | 59.6 | 418 | 152 | 103 | 64 | 114 | 224 | 62 | 59 |
| q0wired-quiet | Pi | 0 | 9645 | 24.6 | 439 | 180 | 79 | 27 | 12 | 2 | 2 | 0 |
| q0wired-quiet | robot | 0 | 3567 | 30.5 | 270 | 128 | 56 | 32 | 33 | 43 | 25 | 25 |
| efwired-quiet | Pi | 5 | 9558 | 43.6 | 531 | 378 | 189 | 84 | 78 | 48 | 6 | 0 |
| efwired-quiet | robot | 5 | 3301 | 49.3 | 215 | 172 | 114 | 69 | 97 | 167 | 50 | 106 |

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
