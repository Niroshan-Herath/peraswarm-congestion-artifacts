# The access point's frames at the laptop's CF-Ends

## 1. Timing (us, start of a frame to start of the next)

A Block Ack takes 32 us at 24 Mbit/s, a CF-End 52 us at 6 Mbit/s, each with 6 us of signal extension; one PIFS is 19 us. So a CF-End one PIFS after the Block Ack starts 57 us after it, and a station that waits one PIFS and k slots after the CF-End starts 77 + 9k us after it.

- cs7~-quiet
  - the access point's Block Ack to the CF-End: 56: 285, 57: 13643, 58: 11412, 59: 9, 69: 48, 70: 16, 75: 1, 101: 1, 102: 1, 103: 1, 105: 2, 110: 3 (of 25430)
  - the CF-End to the access point's next frame, where that is the first seen: 78: 4852, 79: 311, 87: 4737, 88: 319, 95: 175, 96: 3788, 97: 240, 104: 117, 105: 606, 114: 193, 123: 140, 132: 122 (of 16469)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 116: 52, 117: 193, 118: 1, 123: 42, 124: 538, 125: 6, 126: 1, 131: 7, 132: 3, 154: 1 (of 844)
  - the CF-End to a computer's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them:  (of 0)
  - the CF-End to a robot's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a device's ACK, only its data frame between them: 124: 26193, 127: 8164, 128: 13685, 129: 2455, 130: 7335, 131: 182461, 132: 36988, 133: 3893, 136: 1511, 137: 4262, 145: 2364, 169: 1695 (of 298937)
  - the CF-End to a device's ACK, nothing seen between them: 124: 317, 128: 379, 129: 175, 130: 270, 131: 1590, 132: 1270, 133: 180, 134: 134, 137: 185, 138: 141, 169: 145, 170: 176 (of 5730)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: –
  - the CF-End to the second try, the first not seen: –
- ef~-quiet
  - the access point's Block Ack to the CF-End: 56: 303, 57: 14946, 58: 12102, 59: 11, 68: 2, 69: 118, 70: 62, 74: 3, 103: 2, 112: 2, 116: 2, 119: 2 (of 27573)
  - the CF-End to the access point's next frame, where that is the first seen: 78: 3942, 79: 278, 87: 3647, 88: 230, 96: 2927, 97: 204, 104: 136, 105: 1648, 114: 1004, 123: 1153, 132: 1144, 141: 334 (of 17826)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 116: 56, 117: 194, 118: 1, 119: 1, 123: 46, 124: 551, 125: 2, 131: 3, 138: 1, 139: 2, 146: 1, 154: 1 (of 859)
  - the CF-End to a computer's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them:  (of 0)
  - the CF-End to a robot's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a device's ACK, only its data frame between them: 123: 1620, 124: 27308, 127: 9892, 128: 15879, 129: 2489, 130: 7161, 131: 189454, 132: 36871, 133: 3269, 136: 1209, 137: 3745, 145: 2268 (of 306944)
  - the CF-End to a device's ACK, nothing seen between them: 124: 230, 128: 418, 129: 209, 130: 260, 131: 1316, 132: 927, 133: 165, 134: 111, 137: 142, 138: 141, 145: 105, 146: 114 (of 4666)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: –
  - the CF-End to the second try, the first not seen: –
- cs4-quiet
  - the access point's Block Ack to the CF-End: 56: 320, 57: 17892, 58: 14400, 59: 7, 68: 5, 69: 175, 70: 107, 76: 2, 105: 2, 106: 2, 107: 4, 110: 2 (of 32932)
  - the CF-End to the access point's next frame, where that is the first seen: 78: 4365, 79: 284, 87: 2968, 88: 186, 95: 143, 96: 2686, 97: 177, 105: 1500, 114: 1096, 123: 1134, 132: 1125, 141: 478 (of 17463)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 124: 503, 131: 19780, 132: 3855, 134: 1440, 135: 755, 138: 1242, 139: 720, 145: 761, 146: 955, 160: 1143, 167: 645, 174: 482 (of 35400)
  - the CF-End to a computer's Block Ack, nothing seen between them: 131: 1234, 132: 783, 134: 62, 135: 82, 138: 58, 139: 76, 145: 26, 146: 64, 160: 32, 167: 36, 174: 24, 175: 29 (of 2699)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them:  (of 0)
  - the CF-End to a robot's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a device's ACK, only its data frame between them: 127: 9918, 128: 16550, 129: 3428, 130: 9057, 131: 635, 132: 1823, 133: 4206, 134: 319, 136: 1627, 137: 4758, 138: 323, 145: 1155 (of 55392)
  - the CF-End to a device's ACK, nothing seen between them: 127: 105, 128: 467, 129: 223, 130: 396, 131: 214, 132: 65, 133: 158, 134: 76, 136: 35, 137: 177, 138: 136, 139: 55 (of 2239)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 79, 10%: 80, 25%: 97, 50%: 115, 75%: 142, 90%: 193 (20572)
  - the CF-End to the second try, the first not seen: 5%: 96, 10%: 115, 25%: 142, 50%: 179, 75%: 225, 90%: 252 (668)
