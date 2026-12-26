## 1. The access point's RTS and the NAV of its Block Acks to the laptop

The Duration of the access point's Block Acks to the laptop (the NAV they set, us), by TID: how many, the median and the 10th-90th percentiles.

| Setting | TID 0 | TID 5 | TID 6 |
|---|---|---|---|
| q0-quiet | 26659: 0 (0-0) | – | – |
| ef-quiet | 50: 0 (0-0) | 32425: 2723 (2492-2803) | – |
| sn-quiet | 29517: 0 (0-0) | – | – |
| snef-quiet | 53: 0 (0-0) | 34546: 2742 (2533-2807) | – |
| q0-bulk | 30910: 0 (0-0) | – | – |
| ef-bulk | 22385: 0 (0-0) | 13963: 2645 (2535-2754) | – |
| cs6-bulk | 20024: 0 (0-0) | – | 14806: 1141 (1035-1257) |
| sn-bulk | 31259: 0 (0-0) | – | – |
| sncs6-bulk | 19018: 0 (0-0) | – | 15469: 1178 (1094-1275) |
| q0-pibulk | 11950: 0 (0-0) | – | – |
| ef-pibulk | 116: 0 (0-0) | 13899: 2645 (2484-2760) | – |
| cs6-pibulk | 99: 0 (0-0) | – | 14245: 1138 (1029-1256) |
| sn-pibulk | 12233: 0 (0-0) | – | – |
| sncs6-pibulk | 125: 0 (0-0) | – | 14518: 1178 (1068-1275) |

The Duration of the laptop's RTS to the access point (us: the time its TXOP reserves): how many, the median and the 10th-90th percentiles.

| Setting | Laptop's RTS |
|---|---|
| q0-quiet | – |
| ef-quiet | – |
| sn-quiet | – |
| snef-quiet | – |
| q0-bulk | – |
| ef-bulk | – |
| cs6-bulk | – |
| sn-bulk | – |
| sncs6-bulk | – |
| q0-pibulk | – |
| ef-pibulk | – |
| cs6-pibulk | – |
| sn-pibulk | – |
| sncs6-pibulk | – |

Per setting: the share of the access point's RTS to the devices answered with a CTS, for those inside the NAV of the access point's last Block Ack to the laptop and those outside it (in brackets: how many); first attempts (not a retry within 3 ms) and all.

| Setting | Pis, first: inside | outside | Pis, all: inside | outside | Robots, all: inside | outside |
|---|---|---|---|---|---|---|
| q0-quiet | – | 0.984 (41141) | – | 0.983 (42395) | – | 0.994 (8178) |
| ef-quiet | 0.775 (28065) | 0.982 (4032) | 0.426 (60190) | 0.939 (5650) | 0.996 (6257) | 0.994 (1278) |
| sn-quiet | – | 0.993 (42181) | – | 0.992 (43135) | – | 0.999 (6281) |
| snef-quiet | 0.793 (34467) | 0.983 (4079) | 0.496 (65486) | 0.958 (5555) | 0.995 (5088) | 0.998 (904) |
| q0-bulk | – | 0.963 (55347) | – | 0.956 (57160) | – | 0.993 (8316) |
| ef-bulk | 0.852 (14061) | 0.961 (54222) | 0.721 (17797) | 0.949 (58608) | 0.995 (389) | 0.995 (7420) |
| cs6-bulk | 0.939 (2905) | 0.928 (28298) | 0.927 (3023) | 0.915 (29802) | – | – |
| sn-bulk | – | 0.969 (57943) | – | 0.957 (59856) | – | 0.992 (9743) |
| sncs6-bulk | 0.960 (4067) | 0.946 (29904) | 0.948 (4213) | 0.925 (31288) | – | – |
| q0-pibulk | – | 0.947 (47457) | – | 0.924 (50567) | – | 0.990 (6840) |
| ef-pibulk | 0.863 (13163) | 0.949 (48726) | 0.740 (16755) | 0.921 (54448) | 0.998 (435) | 0.995 (7561) |
| cs6-pibulk | 0.933 (3383) | 0.918 (25488) | 0.918 (3587) | 0.897 (27821) | – | – |
| sn-pibulk | – | 0.949 (49083) | – | 0.922 (52511) | – | 0.993 (7498) |
| sncs6-pibulk | 0.940 (4502) | 0.930 (26252) | 0.922 (4772) | 0.898 (28707) | – | – |

