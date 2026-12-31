# The access point's frames at the laptop's CF-Ends

## 1. Timing (us, start of a frame to start of the next)

A Block Ack takes 32 us at 24 Mbit/s, a CF-End 52 us at 6 Mbit/s, each with 6 us of signal extension; one PIFS is 19 us. So a CF-End one PIFS after the Block Ack starts 57 us after it, and a station that waits one PIFS and k slots after the CF-End starts 77 + 9k us after it.

- ef-quiet
  - the access point's Block Ack to the CF-End: 56: 244, 57: 20804, 58: 18690, 59: 31, 72: 1, 73: 2, 74: 4, 75: 1, 99: 1, 109: 1, 114: 1, 119: 1 (of 39781)
  - the CF-End to the access point's next frame, where that is the first seen: 77: 129, 78: 6768, 87: 3531, 95: 221, 96: 3369, 104: 192, 105: 2471, 113: 145, 114: 2120, 123: 1119, 132: 836, 141: 409 (of 22451)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 124: 1102, 131: 37856, 132: 5766, 138: 2821, 139: 1375, 145: 1643, 146: 1901, 160: 2827, 167: 1321, 174: 894, 175: 469, 189: 513 (of 60174)
  - the CF-End to a computer's Block Ack, nothing seen between them: 131: 3017, 132: 1665, 134: 58, 138: 88, 139: 86, 145: 39, 146: 83, 160: 41, 167: 53, 168: 39, 174: 44, 175: 42 (of 5464)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them: 120: 14, 127: 1617, 128: 9555, 129: 1729, 130: 1834, 131: 597, 132: 22, 133: 324, 134: 139, 135: 12, 137: 169, 138: 70 (of 16177)
  - the CF-End to a robot's Block Ack, nothing seen between them: 128: 84, 129: 60, 130: 83, 131: 104, 137: 52, 138: 93, 145: 49, 146: 88, 169: 163, 170: 347, 171: 86, 172: 79 (of 1570)
  - the access point's CTS to itself to a device's ACK, only its data frame between them:  (of 0)
  - the CF-End to a device's ACK, nothing seen between them:  (of 0)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 79, 10%: 79, 25%: 96, 50%: 115, 75%: 133, 90%: 143 (11420)
  - the CF-End to the second try, the first not seen: 5%: 115, 10%: 123, 25%: 143, 50%: 179, 75%: 224, 90%: 251 (926)

## 2. What the access point did at each CF-End inside a reservation, and the computers' answers after it

Waited: its next frame came 66-145 us after the CF-End, the first frame seen. Hidden exchange: the first frame seen was a device's Block Ack or ACK 118-200 us after it. Hidden first try: its first frame seen, within 300 us, was an RTS to a computer at the retries' rate; to it: the answers of that computer. Hidden try to a robot: its first frame seen came later than its backoff before a first try can last, up to 400 us, and was a robot's sent again, no earlier try of it seen. Late first try: as late, a robot's sent for the first time. Late: as late, another frame (after a hidden exchange that failed, or with nothing to send until then). Idle: later still, or none. Answered: its first RTS to each computer in the rest of the reservation (how many).

