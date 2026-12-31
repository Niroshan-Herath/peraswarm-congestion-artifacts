# The access point's frames at the laptop's CF-Ends

## 1. Timing (us, start of a frame to start of the next)

A Block Ack takes 32 us at 24 Mbit/s, a CF-End 52 us at 6 Mbit/s, each with 6 us of signal extension; one PIFS is 19 us. So a CF-End one PIFS after the Block Ack starts 57 us after it, and a station that waits one PIFS and k slots after the CF-End starts 77 + 9k us after it.

- efpsoff-quiet
  - the access point's Block Ack to the CF-End: 56: 123, 57: 16197, 58: 16787, 59: 27, 68: 7, 69: 151, 70: 76, 103: 2, 105: 1, 109: 2, 110: 2, 114: 1 (of 33379)
  - the CF-End to the access point's next frame, where that is the first seen: 78: 4446, 87: 3274, 95: 171, 96: 3679, 104: 159, 105: 2349, 113: 117, 114: 1679, 122: 100, 123: 1362, 132: 1311, 141: 381 (of 20081)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 124: 881, 131: 19005, 132: 5047, 134: 321, 138: 1457, 139: 1015, 145: 747, 146: 1163, 160: 1372, 167: 589, 174: 426, 189: 270 (of 33863)
  - the CF-End to a computer's Block Ack, nothing seen between them: 131: 1458, 132: 861, 134: 45, 135: 108, 138: 82, 139: 95, 145: 27, 146: 74, 167: 46, 174: 19, 175: 25, 189: 27 (of 3042)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them: 119: 30, 127: 1836, 128: 11469, 129: 2169, 130: 3062, 131: 1098, 132: 59, 133: 582, 134: 212, 137: 367, 138: 129, 149: 32 (of 21317)
  - the CF-End to a robot's Block Ack, nothing seen between them: 128: 137, 129: 75, 130: 137, 131: 174, 133: 59, 134: 44, 137: 123, 138: 136, 145: 45, 146: 76, 169: 49, 170: 78 (of 1416)
  - the access point's CTS to itself to a device's ACK, only its data frame between them: 99: 1, 124: 1 (of 2)
  - the CF-End to a device's ACK, nothing seen between them:  (of 0)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 79, 10%: 80, 25%: 97, 50%: 115, 75%: 133, 90%: 143 (8271)
  - the CF-End to the second try, the first not seen: 5%: 115, 10%: 123, 25%: 143, 50%: 180, 75%: 223, 90%: 250 (1116)
- ef-quiet
  - the access point's Block Ack to the CF-End: 56: 147, 57: 16335, 58: 17449, 59: 24, 69: 150, 70: 105, 73: 2, 101: 1, 102: 3, 105: 1, 106: 1, 113: 1 (of 34226)
  - the CF-End to the access point's next frame, where that is the first seen: 77: 110, 78: 4697, 87: 3127, 95: 190, 96: 3464, 104: 158, 105: 2307, 113: 120, 114: 1658, 123: 1360, 132: 1262, 141: 382 (of 19798)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 124: 823, 131: 19227, 132: 5513, 134: 325, 138: 1479, 139: 1032, 145: 789, 146: 1182, 160: 1504, 167: 661, 174: 447, 175: 323 (of 34995)
  - the CF-End to a computer's Block Ack, nothing seen between them: 131: 1357, 132: 915, 134: 45, 135: 88, 138: 81, 139: 119, 145: 31, 146: 73, 167: 41, 174: 29, 175: 24, 189: 25 (of 3030)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them: 127: 1537, 128: 10028, 129: 1990, 130: 3048, 131: 1157, 132: 45, 133: 642, 134: 236, 136: 28, 137: 366, 138: 123, 149: 25 (of 19491)
  - the CF-End to a robot's Block Ack, nothing seen between them: 128: 142, 129: 84, 130: 152, 131: 156, 133: 55, 137: 160, 138: 144, 140: 45, 145: 54, 146: 120, 169: 82, 170: 114 (of 1584)
  - the access point's CTS to itself to a device's ACK, only its data frame between them:  (of 0)
  - the CF-End to a device's ACK, nothing seen between them:  (of 0)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 79, 10%: 80, 25%: 97, 50%: 115, 75%: 133, 90%: 150 (8696)
  - the CF-End to the second try, the first not seen: 5%: 115, 10%: 123, 25%: 143, 50%: 186, 75%: 224, 90%: 251 (1019)