## 2. The frames the access point gave up

Per setting, device kind and TID: frames acknowledged; sequence numbers skipped (never acknowledged though later ones were) per device-minute and per 1,000 frames; of those, moved past by a BAR (median ms from the BAR to the first later frame acknowledged; negative: the BAR came first), or by nothing seen.

| Setting | Devices | TID | Acknowledged | Skipped/min | Skipped per 1,000 | Moved by a BAR | BAR, median (ms) | No BAR seen |
|---|---|---|---|---|---|---|---|---|
| q0-quiet | Pi | 0 | 144962 | 0.0 | 0.0 | 0 | nan | 0 |
| q0-quiet | robot | 0 | 36683 | 0.0 | 0.0 | 0 | nan | 0 |
| ef-quiet | Pi | 0 | 1196 | 0.0 | 0.0 | 0 | nan | 0 |
| ef-quiet | Pi | 5 | 124255 | 225.1 | 27.3 | 3386 | -1.0 | 0 |
| ef-quiet | robot | 5 | 36567 | 1.4 | 0.4 | 14 | -3.6 | 0 |
| sn-quiet | Pi | 0 | 145451 | 0.1 | 0.0 | 1 | -0.7 | 0 |
| sn-quiet | robot | 0 | 36708 | 0.0 | 0.0 | 0 | nan | 0 |
| snef-quiet | Pi | 0 | 1266 | 0.0 | 0.0 | 0 | nan | 0 |
| snef-quiet | Pi | 5 | 141547 | 176.5 | 18.7 | 2654 | -1.0 | 0 |
| snef-quiet | robot | 5 | 36553 | 1.1 | 0.3 | 11 | -2.6 | 0 |
| q0-bulk | Pi | 0 | 945114 | 1.1 | 0.0 | 16 | -20.7 | 1 |
| q0-bulk | robot | 0 | 27322 | 0.0 | 0.0 | 0 | nan | 0 |
| ef-bulk | Pi | 0 | 766977 | 0.2 | 0.0 | 3 | -11.7 | 0 |
| ef-bulk | Pi | 5 | 141416 | 11.0 | 1.2 | 165 | -0.9 | 0 |
| ef-bulk | robot | 5 | 36317 | 0.1 | 0.0 | 1 | -2.0 | 0 |
| cs6-bulk | Pi | 0 | 654235 | 0.3 | 0.0 | 4 | -10.2 | 0 |
| sn-bulk | Pi | 0 | 997921 | 2.1 | 0.0 | 32 | -1.0 | 0 |
| sn-bulk | robot | 0 | 30277 | 0.0 | 0.0 | 0 | nan | 0 |
| sncs6-bulk | Pi | 0 | 718474 | 0.4 | 0.0 | 6 | -6.8 | 0 |
| q0-pibulk | Pi | 0 | 810296 | 1.9 | 0.0 | 29 | -4.6 | 0 |
| q0-pibulk | robot | 0 | 23776 | 0.0 | 0.0 | 0 | nan | 0 |
| ef-pibulk | Pi | 0 | 636079 | 2.7 | 0.1 | 41 | -14.8 | 0 |
| ef-pibulk | Pi | 5 | 139073 | 15.7 | 1.7 | 236 | -0.9 | 0 |
| ef-pibulk | robot | 5 | 35846 | 0.0 | 0.0 | 0 | nan | 0 |
| cs6-pibulk | Pi | 0 | 550059 | 1.8 | 0.0 | 22 | -5.5 | 5 |
| sn-pibulk | Pi | 0 | 850588 | 2.3 | 0.0 | 35 | -5.2 | 0 |
| sn-pibulk | robot | 0 | 25707 | 0.0 | 0.0 | 0 | nan | 0 |
| sncs6-pibulk | Pi | 0 | 603403 | 1.7 | 0.0 | 26 | -9.3 | 0 |

The access point's BARs: per setting, device kind and TID, how many; the RTS to the device in the chain just before each (each within 3 ms of the next): the median and the 10th-90th percentiles, and the share of them answered; the BARs' rates (Mbit/s: count).

