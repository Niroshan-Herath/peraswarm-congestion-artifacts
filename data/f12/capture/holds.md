## 1. The access point's RTS and the NAV of its Block Acks to the laptop

The Duration of the access point's Block Acks to the laptop (the NAV they set, us), by TID: how many, the median and the 10th-90th percentiles.

| Setting | TID 0 | TID 5 | TID 6 |
|---|---|---|---|
| q0-quiet | 32801: 0 (0-0) | – | – |
| ef-quiet | 137: 0 (0-0) | 34469: 2657 (2428-2779) | – |
| q0-nagle-quiet | 24806: 0 (0-0) | – | – |
| ef-nagle-quiet | 516: 0 (0-0) | 30426: 2585 (2204-2772) | – |

The Duration of the laptop's RTS to the access point (us: the time its TXOP reserves): how many, the median and the 10th-90th percentiles.

| Setting | Laptop's RTS |
|---|---|
| q0-quiet | 54255: 220 (166-328) |
| ef-quiet | 48608: 2978 (192-2979) |
| q0-nagle-quiet | 39587: 242 (170-432) |
| ef-nagle-quiet | 35176: 2978 (182-2979) |

Per setting: the share of the access point's RTS to the devices answered with a CTS, for those inside the NAV of the access point's last Block Ack to the laptop and those outside it (in brackets: how many); first attempts (not a retry within 3 ms) and all.

| Setting | Pis, first: inside | outside | Pis, all: inside | outside | Robots, all: inside | outside |
|---|---|---|---|---|---|---|
| q0-quiet | – | 0.972 (52550) | – | 0.969 (55758) | – | 0.995 (204) |
| ef-quiet | 0.860 (36034) | 0.944 (8545) | 0.577 (58975) | 0.915 (11820) | 0.990 (98) | 1.000 (15) |
| q0-nagle-quiet | – | 0.969 (35986) | – | 0.965 (38228) | – | 0.994 (11271) |
| ef-nagle-quiet | 0.880 (28242) | 0.938 (6861) | 0.663 (41066) | 0.887 (9249) | 0.997 (7924) | 0.995 (2251) |

## 2. The frames the access point gave up

Per setting, device kind and TID: frames acknowledged; sequence numbers skipped (never acknowledged though later ones were) per device-minute and per 1,000 frames; of those, moved past by a BAR (median ms from the BAR to the first later frame acknowledged; negative: the BAR came first), or by nothing seen.

| Setting | Devices | TID | Acknowledged | Skipped/min | Skipped per 1,000 | Moved by a BAR | BAR, median (ms) | No BAR seen |
|---|---|---|---|---|---|---|---|---|
| q0-quiet | Pi | 0 | 144457 | 6.2 | 0.6 | 93 | -6.7 | 0 |
| q0-quiet | robot | 0 | 35640 | 17.9 | 5.0 | 179 | -12.8 | 0 |
| ef-quiet | Pi | 5 | 125884 | 176.6 | 21.1 | 2656 | -0.8 | 0 |
| ef-quiet | robot | 5 | 34284 | 41.0 | 12.0 | 410 | -16.0 | 1 |
| q0-nagle-quiet | Pi | 0 | 144453 | 3.8 | 0.4 | 55 | -11.1 | 2 |
| q0-nagle-quiet | robot | 0 | 35508 | 9.9 | 2.8 | 99 | -24.1 | 0 |
| ef-nagle-quiet | Pi | 5 | 137164 | 96.4 | 10.6 | 1448 | -1.0 | 1 |
| ef-nagle-quiet | robot | 5 | 34161 | 4.3 | 1.3 | 41 | -15.0 | 2 |

The access point's BARs: per setting, device kind and TID, how many; the RTS to the device in the chain just before each (each within 3 ms of the next): the median and the 10th-90th percentiles, and the share of them answered; the BARs' rates (Mbit/s: count).

| Setting | Devices | TID | BARs | RTS before, median (10th-90th) | Answered | Rates |
|---|---|---|---|---|---|---|
| q0-quiet | Pi | 0 | 103 | 0 (0-1) | 0.722 | 1: 103 |
| q0-quiet | Pi | 5 | 23 | 0 (0-0) | 0.500 | 1: 23 |
| q0-quiet | robot | 0 | 176 | 0 (0-0) | 0.000 | 1: 176 |
| ef-quiet | Pi | 0 | 42 | 0 (0-0) | 1.000 | 1: 42 |
| ef-quiet | Pi | 5 | 2590 | 8 (7-8) | 0.002 | 1: 2590 |
| ef-quiet | robot | 5 | 406 | 0 (0-0) | 0.000 | 1: 406 |
| q0-nagle-quiet | Pi | 0 | 68 | 0 (0-0) | 1.000 | 1: 68 |
| q0-nagle-quiet | robot | 0 | 95 | 0 (0-0) | 0.000 | 1: 95 |
| ef-nagle-quiet | Pi | 0 | 45 | 0 (0-1) | 1.000 | 1: 45 |
| ef-nagle-quiet | Pi | 5 | 1397 | 8 (0-8) | 0.012 | 1: 1397 |
| ef-nagle-quiet | robot | 5 | 44 | 0 (0-0) | 0.000 | 1: 44 |