## 2. What the access point did at each CF-End inside a reservation, and the computers' answers after it

Waited: its next frame came 66-145 us after the CF-End, the first frame seen. Hidden exchange: the first frame seen was a device's Block Ack or ACK 118-200 us after it. Hidden first try: its first frame seen, within 300 us, was an RTS to a computer at the retries' rate; to it: the answers of that computer. Hidden try to a robot: its first frame seen came later than its backoff before a first try can last, up to 400 us, and was a robot's sent again, no earlier try of it seen. Late first try: as late, a robot's sent for the first time. Late: as late, another frame (after a hidden exchange that failed, or with nothing to send until then). Idle: later still, or none. Answered: its first RTS to each computer in the rest of the reservation (how many).

| Setting | At the CF-End | CF-Ends | per minute | Share | opi14 | opi20 | opi21 | All |
|---|---|---|---|---|---|---|---|---|
| efpsoff-quiet | waited | 20,021 | 1994 | 42.1% | 89.7% (9,387) | 98.8% (10,768) | 99.7% (11,006) | 96.4% (31,161) |
| efpsoff-quiet | hidden exchange | 4,451 | 443 | 9.4% | 3.4% (1,048) | 10.2% (1,074) | 17.9% (803) | 9.9% (2,925) |
| efpsoff-quiet | hidden first try | 1,116 | 111 | 2.3% | 12.7% (692) | 26.2% (504) | 72.7% (220) | 26.8% (1,416) |
| efpsoff-quiet | hidden try to a robot | 3,928 | 391 | 8.3% | 5.4% (1,833) | 16.1% (1,089) | 32.3% (551) | 13.0% (3,473) |
| efpsoff-quiet | late first try | 841 | 84 | 1.8% | 50.8% (370) | 80.1% (332) | 93.1% (275) | 72.7% (977) |
| efpsoff-quiet | late | 4,179 | 416 | 8.8% | 23.3% (1,554) | 49.2% (1,568) | 62.7% (1,261) | 43.9% (4,383) |
| efpsoff-quiet | idle | 11,958 | 1191 | 25.2% | 29.2% (2,833) | 90.7% (2,531) | 97.3% (1,940) | 68.6% (7,304) |
| efpsoff-quiet | hidden first try, to it | 1,116 | 111 | 2.3% | 9.4% (663) | 4.9% (389) | 7.8% (64) | 7.7% (1,116) |
| efpsoff-quiet | in a chain | 820 | 82 | 1.7% | 86.3% (651) | 96.3% (537) | 98.3% (580) | 93.3% (1,768) |
| efpsoff-quiet | unclear | 218 | 22 | 0.5% | 38.0% (92) | 63.0% (73) | 83.0% (53) | 57.3% (218) |
| ef-quiet | waited | 19,719 | 1965 | 41.9% | 89.9% (8,997) | 98.9% (10,410) | 99.6% (10,671) | 96.5% (30,078) |
| ef-quiet | hidden exchange | 4,609 | 459 | 9.8% | 3.2% (1,115) | 11.0% (1,124) | 20.6% (801) | 10.7% (3,040) |
| ef-quiet | hidden first try | 1,019 | 102 | 2.2% | 10.2% (688) | 31.3% (418) | 76.1% (188) | 26.6% (1,294) |
| ef-quiet | hidden try to a robot | 4,129 | 411 | 8.8% | 4.8% (1,884) | 15.4% (1,217) | 29.1% (547) | 12.0% (3,648) |
| ef-quiet | late first try | 835 | 83 | 1.8% | 51.4% (397) | 81.1% (333) | 93.0% (272) | 72.6% (1,002) |
| ef-quiet | late | 4,299 | 428 | 9.1% | 22.1% (1,522) | 48.3% (1,584) | 59.7% (1,239) | 42.4% (4,345) |
| ef-quiet | idle | 11,406 | 1136 | 24.3% | 27.5% (2,521) | 89.5% (2,230) | 97.0% (1,583) | 66.7% (6,334) |
| ef-quiet | hidden first try, to it | 1,019 | 102 | 2.2% | 8.2% (668) | 5.0% (300) | 11.8% (51) | 7.5% (1,019) |
| ef-quiet | in a chain | 794 | 79 | 1.7% | 88.2% (634) | 93.7% (522) | 98.4% (575) | 93.2% (1,731) |
| ef-quiet | unclear | 208 | 21 | 0.4% | 44.3% (97) | 79.2% (101) | 85.3% (75) | 68.5% (273) |