| Setting | Devices | TID | BARs | RTS before, median (10th-90th) | Answered | Rates |
|---|---|---|---|---|---|---|
| q0-quiet | Pi | 5 | 20 | 0 (0-0) | 0.000 | 1: 20 |
| ef-quiet | Pi | 5 | 3316 | 8 (7-9) | 0.016 | 1: 3316 |
| sn-quiet | Pi | 0 | 20 | 0 (0-1) | 0.222 | 1: 20 |
| sn-quiet | Pi | 5 | 21 | 0 (0-0) | 1.000 | 1: 21 |
| snef-quiet | Pi | 5 | 2636 | 8 (6-9) | 0.028 | 1: 2636 |
| q0-bulk | Pi | 0 | 87 | 0 (0-0) | 0.000 | 1: 87 |
| q0-bulk | Pi | 5 | 82 | 0 (0-0) | 0.000 | 1: 82 |
| ef-bulk | Pi | 5 | 179 | 7 (0-9) | 0.007 | 1: 179 |
| cs6-bulk | Pi | 0 | 22 | 0 (0-0) | 0.000 | 1: 22 |
| cs6-bulk | Pi | 5 | 22 | 0 (0-0) | 0.000 | 1: 22 |
| sn-bulk | Pi | 0 | 71 | 0 (0-5) | 0.000 | 1: 71 |
| sn-bulk | Pi | 5 | 57 | 0 (0-0) | 0.000 | 1: 57 |
| sncs6-bulk | Pi | 0 | 22 | 0 (0-6) | 0.000 | 1: 22 |
| sncs6-bulk | Pi | 5 | 20 | 0 (0-0) | 0.000 | 1: 20 |
| q0-pibulk | Pi | 0 | 68 | 0 (0-8) | 0.014 | 1: 68 |
| q0-pibulk | Pi | 5 | 38 | 0 (0-0) | 0.000 | 1: 38 |
| ef-pibulk | Pi | 0 | 34 | 0 (0-8) | 0.009 | 1: 34 |
| ef-pibulk | Pi | 5 | 245 | 8 (0-10) | 0.007 | 1: 245 |
| cs6-pibulk | Pi | 0 | 29 | 7 (0-8) | 0.000 | 1: 29 |
| sn-pibulk | Pi | 0 | 68 | 0 (0-8) | 0.006 | 1: 68 |
| sn-pibulk | Pi | 5 | 37 | 0 (0-0) | 0.000 | 1: 37 |
| sncs6-pibulk | Pi | 0 | 30 | 3 (0-8) | 0.000 | 1: 30 |

## 3. The Pis' late commands against the skipped frames

Each run's clocks aligned by the laptop's uplink of each tick: ef-quiet-r1: 1598/3600 ticks, spread 2.6 ms, drift 74 ppm; ef-pibulk-r1: 786/3600 ticks, spread 5.5 ms, drift 38 ppm; snef-quiet-r1: 1562/3600 ticks, spread 2.5 ms, drift 80 ppm; ef-bulk-r1: 928/3600 ticks, spread 5.1 ms, drift 48 ppm; ef-pibulk-r2: 737/3600 ticks, spread 5.2 ms, drift 48 ppm; snef-quiet-r2: 1616/3600 ticks, spread 2.5 ms, drift 77 ppm; ef-quiet-r2: 1603/3600 ticks, spread 2.7 ms, drift 73 ppm; ef-bulk-r2: 835/3600 ticks, spread 5.3 ms, drift 51 ppm; ef-pibulk-r3: 797/3600 ticks, spread 5.5 ms, drift 41 ppm; ef-bulk-r3: 864/3600 ticks, spread 5.2 ms, drift 47 ppm; ef-quiet-r3: 1585/3600 ticks, spread 2.6 ms, drift 76 ppm; snef-quiet-r3: 1607/3600 ticks, spread 2.9 ms, drift 70 ppm; ef-bulk-r4: 945/3600 ticks, spread 5.1 ms, drift 50 ppm; ef-quiet-r4: 1488/3600 ticks, spread 2.8 ms, drift 73 ppm; ef-pibulk-r4: 774/3600 ticks, spread 5.5 ms, drift 41 ppm; snef-quiet-r4: 1568/3600 ticks, spread 2.7 ms, drift 78 ppm; ef-bulk-r5: 904/3600 ticks, spread 5.0 ms, drift 54 ppm; snef-quiet-r5: 1627/3600 ticks, spread 2.5 ms, drift 77 ppm; ef-pibulk-r5: 764/3600 ticks, spread 5.4 ms, drift 41 ppm; ef-quiet-r5: 1550/3600 ticks, spread 2.6 ms, drift 74 ppm.