| Setting | At the CF-End | CF-Ends | per minute | Share | opi14 | opi20 | opi21 | All |
|---|---|---|---|---|---|---|---|---|
| ef-quiet | waited | 22,402 | 2233 | 41.1% | 98.2% (7,045) | 99.7% (7,746) | 99.7% (7,353) | 99.2% (22,144) |
| ef-quiet | hidden exchange | 7,026 | 700 | 12.9% | 4.2% (1,536) | 11.1% (2,089) | 28.3% (1,572) | 14.3% (5,197) |
| ef-quiet | hidden first try | 926 | 92 | 1.7% | 19.8% (641) | 43.2% (417) | 77.0% (187) | 36.2% (1,245) |
| ef-quiet | hidden try to a robot | 5,511 | 549 | 10.1% | 4.6% (2,380) | 11.3% (1,363) | 20.9% (597) | 9.0% (4,340) |
| ef-quiet | late first try | 716 | 71 | 1.3% | 68.4% (209) | 77.7% (188) | 88.8% (134) | 76.8% (531) |
| ef-quiet | late | 4,267 | 425 | 7.8% | 31.3% (1,254) | 46.5% (1,314) | 30.8% (1,647) | 35.8% (4,215) |
| ef-quiet | idle | 12,298 | 1226 | 22.5% | 67.3% (1,232) | 84.4% (1,083) | 89.1% (845) | 79.0% (3,160) |
| ef-quiet | hidden first try, to it | 926 | 92 | 1.7% | 17.4% (622) | 7.8% (257) | 8.5% (47) | 14.3% (926) |
| ef-quiet | in a chain | 1,353 | 135 | 2.5% | 89.6% (1,064) | 96.3% (807) | 98.9% (829) | 94.4% (2,700) |
| ef-quiet | unclear | 58 | 6 | 0.1% | 27.3% (22) | 63.6% (11) | 70.0% (10) | 46.5% (43) |

The same answers by what the computer could overhear since the CF-End: no RTS to another computer (first asked), only answered ones, or one left unanswered; apart from these, the RTS sent in time that another station's answer to the access point had just reserved (its Duration), which sets the computer's NAV anew.

| Setting | At the CF-End | first asked | after others' answered RTS | after another's unanswered RTS | in time another's answer reserved | first asked: opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|---|---|
| ef-quiet | waited | 98.9% (13,621) | 99.6% (8,415) | 97.1% (105) | 100.0% (3) | 98.1% (6,651) | 99.7% (4,455) | 99.6% (2,515) |
| ef-quiet | hidden exchange | 0.6% (4,480) | – | 99.9% (717) | – | 0.7% (1,481) | 0.7% (1,869) | 0.3% (1,130) |
| ef-quiet | hidden first try | 14.3% (926) | 100.0% (145) | 100.0% (174) | – | 17.4% (622) | 7.8% (257) | 8.5% (47) |
| ef-quiet | hidden try to a robot | 3.7% (4,096) | 94.4% (108) | 100.0% (136) | – | 4.1% (2,366) | 3.2% (1,246) | 2.9% (484) |
| ef-quiet | late first try | 64.9% (350) | 100.0% (170) | 100.0% (11) | – | 67.8% (205) | 61.8% (110) | 57.1% (35) |
| ef-quiet | late | 19.8% (3,361) | 98.6% (491) | 99.7% (360) | 33.3% (3) | 26.9% (1,178) | 24.7% (929) | 9.6% (1,254) |
| ef-quiet | idle | 66.0% (1,816) | 96.8% (1,276) | 95.3% (64) | 25.0% (4) | 66.3% (1,165) | 66.9% (468) | 62.3% (183) |

## 3. The tries seen in the chains that a BAR of the commands' TID ended, by the rate of the first one seen

| Setting | First seen at | Chains | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Others |
|---|---|---|---|---|---|---|---|---|---|---|
| ef-quiet | 24 Mbit/s | 9293 | 3 | 10 | 63 | 456 | 8739 | 0 | 0 | 22 |
| ef-quiet | 6 Mbit/s | 894 | 3 | 5 | 43 | 836 | 0 | 0 | 0 | 7 |

## 4. The same chains by what the access point did at the last CF-End before their first try (3 ms)

- ef-quiet: 10187 chains; hidden exchange: 3595 (35%), hidden try to a robot: 2978 (29%), late: 2183 (21%), hidden first try: 719 (7%), idle: 518 (5%), no CF-End in the 3 ms before: 92 (1%), late first try: 70 (1%), waited: 15 (0%), unclear: 12 (0%), in a chain: 5 (0%)

## 5. The chains whose first RTS stayed unanswered after a CF-End, by the time left in the reservation at that RTS

