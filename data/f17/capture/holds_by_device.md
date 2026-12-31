## 1. The access point's RTS and the NAV of its Block Acks to the laptop

The Duration of the access point's Block Acks to the laptop (the NAV they set, us), by TID: how many, the median and the 10th-90th percentiles.

| Setting | TID 0 | TID 5 | TID 6 |
|---|---|---|---|
| q0-quiet | 72446: 0 (0-0) | – | – |
| newest-ef-quiet | 253: 0 (0-0) | 58127: 2794 (2657-2808) | – |
| ef-quiet | 227: 0 (0-0) | 66898: 2772 (2620-2807) | – |
| ef-r2first-quiet | 178: 0 (0-0) | 66006: 2772 (2612-2807) | – |
| cs4-quiet | 188: 0 (0-0) | – | – |
| cs6~-quiet | 221: 0 (0-0) | – | 77208: 1238 (1044-1300) |
| snef-quiet | 51: 0 (0-0) | 15053: 2772 (2644-2808) | – |
| q0-bulk | 64864: 0 (0-0) | – | – |
| ef-bulk | 44192: 0 (0-0) | 40795: 2692 (2537-2757) | – |
| cs6~-bulk | 38741: 0 (0-0) | – | 41953: 1185 (1073-1257) |
| sncs6~-bulk | 40591: 0 (0-0) | – | 42558: 1196 (1098-1271) |
| q0-pibulk | 33239: 0 (0-0) | – | – |
| ef-pibulk | 552: 0 (0-0) | 40994: 2717 (2486-2772) | – |
| cs6~-pibulk | 500: 0 (0-0) | – | 44860: 1214 (1074-1281) |
| sncs6~-pibulk | 561: 0 (0-0) | – | 42755: 1236 (1093-1290) |

The Duration of the laptop's RTS to the access point (us: the time its TXOP reserves): how many, the median and the 10th-90th percentiles.

| Setting | Laptop's RTS |
|---|---|
| q0-quiet | 110430: 184 (159-249) |
| newest-ef-quiet | 121074: 2978 (1967-2979) |
| ef-quiet | 116604: 2978 (2954-2979) |
| ef-r2first-quiet | 117002: 2978 (2954-2979) |
| cs4-quiet | 116407: 2978 (2954-2979) |
| cs6~-quiet | 84284: 1474 (1450-1475) |
| snef-quiet | 19671: 2978 (1555-2979) |
| q0-bulk | 87075: 3090 (256-5340) |
| ef-bulk | 117663: 2979 (1896-5336) |
| cs6~-bulk | 116100: 1475 (1450-5336) |
| sncs6~-bulk | 108301: 1475 (1450-5340) |
| q0-pibulk | 50935: 254 (166-375) |
| ef-pibulk | 65986: 2978 (1171-2979) |
| cs6~-pibulk | 72606: 1474 (1450-1475) |
| sncs6~-pibulk | 67095: 1474 (1450-1475) |

Per setting: the share of the access point's RTS to the devices answered with a CTS, for those inside the NAV of the access point's last Block Ack to the laptop and those outside it (in brackets: how many); first attempts (not a retry within 3 ms) and all.

| Setting | Pis, first: inside | outside | Pis, all: inside | outside | Robots, all: inside | outside |
|---|---|---|---|---|---|---|
| q0-quiet | – | 0.985 (102793) | – | 0.983 (104461) | – | 0.978 (644) |
| newest-ef-quiet | 0.709 (36507) | 0.970 (4615) | 0.310 (95731) | 0.835 (7144) | 0.980 (405) | 0.983 (179) |
| ef-quiet | 0.700 (48417) | 0.976 (9652) | 0.276 (137449) | 0.906 (15335) | 0.983 (174) | 0.958 (24) |
| ef-r2first-quiet | 0.689 (46737) | 0.981 (8600) | 0.261 (138346) | 0.907 (14110) | 1.000 (153) | 0.970 (33) |
| cs4-quiet | 0.531 (50547) | 0.889 (9892) | 0.278 (144517) | 0.842 (17007) | – | – |
| cs6~-quiet | 0.000 (1) | 0.750 (32) | 0.000 (1) | 0.681 (47) | – | – |
| snef-quiet | 0.533 (12924) | 0.896 (3497) | 0.242 (40903) | 0.884 (5743) | 1.000 (19) | – |
| q0-bulk | – | 0.942 (99687) | – | 0.931 (104505) | – | 0.980 (11620) |
| ef-bulk | 0.871 (34088) | 0.949 (98769) | 0.766 (43147) | 0.934 (110872) | 0.922 (499) | 0.963 (2830) |
| cs6~-bulk | 0.922 (9703) | 0.880 (38607) | 0.913 (10385) | 0.866 (41723) | – | – |
| sncs6~-bulk | 0.956 (11098) | 0.914 (39981) | 0.941 (11609) | 0.882 (42778) | – | – |
| q0-pibulk | – | 0.935 (90871) | – | 0.913 (97309) | – | 0.984 (11644) |
| ef-pibulk | 0.886 (33989) | 0.943 (93103) | 0.803 (42441) | 0.917 (107337) | 0.974 (389) | 0.974 (4256) |
| cs6~-pibulk | 0.913 (13331) | 0.872 (39749) | 0.899 (14532) | 0.846 (45080) | – | – |
| sncs6~-pibulk | 0.952 (17308) | 0.909 (39760) | 0.940 (18371) | 0.876 (43659) | – | – |

## 2. The frames the access point gave up

Per setting, device kind and TID: frames acknowledged; sequence numbers skipped (never acknowledged though later ones were) per device-minute and per 1,000 frames; of those, moved past by a BAR (median ms from the BAR to the first later frame acknowledged; negative: the BAR came first), or by nothing seen.

| Setting | Devices | TID | Acknowledged | Skipped/min | Skipped per 1,000 | Moved by a BAR | BAR, median (ms) | No BAR seen |
|---|---|---|---|---|---|---|---|---|
| q0-quiet | esp0 | 0 | 32014 | 12.7 | 4.0 | 2 | -13.8 | 125 |
| q0-quiet | esp2 | 0 | 36684 | 0.6 | 0.2 | 6 | -13.7 | 0 |
| q0-quiet | opi14 | 0 | 108657 | 0.9 | 0.1 | 9 | -0.5 | 0 |
| q0-quiet | opi20 | 0 | 108421 | 0.1 | 0.0 | 1 | -13.8 | 0 |
| q0-quiet | opi21 | 0 | 72563 | 0.1 | 0.0 | 1 | -7.4 | 0 |
| newest-ef-quiet | esp0 | 5 | 27171 | 70.9 | 26.2 | 705 | 751.6 | 7 |
| newest-ef-quiet | esp2 | 5 | 32653 | 6.4 | 2.0 | 55 | 2870.9 | 9 |
| newest-ef-quiet | opi14 | 5 | 52578 | 296.2 | 56.5 | 2973 | -0.6 | 0 |
| newest-ef-quiet | opi20 | 5 | 55577 | 279.0 | 50.4 | 2800 | -0.6 | 0 |
| newest-ef-quiet | opi21 | 5 | 47390 | 153.4 | 32.5 | 1540 | -0.6 | 0 |
| ef-quiet | esp0 | 5 | 32482 | 133.7 | 41.3 | 1336 | -16.0 | 6 |
| ef-quiet | esp2 | 5 | 36324 | 7.7 | 2.1 | 77 | -15.9 | 0 |
| ef-quiet | opi14 | 5 | 65281 | 470.1 | 72.3 | 4718 | -0.8 | 0 |
| ef-quiet | opi20 | 5 | 72114 | 409.7 | 57.0 | 4112 | -0.8 | 0 |
| ef-quiet | opi21 | 5 | 59348 | 249.5 | 42.2 | 2504 | -0.6 | 0 |
| ef-r2first-quiet | esp0 | 5 | 29056 | 19.7 | 6.8 | 198 | 1283.8 | 0 |
| ef-r2first-quiet | esp2 | 5 | 33449 | 92.3 | 27.7 | 926 | -16.2 | 0 |
| ef-r2first-quiet | opi14 | 5 | 64143 | 469.2 | 73.4 | 4708 | -0.7 | 0 |
| ef-r2first-quiet | opi20 | 5 | 70244 | 424.6 | 60.7 | 4261 | -0.8 | 0 |
| ef-r2first-quiet | opi21 | 5 | 58092 | 273.8 | 47.3 | 2747 | -0.6 | 0 |
| cs4-quiet | opi14 | 4 | 65756 | 455.4 | 69.5 | 4570 | -0.7 | 0 |
| cs4-quiet | opi20 | 4 | 73534 | 399.1 | 54.5 | 4005 | -0.7 | 0 |
| cs4-quiet | opi21 | 4 | 61762 | 226.6 | 36.8 | 2274 | -0.6 | 0 |
| snef-quiet | esp0 | 5 | 5946 | 192.2 | 64.9 | 386 | -16.0 | 0 |
| snef-quiet | esp2 | 5 | 7155 | 37.4 | 10.5 | 75 | -16.0 | 0 |
| snef-quiet | opi14 | 5 | 8993 | 497.5 | 111.1 | 999 | -0.9 | 0 |
| snef-quiet | opi20 | 5 | 17961 | 762.0 | 85.2 | 1530 | -0.9 | 0 |
| snef-quiet | opi21 | 5 | 13898 | 265.9 | 38.4 | 534 | -0.8 | 0 |
| q0-bulk | esp0 | 0 | 25428 | 8.8 | 3.5 | 0 | nan | 88 |
| q0-bulk | esp2 | 0 | 27441 | 0.0 | 0.0 | 0 | nan | 0 |
| q0-bulk | opi14 | 0 | 102286 | 0.6 | 0.1 | 6 | -1.5 | 0 |
| q0-bulk | opi20 | 0 | 100655 | 0.4 | 0.0 | 4 | -4.7 | 0 |
| q0-bulk | opi21 | 0 | 1376698 | 3.2 | 0.0 | 31 | 45556.3 | 1 |
| ef-bulk | esp0 | 5 | 30342 | 21.8 | 7.2 | 217 | 2175.0 | 2 |
| ef-bulk | esp2 | 5 | 31693 | 3.5 | 1.1 | 35 | -8.6 | 0 |
| ef-bulk | opi14 | 5 | 98978 | 50.7 | 5.1 | 509 | -0.7 | 0 |
| ef-bulk | opi20 | 5 | 104609 | 8.0 | 0.8 | 80 | -1.2 | 0 |
| ef-bulk | opi21 | 0 | 1176588 | 3.4 | 0.0 | 34 | -28.7 | 0 |
| ef-bulk | opi21 | 5 | 70400 | 4.7 | 0.7 | 47 | -1.2 | 0 |
| cs6~-bulk | opi21 | 0 | 987442 | 4.8 | 0.0 | 41 | -8.3 | 7 |
| sncs6~-bulk | opi21 | 0 | 1078923 | 6.4 | 0.1 | 55 | -12.5 | 9 |
| q0-pibulk | esp0 | 0 | 21363 | 0.0 | 0.0 | 0 | nan | 0 |
| q0-pibulk | esp2 | 0 | 24073 | 0.0 | 0.0 | 0 | nan | 0 |
| q0-pibulk | opi14 | 0 | 92243 | 2.1 | 0.2 | 21 | 1.2 | 0 |
| q0-pibulk | opi20 | 0 | 183158 | 2.0 | 0.1 | 0 | nan | 20 |
| q0-pibulk | opi21 | 0 | 1270257 | 3.7 | 0.0 | 37 | -5.0 | 0 |
| ef-pibulk | esp0 | 5 | 26880 | 5.2 | 1.9 | 49 | 352.6 | 3 |
| ef-pibulk | esp2 | 5 | 29933 | 3.2 | 1.1 | 31 | -7.9 | 1 |
| ef-pibulk | opi14 | 5 | 98579 | 43.0 | 4.4 | 431 | -1.5 | 0 |
| ef-pibulk | opi20 | 0 | 77357 | 4.0 | 0.5 | 4 | 25204.4 | 36 |
| ef-pibulk | opi20 | 5 | 103385 | 9.8 | 0.9 | 98 | -1.3 | 0 |
| ef-pibulk | opi21 | 0 | 1061558 | 2.1 | 0.0 | 21 | -6.2 | 0 |
| ef-pibulk | opi21 | 5 | 69207 | 10.3 | 1.5 | 103 | -0.6 | 0 |
| cs6~-pibulk | opi20 | 0 | 74847 | 0.0 | 0.0 | 0 | nan | 0 |
| cs6~-pibulk | opi21 | 0 | 927191 | 6.2 | 0.1 | 61 | -5.1 | 1 |
| sncs6~-pibulk | opi20 | 0 | 69469 | 0.1 | 0.0 | 1 | -2.5 | 0 |
| sncs6~-pibulk | opi21 | 0 | 1051372 | 3.2 | 0.0 | 32 | -8.4 | 0 |