- cs6-quiet
  - the access point's Block Ack to the CF-End: 56: 311, 57: 15112, 58: 11667, 59: 9, 68: 2, 69: 38, 70: 5, 76: 1, 103: 2, 106: 2, 109: 2, 113: 2 (of 27158)
  - the CF-End to the access point's next frame, where that is the first seen: 78: 5011, 79: 414, 87: 4556, 88: 293, 95: 150, 96: 3607, 97: 256, 104: 156, 105: 868, 114: 242, 123: 157, 132: 123 (of 16896)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 117: 200, 124: 469, 131: 15325, 132: 2788, 134: 680, 135: 391, 138: 659, 139: 296, 145: 258, 146: 379, 153: 345, 191: 207 (of 23396)
  - the CF-End to a computer's Block Ack, nothing seen between them: 130: 9, 131: 1397, 132: 924, 133: 19, 134: 59, 135: 62, 138: 29, 139: 35, 145: 8, 146: 39, 160: 8, 175: 8 (of 2665)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them:  (of 0)
  - the CF-End to a robot's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a device's ACK, only its data frame between them: 127: 8133, 128: 13533, 129: 2611, 130: 7980, 131: 720, 132: 1464, 133: 3519, 136: 1495, 137: 4087, 145: 2826, 146: 550, 169: 2045 (of 52514)
  - the CF-End to a device's ACK, nothing seen between them: 127: 92, 128: 364, 129: 193, 130: 266, 131: 170, 133: 122, 137: 189, 138: 168, 145: 154, 146: 170, 169: 167, 170: 184 (of 2713)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 79, 10%: 79, 25%: 88, 50%: 97, 75%: 107, 90%: 169 (27023)
  - the CF-End to the second try, the first not seen: 5%: 115, 10%: 116, 25%: 133, 50%: 152, 75%: 178, 90%: 198 (1206)

## 2. What the access point did at each CF-End inside a reservation, and the computers' answers after it

Waited: its next frame came 66-145 us after the CF-End, the first frame seen. Hidden exchange: the first frame seen was a device's Block Ack or ACK 118-200 us after it. Hidden first try: its first frame seen, within 300 us, was an RTS to a computer at the retries' rate; to it: the answers of that computer. Hidden try to a robot: its first frame seen came later than its backoff before a first try can last, up to 400 us, and was a robot's sent again, no earlier try of it seen. Late first try: as late, a robot's sent for the first time. Late: as late, another frame (after a hidden exchange that failed, or with nothing to send until then). Idle: later still, or none. Answered: its first RTS to each computer in the rest of the reservation (how many).