The same answers by what the computer could overhear since the CF-End: no RTS to another computer (first asked), only answered ones, or one left unanswered; apart from these, the RTS sent in time that another station's answer to the access point had just reserved (its Duration), which sets the computer's NAV anew.

| Setting | At the CF-End | first asked | after others' answered RTS | after another's unanswered RTS | in time another's answer reserved | first asked: opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|---|---|
| efpsoff-quiet | waited | 93.9% (15,648) | 99.0% (14,481) | 97.5% (1,016) | 81.2% (16) | 89.9% (8,568) | 98.5% (5,010) | 99.3% (2,070) |
| efpsoff-quiet | hidden exchange | 0.4% (2,633) | 0.0% (3) | 97.2% (288) | 0.0% (1) | 0.4% (1,010) | 0.3% (963) | 0.5% (660) |
| efpsoff-quiet | hidden first try | 7.7% (1,115) | 97.3% (113) | 98.4% (187) | 0.0% (1) | 9.4% (662) | 4.9% (389) | 7.8% (64) |
| efpsoff-quiet | hidden try to a robot | 5.3% (3,171) | 90.0% (170) | 99.2% (132) | – | 4.6% (1,812) | 7.1% (975) | 4.2% (384) |
| efpsoff-quiet | late first try | 55.6% (565) | 96.1% (311) | 96.0% (101) | – | 50.0% (344) | 63.9% (166) | 65.5% (55) |
| efpsoff-quiet | late | 24.8% (3,187) | 92.7% (689) | 98.8% (500) | 28.6% (7) | 21.4% (1,470) | 29.3% (1,108) | 24.8% (609) |
| efpsoff-quiet | idle | 48.8% (4,097) | 91.6% (1,649) | 97.7% (1,525) | 39.4% (33) | 28.8% (2,628) | 83.1% (1,074) | 88.6% (395) |
| ef-quiet | waited | 94.1% (15,223) | 99.0% (13,900) | 98.5% (939) | 93.8% (16) | 90.3% (8,304) | 98.4% (4,877) | 99.1% (2,042) |
| ef-quiet | hidden exchange | 1.1% (2,737) | – | 99.0% (298) | 0.0% (5) | 1.5% (1,089) | 0.8% (1,006) | 0.9% (642) |
| ef-quiet | hidden first try | 7.5% (1,018) | 95.3% (106) | 98.8% (169) | 0.0% (1) | 8.2% (667) | 5.0% (300) | 11.8% (51) |
| ef-quiet | hidden try to a robot | 5.3% (3,366) | 87.3% (150) | 97.7% (131) | 100.0% (1) | 4.2% (1,867) | 7.5% (1,101) | 4.3% (398) |
| ef-quiet | late first try | 53.7% (568) | 97.4% (340) | 96.8% (94) | – | 51.3% (382) | 57.0% (135) | 62.7% (51) |
| ef-quiet | late | 23.3% (3,212) | 94.4% (627) | 99.2% (505) | 100.0% (1) | 19.8% (1,446) | 29.0% (1,146) | 20.8% (620) |
| ef-quiet | idle | 46.6% (3,671) | 91.5% (1,415) | 98.5% (1,230) | 27.8% (18) | 27.3% (2,344) | 79.4% (1,034) | 85.7% (293) |

## 3. The tries seen in the chains that a BAR of the commands' TID ended, by the rate of the first one seen

| Setting | First seen at | Chains | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Others |
|---|---|---|---|---|---|---|---|---|---|---|
| efpsoff-quiet | 24 Mbit/s | 6006 | 1 | 4 | 39 | 212 | 5735 | 1 | 1 | 13 |
| efpsoff-quiet | 6 Mbit/s | 1002 | 6 | 2 | 31 | 954 | 0 | 0 | 0 | 9 |
| ef-quiet | 24 Mbit/s | 6295 | 1 | 6 | 27 | 228 | 6008 | 5 | 2 | 18 |
| ef-quiet | 6 Mbit/s | 943 | 3 | 4 | 28 | 897 | 0 | 1 | 0 | 10 |

