## 1. The access point's RTS and the NAV of its Block Acks to the laptop

The Duration of the access point's Block Acks to the laptop (the NAV they set, us), by TID: how many, the median and the 10th-90th percentiles.

| Setting | TID 0 | TID 5 | TID 6 |
|---|---|---|---|
| q0-quiet | 74864: 0 (0-0) | – | – |
| ef-quiet | 550: 0 (0-0) | 69370: 2768 (2571-2804) | – |

The Duration of the laptop's RTS to the access point (us: the time its TXOP reserves): how many, the median and the 10th-90th percentiles.

| Setting | Laptop's RTS |
|---|---|
| q0-quiet | 120687: 184 (159-242) |
| ef-quiet | 125684: 2978 (175-2979) |

Per setting: the share of the access point's RTS to the devices answered with a CTS, for those inside the NAV of the access point's last Block Ack to the laptop and those outside it (in brackets: how many); first attempts (not a retry within 3 ms) and all.

| Setting | Pis, first: inside | outside | Pis, all: inside | outside | Robots, all: inside | outside |
|---|---|---|---|---|---|---|
| q0-quiet | – | 0.996 (105085) | – | 0.995 (105840) | – | 1.000 (11) |
| ef-quiet | 0.724 (50001) | 0.975 (11277) | 0.301 (133841) | 0.916 (16906) | 1.000 (353) | 1.000 (79) |

## 2. The frames the access point gave up

Per setting, device kind and TID: frames acknowledged; sequence numbers skipped (never acknowledged though later ones were) per device-minute and per 1,000 frames; of those, moved past by a BAR (median ms from the BAR to the first later frame acknowledged; negative: the BAR came first), or by nothing seen.

| Setting | Devices | TID | Acknowledged | Skipped/min | Skipped per 1,000 | Moved by a BAR | BAR, median (ms) | No BAR seen |
|---|---|---|---|---|---|---|---|---|
| q0-quiet | esp0 | 0 | 32465 | 12.0 | 3.7 | 31 | 10668.2 | 89 |
| q0-quiet | esp2 | 0 | 36754 | 0.0 | 0.0 | 0 | nan | 0 |
| q0-quiet | opi14 | 0 | 108823 | 0.3 | 0.0 | 3 | -0.8 | 0 |
| q0-quiet | opi20 | 0 | 108697 | 0.0 | 0.0 | 0 | nan | 0 |
| q0-quiet | opi21 | 0 | 72698 | 0.1 | 0.0 | 1 | -0.7 | 0 |
| ef-quiet | esp0 | 5 | 33402 | 89.2 | 26.8 | 894 | -16.1 | 1 |
| ef-quiet | esp2 | 5 | 36448 | 6.2 | 1.7 | 62 | -16.3 | 0 |
| ef-quiet | opi14 | 5 | 71485 | 414.7 | 58.2 | 4161 | -0.7 | 0 |
| ef-quiet | opi20 | 5 | 76891 | 372.9 | 48.7 | 3741 | -0.8 | 0 |
| ef-quiet | opi21 | 5 | 58282 | 263.4 | 45.3 | 2643 | -0.6 | 0 |

The access point's BARs: per setting, device kind and TID, how many; the RTS to the device in the chain just before each (each within 3 ms of the next): the median and the 10th-90th percentiles, and the share of them answered; the BARs' rates (Mbit/s: count).

| Setting | Devices | TID | BARs | RTS before, median (10th-90th) | Answered | Rates |
|---|---|---|---|---|---|---|
| ef-quiet | esp0 | 5 | 831 | 0 (0-0) | 0.000 | 1: 831 |
| ef-quiet | esp2 | 5 | 62 | 0 (0-0) | 0.000 | 1: 62 |
| ef-quiet | opi14 | 5 | 4047 | 8 (7-8) | 0.001 | 1: 4047 |
| ef-quiet | opi20 | 5 | 3572 | 8 (7-8) | 0.002 | 1: 3572 |
| ef-quiet | opi21 | 5 | 2644 | 8 (8-8) | 0.001 | 1: 2644 |

## 3. The Pis' late commands against the skipped frames

The clocks of 20 runs aligned by the capture's own records; the sniffer's drifts 76 to 89 ppm against the host's.