The share of them that ended in a BAR, not an answer (how many chains), in steps of 100 us of the time left; and, for the chains that did, the time from the first RTS to the BAR and to the last try, and what was left of the reservation at the last try (us). Covered: only the computer asked first after a hidden exchange, first try or try to a robot.

- ef-quiet: 12,636 chains, 76.9% ended in a BAR, after 5%: 1484, 10%: 1528, 25%: 1603, 50%: 1693, 75%: 1798, 90%: 1909 (9715)
  - to the last try: 5%: 958, 10%: 996, 25%: 1068, 50%: 1156, 75%: 1247, 90%: 1344 (9715); left at it: 5%: 459, 10%: 646, 25%: 907, 50%: 1185, 75%: 1373, 90%: 1488 (9715)
  - all, 76.9% (12,636): 500-600: 4.8% (21); 700-800: 0.0% (22); 800-900: 0.0% (32); 900-1000: 0.0% (22); 1000-1100: 5.3% (38); 1100-1200: 32.8% (64); 1200-1300: 42.4% (85); 1300-1400: 66.2% (142); 1400-1500: 65.9% (129); 1500-1600: 68.6% (140); 1600-1700: 75.9% (141); 1700-1800: 74.6% (331); 1800-1900: 75.5% (514); 1900-2000: 69.6% (828); 2000-2100: 67.4% (1,105); 2100-2200: 72.1% (1,028); 2200-2300: 70.6% (1,366); 2300-2400: 85.2% (1,823); 2400-2500: 80.2% (1,107); 2500-2600: 88.2% (3,454); 2600-2700: 82.1% (151)
  - covered, 79.4% (9,070): 1500-1600: 83.3% (36); 1600-1700: 90.2% (82); 1700-1800: 80.4% (245); 1800-1900: 80.5% (420); 1900-2000: 71.0% (715); 2000-2100: 69.2% (918); 2100-2200: 75.2% (831); 2200-2300: 71.1% (1,026); 2300-2400: 85.8% (1,392); 2400-2500: 80.3% (832); 2500-2600: 87.8% (2,464); 2600-2700: 73.1% (26)

## 6. The robots: their frames acknowledged, and those the access point gave up (passed over by a BAR)

The access point sends each of these frames after a CTS to itself. Seen: by the sniffer. An unanswered CTS may have been for another device's frame.

| Setting | Robot | Acknowledged exchanges | the CTS seen | the data frame seen | Frames given up | per minute | a try's data frame seen | BARs | with an unanswered CTS since the last acknowledgement | ms since then, median (10th-90th percentile) | Acknowledged, begun with a CF-End | BARs with only a CF-End in the 2 ms before, not the access point | by chance | The commands' frames seen | of these, sent before | with only a CF-End seen before them |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q0-quiet | esp0 | 29,467 | 92.4% | 0.1% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 164 | 51 (31.1%) | 0.0% |
| q0-quiet | esp2 | 35,981 | 95.4% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 122 | 18 (14.8%) | 0.0% |
| ef-quiet | esp0 | 31,691 | 56.9% | 85.8% | 992 | 98.9 | 46 | 826 | 83 | 17.3 (15.8-19.6) | 1340 | 782 | 34.3 | 29,249 | 9,039 (30.9%) | 95.2% |
| ef-quiet | esp2 | 35,387 | 95.6% | 56.3% | 64 | 6.4 | 0 | 62 | 12 | 17.5 (15.7-19.8) | 438 | 45 | 2.6 | 20,007 | 3,549 (17.7%) | 95.2% |

## 7. Whose exchanges started with a CF-End

Of the exchanges that the access point began with a CTS to itself and a device's Block Ack ended, how many had started with a CF-End, and how many had waited for one, per device; and the first against the second. The access point's backoff does not know the addressee, so where this ratio is far below the other computers', the overlap cost the device the access point's frame too.