| Setting | At the CF-End | CF-Ends | per minute | Share | opi14 | opi20 | opi21 | All |
|---|---|---|---|---|---|---|---|---|
| cs7~-quiet | waited | 16,414 | 1636 | 38.0% | – | – | – | – |
| cs7~-quiet | hidden exchange | 5,720 | 570 | 13.2% | – | – | – | – |
| cs7~-quiet | hidden first try | 0 | 0 | 0.0% | – | – | – | – |
| cs7~-quiet | hidden try to a robot | 2,607 | 260 | 6.0% | – | – | – | – |
| cs7~-quiet | late first try | 388 | 39 | 0.9% | – | – | – | – |
| cs7~-quiet | late | 6,130 | 611 | 14.2% | – | – | – | – |
| cs7~-quiet | idle | 11,899 | 1186 | 27.5% | 0.0% (1) | – | – | 0.0% (1) |
| cs7~-quiet | hidden first try, to it | 0 | 0 | 0.0% | – | – | – | – |
| cs7~-quiet | in a chain | 0 | 0 | 0.0% | – | – | – | – |
| cs7~-quiet | unclear | 41 | 4 | 0.1% | – | – | – | – |
| ef~-quiet | waited | 17,755 | 1769 | 38.4% | 100.0% (3) | 0.0% (1) | – | 75.0% (4) |
| ef~-quiet | hidden exchange | 4,657 | 464 | 10.1% | – | – | – | – |
| ef~-quiet | hidden first try | 0 | 0 | 0.0% | – | – | – | – |
| ef~-quiet | hidden try to a robot | 1,958 | 195 | 4.2% | 0.0% (1) | – | – | 0.0% (1) |
| ef~-quiet | late first try | 735 | 73 | 1.6% | – | – | – | – |
| ef~-quiet | late | 6,481 | 646 | 14.0% | 0.0% (2) | – | – | 0.0% (2) |
| ef~-quiet | idle | 14,643 | 1459 | 31.6% | – | – | – | – |
| ef~-quiet | hidden first try, to it | 0 | 0 | 0.0% | – | – | – | – |
| ef~-quiet | in a chain | 0 | 0 | 0.0% | – | – | – | – |
| ef~-quiet | unclear | 58 | 6 | 0.1% | – | – | – | – |
| cs4-quiet | waited | 17,377 | 1731 | 37.1% | 34.1% (7,659) | 65.6% (8,697) | 86.8% (8,868) | 63.5% (25,224) |
| cs4-quiet | hidden exchange | 4,933 | 492 | 10.5% | 2.4% (1,522) | 10.1% (1,360) | 23.1% (850) | 9.9% (3,732) |
| cs4-quiet | hidden first try | 668 | 67 | 1.4% | 17.3% (446) | 31.1% (296) | 65.8% (152) | 30.1% (894) |
| cs4-quiet | hidden try to a robot | 1,691 | 168 | 3.6% | 1.4% (803) | 6.8% (501) | 19.9% (216) | 5.8% (1,520) |
| cs4-quiet | late first try | 776 | 77 | 1.7% | 23.0% (331) | 58.3% (360) | 85.8% (345) | 56.2% (1,036) |
| cs4-quiet | late | 7,416 | 739 | 15.8% | 13.6% (3,434) | 42.8% (3,156) | 69.0% (2,493) | 38.9% (9,083) |
| cs4-quiet | idle | 13,038 | 1299 | 27.8% | 22.8% (2,624) | 59.3% (2,299) | 81.0% (1,775) | 50.8% (6,698) |
| cs4-quiet | hidden first try, to it | 668 | 67 | 1.4% | 15.9% (421) | 14.9% (201) | 15.2% (46) | 15.6% (668) |
| cs4-quiet | in a chain | 907 | 90 | 1.9% | 79.3% (680) | 76.3% (620) | 87.0% (607) | 80.8% (1,907) |
| cs4-quiet | unclear | 91 | 9 | 0.2% | 24.4% (45) | 67.6% (34) | 80.0% (35) | 54.4% (114) |
| cs6-quiet | waited | 16,795 | 1674 | 37.3% | 27.8% (11,649) | 73.2% (9,666) | 90.8% (5,066) | 56.5% (26,381) |
| cs6-quiet | hidden exchange | 5,369 | 535 | 11.9% | 0.7% (2,558) | 0.8% (1,214) | 0.6% (516) | 0.7% (4,288) |
| cs6-quiet | hidden first try | 1,206 | 120 | 2.7% | 6.5% (918) | 12.4% (290) | 43.4% (99) | 10.6% (1,307) |
| cs6-quiet | hidden try to a robot | 2,762 | 275 | 6.1% | 1.1% (2,108) | 8.6% (432) | 28.9% (45) | 2.9% (2,585) |
| cs6-quiet | late first try | 462 | 46 | 1.0% | 17.8% (241) | 60.8% (120) | 86.0% (43) | 37.9% (404) |
| cs6-quiet | late | 6,067 | 605 | 13.5% | 8.7% (4,100) | 45.3% (1,781) | 66.1% (823) | 25.5% (6,704) |
| cs6-quiet | idle | 11,710 | 1167 | 26.0% | 21.0% (1,484) | 65.1% (601) | 79.8% (258) | 38.8% (2,343) |
| cs6-quiet | hidden first try, to it | 1,206 | 120 | 2.7% | 6.4% (915) | 4.2% (240) | 9.8% (51) | 6.1% (1,206) |
| cs6-quiet | in a chain | 656 | 65 | 1.5% | 74.0% (588) | 73.8% (465) | 90.2% (396) | 78.3% (1,449) |
| cs6-quiet | unclear | 44 | 4 | 0.1% | 28.0% (25) | 52.9% (17) | 87.5% (8) | 46.0% (50) |

The same answers by what the computer could overhear since the CF-End: no RTS to another computer (first asked), only answered ones, or one left unanswered; apart from these, the RTS sent in time that another station's answer to the access point had just reserved (its Duration), which sets the computer's NAV anew.

