# The access point's frames at the laptop's CF-Ends

## 1. Timing (us, start of a frame to start of the next)

A Block Ack takes 32 us at 24 Mbit/s, a CF-End 52 us at 6 Mbit/s, each with 6 us of signal extension; one PIFS is 19 us. So a CF-End one PIFS after the Block Ack starts 57 us after it, and a station that waits one PIFS and k slots after the CF-End starts 77 + 9k us after it.

- ef-quiet
  - the access point's Block Ack to the CF-End: 56: 7, 57: 4090, 58: 7403, 59: 26, 69: 1, 70: 2, 74: 2 (of 11531)
  - the CF-End to the access point's next frame, where that is the first seen: 77: 81, 78: 2148, 87: 1229, 95: 66, 96: 1184, 104: 67, 105: 754, 113: 42, 114: 598, 123: 415, 132: 350, 141: 131 (of 7399)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 124: 733, 131: 11387, 132: 2929, 138: 1100, 139: 770, 145: 464, 146: 690, 153: 491, 160: 418, 167: 371, 174: 167, 182: 173 (of 20619)
  - the CF-End to a computer's Block Ack, nothing seen between them: 124: 13, 130: 15, 131: 869, 132: 438, 133: 27, 134: 29, 138: 70, 139: 27, 145: 31, 146: 46, 153: 14, 167: 25 (of 1707)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them: 119: 9, 127: 2846, 128: 12548, 129: 1670, 130: 485, 131: 88, 134: 5, 135: 2, 136: 3, 137: 35, 138: 7, 165: 5 (of 17712)
  - the CF-End to a robot's Block Ack, nothing seen between them: 117: 1, 120: 1, 127: 46, 128: 225, 129: 79, 130: 35, 131: 20, 137: 1 (of 408)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 79, 10%: 80, 25%: 97, 50%: 115, 75%: 142, 90%: 196 (3690)
  - the CF-End to the second try, the first not seen: 5%: 87, 10%: 105, 25%: 131, 50%: 168, 75%: 213, 90%: 242 (1471)

## 2. What the access point did at each CF-End inside a reservation, and the computers' answers after it

Waited: its next frame came 66-145 us after the CF-End, the first frame seen. Hidden exchange: the first frame seen was a device's Block Ack or ACK 118-200 us after it. Hidden first try: its first frame seen, within 300 us, was an RTS to a computer at the retries' rate; to it: the answers of that computer. Hidden try to a robot: its first frame seen came later than its backoff before a first try can last, up to 400 us, and was a robot's sent again, no earlier try of it seen. Late first try: as late, a robot's sent for the first time. Late: as late, another frame (after a hidden exchange that failed, or with nothing to send until then). Idle: later still, or none. Answered: its first RTS to each computer in the rest of the reservation (how many).

| Setting | At the CF-End | CF-Ends | per minute | Share | opi14 | opi20 | opi21 | All |
|---|---|---|---|---|---|---|---|---|
| ef-quiet | waited | 7,380 | 1472 | 39.5% | 96.4% (4,096) | 99.7% (3,807) | 99.8% (3,715) | 98.6% (11,618) |
| ef-quiet | hidden exchange | 2,107 | 420 | 11.3% | 5.6% (771) | 10.1% (416) | 13.0% (339) | 8.5% (1,526) |
| ef-quiet | hidden first try | 1,471 | 293 | 7.9% | 53.9% (785) | 56.1% (883) | 66.5% (740) | 58.6% (2,408) |
| ef-quiet | hidden try to a robot | 48 | 10 | 0.3% | 3.6% (28) | 0.0% (11) | 0.0% (8) | 2.1% (47) |
| ef-quiet | late first try | 12 | 2 | 0.1% | 71.4% (7) | 100.0% (5) | 100.0% (5) | 88.2% (17) |
| ef-quiet | late | 2,980 | 594 | 16.0% | 41.3% (1,008) | 25.3% (1,362) | 43.5% (918) | 35.2% (3,288) |
| ef-quiet | idle | 3,303 | 659 | 17.7% | 88.3% (188) | 86.2% (189) | 92.0% (174) | 88.7% (551) |
| ef-quiet | hidden first try, to it | 1,471 | 293 | 7.9% | 30.7% (502) | 36.8% (608) | 31.9% (361) | 33.5% (1,471) |
| ef-quiet | in a chain | 1,347 | 269 | 7.2% | 87.8% (992) | 94.0% (885) | 97.0% (948) | 92.8% (2,825) |
| ef-quiet | unclear | 18 | 4 | 0.1% | 100.0% (11) | 26.7% (15) | 80.0% (5) | 61.3% (31) |