The access point's BARs: per setting, device kind and TID, how many; the RTS to the device in the chain just before each (each within 3 ms of the next): the median and the 10th-90th percentiles, and the share of them answered; the BARs' rates (Mbit/s: count).

| Setting | Devices | TID | BARs | RTS before, median (10th-90th) | Answered | Rates |
|---|---|---|---|---|---|---|
| q0-quiet | opi20 | 0 | 20 | 0 (0-0) | 1.000 | 1: 20 |
| newest-ef-quiet | esp0 | 5 | 385 | 0 (0-0) | 0.000 | 1: 385 |
| newest-ef-quiet | esp2 | 5 | 66 | 0 (0-0) | 0.000 | 1: 66 |
| newest-ef-quiet | opi14 | 5 | 2850 | 8 (7-8) | 0.001 | 1: 2850 |
| newest-ef-quiet | opi20 | 0 | 21 | 0 (0-1) | 1.000 | 1: 21 |
| newest-ef-quiet | opi20 | 5 | 2701 | 8 (7-8) | 0.000 | 1: 2701 |
| newest-ef-quiet | opi21 | 5 | 1547 | 8 (8-8) | 0.000 | 1: 1547 |
| ef-quiet | esp0 | 5 | 973 | 0 (0-0) | 0.000 | 1: 973 |
| ef-quiet | esp2 | 5 | 78 | 0 (0-0) | 0.000 | 1: 78 |
| ef-quiet | opi14 | 5 | 4438 | 8 (7-8) | 0.001 | 1: 4438 |
| ef-quiet | opi20 | 5 | 3952 | 8 (7-8) | 0.001 | 1: 3952 |
| ef-quiet | opi21 | 5 | 2497 | 8 (8-8) | 0.000 | 1: 2497 |
| ef-r2first-quiet | esp0 | 5 | 75 | 0 (0-0) | 0.000 | 1: 75 |
| ef-r2first-quiet | esp2 | 5 | 925 | 0 (0-0) | 0.000 | 1: 925 |
| ef-r2first-quiet | opi14 | 5 | 4489 | 8 (7-8) | 0.001 | 1: 4489 |
| ef-r2first-quiet | opi20 | 5 | 4077 | 8 (7-8) | 0.001 | 1: 4077 |
| ef-r2first-quiet | opi21 | 5 | 2742 | 8 (8-8) | 0.000 | 1: 2742 |
| snef-quiet | esp0 | 5 | 345 | 0 (0-0) | 0.000 | 1: 345 |
| snef-quiet | esp2 | 5 | 75 | 0 (0-0) | 0.000 | 1: 75 |
| snef-quiet | opi14 | 5 | 1000 | 8 (7-8) | 0.000 | 1: 1000 |
| snef-quiet | opi20 | 5 | 1531 | 8 (8-8) | 0.000 | 1: 1531 |
| snef-quiet | opi21 | 5 | 536 | 8 (8-8) | 0.000 | 1: 536 |
| q0-bulk | opi14 | 0 | 66 | 0 (0-0) | 0.000 | 1: 66 |
| q0-bulk | opi14 | 5 | 59 | 0 (0-0) | 1.000 | 1: 59 |
| q0-bulk | opi20 | 0 | 112 | 0 (0-0) | 0.045 | 1: 112 |
| q0-bulk | opi20 | 5 | 102 | 0 (0-0) | 1.000 | 1: 102 |
| q0-bulk | opi21 | 0 | 27 | 0 (0-3) | 0.107 | 1: 27 |
| ef-bulk | esp0 | 5 | 46 | 0 (0-0) | 0.000 | 1: 46 |
| ef-bulk | esp2 | 5 | 32 | 0 (0-0) | 0.000 | 1: 32 |
| ef-bulk | opi14 | 0 | 24 | 0 (0-1) | 1.000 | 1: 24 |
| ef-bulk | opi14 | 5 | 388 | 7 (0-8) | 0.005 | 1: 388 |
| ef-bulk | opi20 | 5 | 102 | 0 (0-8) | 0.028 | 1: 102 |
| ef-bulk | opi21 | 5 | 47 | 0 (0-10) | 0.019 | 1: 47 |
| cs6~-bulk | opi14 | 0 | 40 | 0 (0-0) | 0.000 | 1: 40 |
| cs6~-bulk | opi14 | 5 | 39 | 0 (0-0) | 0.000 | 1: 39 |
| cs6~-bulk | opi20 | 0 | 28 | 0 (0-0) | 0.000 | 1: 28 |
| cs6~-bulk | opi20 | 5 | 29 | 0 (0-0) | 0.000 | 1: 29 |
| sncs6~-bulk | opi14 | 0 | 34 | 0 (0-0) | 0.000 | 1: 34 |
| sncs6~-bulk | opi14 | 5 | 34 | 0 (0-0) | 0.000 | 1: 34 |
| sncs6~-bulk | opi20 | 0 | 27 | 0 (0-0) | 0.000 | 1: 27 |
| sncs6~-bulk | opi20 | 5 | 22 | 0 (0-0) | 0.000 | 1: 22 |
| sncs6~-bulk | opi21 | 0 | 23 | 0 (0-8) | 0.000 | 1: 23 |
| q0-pibulk | opi14 | 0 | 272 | 0 (0-0) | 0.054 | 1: 272 |
| q0-pibulk | opi14 | 5 | 275 | 0 (0-0) | 1.000 | 1: 275 |
| q0-pibulk | opi21 | 0 | 36 | 4 (0-8) | 0.000 | 1: 36 |
| ef-pibulk | esp0 | 5 | 37 | 0 (0-0) | 0.000 | 1: 37 |
| ef-pibulk | esp2 | 5 | 33 | 0 (0-0) | 0.000 | 1: 33 |
| ef-pibulk | opi14 | 0 | 20 | 0 (0-0) | 1.000 | 1: 20 |
| ef-pibulk | opi14 | 5 | 305 | 7 (0-8) | 0.005 | 1: 305 |
| ef-pibulk | opi20 | 5 | 90 | 0 (0-10) | 0.007 | 1: 90 |
| ef-pibulk | opi21 | 0 | 21 | 7 (0-8) | 0.031 | 1: 21 |
| ef-pibulk | opi21 | 5 | 99 | 9 (0-11) | 0.021 | 1: 99 |
| cs6~-pibulk | opi21 | 0 | 39 | 2 (0-8) | 0.000 | 1: 39 |
| sncs6~-pibulk | opi14 | 0 | 32 | 0 (0-0) | 0.000 | 1: 32 |
| sncs6~-pibulk | opi14 | 5 | 32 | 0 (0-0) | 0.000 | 1: 32 |
| sncs6~-pibulk | opi21 | 0 | 32 | 4 (0-8) | 0.000 | 1: 32 |

## 3. The Pis' late commands against the skipped frames

The clocks of 82 runs aligned by the capture's own records; the sniffer's drifts 78 to 92 ppm against the host's.