## 4. The same chains by what the access point did at the last CF-End before their first try (3 ms)

- efpsoff-quiet: 7015 chains; hidden try to a robot: 2139 (30%), hidden exchange: 1922 (27%), late: 1485 (21%), hidden first try: 885 (13%), idle: 261 (4%), late first try: 111 (2%), no CF-End in the 3 ms before: 106 (2%), waited: 59 (1%), unclear: 40 (1%), in a chain: 7 (0%)
- ef-quiet: 7238 chains; hidden try to a robot: 2241 (31%), hidden exchange: 1931 (27%), late: 1563 (22%), hidden first try: 815 (11%), idle: 331 (5%), no CF-End in the 3 ms before: 128 (2%), late first try: 105 (1%), waited: 76 (1%), unclear: 40 (1%), in a chain: 8 (0%)

## 5. The chains whose first RTS stayed unanswered after a CF-End, by the time left in the reservation at that RTS

The share of them that ended in a BAR, not an answer (how many chains), in steps of 100 us of the time left; and, for the chains that did, the time from the first RTS to the BAR and to the last try, and what was left of the reservation at the last try (us). Covered: only the computer asked first after a hidden exchange, first try or try to a robot.

- efpsoff-quiet: 9,760 chains, 68.9% ended in a BAR, after 5%: 1473, 10%: 1518, 25%: 1599, 50%: 1696, 75%: 1804, 90%: 1932 (6727)
  - to the last try: 5%: 941, 10%: 986, 25%: 1064, 50%: 1147, 75%: 1246, 90%: 1354 (6727); left at it: 5%: 385, 10%: 557, 25%: 805, 50%: 1063, 75%: 1293, 90%: 1442 (6727)
  - all, 68.9% (9,760): 0-100: 0.0% (21); 100-200: 0.0% (34); 200-300: 0.0% (37); 300-400: 0.0% (35); 400-500: 0.0% (27); 500-600: 0.0% (37); 600-700: 2.7% (37); 700-800: 0.0% (45); 800-900: 2.1% (48); 900-1000: 0.0% (61); 1000-1100: 5.5% (73); 1100-1200: 15.3% (72); 1200-1300: 30.5% (95); 1300-1400: 49.2% (120); 1400-1500: 47.5% (99); 1500-1600: 57.0% (135); 1600-1700: 59.7% (221); 1700-1800: 66.7% (324); 1800-1900: 73.9% (509); 1900-2000: 70.4% (847); 2000-2100: 70.1% (1,092); 2100-2200: 73.2% (1,063); 2200-2300: 68.4% (1,105); 2300-2400: 77.7% (1,212); 2400-2500: 74.4% (933); 2500-2600: 85.0% (1,448); 2600-2700: 40.0% (30)
  - covered, 79.0% (6,202): 1500-1600: 77.4% (31); 1600-1700: 88.8% (107); 1700-1800: 85.2% (196); 1800-1900: 83.6% (354); 1900-2000: 77.3% (599); 2000-2100: 74.1% (776); 2100-2200: 78.8% (716); 2200-2300: 71.9% (755); 2300-2400: 82.2% (883); 2400-2500: 79.1% (694); 2500-2600: 87.0% (998)
- ef-quiet: 9,799 chains, 70.5% ended in a BAR, after 5%: 1478, 10%: 1519, 25%: 1599, 50%: 1697, 75%: 1804, 90%: 1940 (6904)
  - to the last try: 5%: 948, 10%: 987, 25%: 1059, 50%: 1149, 75%: 1246, 90%: 1363 (6904); left at it: 5%: 371, 10%: 552, 25%: 807, 50%: 1058, 75%: 1302, 90%: 1449 (6904)
  - all, 70.5% (9,799): 0-100: 0.0% (21); 100-200: 0.0% (27); 200-300: 0.0% (27); 300-400: 2.8% (36); 400-500: 0.0% (34); 500-600: 0.0% (33); 600-700: 3.3% (30); 700-800: 2.9% (34); 800-900: 0.0% (32); 900-1000: 0.0% (53); 1000-1100: 1.9% (53); 1100-1200: 25.3% (83); 1200-1300: 47.6% (84); 1300-1400: 56.0% (100); 1400-1500: 56.7% (127); 1500-1600: 47.7% (155); 1600-1700: 65.0% (200); 1700-1800: 70.1% (361); 1800-1900: 72.3% (564); 1900-2000: 70.9% (817); 2000-2100: 71.2% (1,052); 2100-2200: 71.7% (996); 2200-2300: 66.3% (1,215); 2300-2400: 79.6% (1,197); 2400-2500: 77.9% (900); 2500-2600: 86.7% (1,521); 2600-2700: 53.2% (47)
  - covered, 78.7% (6,281): 1400-1500: 80.0% (20); 1500-1600: 81.1% (37); 1600-1700: 82.2% (101); 1700-1800: 82.1% (234); 1800-1900: 80.7% (394); 1900-2000: 76.0% (588); 2000-2100: 75.7% (767); 2100-2200: 76.8% (673); 2200-2300: 69.6% (888); 2300-2400: 82.5% (828); 2400-2500: 81.9% (680); 2500-2600: 87.8% (990)