The same answers by what the computer could overhear since the CF-End: no RTS to another computer (first asked), only answered ones, or one left unanswered; apart from these, the RTS sent in time that another station's answer to the access point had just reserved (its Duration), which sets the computer's NAV anew.

| Setting | At the CF-End | first asked | after others' answered RTS | after another's unanswered RTS | in time another's answer reserved | first asked: opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|---|---|
| ef-quiet | waited | 98.6% (5,981) | 98.5% (5,550) | 100.0% (78) | 100.0% (9) | 97.2% (2,495) | 99.6% (2,086) | 99.6% (1,400) |
| ef-quiet | hidden exchange | 2.3% (1,424) | 0.0% (3) | 98.0% (98) | 0.0% (1) | 2.2% (741) | 3.1% (385) | 1.7% (298) |
| ef-quiet | hidden first try | 33.5% (1,471) | 97.7% (739) | 98.5% (198) | – | 30.7% (502) | 36.8% (608) | 31.9% (361) |
| ef-quiet | hidden try to a robot | 0.0% (46) | – | 100.0% (1) | – | 0.0% (27) | 0.0% (11) | 0.0% (8) |
| ef-quiet | late first try | 80.0% (10) | 100.0% (7) | – | – | 66.7% (6) | 100.0% (2) | 100.0% (2) |
| ef-quiet | late | 20.5% (2,600) | 88.3% (496) | 98.4% (191) | 0.0% (1) | 30.5% (837) | 13.7% (1,140) | 19.6% (623) |
| ef-quiet | idle | 80.7% (295) | 98.0% (247) | 100.0% (9) | – | 84.5% (116) | 77.0% (113) | 80.3% (66) |

## 3. The tries seen in the chains that a BAR of the commands' TID ended, by the rate of the first one seen

| Setting | First seen at | Chains | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Others |
|---|---|---|---|---|---|---|---|---|---|---|
| ef-quiet | 24 Mbit/s | 2749 | 4 | 17 | 53 | 246 | 2386 | 3 | 3 | 37 |
| ef-quiet | 6 Mbit/s | 1058 | 3 | 18 | 88 | 933 | 1 | 0 | 1 | 14 |

## 4. The same chains by what the access point did at the last CF-End before their first try (3 ms)

- ef-quiet: 3807 chains; late: 1358 (36%), hidden first try: 847 (22%), hidden exchange: 805 (21%), no CF-End in the 3 ms before: 448 (12%), idle: 242 (6%), waited: 37 (1%), in a chain: 33 (1%), hidden try to a robot: 27 (1%), unclear: 10 (0%)

## 5. The chains whose first RTS stayed unanswered after a CF-End, by the time left in the reservation at that RTS

The share of them that ended in a BAR, not an answer (how many chains), in steps of 100 us of the time left; and, for the chains that did, the time from the first RTS to the BAR and to the last try, and what was left of the reservation at the last try (us). Covered: only the computer asked first after a hidden exchange, first try or try to a robot.

- ef-quiet: 4,366 chains, 63.1% ended in a BAR, after 5%: 1429, 10%: 1482, 25%: 1572, 50%: 1682, 75%: 1817, 90%: 2026 (2753)
  - to the last try: 5%: 899, 10%: 951, 25%: 1032, 50%: 1138, 75%: 1257, 90%: 1419 (2753); left at it: 5%: 441, 10%: 655, 25%: 940, 50%: 1181, 75%: 1353, 90%: 1479 (2753)
  - all, 63.1% (4,366): 1300-1400: 43.5% (23); 1400-1500: 65.2% (23); 1500-1600: 56.4% (39); 1600-1700: 64.4% (45); 1700-1800: 58.2% (91); 1800-1900: 68.7% (115); 1900-2000: 64.4% (205); 2000-2100: 62.8% (317); 2100-2200: 59.8% (443); 2200-2300: 55.3% (657); 2300-2400: 67.3% (600); 2400-2500: 56.0% (850); 2500-2600: 78.9% (816); 2600-2700: 66.2% (68)
  - covered, 68.4% (2,238): 1700-1800: 56.0% (25); 1800-1900: 79.5% (39); 1900-2000: 76.0% (96); 2000-2100: 73.3% (172); 2100-2200: 74.0% (246); 2200-2300: 61.3% (364); 2300-2400: 71.7% (357); 2400-2500: 58.8% (485); 2500-2600: 78.3% (382); 2600-2700: 57.7% (26)