Per setting: of the commands over 60 ms late at a Pi's receivers (and of all its commands), the share that arrived 95-125 ms after a frame the access point skipped for that Pi, against the same with the skips moved 25 ms; the share of skips followed 95-125 ms later by a late command at the Pi.

| Setting | Late commands | After a skip | Skips moved | All commands | After a skip | Skips moved | Skips followed by a late command |
|---|---|---|---|---|---|---|---|
| ef-quiet | 49097 | 0.462 | 0.094 | 144000 | 0.257 | 0.078 | 0.600 (3283) |
| snef-quiet | 33655 | 0.505 | 0.116 | 141383 | 0.214 | 0.068 | 0.623 (2580) |
| ef-bulk | 7824 | 0.087 | 0.015 | 144000 | 0.009 | 0.005 | 0.526 (156) |
| ef-pibulk | 18982 | 0.028 | 0.032 | 144000 | 0.007 | 0.008 | 0.300 (213) |

The late commands' arrival less every skip on their Pi in the 300 ms before it, in 2 ms bins from 80 ms (count; with the skips moved in brackets):

- ef-quiet: 80: 114 (3322), 82: 120 (5846), 84: 92 (4677), 86: 123 (3178), 88: 810 (1585), 90: 1798 (653), 92: 1483 (401), 94: 1008 (315), 96: 598 (260), 98: 327 (252), 100: 257 (254), 102: 284 (276), 104: 1612 (308), 106: 4956 (293), 108: 5587 (344), 110: 3847 (394), 112: 2406 (351), 114: 960 (371), 116: 494 (406), 118: 351 (437), 120: 283 (403), 122: 250 (378), 124: 263 (305), 126: 256 (265), 128: 290 (198), 130: 305 (185), 132: 309 (199), 134: 377 (276), 136: 381 (360), 138: 347 (363)
- snef-quiet: 80: 96 (6718), 82: 52 (7072), 84: 36 (697), 86: 89 (427), 88: 1664 (328), 90: 1967 (121), 92: 463 (84), 94: 164 (82), 96: 106 (71), 98: 85 (346), 100: 54 (546), 102: 27 (608), 104: 3980 (527), 106: 7433 (205), 108: 3549 (212), 110: 497 (108), 112: 376 (72), 114: 235 (97), 116: 115 (251), 118: 70 (262), 120: 55 (231), 122: 192 (233), 124: 435 (206), 126: 617 (61), 128: 655 (82), 130: 265 (115), 132: 242 (122), 134: 160 (421), 136: 85 (507), 138: 65 (459)
- ef-bulk: 80: 0 (0), 82: 0 (34), 84: 2 (177), 86: 3 (194), 88: 3 (113), 90: 24 (21), 92: 74 (8), 94: 134 (5), 96: 49 (2), 98: 9 (0), 100: 3 (2), 102: 1 (4), 104: 0 (8), 106: 6 (11), 108: 97 (13), 110: 208 (5), 112: 161 (8), 114: 59 (14), 116: 12 (11), 118: 7 (10), 120: 4 (14), 122: 0 (19), 124: 1 (20), 126: 3 (22), 128: 4 (10), 130: 9 (7), 132: 16 (2), 134: 7 (2), 136: 7 (9), 138: 10 (12)
- ef-pibulk: 80: 77 (14), 82: 31 (55), 84: 26 (112), 86: 11 (133), 88: 17 (41), 90: 6 (19), 92: 2 (18), 94: 2 (15), 96: 4 (24), 98: 10 (40), 100: 18 (100), 102: 15 (130), 104: 15 (115), 106: 23 (59), 108: 83 (16), 110: 135 (12), 112: 97 (10), 114: 21 (20), 116: 19 (12), 118: 14 (16), 120: 18 (15), 122: 24 (14), 124: 74 (14), 126: 124 (9), 128: 127 (12), 130: 84 (39), 132: 35 (51), 134: 12 (30), 136: 10 (16), 138: 17 (28)