## 6. The robots: their frames acknowledged, and those the access point gave up (passed over by a BAR)

The access point sends each of these frames after a CTS to itself. Seen: by the sniffer. An unanswered CTS may have been for another device's frame.

| Setting | Robot | Acknowledged exchanges | the CTS seen | the data frame seen | Frames given up | per minute | a try's data frame seen | BARs | with an unanswered CTS since the last acknowledgement | ms since then, median (10th-90th percentile) | Acknowledged, begun with a CF-End | BARs with only a CF-End in the 2 ms before, not the access point | by chance | The commands' frames seen | of these, sent before | with only a CF-End seen before them |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| efpsoff-quiet | esp0 | 26,621 | 74.3% | 83.7% | 1791 | 178.4 | 326 | 1079 | 435 | 19.0 (14.9-53.3) | 1059 | 587 | 53.0 | 26,069 | 7,412 (28.4%) | 86.7% |
| efpsoff-quiet | esp2 | 33,425 | 94.2% | 38.0% | 361 | 36.0 | 3 | 339 | 119 | 18.3 (12.7-26.3) | 567 | 113 | 16.6 | 12,972 | 2,174 (16.8%) | 88.2% |
| q0wired-quiet | esp0 | 29,701 | 92.1% | 21.8% | 448 | 44.7 | 115 | 224 | 121 | 23.1 (15.5-61.5) | 0 | 0 | 0.0 | 10,083 | 1,905 (18.9%) | 0.0% |
| q0wired-quiet | esp2 | 33,879 | 95.0% | 5.3% | 187 | 18.6 | 1 | 180 | 74 | 22.7 (16.3-28.8) | 0 | 0 | 0.0 | 2,013 | 158 (7.8%) | 0.0% |
| psoff-quiet | esp0 | 24,142 | 85.3% | 31.3% | 1310 | 130.5 | 272 | 342 | 221 | 31.3 (17.7-136.3) | 0 | 0 | 0.0 | 17,950 | 3,223 (18.0%) | 0.0% |
| psoff-quiet | esp2 | 32,569 | 89.9% | 5.8% | 230 | 22.9 | 1 | 226 | 114 | 23.8 (14.6-35.5) | 0 | 0 | 0.0 | 2,178 | 212 (9.7%) | 0.0% |
| efwired-quiet | esp0 | 26,107 | 93.5% | 22.8% | 2773 | 276.3 | 545 | 874 | 538 | 26.7 (14.5-154.6) | 0 | 0 | 0.0 | 9,966 | 2,477 (24.9%) | 0.0% |
| efwired-quiet | esp2 | 34,609 | 99.4% | 2.0% | 226 | 22.5 | 0 | 219 | 77 | 17.2 (13.5-22.9) | 0 | 0 | 0.0 | 708 | 49 (6.9%) | 0.0% |
| q0-quiet | esp0 | 28,938 | 85.5% | 18.6% | 428 | 42.7 | 85 | 207 | 90 | 25.5 (15.8-92.5) | 0 | 0 | 0.0 | 9,638 | 1,599 (16.6%) | 0.2% |
| q0-quiet | esp2 | 33,069 | 91.1% | 1.1% | 174 | 17.3 | 1 | 171 | 62 | 24.2 (16.7-35.0) | 0 | 0 | 0.0 | 521 | 60 (11.5%) | 0.0% |
| ef-quiet | esp0 | 27,073 | 69.5% | 86.8% | 2070 | 206.2 | 336 | 1091 | 419 | 18.3 (14.1-57.2) | 1222 | 604 | 50.5 | 27,730 | 7,888 (28.4%) | 85.9% |
| ef-quiet | esp2 | 33,830 | 94.9% | 41.0% | 359 | 35.8 | 4 | 335 | 120 | 18.7 (12.8-29.6) | 604 | 85 | 15.5 | 14,067 | 2,508 (17.8%) | 86.6% |

