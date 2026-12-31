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
| q0-quiet | esp0 | 0 | 17820 | 12.6 | 3.5 | 63 | -12.8 | 0 |
| q0-quiet | esp2 | 0 | 17820 | 23.1 | 6.5 | 116 | -12.8 | 0 |
| q0-quiet | opi14 | 0 | 54351 | 4.0 | 0.4 | 20 | -5.3 | 0 |
| q0-quiet | opi20 | 0 | 54165 | 4.6 | 0.4 | 23 | -10.3 | 0 |
| q0-quiet | opi21 | 0 | 35941 | 10.0 | 1.4 | 50 | -6.4 | 0 |
| ef-quiet | esp0 | 5 | 16689 | 58.0 | 17.4 | 290 | -16.1 | 1 |
| ef-quiet | esp2 | 5 | 17595 | 23.9 | 6.8 | 120 | -15.8 | 0 |
| ef-quiet | opi14 | 5 | 44753 | 246.1 | 27.6 | 1234 | -0.8 | 0 |
| ef-quiet | opi20 | 5 | 47313 | 187.3 | 19.8 | 939 | -0.9 | 0 |
| ef-quiet | opi21 | 5 | 33818 | 96.3 | 14.3 | 483 | -0.6 | 0 |
| q0-nagle-quiet | esp0 | 0 | 17877 | 10.0 | 2.8 | 50 | -23.3 | 0 |
| q0-nagle-quiet | esp2 | 0 | 17631 | 9.8 | 2.8 | 49 | -24.9 | 0 |
| q0-nagle-quiet | opi14 | 0 | 54286 | 4.4 | 0.4 | 21 | -11.1 | 1 |
| q0-nagle-quiet | opi20 | 0 | 54109 | 2.4 | 0.2 | 11 | -9.7 | 1 |
| q0-nagle-quiet | opi21 | 0 | 36058 | 4.6 | 0.6 | 23 | -11.6 | 0 |
| ef-nagle-quiet | esp0 | 5 | 17547 | 5.6 | 1.6 | 27 | -15.3 | 1 |
| ef-nagle-quiet | esp2 | 5 | 16614 | 3.0 | 0.9 | 14 | -13.3 | 1 |
| ef-nagle-quiet | opi14 | 5 | 51596 | 104.4 | 10.1 | 523 | -1.0 | 0 |
| ef-nagle-quiet | opi20 | 5 | 51032 | 108.4 | 10.6 | 542 | -1.0 | 1 |
| ef-nagle-quiet | opi21 | 5 | 34536 | 76.4 | 11.1 | 383 | -0.9 | 0 |

The access point's BARs: per setting, device kind and TID, how many; the RTS to the device in the chain just before each (each within 3 ms of the next): the median and the 10th-90th percentiles, and the share of them answered; the BARs' rates (Mbit/s: count).