## 4. Over the air: pauses in the frames newly acknowledged

Per setting and device kind, in the TID that carried each device's commands: frames newly acknowledged per device-minute; the pauses between them over 60 ms per device-minute; their count by length (ms).

| Setting | Devices | TID | Frames/min | Pauses > 60 ms/min | 60-80 | 80-100 | 100-120 | 120-140 | 140-180 | 180-240 | 240-300 | > 300 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q0-quiet | Pi | 0 | 9640 | 5.1 | 73 | 1 | 0 | 0 | 0 | 2 | 0 | 0 |
| q0-quiet | robot | 0 | 3659 | 5.9 | 58 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| ef-quiet | Pi | 5 | 8261 | 45.9 | 416 | 193 | 71 | 9 | 2 | 0 | 0 | 0 |
| ef-quiet | robot | 5 | 3647 | 7.4 | 55 | 14 | 2 | 1 | 2 | 0 | 0 | 0 |
| sn-quiet | Pi | 0 | 9671 | 6.9 | 15 | 4 | 3 | 60 | 22 | 0 | 0 | 0 |
| sn-quiet | robot | 0 | 3661 | 7.6 | 16 | 2 | 1 | 38 | 19 | 0 | 0 | 0 |
| snef-quiet | Pi | 5 | 9414 | 1.4 | 21 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| snef-quiet | robot | 5 | 3647 | 0.8 | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| q0-bulk | Pi | 0 | 62816 | 137.2 | 1433 | 424 | 117 | 55 | 21 | 7 | 1 | 7 |
| q0-bulk | robot | 0 | 2724 | 240.7 | 1268 | 459 | 147 | 98 | 90 | 94 | 69 | 189 |
| ef-bulk | Pi | 0,5 | 57939 | 13.8 | 163 | 24 | 9 | 1 | 3 | 3 | 1 | 3 |
| ef-bulk | robot | 5 | 3620 | 19.7 | 154 | 20 | 4 | 3 | 8 | 2 | 4 | 3 |
| cs6-bulk | Pi | 0 | 43484 | 32.8 | 56 | 27 | 11 | 20 | 23 | 24 | 30 | 302 |
| sn-bulk | Pi | 0 | 66328 | 146.0 | 1469 | 525 | 130 | 40 | 21 | 7 | 1 | 3 |
| sn-bulk | robot | 0 | 3019 | 239.6 | 1338 | 474 | 161 | 96 | 103 | 67 | 56 | 108 |
| sncs6-bulk | Pi | 0 | 47747 | 34.6 | 42 | 21 | 13 | 14 | 23 | 35 | 43 | 329 |
| q0-pibulk | Pi | 0 | 53855 | 134.9 | 1287 | 435 | 140 | 70 | 49 | 32 | 7 | 10 |
| q0-pibulk | robot | 0 | 2370 | 246.5 | 1095 | 431 | 179 | 114 | 121 | 128 | 86 | 319 |
| ef-pibulk | Pi | 0,5 | 46537 | 79.7 | 817 | 232 | 97 | 25 | 20 | 4 | 1 | 3 |
| ef-pibulk | robot | 5 | 3574 | 96.3 | 653 | 166 | 81 | 22 | 10 | 11 | 11 | 12 |
| cs6-pibulk | Pi | 0 | 36554 | 168.3 | 1079 | 589 | 278 | 177 | 123 | 59 | 38 | 190 |
| sn-pibulk | Pi | 0 | 56532 | 146.2 | 1434 | 455 | 178 | 46 | 54 | 22 | 6 | 5 |
| sn-pibulk | robot | 0 | 2563 | 259.2 | 1209 | 487 | 200 | 102 | 159 | 97 | 70 | 276 |
| sncs6-pibulk | Pi | 0 | 40097 | 162.2 | 1018 | 511 | 284 | 162 | 161 | 89 | 40 | 176 |

## 5. Block Ack agreements the access point tried to set up

Per setting and device, per minute of stream: the access point's ADDBA requests by TID; the device's answers by (TID, status): 0 accepted, 1 unspecified failure, 37 declined; the frames by rate (Mbit/s); and the time these frames and the ACKs that answer them took on the air, in ms per second of stream. Settings with none are left out.