## 7. Whose exchanges started with a CF-End

Of the exchanges that the access point began with a CTS to itself and a device's Block Ack ended, how many had started with a CF-End, and how many had waited for one, per device; and the first against the second. The access point's backoff does not know the addressee, so where this ratio is far below the other computers', the overlap cost the device the access point's frame too.

| Setting | Exchanges | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|---|
| efpsoff-quiet | started with a CF-End | 1,270 (126/min) | 1,116 (111/min) | 649 (65/min) | 887 (88/min) | 529 (53/min) |
| efpsoff-quiet | waited for one | 1,355 (135/min) | 977 (97/min) | 474 (47/min) | 6,603 (658/min) | 4,311 (429/min) |
| efpsoff-quiet | ratio | 0.94 | 1.14 | 1.37 | 0.13 | 0.12 |
| ef-quiet | started with a CF-End | 1,257 (125/min) | 1,076 (107/min) | 692 (69/min) | 1,027 (102/min) | 557 (55/min) |
| ef-quiet | waited for one | 1,335 (133/min) | 917 (91/min) | 546 (54/min) | 6,644 (662/min) | 4,356 (434/min) |
| ef-quiet | ratio | 0.94 | 1.17 | 1.27 | 0.15 | 0.13 |

The median strength at the sniffer (dBm), of the laptop's RTS and of the others' Block Acks:

- efpsoff-quiet: laptop -40, ap -53, opi14 -72, opi20 -63, opi21 -60, esp0 -65, esp2 -60
- ef-quiet: laptop -40, ap -53, opi14 -72, opi20 -64, opi21 -60, esp0 -54, esp2 -60

## 8. Per run

