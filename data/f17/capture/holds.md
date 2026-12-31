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
| q0-quiet | Pi | 0 | 289641 | 0.4 | 0.0 | 11 | -0.5 | 0 |
| q0-quiet | robot | 0 | 68698 | 6.6 | 1.9 | 8 | -13.7 | 125 |
| newest-ef-quiet | Pi | 0 | 1840 | 0.1 | 1.1 | 0 | nan | 2 |
| newest-ef-quiet | Pi | 5 | 155545 | 242.9 | 47.0 | 7313 | -0.6 | 0 |
| newest-ef-quiet | robot | 5 | 59824 | 38.7 | 13.0 | 760 | 802.6 | 16 |
| ef-quiet | Pi | 0 | 1848 | 0.1 | 1.6 | 1 | -27.3 | 2 |
| ef-quiet | Pi | 5 | 196743 | 376.4 | 57.6 | 11334 | -0.7 | 0 |
| ef-quiet | robot | 5 | 68806 | 70.7 | 20.6 | 1413 | -16.0 | 6 |
| ef-r2first-quiet | Pi | 0 | 1958 | 0.0 | 0.0 | 0 | nan | 0 |
| ef-r2first-quiet | Pi | 5 | 192479 | 389.2 | 60.9 | 11716 | -0.7 | 0 |
| ef-r2first-quiet | robot | 5 | 62505 | 56.0 | 18.0 | 1124 | -16.0 | 0 |
| cs4-quiet | Pi | 0 | 1874 | 0.1 | 1.1 | 2 | -5.0 | 0 |
| cs4-quiet | Pi | 4 | 201052 | 360.4 | 54.0 | 10849 | -0.7 | 0 |
| cs6~-quiet | Pi | 0 | 1912 | 0.0 | 0.5 | 0 | nan | 1 |
| snef-quiet | Pi | 5 | 40852 | 508.5 | 75.0 | 3063 | -0.9 | 0 |
| snef-quiet | robot | 5 | 13101 | 114.8 | 35.2 | 461 | -16.0 | 0 |
| q0-bulk | Pi | 0 | 1579639 | 1.4 | 0.0 | 41 | -1.2 | 1 |
| q0-bulk | robot | 0 | 52869 | 4.4 | 1.7 | 0 | nan | 88 |
| ef-bulk | Pi | 0 | 1177813 | 1.2 | 0.0 | 34 | -28.7 | 2 |
| ef-bulk | Pi | 5 | 273987 | 21.1 | 2.3 | 636 | -0.8 | 0 |
| ef-bulk | robot | 5 | 62035 | 12.7 | 4.1 | 252 | 1606.8 | 2 |
| cs6~-bulk | Pi | 0 | 988668 | 1.6 | 0.0 | 42 | -9.2 | 7 |
| sncs6~-bulk | Pi | 0 | 1080185 | 2.2 | 0.1 | 55 | -12.5 | 11 |
| q0-pibulk | Pi | 0 | 1545658 | 2.6 | 0.1 | 58 | -4.5 | 20 |
| q0-pibulk | robot | 0 | 45436 | 0.0 | 0.0 | 0 | nan | 0 |
| ef-pibulk | Pi | 0 | 1139580 | 2.0 | 0.1 | 25 | -6.2 | 36 |
| ef-pibulk | Pi | 5 | 271171 | 21.0 | 2.3 | 632 | -1.1 | 0 |
| ef-pibulk | robot | 5 | 56813 | 4.2 | 1.5 | 80 | -1.8 | 4 |
| cs6~-pibulk | Pi | 0 | 1002773 | 2.1 | 0.1 | 61 | -5.1 | 3 |
| sncs6~-pibulk | Pi | 0 | 1121594 | 1.1 | 0.0 | 33 | -8.4 | 0 |