- cs6-bulk, opi14: requests TID 6: 18.9; answers (6, 37): 43.1; by rate request at 1: 18.9, response at 1: 43.1; on the air 0.7 ms/s
- cs6-bulk, opi20: requests TID 6: 18.7; answers (6, 37): 23.9; by rate request at 1: 18.7, response at 1: 23.9; on the air 0.5 ms/s
- cs6-bulk, opi21: requests TID 6: 18.9; answers (6, 37): 39.5; by rate request at 1: 18.9, response at 1: 39.5; on the air 0.7 ms/s
- cs6-bulk, esp0: requests TID 6: 1736.3; answers (6, 1): 1627.5; by rate request at 1: 1736.3, response at 1: 0.8, response at 6: 1626.7; on the air 26.6 ms/s
- cs6-bulk, esp2: requests TID 6: 1674.1; answers (6, 1): 2069.1; by rate request at 1: 1674.1, response at 1: 1.8, response at 6: 2067.3; on the air 26.4 ms/s
- cs6-bulk, all five devices: on the air 54.9 ms/s (5.5% of the time)
- sncs6-bulk, opi14: requests TID 6: 19.3; answers (6, 37): 33.3; by rate request at 1: 19.3, response at 1: 33.3; on the air 0.6 ms/s
- sncs6-bulk, opi20: requests TID 6: 18.9; answers (6, 37): 26.9; by rate request at 1: 18.9, response at 1: 26.9; on the air 0.6 ms/s
- sncs6-bulk, opi21: requests TID 6: 19.1; answers (6, 37): 31.3; by rate request at 1: 19.1, response at 1: 31.3; on the air 0.6 ms/s
- sncs6-bulk, esp0: requests TID 6: 1706.4; answers (6, 1): 1670.9; by rate request at 1: 1706.4, response at 1: 0.4, response at 6: 1670.5; on the air 26.3 ms/s
- sncs6-bulk, esp2: requests TID 6: 1612.9; answers (6, 1): 2008.3; by rate request at 1: 1612.9, response at 1: 2.2, response at 6: 2006.1; on the air 25.5 ms/s
- sncs6-bulk, all five devices: on the air 53.6 ms/s (5.4% of the time)
- cs6-pibulk, opi14: requests TID 6: 19.3; answers (6, 37): 47.4; by rate request at 1: 19.3, response at 1: 47.4; on the air 0.7 ms/s
- cs6-pibulk, opi20: requests TID 6: 18.7; answers (6, 37): 22.5; by rate request at 1: 18.7, response at 1: 22.5; on the air 0.5 ms/s
- cs6-pibulk, opi21: requests TID 6: 19.1; answers (6, 37): 41.7; by rate request at 1: 19.1, response at 1: 41.7; on the air 0.7 ms/s
- cs6-pibulk, esp0: requests TID 6: 1528.7; answers (6, 1): 1478.7; by rate request at 1: 1528.7, response at 1: 0.8, response at 6: 1477.9; on the air 23.5 ms/s
- cs6-pibulk, esp2: requests TID 6: 1473.1; answers (6, 1): 1868.4; by rate request at 1: 1473.1, response at 1: 1.4, response at 6: 1867.0; on the air 23.3 ms/s
- cs6-pibulk, all five devices: on the air 48.8 ms/s (4.9% of the time)
- sncs6-pibulk, opi14: requests TID 6: 19.3; answers (6, 37): 32.7; by rate request at 1: 19.3, response at 1: 32.7; on the air 0.6 ms/s
- sncs6-pibulk, opi20: requests TID 6: 19.3; answers (6, 37): 24.9; by rate request at 1: 19.3, response at 1: 24.9; on the air 0.5 ms/s
- sncs6-pibulk, opi21: requests TID 6: 19.1; answers (6, 37): 36.7; by rate request at 1: 19.1, response at 1: 36.7; on the air 0.6 ms/s
- sncs6-pibulk, esp0: requests TID 6: 1373.6; answers (6, 1): 1363.6; by rate request at 1: 1373.6, response at 1: 6.4, response at 6: 1357.2; on the air 21.2 ms/s
- sncs6-pibulk, esp2: requests TID 6: 1313.8; answers (6, 1): 1660.4; by rate request at 1: 1313.8, response at 1: 2.0, response at 6: 1658.4; on the air 20.8 ms/s
- sncs6-pibulk, all five devices: on the air 43.9 ms/s (4.4% of the time)