| Setting | Devices | TID | BARs | RTS before, median (10th-90th) | Answered | Rates |
|---|---|---|---|---|---|---|
| q0-quiet | esp0 | 0 | 61 | 0 (0-0) | 0.000 | 1: 61 |
| q0-quiet | esp2 | 0 | 115 | 0 (0-0) | 0.000 | 1: 115 |
| q0-quiet | opi14 | 0 | 25 | 0 (0-0) | 0.000 | 1: 25 |
| q0-quiet | opi20 | 0 | 25 | 0 (0-1) | 1.000 | 1: 25 |
| q0-quiet | opi21 | 0 | 53 | 0 (0-1) | 0.917 | 1: 53 |
| ef-quiet | esp0 | 5 | 288 | 0 (0-0) | 0.000 | 1: 288 |
| ef-quiet | esp2 | 5 | 118 | 0 (0-0) | 0.000 | 1: 118 |
| ef-quiet | opi14 | 5 | 1204 | 8 (7-8) | 0.002 | 1: 1204 |
| ef-quiet | opi20 | 5 | 903 | 8 (7-8) | 0.002 | 1: 903 |
| ef-quiet | opi21 | 5 | 483 | 8 (0-8) | 0.003 | 1: 483 |
| q0-nagle-quiet | esp0 | 0 | 47 | 0 (0-0) | 0.000 | 1: 47 |
| q0-nagle-quiet | esp2 | 0 | 48 | 0 (0-0) | 0.000 | 1: 48 |
| q0-nagle-quiet | opi14 | 0 | 25 | 0 (0-1) | 1.000 | 1: 25 |
| q0-nagle-quiet | opi21 | 0 | 27 | 0 (0-0) | 0.000 | 1: 27 |
| ef-nagle-quiet | esp0 | 5 | 27 | 0 (0-0) | 0.000 | 1: 27 |
| ef-nagle-quiet | opi14 | 5 | 491 | 8 (3-8) | 0.013 | 1: 491 |
| ef-nagle-quiet | opi20 | 5 | 522 | 7 (1-8) | 0.012 | 1: 522 |
| ef-nagle-quiet | opi21 | 5 | 384 | 8 (0-8) | 0.013 | 1: 384 |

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
| q0-quiet | esp0 | 0 | 3555 | 9.6 | 8 | 4 | 7 | 8 | 5 | 10 | 1 | 5 |
| q0-quiet | esp2 | 0 | 3555 | 12.8 | 9 | 6 | 4 | 12 | 12 | 18 | 2 | 1 |
| q0-quiet | opi14 | 0 | 10842 | 2.6 | 4 | 2 | 2 | 3 | 2 | 0 | 0 | 0 |
| q0-quiet | opi20 | 0 | 10805 | 2.4 | 5 | 0 | 0 | 5 | 2 | 0 | 0 | 0 |
| q0-quiet | opi21 | 0 | 7170 | 2.8 | 6 | 1 | 0 | 5 | 2 | 0 | 0 | 0 |
| ef-quiet | esp0 | 5 | 3329 | 33.1 | 33 | 17 | 11 | 14 | 21 | 57 | 8 | 5 |
| ef-quiet | esp2 | 5 | 3510 | 16.8 | 23 | 10 | 7 | 2 | 19 | 22 | 1 | 0 |
| ef-quiet | opi14 | 5 | 8926 | 49.1 | 121 | 77 | 44 | 1 | 3 | 0 | 0 | 0 |
| ef-quiet | opi20 | 5 | 9437 | 34.3 | 85 | 62 | 20 | 2 | 3 | 0 | 0 | 0 |
| ef-quiet | opi21 | 5 | 6745 | 18.4 | 45 | 16 | 18 | 8 | 5 | 0 | 0 | 0 |
| q0-nagle-quiet | esp0 | 0 | 3565 | 15.2 | 42 | 2 | 2 | 2 | 10 | 10 | 5 | 3 |
| q0-nagle-quiet | esp2 | 0 | 3516 | 12.4 | 23 | 4 | 1 | 6 | 11 | 5 | 1 | 11 |
| q0-nagle-quiet | opi14 | 0 | 10827 | 5.6 | 28 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| q0-nagle-quiet | opi20 | 0 | 10791 | 5.2 | 25 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| q0-nagle-quiet | opi21 | 0 | 7191 | 3.0 | 14 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| ef-nagle-quiet | esp0 | 5 | 3502 | 23.5 | 58 | 14 | 5 | 8 | 14 | 9 | 4 | 6 |
| ef-nagle-quiet | esp2 | 5 | 3316 | 16.8 | 37 | 6 | 1 | 2 | 10 | 7 | 5 | 16 |
| ef-nagle-quiet | opi14 | 5 | 10297 | 18.6 | 55 | 29 | 5 | 2 | 2 | 0 | 0 | 0 |
| ef-nagle-quiet | opi20 | 5 | 10184 | 22.9 | 74 | 21 | 10 | 4 | 2 | 3 | 0 | 1 |
| ef-nagle-quiet | opi21 | 5 | 6892 | 15.2 | 51 | 17 | 4 | 2 | 1 | 1 | 0 | 0 |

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

## 8. Per run: the laptop's bursts, CF-Ends, and the frames given up at each device

The laptop's bursts to the access point per second (a new one after 5 ms without a Block Ack to it); per minute, the CF-Ends and the frames given up at each device, in the category that carried its commands.