| Setting | At the CF-End | first asked | after others' answered RTS | after another's unanswered RTS | in time another's answer reserved | first asked: opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|---|---|
| cs7~-quiet | waited | – | – | – | – | – | – | – |
| cs7~-quiet | hidden exchange | – | – | – | – | – | – | – |
| cs7~-quiet | hidden first try | – | – | – | – | – | – | – |
| cs7~-quiet | hidden try to a robot | – | – | – | – | – | – | – |
| cs7~-quiet | late first try | – | – | – | – | – | – | – |
| cs7~-quiet | late | – | – | – | – | – | – | – |
| cs7~-quiet | idle | 0.0% (1) | – | – | – | 0.0% (1) | – | – |
| ef~-quiet | waited | 75.0% (4) | – | – | – | 100.0% (3) | 0.0% (1) | – |
| ef~-quiet | hidden exchange | – | – | – | – | – | – | – |
| ef~-quiet | hidden first try | – | – | – | – | – | – | – |
| ef~-quiet | hidden try to a robot | 0.0% (1) | – | – | – | 0.0% (1) | – | – |
| ef~-quiet | late first try | – | – | – | – | – | – | – |
| ef~-quiet | late | 0.0% (2) | – | – | – | 0.0% (2) | – | – |
| ef~-quiet | idle | – | – | – | – | – | – | – |
| cs4-quiet | waited | 90.3% (6,783) | 97.0% (3,300) | 97.0% (6,818) | 0.9% (8,323) | 81.5% (2,577) | 94.7% (2,586) | 97.4% (1,620) |
| cs4-quiet | hidden exchange | 1.5% (1,887) | 90.0% (10) | 99.4% (331) | 0.2% (1,504) | 1.5% (524) | 1.6% (816) | 1.3% (547) |
| cs4-quiet | hidden first try | 15.4% (667) | 79.5% (73) | 98.2% (109) | 2.2% (45) | 15.9% (421) | 14.5% (200) | 15.2% (46) |
| cs4-quiet | hidden try to a robot | 5.1% (274) | 100.0% (10) | 100.0% (58) | 0.5% (1,178) | 4.1% (49) | 7.1% (127) | 3.1% (98) |
| cs4-quiet | late first try | 79.2% (130) | 97.5% (81) | 95.9% (387) | 6.6% (438) | 80.0% (45) | 78.4% (51) | 79.4% (34) |
| cs4-quiet | late | 43.7% (2,494) | 89.0% (634) | 94.1% (1,987) | 0.4% (3,968) | 39.0% (896) | 48.7% (1,022) | 42.2% (576) |
| cs4-quiet | idle | 59.3% (2,135) | 89.8% (794) | 94.1% (1,502) | 0.4% (2,267) | 45.2% (1,153) | 75.0% (691) | 78.0% (291) |
| cs6-quiet | waited | 81.7% (5,715) | 96.9% (3,996) | 96.8% (6,407) | 1.6% (10,263) | 73.5% (3,460) | 93.7% (1,631) | 95.7% (624) |
| cs6-quiet | hidden exchange | 0.8% (2,141) | 25.0% (4) | – | 0.5% (2,143) | 1.2% (727) | 0.6% (931) | 0.6% (483) |
| cs6-quiet | hidden first try | 6.1% (1,205) | 94.0% (50) | 100.0% (18) | 2.9% (34) | 6.4% (915) | 4.2% (240) | 8.0% (50) |
| cs6-quiet | hidden try to a robot | 9.9% (152) | 80.0% (10) | 90.5% (42) | 0.5% (2,381) | 19.0% (58) | 0.0% (77) | 23.5% (17) |
| cs6-quiet | late first try | 69.8% (43) | 96.0% (25) | 96.4% (83) | 7.5% (253) | 75.9% (29) | 53.8% (13) | 100.0% (1) |
| cs6-quiet | late | 31.8% (2,056) | 87.8% (468) | 93.5% (665) | 0.6% (3,515) | 27.0% (1,094) | 37.7% (663) | 36.5% (299) |
| cs6-quiet | idle | 48.8% (1,108) | 88.1% (253) | 95.8% (144) | 0.7% (838) | 39.4% (749) | 66.7% (234) | 72.0% (125) |

## 3. The tries seen in the chains that a BAR of the commands' TID ended, by the rate of the first one seen

| Setting | First seen at | Chains | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Others |
|---|---|---|---|---|---|---|---|---|---|---|
| cs4-quiet | 24 Mbit/s | 5840 | 1 | 4 | 54 | 430 | 5322 | 3 | 0 | 26 |
| cs4-quiet | 6 Mbit/s | 791 | 3 | 10 | 46 | 723 | 0 | 0 | 1 | 8 |
| cs6-quiet | 24 Mbit/s | 1341 | 3 | 13 | 69 | 155 | 1097 | 0 | 0 | 4 |
| cs6-quiet | 6 Mbit/s | 730 | 1 | 9 | 33 | 685 | 1 | 0 | 0 | 1 |