## 6. CF-End frames (kept from the F10 capture on)

A CF-End ends a TXOP early and resets the NAV of every station that hears it. Per setting: CF-End and CF-End+CF-Ack frames whose BSSID (TA) is listed, per minute of stream; by that address (a non-AP station that ends its TXOP puts the BSSID there too); how many fell inside the NAV of the access point's last Block Ack to the laptop, and the median time after that Block Ack (ms); their signal (dBm, median) against the laptop's own RTS, and rates; the share of the Block Acks to the laptop with a Duration that a CF-End followed inside their NAV, and the time to the first (us, median and 10th-90th percentiles).

| Setting | Minutes | CF-End | CF-End+Ack | Per minute | By address | Inside the NAV | After the BA, median (ms) | Signal | Laptop's RTS | Rates | Block Acks followed by one | First after the BA (us) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q0-quiet | 5.0 | 0 | 0 | 0.00 | – | 0 | – | – | – | – | – | – |
| ef-quiet | 5.0 | 0 | 0 | 0.00 | – | 0 | – | – | – | – | 0.000 of 32365 | – |
| sn-quiet | 5.0 | 0 | 0 | 0.00 | – | 0 | – | – | – | – | – | – |
| snef-quiet | 5.0 | 0 | 0 | 0.00 | – | 0 | – | – | – | – | 0.000 of 34481 | – |
| q0-bulk | 5.0 | 0 | 0 | 0.00 | – | 0 | – | – | – | – | – | – |
| ef-bulk | 5.0 | 0 | 0 | 0.00 | – | 0 | – | – | – | – | 0.000 of 13932 | – |
| cs6-bulk | 5.0 | 0 | 0 | 0.00 | – | 0 | – | – | – | – | 0.000 of 14771 | – |
| sn-bulk | 5.0 | 0 | 0 | 0.00 | – | 0 | – | – | – | – | – | – |
| sncs6-bulk | 5.0 | 0 | 0 | 0.00 | – | 0 | – | – | – | – | 0.000 of 15430 | – |
| q0-pibulk | 5.0 | 0 | 0 | 0.00 | – | 0 | – | – | – | – | – | – |
| ef-pibulk | 5.0 | 0 | 0 | 0.00 | – | 0 | – | – | – | – | 0.000 of 13874 | – |
| cs6-pibulk | 5.0 | 0 | 0 | 0.00 | – | 0 | – | – | – | – | 0.000 of 14209 | – |
| sn-pibulk | 5.0 | 0 | 0 | 0.00 | – | 0 | – | – | – | – | – | – |
| sncs6-pibulk | 5.0 | 0 | 0 | 0.00 | – | 0 | – | – | – | – | 0.000 of 14482 | – |

## 7. The devices' NAV, modelled

Per setting and device kind: the share of the access point's RTS answered (in brackets: how many), for first attempts and retries, when the device's NAV as modelled from the kept frames was idle in both models, idle only because a CF-End reset it (freed by a CF-End), and busy in both. CTS frames are kept without their Duration and frames the sniffer cannot decode are missing, so the model sets the NAV less than the devices may.