| Run | waited: share; answered | hidden exchange: share; answered | hidden first try: share; answered | hidden try to a robot: share; answered | late first try: share; answered | late: share; answered | idle: share; answered |
|---|---|---|---|---|---|---|---|
| ef-quiet-r1 | 41.7%; 97.5% (2,567) | 12.3%; 11.5% (400) | 2.3%; 30.3% (155) | 9.5%; 9.7% (383) | 1.7%; 72.0% (75) | 9.3%; 34.0% (406) | 21.2%; 63.9% (244) |
| ef-quiet-r10 | 41.5%; 95.6% (2,896) | 10.5%; 9.8% (348) | 2.2%; 24.8% (125) | 9.5%; 11.0% (408) | 1.8%; 65.0% (100) | 8.3%; 38.9% (370) | 24.0%; 50.8% (565) |
| ef-quiet-r2 | 41.4%; 97.9% (2,467) | 13.2%; 16.1% (436) | 1.8%; 33.1% (124) | 11.0%; 6.9% (447) | 2.0%; 59.3% (81) | 8.1%; 32.9% (343) | 20.3%; 54.5% (198) |
| ef-quiet-r3 | 45.7%; 99.3% (2,633) | 14.1%; 12.2% (502) | 1.6%; 27.5% (109) | 11.3%; 6.4% (485) | 1.6%; 66.7% (45) | 7.7%; 26.7% (352) | 15.3%; 63.1% (103) |
| ef-quiet-r4 | 37.6%; 95.5% (2,751) | 8.4%; 10.5% (267) | 2.1%; 18.5% (119) | 7.3%; 15.7% (319) | 1.5%; 75.6% (90) | 8.5%; 49.9% (441) | 33.2%; 74.5% (1,163) |
| ef-quiet-r5 | 37.1%; 96.5% (2,880) | 7.7%; 7.5% (227) | 2.9%; 25.3% (166) | 7.8%; 15.1% (337) | 1.7%; 79.6% (113) | 8.8%; 43.6% (388) | 32.0%; 74.3% (988) |
| ef-quiet-r6 | 41.4%; 95.5% (3,213) | 9.0%; 5.0% (238) | 2.6%; 20.7% (145) | 8.7%; 14.4% (375) | 1.8%; 83.6% (122) | 10.5%; 49.7% (479) | 24.1%; 67.3% (767) |
| ef-quiet-r7 | 44.7%; 96.9% (3,076) | 9.4%; 11.1% (289) | 2.4%; 23.5% (136) | 6.9%; 9.9% (284) | 1.4%; 73.6% (72) | 9.9%; 35.8% (433) | 22.3%; 63.3% (510) |
| ef-quiet-r8 | 48.5%; 96.4% (4,039) | 5.9%; 8.9% (179) | 2.4%; 31.1% (122) | 7.1%; 19.5% (292) | 1.8%; 71.8% (131) | 10.0%; 49.4% (500) | 22.4%; 65.0% (749) |
| ef-quiet-r9 | 40.4%; 94.5% (3,556) | 5.3%; 5.8% (154) | 1.6%; 33.3% (93) | 7.6%; 17.0% (318) | 2.5%; 71.1% (173) | 10.9%; 51.0% (633) | 29.7%; 65.1% (1,047) |
| efpsoff-quiet-r1 | 38.6%; 96.7% (2,549) | 10.5%; 11.5% (330) | 2.3%; 32.7% (153) | 7.2%; 14.7% (327) | 2.1%; 63.8% (94) | 8.8%; 38.8% (423) | 26.2%; 65.9% (546) |
| efpsoff-quiet-r10 | 42.8%; 93.9% (3,265) | 7.6%; 10.3% (252) | 2.4%; 30.9% (136) | 8.3%; 15.6% (365) | 2.2%; 63.4% (123) | 10.1%; 40.6% (456) | 24.0%; 56.3% (584) |
| efpsoff-quiet-r2 | 40.7%; 97.7% (2,522) | 12.7%; 11.8% (448) | 1.9%; 28.9% (121) | 9.8%; 10.5% (362) | 1.7%; 52.0% (50) | 9.1%; 28.5% (390) | 21.5%; 59.4% (271) |
| efpsoff-quiet-r3 | 43.9%; 98.3% (3,273) | 11.8%; 9.0% (356) | 2.2%; 29.2% (137) | 9.5%; 16.2% (414) | 1.6%; 80.0% (95) | 7.2%; 42.9% (326) | 21.8%; 68.8% (545) |
| efpsoff-quiet-r4 | 41.3%; 95.9% (3,252) | 7.1%; 8.0% (199) | 2.1%; 27.2% (136) | 6.6%; 17.4% (293) | 1.2%; 86.9% (61) | 8.1%; 46.3% (430) | 32.4%; 75.0% (1,001) |
| efpsoff-quiet-r5 | 42.0%; 97.2% (3,215) | 7.7%; 10.4% (240) | 2.4%; 35.7% (154) | 7.9%; 11.7% (333) | 1.3%; 79.5% (83) | 9.4%; 45.0% (480) | 27.7%; 72.6% (898) |
| efpsoff-quiet-r6 | 43.8%; 96.9% (3,351) | 10.3%; 8.8% (284) | 3.0%; 25.6% (176) | 8.4%; 10.3% (348) | 2.1%; 70.6% (119) | 9.1%; 40.9% (433) | 20.6%; 66.0% (662) |
| efpsoff-quiet-r7 | 44.4%; 96.2% (3,079) | 10.4%; 9.5% (347) | 2.8%; 20.9% (172) | 9.1%; 9.7% (370) | 1.9%; 70.0% (100) | 7.7%; 40.6% (377) | 22.0%; 64.8% (679) |
| efpsoff-quiet-r8 | 46.3%; 97.7% (3,451) | 9.8%; 10.6% (310) | 2.4%; 15.6% (122) | 9.9%; 9.9% (404) | 2.0%; 75.2% (109) | 8.1%; 52.1% (399) | 19.7%; 74.3% (649) |
| efpsoff-quiet-r9 | 37.4%; 93.5% (3,204) | 5.3%; 5.7% (159) | 2.0%; 19.3% (109) | 5.8%; 15.6% (257) | 1.7%; 80.4% (143) | 10.4%; 55.6% (669) | 36.0%; 69.8% (1,469) |