A check, not used for it: in the 20 q0 and ef runs on the quiet network sent by the Wi-Fi, the laptop's first acknowledged uplink came 0.2 to 2.4 ms after a tick's send time (each run's 5th percentile; median 1.2).

Per setting: of the commands over 60 ms late at a Pi's receivers (and of all its commands), the share that arrived 95-125 ms after a frame the access point skipped for that Pi, against the same with the skips moved 25 ms; the share of skips followed 95-125 ms later by a late command at the Pi.

| Setting | Late commands | After a skip | Skips moved | All commands | After a skip | Skips moved | Skips followed by a late command |
|---|---|---|---|---|---|---|---|
| newest-ef-quiet | 16501 | 0.762 | 0.002 | 145746 | 0.239 | 0.112 | 0.997 (7038) |
| ef-quiet | 148066 | 0.391 | 0.020 | 288000 | 0.338 | 0.050 | 0.659 (10808) |
| ef-r2first-quiet | 153019 | 0.371 | 0.016 | 288000 | 0.332 | 0.045 | 0.650 (11246) |
| snef-quiet | 25045 | 0.518 | 0.398 | 54437 | 0.289 | 0.205 | 0.575 (3047) |
| ef-bulk | 25601 | 0.159 | 0.022 | 288000 | 0.022 | 0.006 | 0.874 (476) |
| ef-pibulk | 38205 | 0.088 | 0.009 | 288000 | 0.018 | 0.005 | 0.894 (433) |

The late commands' arrival less every skip on their Pi in the 300 ms before it, in 2 ms bins from 80 ms (count; with the skips moved in brackets):

- newest-ef-quiet: 80: 0 (1472), 82: 0 (67), 84: 0 (42), 86: 2 (47), 88: 0 (34), 90: 5 (20), 92: 2 (13), 94: 0 (9), 96: 5 (6), 98: 0 (3), 100: 1866 (5), 102: 6148 (3), 104: 4277 (1), 106: 80 (3), 108: 58 (2), 110: 50 (1), 112: 32 (1), 114: 27 (4), 116: 15 (1), 118: 16 (0), 120: 4 (1), 122: 6 (4), 124: 4 (0), 126: 4 (0), 128: 1 (1), 130: 3 (0), 132: 2 (5), 134: 2 (6), 136: 0 (0), 138: 2 (3)
- ef-quiet: 80: 262 (14566), 82: 321 (8970), 84: 861 (5066), 86: 1320 (2393), 88: 857 (1499), 90: 684 (925), 92: 721 (617), 94: 560 (366), 96: 461 (283), 98: 511 (256), 100: 2150 (218), 102: 12023 (150), 104: 16591 (105), 106: 11160 (73), 108: 7120 (117), 110: 3406 (123), 112: 1821 (131), 114: 1215 (266), 116: 726 (313), 118: 498 (281), 120: 306 (215), 122: 270 (205), 124: 231 (181), 126: 191 (118), 128: 123 (179), 130: 81 (597), 132: 87 (1140), 134: 141 (1310), 136: 109 (1060), 138: 196 (717)
- ef-r2first-quiet: 80: 226 (14307), 82: 347 (8767), 84: 1036 (4704), 86: 1510 (2134), 88: 1064 (1239), 90: 801 (859), 92: 822 (532), 94: 643 (299), 96: 505 (180), 98: 470 (224), 100: 2255 (149), 102: 12285 (115), 104: 16388 (92), 106: 11049 (64), 108: 6764 (45), 110: 3071 (57), 112: 1567 (95), 114: 1048 (256), 116: 680 (346), 118: 396 (287), 120: 236 (188), 122: 181 (124), 124: 205 (87), 126: 127 (98), 128: 102 (146), 130: 73 (588), 132: 57 (1242), 134: 47 (1319), 136: 69 (1162), 138: 154 (763)
- snef-quiet: 80: 2223 (215), 82: 2215 (103), 84: 996 (143), 86: 323 (353), 88: 174 (1582), 90: 121 (2326), 92: 113 (1247), 94: 238 (330), 96: 1445 (227), 98: 2606 (208), 100: 2324 (110), 102: 1641 (239), 104: 261 (1191), 106: 191 (2355), 108: 98 (1682), 110: 238 (473), 112: 719 (247), 114: 2217 (176), 116: 2090 (181), 118: 556 (149), 120: 236 (619), 122: 232 (2343), 124: 138 (2049), 126: 130 (590), 128: 574 (172), 130: 1990 (234), 132: 2200 (110), 134: 917 (135), 136: 324 (464), 138: 189 (1655)
- ef-bulk: 80: 6 (1137), 82: 6 (419), 84: 13 (188), 86: 8 (142), 88: 9 (123), 90: 13 (100), 92: 15 (71), 94: 7 (50), 96: 11 (35), 98: 3 (38), 100: 129 (35), 102: 929 (32), 104: 1372 (31), 106: 755 (34), 108: 243 (32), 110: 159 (35), 112: 124 (39), 114: 121 (44), 116: 85 (35), 118: 62 (44), 120: 40 (36), 122: 35 (44), 124: 39 (47), 126: 35 (72), 128: 29 (43), 130: 35 (28), 132: 32 (39), 134: 32 (30), 136: 39 (27), 138: 44 (32)
- ef-pibulk: 80: 6 (909), 82: 1 (265), 84: 2 (124), 86: 1 (86), 88: 15 (61), 90: 6 (67), 92: 19 (59), 94: 15 (35), 96: 12 (24), 98: 6 (22), 100: 146 (28), 102: 908 (25), 104: 1185 (28), 106: 542 (19), 108: 148 (12), 110: 111 (10), 112: 66 (10), 114: 63 (15), 116: 71 (29), 118: 46 (20), 120: 24 (28), 122: 22 (36), 124: 27 (19), 126: 27 (25), 128: 25 (22), 130: 28 (10), 132: 15 (7), 134: 9 (15), 136: 9 (21), 138: 12 (21)

The driver's logic replayed on the frames each Pi acknowledged (a window of 64 frames, a timeout of 104 ms), in the TID that carried its commands. Of the commands over 60 ms late at the Pis' receivers, the share that arrived -4 to +20 ms from a moment at which it let held frames go, and at a timeout; the same with those moments moved; the range over the runs with 100 late commands or more; how often it let frames go, by the reason; and the timeouts followed by a late command within 20 ms, by their number in a row. Settings with fewer than 100 late commands are left out.

| Setting | Late commands | At a release | At a timeout | Moved 25 ms | Moved 50 ms | Per run | Timeouts | Filled | Window | 1st followed | 2nd | 3rd | later |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q0-quiet | 1173 | 0.047 | 0.044 | 0.008 | 0.000 | 0.048-0.066 (2) | 6 | 76 | 0 | 0.667 (6) | – | – | – |
| newest-ef-quiet | 16501 | 0.761 | 0.761 | 0.002 | 0.002 | 0.709-0.787 (10) | 7026 | 22 | 0 | 0.997 (7013) | 0.455 (11) | 0.500 (2) | – |
| ef-quiet | 148066 | 0.972 | 0.971 | 0.013 | 0.003 | 0.909-0.989 (10) | 10787 | 62 | 0 | 0.995 (6815) | 0.982 (2739) | 0.968 (847) | 0.933 (386) |
| ef-r2first-quiet | 153019 | 0.980 | 0.980 | 0.005 | 0.003 | 0.940-0.995 (10) | 11218 | 16 | 0 | 0.996 (6957) | 0.983 (2978) | 0.958 (908) | 0.925 (375) |
| cs4-quiet | 142766 | 0.981 | 0.981 | 0.007 | 0.001 | 0.969-0.988 (10) | 10460 | 15 | 0 | 0.997 (6651) | 0.982 (2668) | 0.963 (806) | 0.904 (335) |
| cs6~-quiet | 515 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000-0.000 (1) | 1 | 0 | 0 | 0.000 (1) | – | – | – |
| snef-quiet | 25045 | 0.989 | 0.348 | 0.240 | 0.367 | 0.986-0.992 (2) | 927 | 2 | 2083 | 0.994 (330) | 1.000 (112) | 1.000 (54) | 0.993 (431) |
| ef-bulk | 25601 | 0.216 | 0.186 | 0.020 | 0.023 | 0.099-0.309 (10) | 472 | 197 | 4 | 0.959 (418) | 0.927 (41) | 0.571 (7) | 0.500 (6) |
| ef-pibulk | 38205 | 0.133 | 0.098 | 0.014 | 0.009 | 0.065-0.170 (10) | 432 | 435 | 0 | 0.949 (392) | 0.909 (33) | 1.000 (6) | 1.000 (1) |

The share at a release with the replay's window (frames) or timeout (ms) changed, over the Pis with 100 late commands or more in a run, on the quiet network:

| Setting | Late commands | 16, 104 ms | 32, 104 ms | 48, 104 ms | 96, 104 ms | 128, 104 ms | 64, 96 ms | 64, 100 ms | 64, 108 ms | 64, 112 ms |
|---|---|---|---|---|---|---|---|---|---|---|
| newest-ef-quiet | 16501 | 0.761 | 0.761 | 0.761 | 0.761 | 0.761 | 0.759 | 0.760 | 0.276 | 0.011 |
| ef-quiet | 148066 | 0.875 | 0.962 | 0.970 | 0.972 | 0.972 | 0.546 | 0.826 | 0.481 | 0.073 |
| ef-r2first-quiet | 153019 | 0.904 | 0.970 | 0.978 | 0.980 | 0.980 | 0.542 | 0.837 | 0.466 | 0.058 |
| cs4-quiet | 142766 | 0.894 | 0.974 | 0.980 | 0.981 | 0.981 | 0.547 | 0.837 | 0.490 | 0.078 |
| snef-quiet | 25045 | 0.475 | 0.512 | 0.508 | 0.620 | 0.586 | 0.857 | 0.949 | 0.656 | 0.646 |

## 4. Over the air: pauses in the frames newly acknowledged

Per setting and device kind, in the TID that carried each device's commands: frames newly acknowledged per device-minute; the pauses between them over 60 ms per device-minute; their count by length (ms).

| Setting | Devices | TID | Frames/min | Pauses > 60 ms/min | 60-80 | 80-100 | 100-120 | 120-140 | 140-180 | 180-240 | 240-300 | > 300 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q0-quiet | esp0 | 0 | 3190 | 15.4 | 43 | 23 | 15 | 11 | 8 | 21 | 10 | 24 |
| q0-quiet | esp2 | 0 | 3655 | 6.4 | 50 | 6 | 3 | 1 | 0 | 2 | 0 | 2 |
| q0-quiet | opi14 | 0 | 10826 | 8.6 | 52 | 13 | 10 | 1 | 5 | 1 | 2 | 2 |
| q0-quiet | opi20 | 0 | 10802 | 6.0 | 52 | 3 | 3 | 1 | 0 | 0 | 0 | 1 |
| q0-quiet | opi21 | 0 | 7229 | 5.8 | 52 | 2 | 0 | 2 | 1 | 0 | 0 | 1 |
| newest-ef-quiet | esp0 | 5 | 2707 | 90.7 | 200 | 94 | 50 | 32 | 38 | 334 | 42 | 120 |
| newest-ef-quiet | esp2 | 5 | 3254 | 34.0 | 140 | 27 | 5 | 5 | 5 | 95 | 13 | 51 |
| newest-ef-quiet | opi14 | 5 | 5239 | 258.2 | 640 | 842 | 1054 | 27 | 18 | 10 | 0 | 0 |
| newest-ef-quiet | opi20 | 5 | 5538 | 251.0 | 567 | 1004 | 902 | 22 | 17 | 7 | 0 | 0 |
| newest-ef-quiet | opi21 | 5 | 4722 | 166.8 | 104 | 19 | 1496 | 15 | 19 | 21 | 0 | 0 |
| ef-quiet | esp0 | 5 | 3236 | 54.4 | 108 | 70 | 39 | 33 | 69 | 177 | 18 | 32 |
| ef-quiet | esp2 | 5 | 3619 | 6.0 | 31 | 4 | 1 | 4 | 5 | 13 | 1 | 1 |
| ef-quiet | opi14 | 5 | 6504 | 141.8 | 654 | 495 | 254 | 12 | 5 | 2 | 0 | 1 |
| ef-quiet | opi20 | 5 | 7185 | 114.4 | 576 | 372 | 188 | 7 | 3 | 2 | 0 | 0 |
| ef-quiet | opi21 | 5 | 5913 | 51.2 | 188 | 108 | 146 | 41 | 30 | 1 | 0 | 0 |
| ef-r2first-quiet | esp0 | 5 | 2896 | 23.0 | 84 | 39 | 27 | 9 | 17 | 17 | 7 | 31 |
| ef-r2first-quiet | esp2 | 5 | 3333 | 39.7 | 75 | 38 | 27 | 35 | 53 | 165 | 4 | 1 |
| ef-r2first-quiet | opi14 | 5 | 6392 | 154.6 | 731 | 503 | 296 | 9 | 7 | 2 | 1 | 2 |
| ef-r2first-quiet | opi20 | 5 | 7000 | 122.9 | 623 | 393 | 204 | 10 | 2 | 1 | 0 | 0 |
| ef-r2first-quiet | opi21 | 5 | 5789 | 58.1 | 230 | 113 | 156 | 56 | 26 | 1 | 1 | 0 |
| cs4-quiet | opi14 | 4 | 6553 | 145.5 | 687 | 524 | 238 | 4 | 4 | 2 | 0 | 1 |
| cs4-quiet | opi20 | 4 | 7328 | 107.7 | 491 | 383 | 192 | 8 | 2 | 5 | 0 | 0 |
| cs4-quiet | opi21 | 4 | 6155 | 35.5 | 142 | 68 | 96 | 26 | 24 | 0 | 0 | 0 |
| cs6~-quiet | opi14 | 0 | 68 | 26.4 | 4 | 6 | 5 | 4 | 2 | 6 | 8 | 230 |
| cs6~-quiet | opi20 | 0 | 54 | 26.1 | 3 | 3 | 2 | 1 | 2 | 1 | 0 | 250 |
| cs6~-quiet | opi21 | 0 | 69 | 42.1 | 8 | 3 | 8 | 4 | 4 | 7 | 9 | 379 |
| snef-quiet | esp0 | 5 | 2961 | 87.7 | 19 | 22 | 15 | 12 | 31 | 71 | 4 | 2 |
| snef-quiet | esp2 | 5 | 3563 | 8.5 | 1 | 1 | 1 | 2 | 1 | 11 | 0 | 0 |
| snef-quiet | opi14 | 5 | 4479 | 0.0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| snef-quiet | opi20 | 5 | 8945 | 0.0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| snef-quiet | opi21 | 5 | 6921 | 0.0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| q0-bulk | esp0 | 0 | 2535 | 183.9 | 788 | 310 | 135 | 80 | 98 | 98 | 66 | 270 |
| q0-bulk | esp2 | 0 | 2736 | 174.6 | 871 | 284 | 111 | 56 | 67 | 77 | 59 | 226 |
| q0-bulk | opi14 | 0 | 10197 | 144.8 | 1007 | 295 | 86 | 29 | 24 | 2 | 3 | 6 |
| q0-bulk | opi20 | 0 | 10035 | 141.3 | 985 | 277 | 87 | 21 | 22 | 15 | 4 | 6 |
| q0-bulk | opi21 | 0 | 137247 | 13.2 | 89 | 21 | 8 | 3 | 4 | 0 | 1 | 6 |
| ef-bulk | esp0 | 5 | 3024 | 66.2 | 213 | 79 | 58 | 47 | 62 | 60 | 49 | 96 |
| ef-bulk | esp2 | 5 | 3159 | 70.5 | 238 | 105 | 68 | 55 | 73 | 58 | 42 | 68 |
| ef-bulk | opi14 | 5 | 9866 | 47.2 | 236 | 65 | 45 | 31 | 36 | 29 | 14 | 18 |
| ef-bulk | opi20 | 5 | 10427 | 37.8 | 227 | 55 | 25 | 24 | 19 | 8 | 13 | 8 |
| ef-bulk | opi21 | 0 | 117278 | 36.5 | 208 | 77 | 26 | 20 | 22 | 4 | 4 | 5 |
| cs6~-bulk | opi14 | 0 | 66 | 36.5 | 18 | 12 | 7 | 14 | 17 | 10 | 28 | 260 |
| cs6~-bulk | opi20 | 0 | 56 | 33.0 | 3 | 10 | 8 | 9 | 16 | 15 | 7 | 263 |
| cs6~-bulk | opi21 | 0 | 98432 | 46.5 | 238 | 98 | 52 | 32 | 19 | 11 | 5 | 11 |
| sncs6~-bulk | opi14 | 0 | 71 | 33.7 | 14 | 18 | 8 | 4 | 13 | 13 | 18 | 250 |
| sncs6~-bulk | opi20 | 0 | 55 | 31.5 | 8 | 13 | 6 | 7 | 12 | 27 | 19 | 224 |
| sncs6~-bulk | opi21 | 0 | 107547 | 32.7 | 188 | 68 | 24 | 12 | 16 | 10 | 4 | 6 |
| q0-pibulk | esp0 | 0 | 2366 | 218.6 | 770 | 393 | 169 | 111 | 127 | 79 | 65 | 260 |
| q0-pibulk | esp2 | 0 | 2400 | 231.2 | 922 | 442 | 205 | 116 | 115 | 110 | 70 | 339 |
| q0-pibulk | opi14 | 0 | 9195 | 229.4 | 1217 | 537 | 250 | 100 | 92 | 55 | 19 | 31 |
| q0-pibulk | opi20 | 0 | 18258 | 159.7 | 1081 | 322 | 120 | 43 | 27 | 7 | 2 | 0 |
| q0-pibulk | opi21 | 0 | 126624 | 55.3 | 388 | 114 | 38 | 7 | 7 | 1 | 0 | 0 |
| ef-pibulk | esp0 | 5 | 2679 | 100.0 | 417 | 162 | 92 | 43 | 53 | 54 | 46 | 136 |
| ef-pibulk | esp2 | 5 | 2984 | 102.9 | 421 | 151 | 93 | 48 | 61 | 58 | 57 | 143 |
| ef-pibulk | opi14 | 5 | 9827 | 86.7 | 521 | 170 | 85 | 25 | 20 | 18 | 10 | 21 |
| ef-pibulk | opi20 | 5 | 10306 | 81.8 | 510 | 168 | 84 | 23 | 11 | 6 | 3 | 16 |
| ef-pibulk | opi21 | 0 | 105818 | 87.6 | 516 | 212 | 82 | 40 | 13 | 10 | 4 | 2 |
| cs6~-pibulk | opi14 | 0 | 73 | 39.9 | 7 | 9 | 11 | 9 | 19 | 21 | 22 | 302 |
| cs6~-pibulk | opi20 | 0 | 7462 | 391.0 | 1607 | 883 | 510 | 340 | 335 | 171 | 43 | 33 |
| cs6~-pibulk | opi21 | 0 | 92438 | 104.2 | 540 | 237 | 112 | 54 | 61 | 31 | 7 | 3 |
| sncs6~-pibulk | opi14 | 0 | 75 | 36.4 | 11 | 18 | 11 | 8 | 18 | 24 | 25 | 250 |
| sncs6~-pibulk | opi20 | 0 | 6925 | 405.7 | 1671 | 1032 | 547 | 304 | 335 | 120 | 33 | 28 |
| sncs6~-pibulk | opi21 | 0 | 104806 | 72.1 | 452 | 163 | 69 | 22 | 10 | 4 | 2 | 1 |

## 5. Block Ack agreements the access point tried to set up

Per setting and device, per minute of stream: the access point's ADDBA requests by TID; the device's answers by (TID, status): 0 accepted, 1 unspecified failure, 37 declined; the frames by rate (Mbit/s); and the time these frames and the ACKs that answer them took on the air, in ms per second of stream. Settings with none are left out.

- cs4-quiet, esp0: requests TID 4: 3261.2; answers (4, 1): 3121.8; by rate request at 1: 3261.2, response at 6: 3121.8; on the air 50.3 ms/s
- cs4-quiet, esp2: requests TID 4: 3399.7; answers (4, 1): 3543.0; by rate request at 1: 3399.7, response at 1: 0.5, response at 6: 3542.5; on the air 53.0 ms/s
- cs4-quiet, all five devices: on the air 103.3 ms/s (10.3% of the time)
- cs6~-quiet, opi14: requests TID 6: 20.7; answers (6, 37): 19.4; by rate request at 1: 20.7, response at 1: 19.4; on the air 0.5 ms/s
- cs6~-quiet, opi20: requests TID 6: 20.7; answers (6, 37): 23.5; by rate request at 1: 20.7, response at 1: 23.5; on the air 0.6 ms/s
- cs6~-quiet, opi21: requests TID 6: 23.7; answers (6, 37): 26.5; by rate request at 1: 23.7, response at 1: 26.5; on the air 0.6 ms/s
- cs6~-quiet, esp0: requests TID 6: 2790.3; answers (6, 1): 2681.3; by rate request at 1: 2790.3, response at 1: 0.7, response at 6: 2680.6; on the air 43.0 ms/s
- cs6~-quiet, esp2: requests TID 6: 3311.9; answers (6, 1): 3434.8; by rate request at 1: 3311.9, response at 6: 3434.8; on the air 51.6 ms/s
- cs6~-quiet, all five devices: on the air 96.3 ms/s (9.6% of the time)
- snef-quiet, opi14: requests TID 5: 12.9; answers ; by rate request at 1: 12.9; on the air 0.2 ms/s
- snef-quiet, opi20: requests TID 5: 2.5; answers ; by rate request at 1: 2.5; on the air 0.0 ms/s
- snef-quiet, all five devices: on the air 0.2 ms/s (0.0% of the time)
- cs6~-bulk, opi14: requests TID 6: 19.5; answers (6, 37): 19.2; by rate request at 1: 19.5, response at 1: 19.2; on the air 0.5 ms/s
- cs6~-bulk, opi20: requests TID 6: 20.6; answers (6, 37): 28.7; by rate request at 1: 20.6, response at 1: 28.7; on the air 0.6 ms/s
- cs6~-bulk, opi21: requests TID 6: 22.9; answers (6, 37): 26.8; by rate request at 1: 22.9, response at 1: 26.8; on the air 0.6 ms/s
- cs6~-bulk, esp0: requests TID 6: 1715.7; answers (6, 1): 1336.2; by rate request at 1: 1715.7, response at 1: 0.4, response at 6: 1335.8; on the air 25.8 ms/s
- cs6~-bulk, esp2: requests TID 6: 1797.5; answers (6, 1): 1955.9; by rate request at 1: 1797.5, response at 1: 0.1, response at 6: 1955.8; on the air 27.9 ms/s
- cs6~-bulk, all five devices: on the air 55.4 ms/s (5.5% of the time)
- sncs6~-bulk, opi14: requests TID 6: 19.2; answers (6, 37): 18.7; by rate request at 1: 19.2, response at 1: 18.7; on the air 0.5 ms/s
- sncs6~-bulk, opi20: requests TID 6: 22.4; answers (6, 37): 28.9; by rate request at 1: 22.4, response at 1: 28.9; on the air 0.6 ms/s
- sncs6~-bulk, opi21: requests TID 6: 21.7; answers (6, 37): 24.9; by rate request at 1: 21.7, response at 1: 24.9; on the air 0.6 ms/s
- sncs6~-bulk, esp0: requests TID 6: 1713.7; answers (6, 1): 1405.3; by rate request at 1: 1713.7, response at 1: 0.2, response at 6: 1405.1; on the air 25.9 ms/s
- sncs6~-bulk, esp2: requests TID 6: 1743.5; answers (6, 1): 1844.6; by rate request at 1: 1743.5, response at 6: 1844.6; on the air 27.0 ms/s
- sncs6~-bulk, all five devices: on the air 54.6 ms/s (5.5% of the time)
- cs6~-pibulk, opi14: requests TID 6: 19.3; answers (6, 37): 19.9; by rate request at 1: 19.3, response at 1: 19.9; on the air 0.5 ms/s
- cs6~-pibulk, opi20: requests TID 6: 23.4; answers (6, 0): 0.1, (6, 37): 27.8; by rate request at 1: 23.4, response at 1: 27.9; on the air 0.6 ms/s
- cs6~-pibulk, opi21: requests TID 6: 25.3; answers (6, 37): 25.8; by rate request at 1: 25.3, response at 1: 25.8; on the air 0.6 ms/s
- cs6~-pibulk, esp0: requests TID 6: 1488.5; answers (6, 1): 1187.7; by rate request at 1: 1488.5, response at 1: 1.2, response at 6: 1186.5; on the air 22.4 ms/s
- cs6~-pibulk, esp2: requests TID 6: 1753.3; answers (6, 1): 1955.1; by rate request at 1: 1753.3, response at 1: 0.4, response at 6: 1954.7; on the air 27.3 ms/s
- cs6~-pibulk, all five devices: on the air 51.5 ms/s (5.1% of the time)
- sncs6~-pibulk, opi14: requests TID 6: 19.9; answers (6, 37): 19.7; by rate request at 1: 19.9, response at 1: 19.7; on the air 0.5 ms/s
- sncs6~-pibulk, opi20: requests TID 6: 24.0; answers (6, 37): 31.0; by rate request at 1: 24.0, response at 1: 31.0; on the air 0.6 ms/s
- sncs6~-pibulk, opi21: requests TID 6: 25.4; answers (6, 37): 24.5; by rate request at 1: 25.4, response at 1: 24.5; on the air 0.6 ms/s
- sncs6~-pibulk, esp0: requests TID 6: 1424.0; answers (6, 1): 1196.5; by rate request at 1: 1424.0, response at 1: 0.3, response at 6: 1196.2; on the air 21.6 ms/s
- sncs6~-pibulk, esp2: requests TID 6: 1429.0; answers (6, 1): 1544.4; by rate request at 1: 1429.0, response at 1: 0.2, response at 6: 1544.2; on the air 22.2 ms/s
- sncs6~-pibulk, all five devices: on the air 45.5 ms/s (4.6% of the time)

## 6. CF-End frames (kept from the F10 capture on)

A CF-End ends a TXOP early and resets the NAV of every station that hears it. Per setting: CF-End and CF-End+CF-Ack frames whose BSSID (TA) is listed, per minute of stream; by that address (a non-AP station that ends its TXOP puts the BSSID there too); how many fell inside the NAV of the access point's last Block Ack to the laptop, and the median time after that Block Ack (ms); their signal (dBm, median) against the laptop's own RTS, and rates; the share of the Block Acks to the laptop with a Duration that a CF-End followed inside their NAV, and the time to the first (us, median and 10th-90th percentiles).

| Setting | Minutes | CF-End | CF-End+Ack | Per minute | By address | Inside the NAV | After the BA, median (ms) | Signal | Laptop's RTS | Rates | Block Acks followed by one | First after the BA (us) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q0-quiet | 10.0 | 6 | 0 | 0.60 | ap: 6 | 0 | 717.3 | -38 | -38 | 6: 6 | 0.000 of 383 | – |
| newest-ef-quiet | 10.0 | 103851 | 0 | 10347.88 | ap: 103851 | 61051 | 0.4 | -38 | -38 | 6: 103851 | 0.996 of 57243 | 58 (57-187) |
| ef-quiet | 10.0 | 100646 | 0 | 10027.90 | ap: 100646 | 62837 | 0.2 | -38 | -38 | 6: 100646 | 0.998 of 65792 | 58 (57-201) |
| ef-r2first-quiet | 10.0 | 101564 | 0 | 10121.35 | ap: 101564 | 62260 | 0.2 | -38 | -38 | 6: 101564 | 0.997 of 64951 | 58 (57-203) |
| cs4-quiet | 10.0 | 100327 | 0 | 9997.75 | ap: 100327 | 64737 | 0.1 | -38 | -38 | 6: 100327 | 0.998 of 68736 | 58 (57-210) |
| cs6~-quiet | 10.0 | 73366 | 0 | 7310.84 | ap: 73366 | 55906 | 0.1 | -38 | -38 | 6: 73366 | 0.997 of 76180 | 58 (57-243) |
| snef-quiet | 2.0 | 16605 | 0 | 8269.59 | ap: 16605 | 12118 | 0.1 | -39 | -38 | 6: 16605 | 0.999 of 14950 | 58 (57-199) |
| q0-bulk | 10.0 | 1 | 0 | 0.10 | ap: 1 | 0 | – | -38 | -38 | 6: 1 | 0.000 of 420 | – |
| ef-bulk | 10.0 | 41476 | 0 | 4134.16 | ap: 41476 | 37834 | 0.1 | -38 | -38 | 6: 41476 | 0.988 of 40942 | 58 (57-185) |
| cs6~-bulk | 10.0 | 43508 | 0 | 4337.04 | ap: 43508 | 38665 | 0.1 | -38 | -38 | 6: 43508 | 0.986 of 42023 | 58 (57-185) |
| sncs6~-bulk | 10.0 | 42230 | 0 | 4209.50 | ap: 42230 | 39183 | 0.1 | -38 | -38 | 6: 42230 | 0.964 of 43632 | 58 (57-177) |
| q0-pibulk | 10.0 | 11 | 0 | 1.10 | ap: 11 | 0 | – | -38 | -38 | 6: 11 | – | – |
| ef-pibulk | 10.0 | 44013 | 0 | 4387.28 | ap: 44013 | 38785 | 0.1 | -38 | -38 | 6: 44013 | 0.994 of 40679 | 58 (57-199) |
| cs6~-pibulk | 10.0 | 46293 | 0 | 4615.26 | ap: 46293 | 42279 | 0.1 | -38 | -38 | 6: 46293 | 0.996 of 44531 | 58 (57-190) |
| sncs6~-pibulk | 10.0 | 44572 | 0 | 4443.18 | ap: 44572 | 41556 | 0.1 | -38 | -38 | 6: 44572 | 0.995 of 42460 | 58 (57-183) |

## 7. The devices' NAV, modelled

Per setting and device kind: the share of the access point's RTS answered (in brackets: how many), for first attempts and retries, when the device's NAV as modelled from the kept frames was idle in both models, idle only because a CF-End reset it (freed by a CF-End), and busy in both. Frames the sniffer cannot decode are missing (and the captures of F9-F12 keep CTS and ACK frames without their Duration), so the model sets the NAV less than the devices may.

| Setting | Devices | Attempt | Idle in both | Freed by a CF-End | Busy in both |
|---|---|---|---|---|---|
| q0-quiet | Pi | first | 0.986 (102017) | – | 0.789 (776) |
| q0-quiet | Pi | retry | 0.888 (1548) | – | 0.625 (120) |
| q0-quiet | robot | first | 0.977 (604) | – | 1.000 (23) |
| q0-quiet | robot | retry | 1.000 (17) | – | – |
| newest-ef-quiet | Pi | first | 0.996 (1953) | 0.724 (35888) | 0.747 (3281) |
| newest-ef-quiet | Pi | retry | 0.970 (1451) | 0.065 (57183) | 0.027 (3119) |
| newest-ef-quiet | robot | first | 1.000 (7) | 0.993 (556) | 1.000 (11) |
| newest-ef-quiet | robot | retry | – | 0.125 (8) | 1.000 (2) |
| ef-quiet | Pi | first | 0.983 (5768) | 0.710 (47078) | 0.810 (5223) |
| ef-quiet | Pi | retry | 0.983 (4514) | 0.044 (87286) | 0.052 (2915) |
| ef-quiet | robot | first | 0.941 (17) | 0.982 (170) | 1.000 (9) |
| ef-quiet | robot | retry | 1.000 (1) | 1.000 (1) | – |
| ef-r2first-quiet | Pi | first | 0.990 (4826) | 0.700 (45517) | 0.803 (4994) |
| ef-r2first-quiet | Pi | retry | 0.982 (4442) | 0.042 (89807) | 0.040 (2870) |
| ef-r2first-quiet | robot | first | 1.000 (18) | 1.000 (151) | 0.941 (17) |
| ef-r2first-quiet | robot | retry | – | – | – |
| cs4-quiet | Pi | first | 0.945 (4899) | 0.661 (40384) | 0.284 (15156) |
| cs4-quiet | Pi | retry | 0.955 (5287) | 0.143 (92985) | 0.207 (2813) |
| cs4-quiet | robot | first | – | – | – |
| cs4-quiet | robot | retry | – | – | – |
| cs6~-quiet | Pi | first | 0.680 (25) | 0.500 (2) | 1.000 (6) |
| cs6~-quiet | Pi | retry | 0.533 (15) | – | – |
| cs6~-quiet | robot | first | – | – | – |
| cs6~-quiet | robot | retry | – | – | – |
| snef-quiet | Pi | first | 0.888 (2635) | 0.516 (11896) | 0.816 (1890) |
| snef-quiet | Pi | retry | 0.926 (2063) | 0.106 (27309) | 0.149 (853) |
| snef-quiet | robot | first | – | 1.000 (19) | – |
| snef-quiet | robot | retry | – | – | – |
| q0-bulk | Pi | first | 0.965 (83740) | – | 0.822 (15947) |
| q0-bulk | Pi | retry | 0.859 (2646) | – | 0.480 (2172) |
| q0-bulk | robot | first | 0.980 (9551) | – | 0.986 (1881) |
| q0-bulk | robot | retry | 0.941 (153) | – | 0.971 (35) |
| ef-bulk | Pi | first | 0.972 (85097) | 0.897 (30709) | 0.768 (17051) |
| ef-bulk | Pi | retry | 0.919 (8318) | 0.403 (7735) | 0.492 (5109) |
| ef-bulk | robot | first | 0.969 (2508) | 0.919 (447) | 0.947 (247) |
| ef-bulk | robot | retry | 0.892 (83) | 0.824 (34) | 0.800 (10) |
| cs6~-bulk | Pi | first | 0.932 (26969) | 0.946 (9500) | 0.743 (11841) |
| cs6~-bulk | Pi | retry | 0.830 (1669) | 0.830 (594) | 0.534 (1535) |
| cs6~-bulk | robot | first | – | – | – |
| cs6~-bulk | robot | retry | – | – | – |
| sncs6~-bulk | Pi | first | 0.973 (27561) | 0.983 (10643) | 0.768 (12875) |
| sncs6~-bulk | Pi | retry | 0.738 (661) | 0.847 (321) | 0.313 (2326) |
| sncs6~-bulk | robot | first | – | – | – |
| sncs6~-bulk | robot | retry | – | – | – |
| q0-pibulk | Pi | first | 0.959 (81659) | 1.000 (3) | 0.719 (9209) |
| q0-pibulk | Pi | retry | 0.693 (4486) | – | 0.386 (1952) |
| q0-pibulk | robot | first | 0.984 (10523) | – | 0.985 (957) |
| q0-pibulk | robot | retry | 0.964 (140) | – | 0.958 (24) |
| ef-pibulk | Pi | first | 0.966 (82977) | 0.912 (33405) | 0.684 (10710) |
| ef-pibulk | Pi | retry | 0.850 (10569) | 0.524 (7922) | 0.356 (4195) |
| ef-pibulk | robot | first | 0.978 (3971) | 0.983 (358) | 0.970 (168) |
| ef-pibulk | robot | retry | 0.841 (88) | 0.889 (54) | 0.833 (6) |
| cs6~-pibulk | Pi | first | 0.917 (29831) | 0.932 (13670) | 0.703 (9579) |
| cs6~-pibulk | Pi | retry | 0.742 (3761) | 0.797 (1194) | 0.403 (1577) |
| cs6~-pibulk | robot | first | – | – | – |
| cs6~-pibulk | robot | retry | – | – | – |
| sncs6~-pibulk | Pi | first | 0.957 (27938) | 0.968 (17738) | 0.763 (11392) |
| sncs6~-pibulk | Pi | retry | 0.654 (2002) | 0.796 (996) | 0.418 (1964) |
| sncs6~-pibulk | robot | first | – | – | – |
| sncs6~-pibulk | robot | retry | – | – | – |

The Pis' first attempts freed by a CF-End: the share answered by time since the CF-End (us; how many):

- newest-ef-quiet: 0+: 0.998 (5458), 100+: 0.348 (5043), 200+: 0.673 (10585), 400+: 0.727 (10026), 700+: 0.913 (3291), 1000+: 0.947 (860), 1500+: 0.891 (247), 2000+: 0.841 (378)
- ef-quiet: 0+: 0.996 (4490), 100+: 0.311 (5862), 200+: 0.656 (11535), 400+: 0.729 (14150), 700+: 0.835 (7374), 1000+: 0.882 (2512), 1500+: 0.804 (530), 2000+: 0.728 (625)
- ef-r2first-quiet: 0+: 0.996 (4489), 100+: 0.299 (6127), 200+: 0.656 (10949), 400+: 0.708 (13300), 700+: 0.828 (7034), 1000+: 0.888 (2517), 1500+: 0.875 (618), 2000+: 0.714 (483)
- cs4-quiet: 0+: 0.994 (3927), 100+: 0.346 (4727), 200+: 0.624 (8173), 400+: 0.542 (11529), 700+: 0.768 (7201), 1000+: 0.913 (3661), 1500+: 0.840 (592), 2000+: 0.720 (574)
- cs6~-quiet: 1000+: 0.500 (2)
- snef-quiet: 0+: 1.000 (567), 100+: 0.123 (1288), 200+: 0.541 (2488), 400+: 0.562 (3608), 700+: 0.589 (2147), 1000+: 0.445 (1293), 1500+: 0.329 (240), 2000+: 0.464 (265)
- ef-bulk: 0+: 0.978 (1239), 100+: 0.887 (3727), 200+: 0.762 (2700), 400+: 0.844 (5796), 700+: 0.939 (5627), 1000+: 0.936 (5775), 1500+: 0.925 (3129), 2000+: 0.916 (2716)
- cs6~-bulk: 0+: 0.984 (932), 100+: 0.954 (3493), 200+: 0.928 (914), 400+: 0.934 (2315), 700+: 0.932 (1309), 1000+: 0.957 (492), 1500+: 0.867 (15), 2000+: 0.833 (30)
- sncs6~-bulk: 0+: 0.996 (1134), 100+: 0.993 (5274), 200+: 0.975 (1223), 400+: 0.968 (2032), 700+: 0.955 (710), 1000+: 0.945 (238), 1500+: 1.000 (2), 2000+: 0.933 (30)
- q0-pibulk: 100+: 1.000 (2), 200+: 1.000 (1)
- ef-pibulk: 0+: 0.976 (1268), 100+: 0.909 (4787), 200+: 0.811 (2635), 400+: 0.875 (5917), 700+: 0.924 (4933), 1000+: 0.941 (6139), 1500+: 0.937 (4031), 2000+: 0.931 (3695)
- cs6~-pibulk: 0+: 0.984 (1174), 100+: 0.942 (4621), 200+: 0.900 (1515), 400+: 0.925 (3433), 700+: 0.923 (2062), 1000+: 0.914 (857), 1500+: 1.000 (2), 2000+: 0.833 (6)
- sncs6~-pibulk: 0+: 0.997 (1571), 100+: 0.981 (7264), 200+: 0.952 (2295), 400+: 0.955 (4057), 700+: 0.943 (1848), 1000+: 0.961 (699), 1500+: 1.000 (2), 2000+: 1.000 (2)

After a Pi left a first attempt freed by a CF-End unanswered: the Pi's next answer, and the access point's next BAR to it (each within 20 ms), against the end of the NAV that the CF-End should have cleared (model B; us, the share in each band):

- newest-ef-quiet: 9913 first attempts unanswered
  - the next answer (4713; median -1134): under -1000: 54%, -1000 to -500: 5%, -500 to -200: 1%, -200 to -100: 0%, -100 to 0: 8%, 0 to 100: 14%, 100 to 200: 6%, 200 to 500: 6%, 500 to 1000: 3%, 1000 to 2000: 2%, over 2000: 2%
  - the next BAR (7031; median -653): under -1000: 6%, -1000 to -500: 60%, -500 to -200: 19%, -200 to -100: 3%, -100 to 0: 2%, 0 to 100: 1%, 100 to 200: 1%, 200 to 500: 1%, 500 to 1000: 0%, 1000 to 2000: 0%, over 2000: 6%
- ef-quiet: 13656 first attempts unanswered
  - the next answer (10869; median 161): under -1000: 17%, -1000 to -500: 3%, -500 to -200: 1%, -200 to -100: 0%, -100 to 0: 8%, 0 to 100: 17%, 100 to 200: 7%, 200 to 500: 10%, 500 to 1000: 5%, 1000 to 2000: 3%, over 2000: 30%
  - the next BAR (10830; median -593): under -1000: 5%, -1000 to -500: 53%, -500 to -200: 22%, -200 to -100: 5%, -100 to 0: 3%, 0 to 100: 2%, 100 to 200: 1%, 200 to 500: 2%, 500 to 1000: 0%, 1000 to 2000: 0%, over 2000: 5%
- ef-r2first-quiet: 13671 first attempts unanswered
  - the next answer (10687; median 162): under -1000: 16%, -1000 to -500: 2%, -500 to -200: 0%, -200 to -100: 0%, -100 to 0: 9%, 0 to 100: 17%, 100 to 200: 8%, 200 to 500: 11%, 500 to 1000: 5%, 1000 to 2000: 2%, over 2000: 29%
  - the next BAR (11191; median -608): under -1000: 6%, -1000 to -500: 54%, -500 to -200: 22%, -200 to -100: 5%, -100 to 0: 3%, 0 to 100: 2%, 100 to 200: 1%, 200 to 500: 2%, 500 to 1000: 0%, 1000 to 2000: 0%, over 2000: 5%
- cs4-quiet: 13707 first attempts unanswered
  - the next answer (11824; median -20): under -1000: 44%, -1000 to -500: 2%, -500 to -200: 1%, -200 to -100: 0%, -100 to 0: 5%, 0 to 100: 10%, 100 to 200: 5%, 200 to 500: 7%, 500 to 1000: 3%, 1000 to 2000: 1%, over 2000: 22%
  - the next BAR (8479; median -522): under -1000: 5%, -1000 to -500: 46%, -500 to -200: 22%, -200 to -100: 5%, -100 to 0: 3%, 0 to 100: 2%, 100 to 200: 1%, 200 to 500: 1%, 500 to 1000: 0%, 1000 to 2000: 0%, over 2000: 13%
- cs6~-quiet: 1 first attempts unanswered
  - the next answer (1; median 5738): over 2000: 100%
- snef-quiet: 5753 first attempts unanswered
  - the next answer (5446; median -8): under -1000: 40%, -1000 to -500: 3%, -500 to -200: 1%, -200 to -100: 0%, -100 to 0: 7%, 0 to 100: 15%, 100 to 200: 6%, 200 to 500: 6%, 500 to 1000: 5%, 1000 to 2000: 2%, over 2000: 15%
  - the next BAR (3632; median -526): under -1000: 5%, -1000 to -500: 47%, -500 to -200: 15%, -200 to -100: 3%, -100 to 0: 3%, 0 to 100: 2%, 100 to 200: 2%, 200 to 500: 3%, 500 to 1000: 0%, 1000 to 2000: 0%, over 2000: 20%
- ef-bulk: 3168 first attempts unanswered
  - the next answer (2872; median 1880): under -1000: 16%, -1000 to -500: 6%, -500 to -200: 1%, -200 to -100: 0%, -100 to 0: 2%, 0 to 100: 4%, 100 to 200: 2%, 200 to 500: 5%, 500 to 1000: 6%, 1000 to 2000: 9%, over 2000: 48%
  - the next BAR (417; median -68): under -1000: 4%, -1000 to -500: 14%, -500 to -200: 24%, -200 to -100: 6%, -100 to 0: 4%, 0 to 100: 4%, 100 to 200: 3%, 200 to 500: 13%, 500 to 1000: 4%, 1000 to 2000: 2%, over 2000: 21%
- cs6~-bulk: 510 first attempts unanswered
  - the next answer (456; median 1360): under -1000: 1%, -1000 to -500: 7%, -500 to -200: 10%, -200 to -100: 2%, -100 to 0: 2%, 0 to 100: 4%, 100 to 200: 2%, 200 to 500: 6%, 500 to 1000: 11%, 1000 to 2000: 8%, over 2000: 46%
- sncs6~-bulk: 186 first attempts unanswered
  - the next answer (153; median 3793): under -1000: 1%, -1000 to -500: 4%, -500 to -200: 4%, -200 to -100: 1%, -100 to 0: 6%, 0 to 100: 3%, 100 to 200: 2%, 200 to 500: 8%, 500 to 1000: 7%, 1000 to 2000: 5%, over 2000: 60%
- ef-pibulk: 2951 first attempts unanswered
  - the next answer (2565; median 559): under -1000: 23%, -1000 to -500: 7%, -500 to -200: 5%, -200 to -100: 1%, -100 to 0: 2%, 0 to 100: 4%, 100 to 200: 2%, 200 to 500: 5%, 500 to 1000: 5%, 1000 to 2000: 8%, over 2000: 37%
  - the next BAR (318; median 174): under -1000: 3%, -1000 to -500: 10%, -500 to -200: 20%, -200 to -100: 6%, -100 to 0: 6%, 0 to 100: 3%, 100 to 200: 3%, 200 to 500: 13%, 500 to 1000: 10%, 1000 to 2000: 7%, over 2000: 18%
- cs6~-pibulk: 926 first attempts unanswered
  - the next answer (821; median 665): under -1000: 1%, -1000 to -500: 12%, -500 to -200: 9%, -200 to -100: 3%, -100 to 0: 4%, 0 to 100: 4%, 100 to 200: 3%, 200 to 500: 8%, 500 to 1000: 12%, 1000 to 2000: 12%, over 2000: 31%
  - the next BAR (5; median 2742): -500 to -200: 20%, over 2000: 80%
- sncs6~-pibulk: 566 first attempts unanswered
  - the next answer (444; median 992): under -1000: 0%, -1000 to -500: 10%, -500 to -200: 6%, -200 to -100: 1%, -100 to 0: 4%, 0 to 100: 5%, 100 to 200: 5%, 200 to 500: 9%, 500 to 1000: 9%, 1000 to 2000: 4%, over 2000: 46%
  - the next BAR (5; median 2871): over 2000: 100%

## 8. Per run: the laptop's bursts, CF-Ends, and the frames given up at each device

The laptop's bursts to the access point per second (a new one after 5 ms without a Block Ack to it); per minute, the CF-Ends and the frames given up at each device, in the category that carried its commands.

| Run | Bursts/s | CF-End | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|---|---|
| cs4-quiet-r1 | 63.6 | 8891 | 472 | 422 | 252 | – | – |
| cs4-quiet-r10 | 63.8 | 10923 | 386 | 313 | 146 | – | – |
| cs4-quiet-r2 | 63.9 | 9997 | 473 | 388 | 234 | – | – |
| cs4-quiet-r3 | 64.1 | 9455 | 468 | 424 | 229 | – | – |
| cs4-quiet-r4 | 62.9 | 10390 | 460 | 413 | 237 | – | – |
| cs4-quiet-r5 | 62.3 | 9825 | 477 | 423 | 247 | – | – |
| cs4-quiet-r6 | 63.1 | 9816 | 475 | 459 | 276 | – | – |
| cs4-quiet-r7 | 63.2 | 9929 | 488 | 428 | 247 | – | – |
| cs4-quiet-r8 | 63.5 | 10262 | 428 | 357 | 200 | – | – |
| cs4-quiet-r9 | 63.5 | 10489 | 426 | 365 | 197 | – | – |
| cs6-bulk-r1 | 59.0 | 4271 | 0 | 0 | 17 | – | – |
| cs6-bulk-r10 | 57.9 | 4062 | 0 | 0 | 0 | – | – |
| cs6-bulk-r2 | 55.6 | 5048 | 0 | 0 | 0 | – | – |
| cs6-bulk-r3 | 58.7 | 4294 | 0 | 0 | 7 | – | – |
| cs6-bulk-r4 | 59.0 | 4486 | 0 | 0 | 2 | – | – |
| cs6-bulk-r5 | 59.1 | 4275 | 0 | 0 | 20 | – | – |
| cs6-bulk-r6 | 58.7 | 3927 | 0 | 0 | 0 | – | – |
| cs6-bulk-r7 | 57.0 | 4839 | 1 | 0 | 0 | – | – |
| cs6-bulk-r8 | 58.7 | 4080 | 0 | 0 | 2 | – | – |
| cs6-bulk-r9 | 58.4 | 4088 | 0 | 0 | 0 | – | – |
| cs6-pibulk-r1 | 55.6 | 3894 | 0 | 0 | 9 | – | – |
| cs6-pibulk-r10 | 56.3 | 5710 | 0 | 0 | 2 | – | – |
| cs6-pibulk-r2 | 53.7 | 4767 | 2 | 0 | 3 | – | – |
| cs6-pibulk-r3 | 56.2 | 4424 | 0 | 0 | 27 | – | – |
| cs6-pibulk-r4 | 57.1 | 3937 | 0 | 0 | 4 | – | – |
| cs6-pibulk-r5 | 55.7 | 3830 | 0 | 0 | 2 | – | – |
| cs6-pibulk-r6 | 55.8 | 3818 | 0 | 0 | 3 | – | – |
| cs6-pibulk-r7 | 56.7 | 4166 | 0 | 0 | 3 | – | – |
| cs6-pibulk-r8 | 56.1 | 5611 | 0 | 0 | 2 | – | – |
| cs6-pibulk-r9 | 58.6 | 5995 | 0 | 0 | 7 | – | – |
| cs6-quiet-r1 | 60.3 | 6404 | 0 | 0 | 1 | – | – |
| cs6-quiet-r10 | 59.8 | 8974 | 0 | 0 | 0 | – | – |
| cs6-quiet-r2 | 58.7 | 6474 | 0 | 0 | 0 | – | – |
| cs6-quiet-r3 | 60.0 | 7160 | 0 | 0 | 0 | – | – |
| cs6-quiet-r4 | 55.8 | 6733 | 0 | 0 | 0 | – | – |
| cs6-quiet-r5 | 60.1 | 6919 | 0 | 0 | 0 | – | – |
| cs6-quiet-r6 | 60.0 | 6894 | 0 | 0 | 0 | – | – |
| cs6-quiet-r7 | 60.0 | 7217 | 0 | 0 | 0 | – | – |
| cs6-quiet-r8 | 59.9 | 8153 | 0 | 0 | 0 | – | – |
| cs6-quiet-r9 | 60.0 | 8178 | 0 | 0 | 0 | – | – |
| ef-bulk-r1 | 55.7 | 4910 | 77 | 36 | 1 | 90 | 19 |
| ef-bulk-r10 | 64.9 | 3989 | 38 | 4 | 23 | 0 | 1 |
| ef-bulk-r2 | 59.1 | 4274 | 153 | 9 | 0 | 121 | 12 |
| ef-bulk-r3 | 57.9 | 4136 | 49 | 5 | 3 | 1 | 0 |
| ef-bulk-r4 | 52.4 | 3973 | 18 | 5 | 1 | 2 | 0 |
| ef-bulk-r5 | 51.1 | 3858 | 43 | 6 | 3 | 0 | 0 |
| ef-bulk-r6 | 52.1 | 3893 | 28 | 1 | 2 | 0 | 0 |
| ef-bulk-r7 | 63.0 | 4242 | 25 | 4 | 0 | 5 | 2 |
| ef-bulk-r8 | 51.4 | 4115 | 39 | 5 | 1 | 0 | 0 |
| ef-bulk-r9 | 62.9 | 3952 | 38 | 5 | 0 | 0 | 1 |
| ef-pibulk-r1 | 40.3 | 3211 | 68 | 41 | 1 | 21 | 14 |
| ef-pibulk-r10 | 54.1 | 5030 | 24 | 18 | 1 | 4 | 4 |
| ef-pibulk-r2 | 55.3 | 4948 | 156 | 7 | 4 | 21 | 4 |
| ef-pibulk-r3 | 54.3 | 3929 | 25 | 6 | 3 | 0 | 0 |
| ef-pibulk-r4 | 55.4 | 4821 | 31 | 3 | 2 | 0 | 1 |
| ef-pibulk-r5 | 55.0 | 4061 | 24 | 4 | 4 | 1 | 3 |
| ef-pibulk-r6 | 53.0 | 3672 | 31 | 2 | 3 | 0 | 0 |
| ef-pibulk-r7 | 54.8 | 4092 | 28 | 9 | 1 | 0 | 0 |
| ef-pibulk-r8 | 54.0 | 4907 | 28 | 6 | 2 | 3 | 5 |
| ef-pibulk-r9 | 53.7 | 5203 | 15 | 2 | 0 | 2 | 1 |
| ef-quiet-r1 | 63.8 | 9054 | 414 | 294 | 164 | 147 | 37 |
| ef-quiet-r10 | 63.2 | 10755 | 427 | 368 | 191 | 164 | 3 |
| ef-quiet-r2 | 63.5 | 9928 | 545 | 404 | 262 | 203 | 9 |
| ef-quiet-r3 | 61.2 | 9762 | 473 | 443 | 264 | 97 | 3 |
| ef-quiet-r4 | 63.1 | 10053 | 482 | 425 | 272 | 110 | 4 |
| ef-quiet-r5 | 62.9 | 9867 | 498 | 439 | 280 | 136 | 5 |
| ef-quiet-r6 | 63.6 | 10161 | 485 | 464 | 275 | 89 | 2 |
| ef-quiet-r7 | 62.5 | 9808 | 475 | 439 | 257 | 86 | 1 |
| ef-quiet-r8 | 63.5 | 10223 | 459 | 419 | 253 | 232 | 11 |
| ef-quiet-r9 | 62.8 | 10665 | 441 | 403 | 276 | 73 | 2 |
| ef-r2first-quiet-r1 | 63.2 | 9740 | 459 | 414 | 256 | 38 | 102 |
| ef-r2first-quiet-r10 | 63.0 | 10667 | 414 | 348 | 189 | 10 | 108 |
| ef-r2first-quiet-r2 | 62.0 | 9623 | 470 | 392 | 261 | 3 | 71 |
| ef-r2first-quiet-r3 | 62.7 | 10368 | 469 | 449 | 292 | 3 | 102 |
| ef-r2first-quiet-r4 | 61.3 | 9675 | 501 | 462 | 299 | 3 | 70 |
| ef-r2first-quiet-r5 | 61.4 | 10173 | 521 | 485 | 348 | 1 | 81 |
| ef-r2first-quiet-r6 | 63.0 | 9896 | 480 | 462 | 290 | 1 | 83 |
| ef-r2first-quiet-r7 | 63.3 | 9979 | 492 | 445 | 318 | 103 | 103 |
| ef-r2first-quiet-r8 | 62.2 | 10289 | 449 | 411 | 242 | 25 | 119 |
| ef-r2first-quiet-r9 | 62.7 | 10804 | 437 | 379 | 242 | 11 | 87 |
| newest-ef-quiet-r1 | 58.8 | 10413 | 315 | 310 | 165 | 60 | 5 |
| newest-ef-quiet-r10 | 59.5 | 11147 | 290 | 279 | 158 | 110 | 3 |
| newest-ef-quiet-r2 | 56.9 | 10139 | 303 | 277 | 166 | 66 | 4 |
| newest-ef-quiet-r3 | 58.8 | 10276 | 306 | 298 | 161 | 93 | 12 |
| newest-ef-quiet-r4 | 58.8 | 10447 | 326 | 314 | 185 | 64 | 6 |
| newest-ef-quiet-r5 | 59.9 | 10437 | 305 | 297 | 149 | 64 | 8 |
| newest-ef-quiet-r6 | 59.6 | 10075 | 303 | 263 | 143 | 93 | 9 |
| newest-ef-quiet-r7 | 57.5 | 9887 | 303 | 280 | 155 | 48 | 2 |
| newest-ef-quiet-r8 | 56.0 | 9737 | 257 | 225 | 106 | 24 | 7 |
| newest-ef-quiet-r9 | 55.9 | 10919 | 255 | 247 | 145 | 90 | 8 |
| q0-bulk-r1 | 62.9 | 0 | 1 | 0 | 1 | 0 | 0 |
| q0-bulk-r10 | 78.3 | 0 | 0 | 0 | 0 | 0 | 0 |
| q0-bulk-r2 | 73.8 | 0 | 0 | 0 | 20 | 0 | 0 |
| q0-bulk-r3 | 71.4 | 0 | 0 | 0 | 3 | 0 | 0 |
| q0-bulk-r4 | 80.6 | 0 | 3 | 0 | 0 | 0 | 0 |
| q0-bulk-r5 | 67.4 | 0 | 1 | 0 | 3 | 88 | 0 |
| q0-bulk-r6 | 71.2 | 0 | 0 | 1 | 4 | 0 | 0 |
| q0-bulk-r7 | 68.3 | 1 | 1 | 2 | 1 | 0 | 0 |
| q0-bulk-r8 | 74.7 | 0 | 0 | 0 | 0 | 0 | 0 |
| q0-bulk-r9 | 78.2 | 0 | 0 | 1 | 0 | 0 | 0 |
| q0-pibulk-r1 | 44.9 | 2 | 0 | 0 | 5 | 0 | 0 |
| q0-pibulk-r10 | 42.6 | 1 | 0 | 0 | 0 | – | 0 |
| q0-pibulk-r2 | 47.1 | 0 | 0 | 0 | 6 | 0 | 0 |
| q0-pibulk-r3 | 43.7 | 1 | 16 | 0 | 2 | 0 | 0 |
| q0-pibulk-r4 | 44.7 | 1 | 2 | 0 | 4 | 0 | 0 |
| q0-pibulk-r5 | 41.3 | 3 | 1 | 0 | 4 | 0 | 0 |
| q0-pibulk-r6 | 47.4 | 0 | 0 | 0 | 3 | 0 | 0 |
| q0-pibulk-r7 | 46.1 | 1 | 0 | 20 | 5 | 0 | 0 |
| q0-pibulk-r8 | 44.2 | 1 | 2 | 0 | 5 | 0 | 0 |
| q0-pibulk-r9 | 41.4 | 1 | 0 | 0 | 3 | 0 | 0 |
| q0-quiet-r1 | 57.8 | 0 | 0 | 0 | 0 | 68 | 1 |
| q0-quiet-r10 | 60.1 | 0 | 0 | 0 | 0 | 0 | 0 |
| q0-quiet-r2 | 59.8 | 2 | 7 | 0 | 0 | 0 | 1 |
| q0-quiet-r3 | 59.9 | 0 | 0 | 0 | 0 | 19 | 0 |
| q0-quiet-r4 | 60.1 | 1 | 0 | 0 | 0 | 4 | 0 |
| q0-quiet-r5 | 59.7 | 2 | 1 | 0 | 0 | 1 | 0 |
| q0-quiet-r6 | 60.0 | 0 | 0 | 0 | 0 | 0 | 0 |
| q0-quiet-r7 | 59.9 | 0 | 0 | 0 | 0 | 34 | 0 |
| q0-quiet-r8 | 60.2 | 0 | 1 | 1 | 1 | 1 | 4 |
| q0-quiet-r9 | 60.2 | 1 | 0 | 0 | 0 | 0 | 0 |
| sncs6-bulk-r1 | 59.5 | 4142 | 0 | 0 | 21 | – | – |
| sncs6-bulk-r10 | 58.1 | 3950 | 0 | 0 | 2 | – | – |
| sncs6-bulk-r2 | 65.5 | 4819 | 0 | 1 | 0 | – | – |
| sncs6-bulk-r3 | 51.6 | 4113 | 0 | 0 | 2 | – | – |
| sncs6-bulk-r4 | 57.2 | 3919 | 0 | 0 | 2 | – | – |
| sncs6-bulk-r5 | 57.1 | 4509 | 0 | 0 | 6 | – | – |
| sncs6-bulk-r6 | 58.2 | 4273 | 1 | 0 | 3 | – | – |
| sncs6-bulk-r7 | 57.4 | 4314 | 0 | 0 | 23 | – | – |
| sncs6-bulk-r8 | 57.9 | 3959 | 0 | 0 | 3 | – | – |
| sncs6-bulk-r9 | 57.6 | 4097 | 0 | 0 | 2 | – | – |
| sncs6-pibulk-r1 | 48.9 | 3838 | 0 | 0 | 0 | – | – |
| sncs6-pibulk-r10 | 55.8 | 5255 | 0 | 0 | 4 | – | – |
| sncs6-pibulk-r2 | 54.3 | 4297 | 0 | 0 | 2 | – | – |
| sncs6-pibulk-r3 | 53.8 | 4053 | 0 | 0 | 4 | – | – |
| sncs6-pibulk-r4 | 55.4 | 4684 | 0 | 0 | 5 | – | – |
| sncs6-pibulk-r5 | 54.4 | 3786 | 0 | 0 | 2 | – | – |
| sncs6-pibulk-r6 | 54.7 | 3952 | 0 | 1 | 3 | – | – |
| sncs6-pibulk-r7 | 54.0 | 3784 | 0 | 0 | 1 | – | – |
| sncs6-pibulk-r8 | 55.7 | 5207 | 0 | 0 | 6 | – | – |
| sncs6-pibulk-r9 | 56.1 | 5574 | 0 | 0 | 5 | – | – |
| snef-quiet-r1 | 60.2 | 8251 | 601 | 789 | 154 | 198 | 25 |
| snef-quiet-r2 | 59.9 | 8288 | 394 | 735 | 377 | 186 | 50 |

Per setting, the mean over its runs (and the range).

| Setting | Bursts/s | CF-End | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|---|---|
| q0-bulk | 72.7 (62.9–80.6) | 0.1 (0–1) | 0.6 (0–3) | 0.4 (0–2) | 3.2 (0–20) | 8.8 (0–88) | 0.0 (0–0) |
| ef-bulk | 57.0 (51.1–64.9) | 4134.1 (3858–4910) | 50.7 (18–153) | 8.0 (1–36) | 3.4 (0–23) | 21.8 (0–121) | 3.5 (0–19) |
| cs6~-bulk | 58.2 (55.6–59.1) | 4337.1 (3927–5048) | 0.1 (0–1) | 0.0 (0–0) | 4.8 (0–20) | 0.0 (0–0) | 0.0 (0–0) |
| sncs6~-bulk | 58.0 (51.6–65.5) | 4209.5 (3919–4819) | 0.1 (0–1) | 0.1 (0–1) | 6.4 (0–23) | 0.0 (0–0) | 0.0 (0–0) |
| q0-pibulk | 44.3 (41.3–47.4) | 1.1 (0–3) | 2.1 (0–16) | 2.0 (0–20) | 3.7 (0–6) | 0.0 (0–0) | 0.0 (0–0) |
| ef-pibulk | 53.0 (40.3–55.4) | 4387.4 (3211–5203) | 43.0 (15–156) | 9.8 (2–41) | 2.1 (0–4) | 5.2 (0–21) | 3.2 (0–14) |
| cs6~-pibulk | 56.2 (53.7–58.6) | 4615.1 (3818–5995) | 0.2 (0–2) | 0.0 (0–0) | 6.2 (2–27) | 0.0 (0–0) | 0.0 (0–0) |
| sncs6~-pibulk | 54.3 (48.9–56.1) | 4443.1 (3784–5574) | 0.0 (0–0) | 0.1 (0–1) | 3.2 (0–6) | 0.0 (0–0) | 0.0 (0–0) |
| q0-quiet | 59.8 (57.8–60.2) | 0.6 (0–2) | 0.9 (0–7) | 0.1 (0–1) | 0.1 (0–1) | 12.7 (0–68) | 0.6 (0–4) |
| newest-ef-quiet | 58.2 (55.9–59.9) | 10347.9 (9737–11147) | 296.2 (255–326) | 279.0 (225–314) | 153.4 (106–185) | 70.9 (24–110) | 6.4 (2–12) |
| ef-quiet | 63.0 (61.2–63.8) | 10027.8 (9054–10755) | 470.1 (414–545) | 409.7 (294–464) | 249.5 (164–280) | 133.7 (73–232) | 7.7 (1–37) |
| ef-r2first-quiet | 62.5 (61.3–63.3) | 10121.4 (9623–10804) | 469.2 (414–521) | 424.6 (348–485) | 273.8 (189–348) | 19.7 (1–103) | 92.3 (70–119) |
| cs4-quiet | 63.4 (62.3–64.1) | 9997.7 (8891–10923) | 455.4 (386–488) | 399.1 (313–459) | 226.6 (146–276) | 0.0 (0–0) | 0.0 (0–0) |
| cs6~-quiet | 59.5 (55.8–60.3) | 7310.7 (6404–8974) | 0.0 (0–0) | 0.0 (0–0) | 0.1 (0–1) | 0.0 (0–0) | 0.0 (0–0) |
| snef-quiet | 60.0 (59.9–60.2) | 8269.6 (8251–8288) | 497.6 (394–601) | 762.0 (735–789) | 265.9 (154–377) | 192.2 (186–198) | 37.3 (25–50) |

The ratio of two settings, paired by repeat: the geometric mean [95% t-interval of the log ratio], and the p of the t-test of the log ratio; – where a run counts none.

| Load | Ratio | Bursts/s | CF-End | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|---|---|---|
| quiet | ef / q0 | 1.05 [1.04, 1.07], p 0.0000 | – | – | – | – | – | – |
| bulk | ef / q0 | 0.78 [0.73, 0.85], p 0.0001 | – | – | – | – | – | – |
| pibulk | ef / q0 | 1.19 [1.10, 1.29], p 0.0008 | – | – | – | – | – | – |
| quiet | cs6~ / ef | 0.94 [0.93, 0.96], p 0.0001 | 0.73 [0.69, 0.77], p 0.0000 | – | – | – | – | – |
| bulk | cs6~ / ef | 1.02 [0.95, 1.10], p 0.4838 | 1.05 [0.98, 1.12], p 0.1253 | – | – | – | – | – |
| pibulk | cs6~ / ef | 1.06 [0.99, 1.14], p 0.0716 | 1.05 [0.96, 1.14], p 0.2466 | – | – | – | – | – |
| quiet | snef / ef | 0.94 [0.94, 0.94], p 0.0010 | 0.87 [0.50, 1.52], p 0.1974 | 1.03 [0.01, 86.38], p 0.9549 | 2.21 [0.19, 26.13], p 0.1530 | 1.16 [0.08, 17.49], p 0.6080 | 1.11 [0.10, 12.75], p 0.6841 | 1.94 [0.00, 1249080.32], p 0.6431 |
| bulk | sncs6~ / cs6~ | 1.00 [0.95, 1.05], p 0.8345 | 0.97 [0.93, 1.02], p 0.2026 | – | – | – | – | – |
| pibulk | sncs6~ / cs6~ | 0.97 [0.94, 0.99], p 0.0188 | 0.97 [0.91, 1.03], p 0.2465 | – | – | – | – | – |
| quiet | ef-r2first / ef | 0.99 [0.98, 1.00], p 0.1433 | 1.01 [0.98, 1.04], p 0.4390 | 1.00 [0.95, 1.05], p 0.9576 | 1.04 [0.95, 1.13], p 0.3369 | 1.10 [0.98, 1.23], p 0.1067 | 0.06 [0.02, 0.17], p 0.0003 | 20.81 [9.91, 43.67], p 0.0000 |