| Setting | Devices | Attempt | Idle in both | Freed by a CF-End | Busy in both |
|---|---|---|---|---|---|
| q0-quiet | Pi | first | 0.988 (40546) | – | 0.706 (595) |
| q0-quiet | Pi | retry | 0.974 (1210) | – | 0.682 (44) |
| q0-quiet | robot | first | 0.994 (7935) | – | 1.000 (96) |
| q0-quiet | robot | retry | 0.986 (146) | – | 1.000 (1) |
| ef-quiet | Pi | first | 0.980 (3280) | – | 0.781 (28817) |
| ef-quiet | Pi | retry | 0.848 (1678) | – | 0.118 (32065) |
| ef-quiet | robot | first | 0.992 (978) | – | 0.997 (6457) |
| ef-quiet | robot | retry | 1.000 (26) | – | 0.905 (74) |
| sn-quiet | Pi | first | 0.994 (42022) | – | 0.774 (159) |
| sn-quiet | Pi | retry | 0.963 (924) | – | 0.600 (30) |
| sn-quiet | robot | first | 0.999 (6207) | – | 1.000 (28) |
| sn-quiet | robot | retry | 1.000 (46) | – | – |
| snef-quiet | Pi | first | 0.982 (3581) | – | 0.796 (34965) |
| snef-quiet | Pi | retry | 0.896 (1539) | – | 0.163 (30956) |
| snef-quiet | robot | first | 0.997 (759) | – | 0.995 (5156) |
| snef-quiet | robot | retry | 1.000 (11) | – | 1.000 (66) |
| q0-bulk | Pi | first | 0.981 (50746) | – | 0.764 (4601) |
| q0-bulk | Pi | retry | 0.817 (1218) | – | 0.555 (595) |
| q0-bulk | robot | first | 0.993 (7707) | – | 0.994 (474) |
| q0-bulk | robot | retry | 1.000 (125) | – | 1.000 (10) |
| ef-bulk | Pi | first | 0.979 (49978) | – | 0.830 (18305) |
| ef-bulk | Pi | retry | 0.882 (3489) | – | 0.269 (4633) |
| ef-bulk | robot | first | 0.995 (7257) | – | 0.993 (441) |
| ef-bulk | robot | retry | 0.990 (100) | – | 1.000 (11) |
| cs6-bulk | Pi | first | 0.959 (23089) | – | 0.843 (8114) |
| cs6-bulk | Pi | retry | 0.728 (1046) | – | 0.568 (576) |
| cs6-bulk | robot | first | – | – | – |
| cs6-bulk | robot | retry | – | – | – |
| sn-bulk | Pi | first | 0.986 (53225) | – | 0.786 (4718) |
| sn-bulk | Pi | retry | 0.693 (1075) | – | 0.481 (838) |
| sn-bulk | robot | first | 0.992 (9067) | – | 0.988 (506) |
| sn-bulk | robot | retry | 0.969 (163) | – | 1.000 (7) |
| sncs6-bulk | Pi | first | 0.978 (23314) | – | 0.880 (10657) |
| sncs6-bulk | Pi | retry | 0.483 (648) | – | 0.485 (882) |
| sncs6-bulk | robot | first | – | – | – |
| sncs6-bulk | robot | retry | – | – | – |
| q0-pibulk | Pi | first | 0.967 (42896) | – | 0.766 (4561) |
| q0-pibulk | Pi | retry | 0.608 (2342) | – | 0.430 (768) |
| q0-pibulk | robot | first | 0.990 (6238) | – | 0.994 (464) |
| q0-pibulk | robot | retry | 0.976 (127) | – | 0.909 (11) |
| ef-pibulk | Pi | first | 0.970 (44291) | – | 0.832 (17598) |
| ef-pibulk | Pi | retry | 0.743 (4560) | – | 0.329 (4754) |
| ef-pibulk | robot | first | 0.995 (7337) | – | 0.996 (541) |
| ef-pibulk | robot | retry | 0.990 (100) | – | 1.000 (18) |
| cs6-pibulk | Pi | first | 0.950 (20419) | – | 0.848 (8452) |
| cs6-pibulk | Pi | retry | 0.706 (1736) | – | 0.561 (801) |
| cs6-pibulk | robot | first | – | – | – |
| cs6-pibulk | robot | retry | – | – | – |
| sn-pibulk | Pi | first | 0.968 (44312) | – | 0.771 (4771) |
| sn-pibulk | Pi | retry | 0.598 (2386) | – | 0.406 (1042) |
| sn-pibulk | robot | first | 0.993 (6802) | – | 0.995 (575) |
| sn-pibulk | robot | retry | 0.982 (112) | – | 1.000 (9) |
| sncs6-pibulk | Pi | first | 0.964 (20115) | – | 0.870 (10639) |
| sncs6-pibulk | Pi | retry | 0.596 (1612) | – | 0.522 (1113) |
| sncs6-pibulk | robot | first | – | – | – |
| sncs6-pibulk | robot | retry | – | – | – |

The Pis' first attempts freed by a CF-End: the share answered by time since the CF-End (us; how many):


After a Pi left a first attempt freed by a CF-End unanswered: the Pi's next answer, and the access point's next BAR to it (each within 20 ms), against the end of the NAV that the CF-End should have cleared (model B; us, the share in each band):