| Setting | Exchanges | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|---|
| ef-quiet | started with a CF-End | 3,097 (309/min) | 2,330 (232/min) | 29 (3/min) | 1,156 (115/min) | 414 (41/min) |
| ef-quiet | waited for one | 2,405 (240/min) | 1,713 (171/min) | 885 (88/min) | 8,024 (800/min) | 4,429 (441/min) |
| ef-quiet | ratio | 1.29 | 1.36 | 0.03 | 0.14 | 0.09 |

The median strength at the sniffer (dBm), of the laptop's RTS and of the others' Block Acks:

- ef-quiet: laptop -38, ap -59, opi14 -48, opi20 -62, opi21 -63, esp0 -60, esp2 -55

## 8. Per run

| Run | waited: share; answered | hidden exchange: share; answered | hidden first try: share; answered | hidden try to a robot: share; answered | late first try: share; answered | late: share; answered | idle: share; answered |
|---|---|---|---|---|---|---|---|
| ef-quiet-r1 | 40.2%; 99.9% (2,181) | 13.3%; 13.2% (506) | 2.1%; 42.5% (160) | 11.0%; 6.3% (459) | 1.0%; 50.0% (30) | 7.7%; 30.8% (402) | 22.3%; 51.3% (113) |
| ef-quiet-r10 | 45.6%; 99.9% (2,255) | 12.5%; 14.3% (533) | 1.2%; 29.8% (84) | 12.7%; 8.6% (560) | 1.7%; 64.5% (62) | 7.3%; 30.7% (358) | 15.9%; 54.5% (132) |
| ef-quiet-r2 | 40.2%; 99.7% (2,242) | 13.3%; 12.8% (525) | 1.8%; 45.3% (150) | 10.6%; 6.0% (467) | 1.7%; 51.6% (62) | 7.9%; 25.1% (398) | 20.6%; 66.4% (125) |
| ef-quiet-r3 | 41.1%; 99.7% (2,218) | 14.5%; 15.8% (568) | 2.0%; 35.5% (155) | 11.1%; 9.0% (487) | 1.3%; 83.0% (53) | 6.4%; 32.1% (312) | 21.2%; 54.1% (74) |
| ef-quiet-r4 | 41.1%; 99.7% (2,317) | 14.0%; 14.4% (561) | 1.8%; 39.0% (141) | 9.1%; 8.2% (389) | 0.8%; 78.3% (23) | 8.8%; 21.0% (429) | 22.1%; 60.4% (101) |
| ef-quiet-r5 | 41.9%; 99.8% (2,495) | 12.2%; 21.0% (525) | 1.2%; 43.3% (97) | 9.1%; 9.2% (379) | 1.1%; 93.1% (58) | 7.8%; 33.1% (444) | 24.2%; 50.0% (118) |
| ef-quiet-r6 | 42.6%; 99.7% (2,017) | 14.1%; 14.3% (587) | 1.8%; 23.6% (123) | 12.4%; 8.9% (559) | 1.6%; 88.7% (71) | 6.8%; 33.3% (369) | 18.0%; 81.1% (265) |
| ef-quiet-r7 | 44.6%; 99.8% (1,960) | 16.4%; 10.9% (695) | 2.0%; 23.7% (131) | 11.1%; 7.3% (451) | 1.5%; 69.2% (39) | 7.4%; 26.7% (344) | 14.5%; 44.0% (109) |
| ef-quiet-r8 | 42.8%; 98.9% (2,112) | 13.0%; 14.7% (529) | 1.3%; 34.9% (86) | 10.2%; 8.4% (418) | 1.5%; 85.5% (55) | 8.8%; 33.9% (442) | 20.4%; 75.2% (339) |
| ef-quiet-r9 | 30.1%; 95.2% (2,347) | 4.7%; 7.7% (168) | 1.7%; 40.7% (118) | 3.2%; 32.2% (171) | 0.8%; 87.2% (78) | 9.6%; 66.2% (717) | 47.9%; 90.0% (1,784) |