## 6. The robots: their frames acknowledged, and those the access point gave up (passed over by a BAR)

The access point sends each of these frames after a CTS to itself. Seen: by the sniffer. An unanswered CTS may have been for another device's frame.

| Setting | Robot | Acknowledged exchanges | the CTS seen | the data frame seen | Frames given up | per minute | a try's data frame seen | BARs | with an unanswered CTS since the last acknowledgement | ms since then, median (10th-90th percentile) | Acknowledged, begun with a CF-End | BARs with only a CF-End in the 2 ms before, not the access point | by chance | The commands' frames seen | of these, sent before | with only a CF-End seen before them |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q0wired-quiet | esp0 | 14,111 | 66.8% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 61 | 6 (9.8%) | 0.0% |
| q0wired-quiet | esp2 | 13,570 | 64.3% | 1.3% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 289 | 33 (11.4%) | 0.0% |
| ef-quiet | esp0 | 13,772 | 66.7% | 0.0% | 1 | 0.2 | 0 | 1 | 0 | 32.6 (32.6-32.6) | 362 | 1 | 0.0 | 0 | – | – |
| ef-quiet | esp2 | 13,821 | 69.2% | 9.1% | 1 | 0.2 | 0 | 1 | 0 | 16.6 (16.6-16.6) | 56 | 1 | 0.0 | 1,633 | 140 (8.6%) | 60.0% |
| efwired-quiet | esp0 | 16,023 | 87.8% | 0.0% | 1 | 0.2 | 0 | 1 | 0 | 32.9 (32.9-32.9) | 0 | 0 | 0.0 | 0 | – | – |
| efwired-quiet | esp2 | 15,652 | 85.3% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 0 | – | – |
| q0-quiet | esp0 | 14,268 | 66.1% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 60 | 3 (5.0%) | 0.0% |
| q0-quiet | esp2 | 13,924 | 66.4% | 6.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 1,158 | 93 (8.0%) | 0.0% |

## 7. Whose exchanges started with a CF-End

Of the exchanges that the access point began with a CTS to itself and a device's Block Ack ended, how many had started with a CF-End, and how many had waited for one, per device; and the first against the second. The access point's backoff does not know the addressee, so where this ratio is far below the other computers', the overlap cost the device the access point's frame too.

| Setting | Exchanges | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|---|
| ef-quiet | started with a CF-End | 946 (189/min) | 128 (26/min) | 626 (125/min) | 351 (70/min) | 56 (11/min) |
| ef-quiet | waited for one | 835 (167/min) | 915 (183/min) | 720 (144/min) | 599 (119/min) | 614 (122/min) |
| ef-quiet | ratio | 1.13 | 0.14 | 0.87 | 0.59 | 0.09 |

The median strength at the sniffer (dBm), of the laptop's RTS and of the others' Block Acks:

- ef-quiet: laptop -29, ap -56, opi14 -61, opi20 -63, opi21 -60, esp0 -58, esp2 -61

## 8. Per run

| Run | waited: share; answered | hidden exchange: share; answered | hidden first try: share; answered | hidden try to a robot: share; answered | late first try: share; answered | late: share; answered | idle: share; answered |
|---|---|---|---|---|---|---|---|
| ef-quiet-r1 | 40.4%; 98.8% (2,415) | 11.7%; 9.7% (300) | 7.4%; 62.2% (444) | 0.0%; – | 0.0%; – | 16.5%; 34.5% (652) | 17.6%; 86.8% (91) |
| ef-quiet-r2 | 37.6%; 98.4% (2,163) | 12.1%; 9.6% (345) | 7.7%; 61.8% (500) | 0.0%; – | 0.0%; – | 17.3%; 30.8% (711) | 16.2%; 88.2% (85) |
| ef-quiet-r3 | 39.0%; 98.7% (2,275) | 11.6%; 6.2% (308) | 8.0%; 58.1% (492) | 1.0%; 2.5% (40) | 0.2%; 84.6% (13) | 15.2%; 30.2% (625) | 17.0%; 87.8% (98) |
| ef-quiet-r4 | 39.9%; 98.4% (2,316) | 10.5%; 6.9% (291) | 8.1%; 58.4% (486) | 0.2%; 0.0% (7) | 0.1%; 100.0% (4) | 15.4%; 38.2% (636) | 18.8%; 87.4% (143) |
| ef-quiet-r5 | 40.9%; 98.5% (2,449) | 10.5%; 9.9% (282) | 8.2%; 52.5% (486) | 0.0%; – | 0.0%; – | 15.5%; 42.6% (664) | 19.0%; 92.5% (134) |