| Run | Bursts/s | CF-End | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|---|---|
| ef-nagle-quiet-r1 | 38.4 | 5300 | 100 | 114 | 92 | 2 | 2 |
| ef-nagle-quiet-r2 | 41.8 | 5926 | 153 | 119 | 80 | 18 | 4 |
| ef-nagle-quiet-r3 | 37.9 | 5518 | 77 | 104 | 53 | 6 | 6 |
| ef-nagle-quiet-r4 | 39.1 | 4825 | 126 | 130 | 89 | 1 | 1 |
| ef-nagle-quiet-r5 | 37.5 | 4568 | 67 | 76 | 69 | 1 | 2 |
| ef-quiet-r1 | 60.7 | 7224 | 200 | 135 | 64 | 39 | 39 |
| ef-quiet-r2 | 62.6 | 7381 | 303 | 211 | 136 | 69 | 17 |
| ef-quiet-r3 | 62.1 | 7765 | 226 | 184 | 94 | 65 | 11 |
| ef-quiet-r4 | 62.3 | 7900 | 299 | 251 | 123 | 67 | 23 |
| ef-quiet-r5 | 61.8 | 7330 | 202 | 155 | 66 | 51 | 30 |
| q0-nagle-quiet-r1 | 36.5 | 1 | 1 | 1 | 3 | 5 | 3 |
| q0-nagle-quiet-r2 | 35.9 | 0 | 4 | 3 | 3 | 12 | 10 |
| q0-nagle-quiet-r3 | 35.9 | 2 | 12 | 2 | 6 | 16 | 12 |
| q0-nagle-quiet-r4 | 35.7 | 0 | 2 | 2 | 1 | 7 | 6 |
| q0-nagle-quiet-r5 | 36.2 | 1 | 3 | 4 | 10 | 10 | 18 |
| q0-quiet-r1 | 60.2 | 3 | 1 | 2 | 1 | 4 | 6 |
| q0-quiet-r2 | 60.2 | 1 | 6 | 6 | 20 | 16 | 31 |
| q0-quiet-r3 | 59.9 | 4 | 5 | 6 | 7 | 8 | 18 |
| q0-quiet-r4 | 59.0 | 3 | 5 | 5 | 8 | 19 | 25 |
| q0-quiet-r5 | 60.4 | 2 | 3 | 4 | 14 | 16 | 36 |

Per setting, the mean over its runs (and the range).

| Setting | Bursts/s | CF-End | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|---|---|
| q0-quiet | 59.9 (59.0–60.4) | 2.6 (1–4) | 4.0 (1–6) | 4.6 (2–6) | 10.0 (1–20) | 12.6 (4–19) | 23.1 (6–36) |
| ef-quiet | 61.9 (60.7–62.6) | 7519.9 (7224–7900) | 246.1 (200–303) | 187.3 (135–251) | 96.3 (64–136) | 58.0 (39–69) | 23.9 (11–39) |
| q0-nagle-quiet | 36.1 (35.7–36.5) | 0.8 (0–2) | 4.4 (1–12) | 2.4 (1–4) | 4.6 (1–10) | 10.0 (5–16) | 9.8 (3–18) |
| ef-nagle-quiet | 39.0 (37.5–41.8) | 5227.2 (4568–5926) | 104.4 (67–153) | 108.4 (76–130) | 76.4 (53–92) | 5.6 (1–18) | 3.0 (1–6) |

The ratio of two settings, paired by repeat: the geometric mean [95% t-interval of the log ratio], and the p of the t-test of the log ratio; – where a run counts none.

| Load | Ratio | Bursts/s | CF-End | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|---|---|---|
| quiet | ef / q0 | 1.03 [1.01, 1.06], p 0.0158 | 3203.32 [1677.45, 6117.17], p 0.0000 | 71.49 [34.14, 149.69], p 0.0001 | 42.79 [29.06, 63.03], p 0.0000 | 13.35 [3.85, 46.31], p 0.0044 | 5.21 [2.78, 9.75], p 0.0019 | 1.11 [0.32, 3.89], p 0.8320 |
| quiet | ef-nagle / q0-nagle | 1.08 [1.02, 1.14], p 0.0227 | – | 32.20 [8.63, 120.16], p 0.0019 | 49.30 [21.74, 111.79], p 0.0002 | 21.36 [5.92, 77.06], p 0.0027 | 0.32 [0.09, 1.18], p 0.0721 | 0.30 [0.12, 0.77], p 0.0243 |
| quiet | ef / ef-nagle | 1.59 [1.52, 1.67], p 0.0000 | 1.44 [1.25, 1.67], p 0.0020 | 2.43 [1.89, 3.12], p 0.0006 | 1.71 [1.31, 2.24], p 0.0050 | 1.23 [0.75, 2.01], p 0.3187 | 19.42 [4.56, 82.65], p 0.0047 | 8.78 [2.24, 34.40], p 0.0115 |