The access point's BARs: per setting, device kind and TID, how many; the RTS to the device in the chain just before each (each within 3 ms of the next): the median and the 10th-90th percentiles, and the share of them answered; the BARs' rates (Mbit/s: count).

| Setting | Devices | TID | BARs | RTS before, median (10th-90th) | Answered | Rates |
|---|---|---|---|---|---|---|
| q0-quiet | Pi | 0 | 52 | 0 (0-0) | 0.500 | 1: 52 |
| q0-quiet | Pi | 5 | 45 | 0 (0-0) | 0.000 | 1: 45 |
| newest-ef-quiet | Pi | 0 | 50 | 0 (0-1) | 1.000 | 1: 50 |
| newest-ef-quiet | Pi | 5 | 7098 | 8 (7-8) | 0.000 | 1: 7098 |
| newest-ef-quiet | robot | 5 | 451 | 0 (0-0) | 0.000 | 1: 451 |
| ef-quiet | Pi | 0 | 44 | 0 (0-1) | 1.000 | 1: 44 |
| ef-quiet | Pi | 5 | 10887 | 8 (7-8) | 0.001 | 1: 10887 |
| ef-quiet | robot | 5 | 1051 | 0 (0-0) | 0.000 | 1: 1051 |
| ef-r2first-quiet | Pi | 0 | 39 | 0 (0-1) | 0.850 | 1: 39 |
| ef-r2first-quiet | Pi | 5 | 11308 | 8 (7-8) | 0.001 | 1: 11308 |
| ef-r2first-quiet | robot | 5 | 1000 | 0 (0-0) | 0.000 | 1: 1000 |
| cs4-quiet | Pi | 0 | 39 | 0 (0-1) | 0.941 | 1: 39 |
| cs4-quiet | Pi | 5 | 40 | 0 (0-0) | 1.000 | 1: 40 |
| cs6~-quiet | Pi | 0 | 30 | 0 (0-0) | 0.000 | 1: 30 |
| cs6~-quiet | Pi | 5 | 32 | 0 (0-0) | 0.000 | 1: 32 |
| snef-quiet | Pi | 5 | 3067 | 8 (7-8) | 0.000 | 1: 3067 |
| snef-quiet | robot | 5 | 420 | 0 (0-0) | 0.000 | 1: 420 |
| q0-bulk | Pi | 0 | 205 | 0 (0-0) | 0.056 | 1: 205 |
| q0-bulk | Pi | 5 | 177 | 0 (0-0) | 1.000 | 1: 177 |
| ef-bulk | Pi | 0 | 54 | 0 (0-7) | 0.143 | 1: 54 |
| ef-bulk | Pi | 5 | 537 | 6 (0-8) | 0.008 | 1: 537 |
| ef-bulk | robot | 5 | 78 | 0 (0-0) | 0.000 | 1: 78 |
| cs6~-bulk | Pi | 0 | 83 | 0 (0-0) | 0.000 | 1: 83 |
| cs6~-bulk | Pi | 5 | 75 | 0 (0-0) | 0.000 | 1: 75 |
| sncs6~-bulk | Pi | 0 | 84 | 0 (0-2) | 0.000 | 1: 84 |
| sncs6~-bulk | Pi | 5 | 58 | 0 (0-0) | 0.000 | 1: 58 |
| q0-pibulk | Pi | 0 | 308 | 0 (0-0) | 0.011 | 1: 308 |
| q0-pibulk | Pi | 5 | 275 | 0 (0-0) | 1.000 | 1: 275 |
| ef-pibulk | Pi | 0 | 43 | 0 (0-8) | 0.040 | 1: 43 |
| ef-pibulk | Pi | 5 | 494 | 7 (0-10) | 0.010 | 1: 494 |
| ef-pibulk | robot | 5 | 70 | 0 (0-0) | 0.000 | 1: 70 |
| cs6~-pibulk | Pi | 0 | 58 | 0 (0-8) | 0.000 | 1: 58 |
| sncs6~-pibulk | Pi | 0 | 65 | 0 (0-7) | 0.000 | 1: 65 |
| sncs6~-pibulk | Pi | 5 | 32 | 0 (0-0) | 0.000 | 1: 32 |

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
| q0-quiet | Pi | 0 | 9619 | 6.8 | 156 | 18 | 13 | 4 | 6 | 1 | 2 | 4 |
| q0-quiet | robot | 0 | 3422 | 10.9 | 93 | 29 | 18 | 12 | 8 | 23 | 10 | 26 |
| newest-ef-quiet | Pi | 5 | 5166 | 225.3 | 1311 | 1865 | 3452 | 64 | 54 | 38 | 0 | 0 |
| newest-ef-quiet | robot | 5 | 2980 | 62.3 | 340 | 121 | 55 | 37 | 43 | 429 | 55 | 171 |
| ef-quiet | Pi | 5 | 6534 | 102.5 | 1418 | 975 | 588 | 60 | 38 | 5 | 0 | 1 |
| ef-quiet | robot | 5 | 3428 | 30.2 | 139 | 74 | 40 | 37 | 74 | 190 | 19 | 33 |
| ef-r2first-quiet | Pi | 5 | 6394 | 111.8 | 1584 | 1009 | 656 | 75 | 35 | 4 | 2 | 2 |
| ef-r2first-quiet | robot | 5 | 3114 | 31.3 | 159 | 77 | 54 | 44 | 70 | 182 | 11 | 32 |
| cs4-quiet | Pi | 4 | 6678 | 96.2 | 1320 | 975 | 526 | 38 | 30 | 7 | 0 | 1 |
| cs6~-quiet | Pi | 0 | 64 | 31.5 | 15 | 12 | 15 | 9 | 8 | 14 | 17 | 859 |
| snef-quiet | Pi | 5 | 6782 | 0.0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| snef-quiet | robot | 5 | 3262 | 48.1 | 20 | 23 | 16 | 14 | 32 | 82 | 4 | 2 |
| q0-bulk | Pi | 0 | 52493 | 99.7 | 2081 | 593 | 181 | 53 | 50 | 17 | 8 | 18 |
| q0-bulk | robot | 0 | 2635 | 179.2 | 1659 | 594 | 246 | 136 | 165 | 175 | 125 | 496 |
| ef-bulk | Pi | 0,5 | 45857 | 40.5 | 671 | 197 | 96 | 75 | 77 | 41 | 31 | 31 |
| ef-bulk | robot | 5 | 3092 | 68.3 | 451 | 184 | 126 | 102 | 135 | 118 | 91 | 164 |
| cs6~-bulk | Pi | 0 | 32851 | 38.6 | 259 | 120 | 67 | 55 | 52 | 36 | 40 | 534 |
| sncs6~-bulk | Pi | 0 | 35891 | 32.6 | 210 | 99 | 38 | 23 | 41 | 50 | 41 | 480 |
| q0-pibulk | Pi | 0 | 51359 | 148.1 | 2686 | 973 | 408 | 150 | 126 | 63 | 21 | 31 |
| q0-pibulk | robot | 0 | 2384 | 225.2 | 1692 | 835 | 374 | 227 | 242 | 189 | 135 | 599 |
| ef-pibulk | Pi | 0,5 | 41983 | 85.4 | 1547 | 550 | 251 | 88 | 44 | 34 | 17 | 39 |
| ef-pibulk | robot | 5 | 2832 | 101.4 | 838 | 313 | 185 | 91 | 114 | 112 | 103 | 279 |
| cs6~-pibulk | Pi | 0 | 33324 | 178.4 | 2154 | 1129 | 633 | 403 | 415 | 223 | 72 | 338 |
| sncs6~-pibulk | Pi | 0 | 37269 | 171.4 | 2134 | 1213 | 627 | 334 | 363 | 148 | 60 | 279 |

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