## 4. The same chains by what the access point did at the last CF-End before their first try (3 ms)

- cs7~-quiet: 0 chains; 
- ef~-quiet: 0 chains; 
- cs4-quiet: 6631 chains; hidden exchange: 2275 (34%), late: 2127 (32%), hidden try to a robot: 1010 (15%), hidden first try: 462 (7%), idle: 330 (5%), no CF-End in the 3 ms before: 230 (3%), waited: 159 (2%), late first try: 33 (0%), in a chain: 5 (0%)
- cs6-quiet: 2071 chains; hidden exchange: 944 (46%), hidden first try: 604 (29%), late: 315 (15%), idle: 73 (4%), no CF-End in the 3 ms before: 56 (3%), waited: 38 (2%), hidden try to a robot: 35 (2%), late first try: 4 (0%), in a chain: 2 (0%)

## 5. The chains whose first RTS stayed unanswered after a CF-End, by the time left in the reservation at that RTS

The share of them that ended in a BAR, not an answer (how many chains), in steps of 100 us of the time left; and, for the chains that did, the time from the first RTS to the BAR and to the last try, and what was left of the reservation at the last try (us). Covered: only the computer asked first after a hidden exchange, first try or try to a robot.

- cs4-quiet: 21,056 chains, 29.1% ended in a BAR, after 5%: 1491, 10%: 1535, 25%: 1616, 50%: 1724, 75%: 1852, 90%: 2072 (6137)
  - to the last try: 5%: 959, 10%: 1003, 25%: 1077, 50%: 1174, 75%: 1290, 90%: 1472 (6137); left at it: 5%: 373, 10%: 551, 25%: 781, 50%: 1005, 75%: 1229, 90%: 1403 (6137)
  - all, 29.1% (21,056): 0-100: 0.0% (102); 100-200: 0.0% (76); 200-300: 0.0% (74); 300-400: 0.0% (105); 400-500: 0.0% (107); 500-600: 0.8% (129); 600-700: 0.0% (140); 700-800: 0.8% (130); 800-900: 0.6% (160); 900-1000: 0.6% (167); 1000-1100: 1.5% (201); 1100-1200: 2.9% (208); 1200-1300: 4.0% (251); 1300-1400: 4.2% (355); 1400-1500: 5.7% (454); 1500-1600: 7.6% (577); 1600-1700: 10.5% (706); 1700-1800: 18.3% (883); 1800-1900: 27.5% (1,208); 1900-2000: 30.3% (1,754); 2000-2100: 32.8% (2,888); 2100-2200: 26.6% (2,994); 2200-2300: 30.4% (3,142); 2300-2400: 39.5% (1,904); 2400-2500: 49.3% (1,187); 2500-2600: 78.1% (1,128); 2600-2700: 50.0% (26)
  - covered, 78.2% (2,519): 1600-1700: 92.6% (27); 1700-1800: 82.4% (51); 1800-1900: 81.1% (95); 1900-2000: 81.5% (92); 2000-2100: 75.6% (164); 2100-2200: 76.3% (131); 2200-2300: 80.2% (212); 2300-2400: 81.9% (381); 2400-2500: 71.0% (527); 2500-2600: 82.2% (779)
- cs6-quiet: 23,802 chains, 8.1% ended in a BAR, after 5%: 1240, 10%: 1266, 25%: 1314, 50%: 1374, 75%: 1435, 90%: 1643 (1939)
  - to the last try: 5%: 742, 10%: 762, 25%: 807, 50%: 868, 75%: 922, 90%: 1022 (1939); left at it: 5%: -584, 10%: -281, 25%: 81, 50%: 135, 75%: 192, 90%: 245 (1939)
  - all, 8.1% (23,802): 0-100: 1.6% (634); 100-200: 0.8% (1,012); 200-300: 0.7% (1,077); 300-400: 0.6% (1,475); 400-500: 0.7% (2,720); 500-600: 0.6% (3,849); 600-700: 0.9% (3,930); 700-800: 1.6% (3,848); 800-900: 7.0% (2,300); 900-1000: 34.8% (1,396); 1000-1100: 72.6% (1,516); 1100-1200: 40.0% (45)
  - covered, 43.2% (3,293): 200-300: 6.5% (31); 300-400: 2.0% (49); 400-500: 2.9% (68); 500-600: 2.2% (93); 600-700: 2.4% (125); 700-800: 3.5% (343); 800-900: 17.4% (657); 900-1000: 50.7% (775); 1000-1100: 78.1% (1,120)

## 6. The robots: their frames acknowledged, and those the access point gave up (passed over by a BAR)

The access point sends each of these frames after a CTS to itself. Seen: by the sniffer. An unanswered CTS may have been for another device's frame.