## 3. The Pis' late commands against the skipped frames

The clocks of 20 runs aligned by the capture's own records; the sniffer's drifts 83 to 85 ppm against the host's.

A check, not used for it: in the 10 q0 and ef runs on the quiet network sent by the Wi-Fi, the laptop's first acknowledged uplink came 1.5 to 1.7 ms after a tick's send time (each run's 5th percentile; median 1.6).

Per setting: of the commands over 60 ms late at a Pi's receivers (and of all its commands), the share that arrived 95-125 ms after a frame the access point skipped for that Pi, against the same with the skips moved 25 ms; the share of skips followed 95-125 ms later by a late command at the Pi.

| Setting | Late commands | After a skip | Skips moved | All commands | After a skip | Skips moved | Skips followed by a late command |
|---|---|---|---|---|---|---|---|
| ef-quiet | 35223 | 0.465 | 0.044 | 144000 | 0.196 | 0.044 | 0.715 (2572) |
| ef-nagle-quiet | 21510 | 0.705 | 0.072 | 144000 | 0.157 | 0.037 | 0.868 (1375) |

The late commands' arrival less every skip on their Pi in the 300 ms before it, in 2 ms bins from 80 ms (count; with the skips moved in brackets):

- ef-quiet: 80: 38 (3560), 82: 58 (1903), 84: 143 (1307), 86: 193 (830), 88: 152 (524), 90: 132 (365), 92: 84 (262), 94: 86 (146), 96: 81 (124), 98: 129 (123), 100: 713 (117), 102: 3857 (108), 104: 4620 (83), 106: 2406 (68), 108: 1634 (29), 110: 1044 (34), 112: 656 (56), 114: 419 (115), 116: 326 (182), 118: 194 (163), 120: 120 (133), 122: 128 (111), 124: 114 (81), 126: 126 (63), 128: 85 (79), 130: 84 (151), 132: 44 (316), 134: 27 (345), 136: 43 (262), 138: 79 (149)
- ef-nagle-quiet: 80: 27 (3504), 82: 29 (2003), 84: 23 (1417), 86: 31 (883), 88: 24 (567), 90: 23 (394), 92: 33 (246), 94: 22 (188), 96: 20 (171), 98: 30 (173), 100: 502 (158), 102: 2963 (135), 104: 4066 (98), 106: 2651 (67), 108: 1647 (80), 110: 1158 (51), 112: 704 (72), 114: 478 (73), 116: 299 (94), 118: 215 (106), 120: 181 (105), 122: 164 (61), 124: 172 (43), 126: 154 (26), 128: 112 (44), 130: 78 (75), 132: 67 (106), 134: 69 (92), 136: 62 (84), 138: 73 (86)

The driver's logic replayed on the frames each Pi acknowledged (a window of 64 frames, a timeout of 104 ms), in the TID that carried its commands. Of the commands over 60 ms late at the Pis' receivers, the share that arrived -4 to +20 ms from a moment at which it let held frames go, and at a timeout; the same with those moments moved; the range over the runs with 100 late commands or more; how often it let frames go, by the reason; and the timeouts followed by a late command within 20 ms, by their number in a row. Settings with fewer than 100 late commands are left out.

| Setting | Late commands | At a release | At a timeout | Moved 25 ms | Moved 50 ms | Per run | Timeouts | Filled | Window | 1st followed | 2nd | 3rd | later |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q0-quiet | 1424 | 0.621 | 0.619 | 0.027 | 0.000 | 0.378-0.914 (4) | 86 | 336 | 0 | 1.000 (82) | 1.000 (3) | 1.000 (1) | – |
| ef-quiet | 35223 | 0.954 | 0.953 | 0.015 | 0.002 | 0.943-0.973 (5) | 2565 | 399 | 0 | 0.994 (1738) | 0.976 (576) | 0.962 (182) | 0.986 (69) |
| q0-nagle-quiet | 1087 | 0.617 | 0.582 | 0.034 | 0.002 | 0.435-0.780 (4) | 49 | 600 | 0 | 0.957 (46) | 1.000 (3) | – | – |
| ef-nagle-quiet | 21510 | 0.924 | 0.920 | 0.021 | 0.003 | 0.890-0.954 (5) | 1373 | 570 | 1 | 0.992 (1159) | 0.964 (165) | 0.949 (39) | 1.000 (10) |

The share at a release with the replay's window (frames) or timeout (ms) changed, over the Pis with 100 late commands or more in a run, on the quiet network:

| Setting | Late commands | 16, 104 ms | 32, 104 ms | 48, 104 ms | 96, 104 ms | 128, 104 ms | 64, 96 ms | 64, 100 ms | 64, 108 ms | 64, 112 ms |
|---|---|---|---|---|---|---|---|---|---|---|
| ef-quiet | 35223 | 0.794 | 0.953 | 0.954 | 0.954 | 0.954 | 0.590 | 0.825 | 0.501 | 0.119 |
| ef-nagle-quiet | 21510 | 0.589 | 0.922 | 0.924 | 0.924 | 0.924 | 0.752 | 0.866 | 0.623 | 0.223 |

## 4. Over the air: pauses in the frames newly acknowledged

Per setting and device kind, in the TID that carried each device's commands: frames newly acknowledged per device-minute; the pauses between them over 60 ms per device-minute; their count by length (ms).

| Setting | Devices | TID | Frames/min | Pauses > 60 ms/min | 60-80 | 80-100 | 100-120 | 120-140 | 140-180 | 180-240 | 240-300 | > 300 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q0-quiet | Pi | 0 | 9606 | 2.6 | 15 | 3 | 2 | 13 | 6 | 0 | 0 | 0 |
| q0-quiet | robot | 0 | 3555 | 11.2 | 17 | 10 | 11 | 20 | 17 | 28 | 3 | 6 |
| ef-quiet | Pi | 5 | 8370 | 33.9 | 251 | 155 | 82 | 11 | 11 | 0 | 0 | 0 |
| ef-quiet | robot | 5 | 3419 | 24.9 | 56 | 27 | 18 | 16 | 40 | 79 | 9 | 5 |
| q0-nagle-quiet | Pi | 0 | 9603 | 4.6 | 67 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| q0-nagle-quiet | robot | 0 | 3541 | 13.8 | 65 | 6 | 3 | 8 | 21 | 15 | 6 | 14 |
| ef-nagle-quiet | Pi | 5 | 9124 | 18.9 | 180 | 67 | 19 | 8 | 5 | 4 | 0 | 1 |
| ef-nagle-quiet | robot | 5 | 3409 | 20.2 | 95 | 20 | 6 | 10 | 24 | 16 | 9 | 22 |

## 5. Block Ack agreements the access point tried to set up

Per setting and device, per minute of stream: the access point's ADDBA requests by TID; the device's answers by (TID, status): 0 accepted, 1 unspecified failure, 37 declined; the frames by rate (Mbit/s); and the time these frames and the ACKs that answer them took on the air, in ms per second of stream. Settings with none are left out.


## 6. CF-End frames (kept from the F10 capture on)

A CF-End ends a TXOP early and resets the NAV of every station that hears it. Per setting: CF-End and CF-End+CF-Ack frames whose BSSID (TA) is listed, per minute of stream; by that address (a non-AP station that ends its TXOP puts the BSSID there too); how many fell inside the NAV of the access point's last Block Ack to the laptop, and the median time after that Block Ack (ms); their signal (dBm, median) against the laptop's own RTS, and rates; the share of the Block Acks to the laptop with a Duration that a CF-End followed inside their NAV, and the time to the first (us, median and 10th-90th percentiles).

| Setting | Minutes | CF-End | CF-End+Ack | Per minute | By address | Inside the NAV | After the BA, median (ms) | Signal | Laptop's RTS | Rates | Block Acks followed by one | First after the BA (us) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q0-quiet | 5.0 | 13 | 0 | 2.59 | ap: 13 | 0 | 7167.6 | -26 | -26 | 6: 13 | 0.000 of 795 | – |
| ef-quiet | 5.0 | 37701 | 0 | 7519.89 | ap: 37701 | 26188 | 0.1 | -26 | -26 | 6: 37701 | 0.986 of 33550 | 58 (57-311) |
| q0-nagle-quiet | 5.0 | 4 | 0 | 0.80 | ap: 4 | 0 | 781.9 | -26 | -26 | 6: 4 | 0.000 of 648 | – |
| ef-nagle-quiet | 5.0 | 26193 | 0 | 5227.11 | ap: 26193 | 19803 | 0.1 | -26 | -26 | 6: 26193 | 0.979 of 29542 | 58 (57-476) |

## 7. The devices' NAV, modelled

Per setting and device kind: the share of the access point's RTS answered (in brackets: how many), for first attempts and retries, when the device's NAV as modelled from the kept frames was idle in both models, idle only because a CF-End reset it (freed by a CF-End), and busy in both. Frames the sniffer cannot decode are missing (and the captures of F9-F12 keep CTS and ACK frames without their Duration), so the model sets the NAV less than the devices may.

| Setting | Devices | Attempt | Idle in both | Freed by a CF-End | Busy in both |
|---|---|---|---|---|---|
| q0-quiet | Pi | first | 0.977 (51200) | – | 0.763 (1350) |
| q0-quiet | Pi | retry | 0.925 (3088) | – | 0.800 (120) |
| q0-quiet | robot | first | 0.995 (189) | – | 1.000 (14) |
| q0-quiet | robot | retry | 1.000 (1) | – | – |
| ef-quiet | Pi | first | 0.943 (5768) | 0.871 (36675) | 0.788 (2136) |
| ef-quiet | Pi | retry | 0.947 (2609) | 0.145 (21528) | 0.086 (2079) |
| ef-quiet | robot | first | 1.000 (14) | 0.990 (96) | 1.000 (2) |
| ef-quiet | robot | retry | – | 1.000 (1) | – |
| q0-nagle-quiet | Pi | first | 0.976 (34978) | 1.000 (1) | 0.702 (1007) |
| q0-nagle-quiet | Pi | retry | 0.923 (2111) | – | 0.565 (131) |
| q0-nagle-quiet | robot | first | 0.994 (10967) | – | 0.993 (152) |
| q0-nagle-quiet | robot | retry | 0.993 (151) | – | 1.000 (1) |
| ef-nagle-quiet | Pi | first | 0.941 (4708) | 0.895 (28579) | 0.695 (1816) |
| ef-nagle-quiet | Pi | retry | 0.925 (1696) | 0.230 (10726) | 0.043 (2790) |
| ef-nagle-quiet | robot | first | 0.996 (1611) | 0.997 (8093) | 1.000 (382) |
| ef-nagle-quiet | robot | retry | 1.000 (23) | 0.969 (64) | 1.000 (2) |

The Pis' first attempts freed by a CF-End: the share answered by time since the CF-End (us; how many):

- ef-quiet: 0+: 0.984 (1072), 100+: 0.629 (1919), 200+: 0.759 (5298), 400+: 0.856 (8536), 700+: 0.922 (8688), 1000+: 0.929 (6748), 1500+: 0.929 (2730), 2000+: 0.906 (1684)
- q0-nagle-quiet: 100+: 1.000 (1)
- ef-nagle-quiet: 0+: 0.982 (1738), 100+: 0.743 (2758), 200+: 0.850 (4058), 400+: 0.901 (5645), 700+: 0.923 (5023), 1000+: 0.933 (5709), 1500+: 0.918 (2381), 2000+: 0.905 (1267)

After a Pi left a first attempt freed by a CF-End unanswered: the Pi's next answer, and the access point's next BAR to it (each within 20 ms), against the end of the NAV that the CF-End should have cleared (model B; us, the share in each band):

- ef-quiet: 4742 first attempts unanswered
  - the next answer (4363; median 145): under -1000: 20%, -1000 to -500: 8%, -500 to -200: 3%, -200 to -100: 1%, -100 to 0: 5%, 0 to 100: 10%, 100 to 200: 6%, 200 to 500: 13%, 500 to 1000: 9%, 1000 to 2000: 5%, over 2000: 19%
  - the next BAR (2309; median -438): under -1000: 2%, -1000 to -500: 41%, -500 to -200: 29%, -200 to -100: 7%, -100 to 0: 4%, 0 to 100: 3%, 100 to 200: 2%, 200 to 500: 4%, 500 to 1000: 1%, 1000 to 2000: 1%, over 2000: 5%
- ef-nagle-quiet: 2992 first attempts unanswered
  - the next answer (2775; median 40): under -1000: 25%, -1000 to -500: 11%, -500 to -200: 4%, -200 to -100: 1%, -100 to 0: 5%, 0 to 100: 8%, 100 to 200: 6%, 200 to 500: 10%, 500 to 1000: 10%, 1000 to 2000: 9%, over 2000: 10%
  - the next BAR (1010; median -438): under -1000: 4%, -1000 to -500: 41%, -500 to -200: 23%, -200 to -100: 6%, -100 to 0: 4%, 0 to 100: 4%, 100 to 200: 2%, 200 to 500: 7%, 500 to 1000: 4%, 1000 to 2000: 2%, over 2000: 3%