A check, not used for it: in the 20 q0 and ef runs on the quiet network sent by the Wi-Fi, the laptop's first acknowledged uplink came 0.7 to 2.7 ms after a tick's send time (each run's 5th percentile; median 1.4).

Per setting: of the commands over 60 ms late at a Pi's receivers (and of all its commands), the share that arrived 95-125 ms after a frame the access point skipped for that Pi, against the same with the skips moved 25 ms; the share of skips followed 95-125 ms later by a late command at the Pi.

| Setting | Late commands | After a skip | Skips moved | All commands | After a skip | Skips moved | Skips followed by a late command |
|---|---|---|---|---|---|---|---|
| ef-quiet | 137558 | 0.406 | 0.020 | 288000 | 0.328 | 0.050 | 0.676 (10199) |

The late commands' arrival less every skip on their Pi in the 300 ms before it, in 2 ms bins from 80 ms (count; with the skips moved in brackets):

- ef-quiet: 80: 193 (12828), 82: 307 (7715), 84: 869 (4164), 86: 1112 (2144), 88: 672 (1460), 90: 543 (942), 92: 558 (562), 94: 453 (338), 96: 349 (195), 98: 399 (166), 100: 3573 (167), 102: 12976 (131), 104: 15475 (120), 106: 9841 (77), 108: 5890 (65), 110: 2879 (69), 112: 1728 (157), 114: 1206 (298), 116: 730 (416), 118: 433 (384), 120: 260 (236), 122: 152 (144), 124: 179 (89), 126: 156 (90), 128: 123 (211), 130: 97 (599), 132: 68 (1137), 134: 67 (1252), 136: 91 (1021), 138: 238 (709)

The driver's logic replayed on the frames each Pi acknowledged (a window of 64 frames, a timeout of 104 ms), in the TID that carried its commands. Of the commands over 60 ms late at the Pis' receivers, the share that arrived -4 to +20 ms from a moment at which it let held frames go, and at a timeout; the same with those moments moved; the range over the runs with 100 late commands or more; how often it let frames go, by the reason; and the timeouts followed by a late command within 20 ms, by their number in a row. Settings with fewer than 100 late commands are left out.

| Setting | Late commands | At a release | At a timeout | Moved 25 ms | Moved 50 ms | Per run | Timeouts | Filled | Window | 1st followed | 2nd | 3rd | later |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q0-quiet | 239 | 0.188 | 0.188 | 0.000 | 0.000 | – | 4 | 42 | 0 | 1.000 (3) | 1.000 (1) | – | – |
| ef-quiet | 137558 | 0.969 | 0.969 | 0.009 | 0.004 | 0.806-0.991 (10) | 10183 | 23 | 0 | 0.997 (6633) | 0.978 (2572) | 0.959 (726) | 0.925 (252) |

The share at a release with the replay's window (frames) or timeout (ms) changed, over the Pis with 100 late commands or more in a run, on the quiet network:

| Setting | Late commands | 16, 104 ms | 32, 104 ms | 48, 104 ms | 96, 104 ms | 128, 104 ms | 64, 96 ms | 64, 100 ms | 64, 108 ms | 64, 112 ms |
|---|---|---|---|---|---|---|---|---|---|---|
| ef-quiet | 137558 | 0.864 | 0.959 | 0.968 | 0.969 | 0.969 | 0.584 | 0.860 | 0.448 | 0.066 |

## 4. Over the air: pauses in the frames newly acknowledged

Per setting and device kind, in the TID that carried each device's commands: frames newly acknowledged per device-minute; the pauses between them over 60 ms per device-minute; their count by length (ms).

| Setting | Devices | TID | Frames/min | Pauses > 60 ms/min | 60-80 | 80-100 | 100-120 | 120-140 | 140-180 | 180-240 | 240-300 | > 300 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q0-quiet | esp0 | 0 | 3235 | 15.9 | 40 | 36 | 22 | 6 | 12 | 10 | 7 | 27 |
| q0-quiet | esp2 | 0 | 3663 | 0.3 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| q0-quiet | opi14 | 0 | 10845 | 0.0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| q0-quiet | opi20 | 0 | 10832 | 0.0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| q0-quiet | opi21 | 0 | 7245 | 0.0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ef-quiet | esp0 | 5 | 3329 | 49.0 | 148 | 64 | 40 | 34 | 53 | 140 | 5 | 8 |
| ef-quiet | esp2 | 5 | 3633 | 11.6 | 96 | 4 | 3 | 2 | 5 | 4 | 0 | 2 |
| ef-quiet | opi14 | 5 | 7125 | 114.8 | 605 | 363 | 169 | 8 | 4 | 2 | 1 | 0 |
| ef-quiet | opi20 | 5 | 7663 | 101.2 | 556 | 283 | 164 | 6 | 4 | 0 | 1 | 1 |
| ef-quiet | opi21 | 5 | 5809 | 62.5 | 303 | 135 | 131 | 36 | 21 | 0 | 1 | 0 |

## 5. Block Ack agreements the access point tried to set up

Per setting and device, per minute of stream: the access point's ADDBA requests by TID; the device's answers by (TID, status): 0 accepted, 1 unspecified failure, 37 declined; the frames by rate (Mbit/s); and the time these frames and the ACKs that answer them took on the air, in ms per second of stream. Settings with none are left out.


## 6. CF-End frames (kept from the F10 capture on)

A CF-End ends a TXOP early and resets the NAV of every station that hears it. Per setting: CF-End and CF-End+CF-Ack frames whose BSSID (TA) is listed, per minute of stream; by that address (a non-AP station that ends its TXOP puts the BSSID there too); how many fell inside the NAV of the access point's last Block Ack to the laptop, and the median time after that Block Ack (ms); their signal (dBm, median) against the laptop's own RTS, and rates; the share of the Block Acks to the laptop with a Duration that a CF-End followed inside their NAV, and the time to the first (us, median and 10th-90th percentiles).

| Setting | Minutes | CF-End | CF-End+Ack | Per minute | By address | Inside the NAV | After the BA, median (ms) | Signal | Laptop's RTS | Rates | Block Acks followed by one | First after the BA (us) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q0-quiet | 10.0 | 4 | 0 | 0.40 | ap: 4 | 0 | – | -38 | -38 | 6: 4 | – | – |
| ef-quiet | 10.0 | 101698 | 0 | 10135.91 | ap: 101698 | 65379 | 0.2 | -38 | -38 | 6: 101698 | 0.997 of 67662 | 58 (57-211) |

## 7. The devices' NAV, modelled

Per setting and device kind: the share of the access point's RTS answered (in brackets: how many), for first attempts and retries, when the device's NAV as modelled from the kept frames was idle in both models, idle only because a CF-End reset it (freed by a CF-End), and busy in both. Frames the sniffer cannot decode are missing (and the captures of F9-F12 keep CTS and ACK frames without their Duration), so the model sets the NAV less than the devices may.

| Setting | Devices | Attempt | Idle in both | Freed by a CF-End | Busy in both |
|---|---|---|---|---|---|
| q0-quiet | Pi | first | 0.998 (103705) | – | 0.820 (1380) |
| q0-quiet | Pi | retry | 0.883 (690) | – | 0.862 (65) |
| q0-quiet | robot | first | 1.000 (11) | – | – |
| q0-quiet | robot | retry | – | – | – |
| ef-quiet | Pi | first | 0.977 (6875) | 0.737 (49541) | 0.815 (4862) |
| ef-quiet | Pi | retry | 0.992 (4469) | 0.049 (82155) | 0.067 (2845) |
| ef-quiet | robot | first | 1.000 (60) | 1.000 (336) | 1.000 (29) |
| ef-quiet | robot | retry | – | 1.000 (5) | 1.000 (2) |

The Pis' first attempts freed by a CF-End: the share answered by time since the CF-End (us; how many):

- ef-quiet: 0+: 0.995 (4330), 100+: 0.313 (5794), 200+: 0.653 (11655), 400+: 0.756 (13962), 700+: 0.877 (7895), 1000+: 0.915 (3690), 1500+: 0.896 (1148), 2000+: 0.840 (1067)

After a Pi left a first attempt freed by a CF-End unanswered: the Pi's next answer, and the access point's next BAR to it (each within 20 ms), against the end of the NAV that the CF-End should have cleared (model B; us, the share in each band):

- ef-quiet: 13025 first attempts unanswered
  - the next answer (10538; median 156): under -1000: 17%, -1000 to -500: 3%, -500 to -200: 1%, -200 to -100: 0%, -100 to 0: 8%, 0 to 100: 16%, 100 to 200: 7%, 200 to 500: 10%, 500 to 1000: 5%, 1000 to 2000: 3%, over 2000: 29%
  - the next BAR (10247; median -624): under -1000: 6%, -1000 to -500: 56%, -500 to -200: 21%, -200 to -100: 4%, -100 to 0: 3%, 0 to 100: 2%, 100 to 200: 1%, 200 to 500: 2%, 500 to 1000: 0%, 1000 to 2000: 0%, over 2000: 5%

## 8. Per run: the laptop's bursts, CF-Ends, and the frames given up at each device

The laptop's bursts to the access point per second (a new one after 5 ms without a Block Ack to it); per minute, the CF-Ends and the frames given up at each device, in the category that carried its commands.

| Run | Bursts/s | CF-End | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|---|---|
| ef-quiet-r1 | 62.5 | 10637 | 437 | 378 | 288 | 163 | 5 |
| ef-quiet-r10 | 63.1 | 10176 | 465 | 416 | 294 | 121 | 4 |
| ef-quiet-r2 | 63.4 | 10502 | 426 | 392 | 283 | 95 | 5 |
| ef-quiet-r3 | 62.5 | 11131 | 434 | 407 | 275 | 69 | 7 |
| ef-quiet-r4 | 63.3 | 10700 | 436 | 381 | 284 | 77 | 4 |
| ef-quiet-r5 | 62.4 | 10731 | 408 | 349 | 209 | 96 | 10 |
| ef-quiet-r6 | 63.2 | 10288 | 467 | 431 | 310 | 70 | 4 |
| ef-quiet-r7 | 63.1 | 9967 | 469 | 470 | 320 | 89 | 0 |
| ef-quiet-r8 | 60.3 | 9265 | 414 | 375 | 271 | 77 | 5 |
| ef-quiet-r9 | 56.2 | 7963 | 192 | 132 | 100 | 38 | 18 |
| q0-quiet-r1 | 60.1 | 0 | 0 | 0 | 0 | 0 | 0 |
| q0-quiet-r10 | 60.0 | 0 | 0 | 0 | 0 | 0 | 0 |
| q0-quiet-r2 | 59.9 | 0 | 0 | 0 | 0 | 0 | 0 |
| q0-quiet-r3 | 60.1 | 0 | 0 | 0 | 0 | 0 | 0 |
| q0-quiet-r4 | 60.1 | 0 | 0 | 0 | 0 | 0 | 0 |
| q0-quiet-r5 | 60.1 | 2 | 0 | 0 | 0 | 0 | 0 |
| q0-quiet-r6 | 60.1 | 0 | 0 | 0 | 0 | 50 | 0 |
| q0-quiet-r7 | 60.0 | 0 | 0 | 0 | 0 | 39 | 0 |
| q0-quiet-r8 | 60.3 | 0 | 3 | 0 | 1 | 0 | 0 |
| q0-quiet-r9 | 60.4 | 2 | 0 | 0 | 0 | 31 | 0 |

Per setting, the mean over its runs (and the range).

| Setting | Bursts/s | CF-End | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|---|---|
| q0-quiet | 60.1 (59.9–60.4) | 0.4 (0–2) | 0.3 (0–3) | 0.0 (0–0) | 0.1 (0–1) | 12.0 (0–50) | 0.0 (0–0) |
| ef-quiet | 62.0 (56.2–63.4) | 10136.0 (7963–11131) | 414.7 (192–469) | 372.9 (132–470) | 263.4 (100–320) | 89.2 (38–163) | 6.2 (0–18) |

The ratio of two settings, paired by repeat: the geometric mean [95% t-interval of the log ratio], and the p of the t-test of the log ratio; – where a run counts none.

| Load | Ratio | Bursts/s | CF-End | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|---|---|---|
| quiet | ef / q0 | 1.03 [1.00, 1.06], p 0.0374 | – | – | – | – | – | – |