| Setting | Robot | Acknowledged exchanges | the CTS seen | the data frame seen | Frames given up | per minute | a try's data frame seen | BARs | with an unanswered CTS since the last acknowledgement | ms since then, median (10th-90th percentile) | Acknowledged, begun with a CF-End | BARs with only a CF-End in the 2 ms before, not the access point | by chance | The commands' frames seen | of these, sent before | with only a CF-End seen before them |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cs7~-quiet | esp0 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 12,766 | 4,960 (38.9%) | 91.9% |
| cs7~-quiet | esp2 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 2,808 | 445 (15.8%) | 85.2% |
| q0-quiet | esp0 | 25,240 | 82.7% | 9.0% | 822 | 81.9 | 93 | 212 | 123 | 30.5 (16.8-121.0) | 0 | 1 | 0.0 | 5,432 | 1,218 (22.4%) | 0.1% |
| q0-quiet | esp2 | 32,571 | 87.6% | 0.2% | 149 | 14.8 | 0 | 146 | 92 | 21.4 (14.4-30.5) | 0 | 0 | 0.0 | 179 | 30 (16.8%) | 0.0% |
| ef~-quiet | esp0 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 12,269 | 4,093 (33.4%) | 88.1% |
| ef~-quiet | esp2 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 2,679 | 329 (12.3%) | 82.4% |
| cs4-quiet | esp0 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 10,997 | 3,311 (30.1%) | 92.0% |
| cs4-quiet | esp2 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 2,445 | 324 (13.3%) | 88.3% |
| cs6-quiet | esp0 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 14,067 | 5,234 (37.2%) | 93.2% |
| cs6-quiet | esp2 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 3,409 | 470 (13.8%) | 90.9% |

## 7. Whose exchanges started with a CF-End

Of the exchanges that the access point began with a CTS to itself and a device's Block Ack ended, how many had started with a CF-End, and how many had waited for one, per device; and the first against the second. The access point's backoff does not know the addressee, so where this ratio is far below the other computers', the overlap cost the device the access point's frame too.

| Setting | Exchanges | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|---|
| cs7~-quiet | started with a CF-End | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) |
| cs7~-quiet | waited for one | 2 (0/min) | 1 (0/min) | 1 (0/min) | 0 (0/min) | 0 (0/min) |
| cs7~-quiet | ratio | 0.00 | 0.00 | 0.00 | – | – |
| ef~-quiet | started with a CF-End | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) |
| ef~-quiet | waited for one | 7 (1/min) | 7 (1/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) |
| ef~-quiet | ratio | 0.00 | 0.00 | – | – | – |
| cs4-quiet | started with a CF-End | 1,172 (117/min) | 1,011 (101/min) | 512 (51/min) | 0 (0/min) | 0 (0/min) |
| cs4-quiet | waited for one | 1,173 (117/min) | 966 (96/min) | 520 (52/min) | 0 (0/min) | 0 (0/min) |
| cs4-quiet | ratio | 1.00 | 1.05 | 0.98 | – | – |
| cs6-quiet | started with a CF-End | 1,328 (132/min) | 957 (95/min) | 373 (37/min) | 0 (0/min) | 0 (0/min) |
| cs6-quiet | waited for one | 1,156 (115/min) | 766 (76/min) | 386 (38/min) | 0 (0/min) | 0 (0/min) |
| cs6-quiet | ratio | 1.15 | 1.25 | 0.97 | – | – |

The median strength at the sniffer (dBm), of the laptop's RTS and of the others' Block Acks:

- cs7~-quiet: laptop -35, ap -60, opi14 -74, opi20 -63, opi21 -60, esp0 -58, esp2 -52
- ef~-quiet: laptop -35, ap -60, opi14 -73, opi20 -63, opi21 -60, esp0 -73, esp2 -52
- cs4-quiet: laptop -35, ap -60, opi14 -74, opi20 -63, opi21 -61, esp0 -63, esp2 -52
- cs6-quiet: laptop -35, ap -60, opi14 -74, opi20 -63, opi21 -61, esp0 -72, esp2 -53

## 8. Per run

| Run | waited: share; answered | hidden exchange: share; answered | hidden first try: share; answered | hidden try to a robot: share; answered | late first try: share; answered | late: share; answered | idle: share; answered |
|---|---|---|---|---|---|---|---|
| cs4-quiet-r1 | 39.6%; 70.0% (2,561) | 14.8%; 15.8% (603) | 1.1%; 29.1% (86) | 4.2%; 5.9% (188) | 1.7%; 49.2% (63) | 10.5%; 35.8% (525) | 25.8%; 57.7% (196) |
| cs4-quiet-r10 | 42.1%; 67.2% (2,633) | 12.4%; 13.6% (521) | 1.2%; 27.8% (72) | 5.2%; 3.4% (236) | 1.9%; 48.6% (74) | 12.7%; 32.4% (618) | 21.9%; 54.1% (294) |
| cs4-quiet-r2 | 35.1%; 58.7% (2,537) | 7.5%; 10.0% (241) | 1.6%; 34.0% (94) | 4.5%; 6.0% (167) | 2.5%; 58.8% (187) | 15.4%; 35.1% (811) | 32.1%; 52.8% (508) |
| cs4-quiet-r3 | 39.3%; 62.6% (2,497) | 11.6%; 6.7% (418) | 1.2%; 39.0% (77) | 2.6%; 3.8% (106) | 1.7%; 57.9% (114) | 15.7%; 37.4% (821) | 25.3%; 45.7% (619) |
| cs4-quiet-r4 | 30.8%; 58.0% (2,496) | 7.5%; 3.3% (269) | 1.3%; 20.8% (72) | 1.9%; 12.8% (86) | 1.1%; 59.3% (91) | 25.2%; 45.6% (1,990) | 30.0%; 48.4% (1,040) |
| cs4-quiet-r5 | 39.1%; 57.6% (2,688) | 11.5%; 8.6% (374) | 1.1%; 23.2% (56) | 3.7%; 5.3% (152) | 2.0%; 57.4% (148) | 15.4%; 32.0% (754) | 25.9%; 46.8% (587) |
| cs4-quiet-r6 | 35.1%; 66.1% (2,328) | 9.4%; 9.1% (319) | 1.7%; 34.2% (111) | 3.2%; 2.3% (128) | 1.4%; 65.5% (84) | 16.5%; 40.2% (964) | 30.0%; 54.6% (934) |
| cs4-quiet-r7 | 36.4%; 63.6% (2,627) | 10.0%; 5.2% (326) | 1.5%; 26.3% (95) | 4.0%; 6.9% (175) | 2.0%; 57.4% (136) | 15.5%; 35.8% (810) | 28.5%; 46.4% (731) |
| cs4-quiet-r8 | 36.6%; 67.1% (2,254) | 11.4%; 10.2% (391) | 2.0%; 28.5% (123) | 2.8%; 3.5% (115) | 1.0%; 42.1% (38) | 16.4%; 35.2% (806) | 27.9%; 54.2% (677) |
| cs4-quiet-r9 | 35.4%; 64.7% (2,603) | 7.7%; 8.9% (270) | 1.7%; 33.3% (108) | 3.8%; 10.2% (167) | 1.4%; 50.5% (101) | 16.1%; 45.4% (984) | 31.8%; 52.5% (1,112) |
| cs6-quiet-r1 | 36.0%; 65.2% (2,640) | 20.3%; 0.4% (833) | 2.2%; 14.1% (135) | 8.3%; 0.7% (403) | 1.3%; 44.7% (38) | 8.0%; 22.0% (409) | 22.4%; 53.6% (84) |
| cs6-quiet-r10 | 37.6%; 63.7% (2,798) | 15.2%; 0.7% (605) | 2.2%; 9.1% (110) | 6.4%; 1.8% (280) | 1.1%; 45.0% (40) | 14.4%; 21.1% (692) | 21.3%; 44.0% (200) |
| cs6-quiet-r2 | 36.4%; 63.0% (2,626) | 18.4%; 0.8% (724) | 2.3%; 9.8% (123) | 8.9%; 1.3% (397) | 1.2%; 36.7% (49) | 9.3%; 20.5% (435) | 21.3%; 46.5% (71) |
| cs6-quiet-r3 | 47.3%; 38.7% (2,676) | 7.5%; 0.4% (249) | 1.2%; 28.6% (56) | 2.6%; 5.9% (102) | 0.5%; 23.1% (26) | 12.6%; 12.5% (495) | 26.9%; 30.0% (210) |
| cs6-quiet-r4 | 36.9%; 58.7% (2,767) | 10.9%; 1.2% (401) | 2.8%; 6.5% (138) | 8.8%; 5.6% (395) | 1.7%; 42.9% (77) | 14.9%; 35.6% (896) | 21.4%; 39.4% (180) |
| cs6-quiet-r5 | 37.5%; 49.9% (2,552) | 6.4%; 0.9% (219) | 2.6%; 4.8% (105) | 6.2%; 7.8% (243) | 1.0%; 42.6% (47) | 16.8%; 28.6% (793) | 28.4%; 34.2% (237) |
| cs6-quiet-r6 | 36.6%; 62.4% (2,619) | 10.0%; 1.7% (351) | 4.2%; 10.1% (199) | 3.6%; 0.7% (144) | 0.8%; 20.8% (24) | 17.8%; 28.6% (872) | 25.6%; 38.5% (312) |
| cs6-quiet-r7 | 35.8%; 51.6% (2,547) | 8.2%; 0.4% (278) | 3.4%; 11.3% (150) | 4.0%; 0.7% (153) | 0.6%; 39.3% (28) | 14.0%; 19.9% (617) | 33.5%; 38.6% (290) |
| cs6-quiet-r8 | 32.3%; 58.9% (2,335) | 9.1%; 0.3% (312) | 3.1%; 7.1% (140) | 3.3%; 3.7% (136) | 0.6%; 33.3% (21) | 14.7%; 28.9% (730) | 35.8%; 40.6% (414) |
| cs6-quiet-r9 | 37.7%; 53.1% (2,821) | 8.5%; 0.3% (316) | 2.9%; 13.9% (151) | 7.3%; 2.1% (332) | 1.2%; 33.3% (54) | 14.2%; 25.2% (765) | 26.8%; 36.8% (345) |
| cs7-quiet-r1 | 37.1%; – | 21.7%; – | 0.0%; – | 8.5%; – | 1.3%; – | 9.8%; – | 21.5%; – |
| cs7-quiet-r10 | 41.2%; – | 14.6%; – | 0.0%; – | 10.4%; – | 1.1%; – | 12.4%; – | 20.3%; – |
| cs7-quiet-r2 | 37.1%; – | 7.7%; – | 0.0%; – | 1.8%; – | 0.5%; – | 13.8%; – | 39.1%; – |
| cs7-quiet-r3 | 46.2%; – | 14.1%; – | 0.0%; – | 5.7%; – | 0.9%; – | 12.4%; – | 20.7%; – |
| cs7-quiet-r4 | 36.9%; – | 12.9%; – | 0.0%; – | 6.1%; – | 0.7%; – | 19.1%; – | 24.3%; – |
| cs7-quiet-r5 | 37.0%; – | 12.2%; – | 0.0%; – | 4.4%; – | 0.9%; – | 16.5%; – | 28.9%; – |
| cs7-quiet-r6 | 30.9%; – | 11.3%; – | 0.0%; – | 6.4%; – | 0.9%; – | 13.4%; – | 37.0%; 0.0% (1) |
| cs7-quiet-r7 | 36.2%; – | 12.7%; – | 0.0%; – | 2.6%; – | 0.5%; – | 17.4%; – | 30.5%; – |
| cs7-quiet-r8 | 41.3%; – | 11.1%; – | 0.0%; – | 6.9%; – | 1.2%; – | 14.7%; – | 24.6%; – |
| cs7-quiet-r9 | 37.3%; – | 11.5%; – | 0.0%; – | 5.7%; – | 0.9%; – | 14.2%; – | 30.4%; – |
| ef-quiet-r1 | 40.6%; – | 16.4%; – | 0.0%; – | 5.3%; – | 1.3%; – | 10.5%; – | 25.8%; – |
| ef-quiet-r10 | 38.3%; – | 10.2%; – | 0.0%; – | 7.7%; – | 3.0%; – | 11.4%; 0.0% (1) | 29.0%; – |
| ef-quiet-r2 | 43.3%; – | 11.8%; – | 0.0%; – | 8.1%; – | 2.3%; – | 12.1%; – | 22.2%; – |
| ef-quiet-r3 | 42.1%; – | 10.1%; – | 0.0%; – | 1.6%; – | 1.1%; – | 14.8%; – | 30.2%; – |
| ef-quiet-r4 | 37.5%; 0.0% (1) | 7.6%; – | 0.0%; – | 3.2%; – | 1.4%; – | 19.9%; – | 30.4%; – |
| ef-quiet-r5 | 37.4%; – | 9.0%; – | 0.0%; – | 4.0%; – | 2.1%; – | 14.6%; – | 32.8%; – |
| ef-quiet-r6 | 34.8%; 100.0% (1) | 8.1%; – | 0.0%; – | 3.8%; 0.0% (1) | 1.3%; – | 14.1%; – | 37.7%; – |
| ef-quiet-r7 | 39.3%; 100.0% (1) | 10.7%; – | 0.0%; – | 2.6%; – | 1.3%; – | 14.9%; 0.0% (1) | 31.0%; – |
| ef-quiet-r8 | 32.3%; – | 7.4%; – | 0.0%; – | 2.2%; – | 1.1%; – | 14.3%; – | 42.7%; – |
| ef-quiet-r9 | 38.2%; 100.0% (1) | 8.4%; – | 0.0%; – | 3.3%; – | 0.9%; – | 14.1%; – | 35.0%; – |
