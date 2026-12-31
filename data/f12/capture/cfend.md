# The access point's frames at the laptop's CF-Ends

## 1. Timing (us, start of a frame to start of the next)

A Block Ack takes 32 us at 24 Mbit/s, a CF-End 52 us at 6 Mbit/s, each with 6 us of signal extension; one PIFS is 19 us. So a CF-End one PIFS after the Block Ack starts 57 us after it, and a station that waits one PIFS and k slots after the CF-End starts 77 + 9k us after it.

- ef-quiet
  - the access point's Block Ack to the CF-End: 56: 29, 57: 5410, 58: 7097, 59: 46, 69: 3, 70: 8, 76: 1, 102: 1, 103: 1, 108: 1, 111: 2, 118: 1 (of 12600)
  - the CF-End to the access point's next frame, where that is the first seen: 78: 1342, 87: 1019, 95: 110, 96: 1377, 104: 85, 105: 963, 113: 89, 114: 648, 122: 98, 123: 602, 132: 509, 141: 200 (of 7770)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 117: 140, 124: 265, 131: 7806, 132: 3428, 134: 162, 135: 161, 138: 478, 139: 459, 145: 223, 146: 523, 160: 315, 167: 138 (of 14894)
  - the CF-End to a computer's Block Ack, nothing seen between them: 131: 285, 132: 185, 134: 11, 135: 14, 138: 9, 139: 18, 145: 8, 146: 16, 151: 5, 160: 5, 167: 7, 168: 8 (of 602)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them: 127: 2599, 128: 13637, 129: 2284, 130: 2842, 131: 922, 132: 53, 133: 612, 134: 196, 137: 144, 138: 57, 157: 40, 166: 49 (of 23653)
  - the CF-End to a robot's Block Ack, nothing seen between them: 127: 10, 128: 72, 129: 29, 130: 61, 131: 53, 132: 15, 133: 23, 134: 12, 137: 14, 138: 15, 145: 9, 146: 12 (of 350)
  - the access point's CTS to itself to a device's ACK, only its data frame between them:  (of 0)
  - the CF-End to a device's ACK, nothing seen between them:  (of 0)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 79, 10%: 88, 25%: 98, 50%: 124, 75%: 160, 90%: 276 (3485)
  - the CF-End to the second try, the first not seen: 5%: 116, 10%: 125, 25%: 152, 50%: 192, 75%: 240, 90%: 255 (322)
- ef-nagle-quiet
  - the access point's Block Ack to the CF-End: 56: 6, 57: 3179, 58: 5060, 59: 28, 69: 73, 70: 61, 106: 1, 116: 1 (of 8409)
  - the CF-End to the access point's next frame, where that is the first seen: 78: 931, 87: 734, 95: 74, 96: 999, 104: 59, 105: 605, 113: 64, 114: 372, 122: 44, 123: 329, 132: 279, 141: 114 (of 5063)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 117: 137, 124: 251, 131: 4953, 132: 2185, 134: 97, 135: 105, 138: 256, 139: 275, 145: 84, 146: 239, 160: 154, 167: 63 (of 9162)
  - the CF-End to a computer's Block Ack, nothing seen between them: 131: 149, 132: 110, 133: 6, 134: 10, 135: 13, 136: 5, 138: 10, 139: 21, 146: 5, 147: 4, 160: 6, 167: 5 (of 367)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them: 120: 13, 127: 1794, 128: 8806, 129: 1260, 130: 362, 131: 86, 133: 96, 134: 37, 137: 44, 138: 16, 165: 27, 166: 13 (of 12665)
  - the CF-End to a robot's Block Ack, nothing seen between them: 127: 3, 128: 24, 129: 11, 130: 7, 131: 3, 135: 1, 136: 1 (of 50)
  - the access point's CTS to itself to a device's ACK, only its data frame between them:  (of 0)
  - the CF-End to a device's ACK, nothing seen between them:  (of 0)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 79, 10%: 88, 25%: 106, 50%: 134, 75%: 214, 90%: 311 (1593)
  - the CF-End to the second try, the first not seen: 5%: 95, 10%: 105, 25%: 132, 50%: 168, 75%: 216, 90%: 251 (705)

## 2. What the access point did at each CF-End inside a reservation, and the computers' answers after it

Waited: its next frame came 66-145 us after the CF-End, the first frame seen. Hidden exchange: the first frame seen was a device's Block Ack or ACK 118-200 us after it. Hidden first try: its first frame seen, within 300 us, was an RTS to a computer at the retries' rate; to it: the answers of that computer. Hidden try to a robot: its first frame seen came later than its backoff before a first try can last, up to 400 us, and was a robot's sent again, no earlier try of it seen. Late first try: as late, a robot's sent for the first time. Late: as late, another frame (after a hidden exchange that failed, or with nothing to send until then). Idle: later still, or none. Answered: its first RTS to each computer in the rest of the reservation (how many).

| Setting | At the CF-End | CF-Ends | per minute | Share | opi14 | opi20 | opi21 | All |
|---|---|---|---|---|---|---|---|---|
| ef-quiet | waited | 7,661 | 1528 | 33.4% | 97.9% (4,410) | 96.9% (4,669) | 97.8% (4,575) | 97.5% (13,654) |
| ef-quiet | hidden exchange | 952 | 190 | 4.2% | 3.5% (287) | 9.0% (233) | 16.6% (145) | 8.3% (665) |
| ef-quiet | hidden first try | 322 | 64 | 1.4% | 12.6% (222) | 31.9% (135) | 81.6% (49) | 27.3% (406) |
| ef-quiet | hidden try to a robot | 1,059 | 211 | 4.6% | 16.0% (543) | 25.4% (351) | 46.5% (185) | 24.3% (1,079) |
| ef-quiet | late first try | 257 | 51 | 1.1% | 93.3% (179) | 88.5% (182) | 95.9% (148) | 92.3% (509) |
| ef-quiet | late | 4,280 | 854 | 18.7% | 79.3% (2,743) | 75.7% (2,699) | 82.6% (2,466) | 79.1% (7,908) |
| ef-quiet | idle | 8,128 | 1621 | 35.5% | 92.2% (2,482) | 87.4% (2,398) | 92.5% (2,179) | 90.7% (7,059) |
| ef-quiet | hidden first try, to it | 322 | 64 | 1.4% | 10.6% (217) | 5.3% (95) | 20.0% (10) | 9.3% (322) |
| ef-quiet | in a chain | 243 | 48 | 1.1% | 89.1% (174) | 94.8% (194) | 95.7% (188) | 93.3% (556) |
| ef-quiet | unclear | 6 | 1 | 0.0% | 100.0% (2) | 100.0% (2) | 100.0% (2) | 100.0% (6) |
| ef-nagle-quiet | waited | 4,994 | 997 | 29.3% | 97.4% (3,605) | 96.0% (3,516) | 97.6% (3,248) | 97.0% (10,369) |
| ef-nagle-quiet | hidden exchange | 416 | 83 | 2.4% | 7.1% (98) | 6.8% (118) | 9.9% (71) | 7.7% (287) |
| ef-nagle-quiet | hidden first try | 705 | 141 | 4.1% | 52.1% (420) | 54.4% (436) | 70.4% (328) | 58.0% (1,184) |
| ef-nagle-quiet | hidden try to a robot | 23 | 5 | 0.1% | 23.1% (13) | 50.0% (6) | 50.0% (8) | 37.0% (27) |
| ef-nagle-quiet | late first try | 6 | 1 | 0.0% | 83.3% (6) | 80.0% (5) | 100.0% (2) | 84.6% (13) |
| ef-nagle-quiet | late | 2,732 | 545 | 16.0% | 85.7% (1,921) | 79.6% (1,873) | 82.5% (1,749) | 82.6% (5,543) |
| ef-nagle-quiet | idle | 7,822 | 1561 | 45.9% | 93.1% (1,721) | 87.9% (1,700) | 91.1% (1,537) | 90.7% (4,958) |
| ef-nagle-quiet | hidden first try, to it | 705 | 141 | 4.1% | 24.7% (263) | 34.1% (296) | 40.4% (146) | 31.9% (705) |
| ef-nagle-quiet | in a chain | 304 | 61 | 1.8% | 91.6% (225) | 91.9% (247) | 91.5% (236) | 91.7% (708) |
| ef-nagle-quiet | unclear | 28 | 6 | 0.2% | 89.5% (19) | 50.0% (18) | 57.1% (14) | 66.7% (51) |

The same answers by what the computer could overhear since the CF-End: no RTS to another computer (first asked), only answered ones, or one left unanswered; apart from these, the RTS sent in time that another station's answer to the access point had just reserved (its Duration), which sets the computer's NAV anew.

| Setting | At the CF-End | first asked | after others' answered RTS | after another's unanswered RTS | in time another's answer reserved | first asked: opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|---|---|
| ef-quiet | waited | 98.0% (6,424) | 97.2% (7,025) | 94.4% (198) | 85.7% (7) | 98.0% (3,942) | 98.0% (1,884) | 97.8% (598) |
| ef-quiet | hidden exchange | 0.7% (611) | 0.0% (3) | 100.0% (51) | – | 1.1% (280) | 0.5% (212) | 0.0% (119) |
| ef-quiet | hidden first try | 9.3% (322) | 94.7% (38) | 97.8% (46) | – | 10.6% (217) | 5.3% (95) | 20.0% (10) |
| ef-quiet | hidden try to a robot | 12.3% (908) | 86.0% (143) | 96.4% (28) | – | 14.4% (533) | 10.4% (280) | 6.3% (95) |
| ef-quiet | late first try | 88.3% (214) | 94.9% (277) | 100.0% (18) | – | 92.4% (158) | 77.6% (49) | 71.4% (7) |
| ef-quiet | late | 65.6% (3,923) | 92.1% (3,663) | 95.6% (320) | 50.0% (2) | 76.9% (2,453) | 53.4% (1,070) | 29.5% (400) |
| ef-quiet | idle | 89.3% (3,151) | 91.7% (3,650) | 95.0% (239) | 68.4% (19) | 91.6% (2,201) | 83.7% (774) | 84.7% (176) |
| ef-nagle-quiet | waited | 97.4% (4,391) | 96.7% (5,810) | 94.0% (168) | – | 96.7% (1,975) | 97.7% (1,509) | 98.5% (907) |
| ef-nagle-quiet | hidden exchange | 1.1% (267) | – | 95.0% (20) | – | 1.1% (92) | 0.9% (110) | 1.5% (65) |
| ef-nagle-quiet | hidden first try | 31.9% (705) | 96.4% (387) | 96.7% (92) | – | 24.7% (263) | 34.1% (296) | 40.4% (146) |
| ef-nagle-quiet | hidden try to a robot | 19.0% (21) | 100.0% (6) | – | – | 16.7% (12) | 0.0% (3) | 33.3% (6) |
| ef-nagle-quiet | late first try | 83.3% (6) | 100.0% (5) | 50.0% (2) | – | 80.0% (5) | 100.0% (1) | – |
| ef-nagle-quiet | late | 72.6% (2,541) | 90.8% (2,743) | 95.0% (258) | 100.0% (1) | 77.5% (1,108) | 70.2% (851) | 66.7% (582) |
| ef-nagle-quiet | idle | 88.7% (2,188) | 92.2% (2,611) | 94.7% (152) | 57.1% (7) | 89.7% (1,001) | 87.8% (722) | 88.0% (465) |

## 3. The tries seen in the chains that a BAR of the commands' TID ended, by the rate of the first one seen

| Setting | First seen at | Chains | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Others |
|---|---|---|---|---|---|---|---|---|---|---|
| ef-quiet | 24 Mbit/s | 2093 | 0 | 5 | 17 | 126 | 1940 | 0 | 0 | 5 |
| ef-quiet | 6 Mbit/s | 288 | 0 | 2 | 16 | 268 | 0 | 0 | 1 | 1 |
| ef-nagle-quiet | 24 Mbit/s | 769 | 0 | 6 | 11 | 70 | 670 | 0 | 1 | 11 |
| ef-nagle-quiet | 6 Mbit/s | 464 | 2 | 3 | 34 | 416 | 0 | 1 | 0 | 8 |

## 4. The same chains by what the access point did at the last CF-End before their first try (3 ms)

- ef-quiet: 2381 chains; late: 856 (36%), hidden try to a robot: 571 (24%), hidden exchange: 425 (18%), hidden first try: 236 (10%), no CF-End in the 3 ms before: 155 (7%), idle: 116 (5%), late first try: 12 (1%), waited: 9 (0%), in a chain: 1 (0%)
- ef-nagle-quiet: 1233 chains; hidden first try: 360 (29%), late: 357 (29%), no CF-End in the 3 ms before: 204 (17%), hidden exchange: 143 (12%), idle: 137 (11%), waited: 14 (1%), hidden try to a robot: 7 (1%), unclear: 6 (0%), in a chain: 5 (0%)

## 5. The chains whose first RTS stayed unanswered after a CF-End, by the time left in the reservation at that RTS

The share of them that ended in a BAR, not an answer (how many chains), in steps of 100 us of the time left; and, for the chains that did, the time from the first RTS to the BAR and to the last try, and what was left of the reservation at the last try (us). Covered: only the computer asked first after a hidden exchange, first try or try to a robot.

- ef-quiet: 4,155 chains, 51.0% ended in a BAR, after 5%: 1466, 10%: 1518, 25%: 1606, 50%: 1708, 75%: 1832, 90%: 2067 (2119)
  - to the last try: 5%: 949, 10%: 994, 25%: 1072, 50%: 1165, 75%: 1273, 90%: 1440 (2119); left at it: 5%: 345, 10%: 563, 25%: 784, 50%: 1014, 75%: 1231, 90%: 1384 (2119)
  - all, 51.0% (4,155): 200-300: 0.0% (21); 300-400: 4.5% (22); 400-500: 3.4% (29); 500-600: 0.0% (28); 600-700: 0.0% (34); 700-800: 0.0% (31); 800-900: 0.0% (27); 900-1000: 2.1% (48); 1000-1100: 5.9% (51); 1100-1200: 0.0% (51); 1200-1300: 5.6% (72); 1300-1400: 9.1% (77); 1400-1500: 9.3% (97); 1500-1600: 6.6% (122); 1600-1700: 20.1% (139); 1700-1800: 34.6% (179); 1800-1900: 45.7% (291); 1900-2000: 57.0% (384); 2000-2100: 59.3% (482); 2100-2200: 64.4% (438); 2200-2300: 67.2% (469); 2300-2400: 71.6% (366); 2400-2500: 73.2% (284); 2500-2600: 76.5% (375)
  - covered, 74.5% (1,642): 1600-1700: 68.2% (22); 1700-1800: 83.7% (43); 1800-1900: 73.7% (114); 1900-2000: 77.1% (175); 2000-2100: 69.2% (253); 2100-2200: 74.5% (231); 2200-2300: 73.5% (264); 2300-2400: 78.8% (198); 2400-2500: 76.8% (181); 2500-2600: 79.7% (133)
- ef-nagle-quiet: 2,188 chains, 37.4% ended in a BAR, after 5%: 1428, 10%: 1475, 25%: 1570, 50%: 1696, 75%: 1904, 90%: 2299 (818)
  - to the last try: 5%: 897, 10%: 959, 25%: 1032, 50%: 1153, 75%: 1300, 90%: 1612 (818); left at it: 5%: 221, 10%: 434, 25%: 738, 50%: 1022, 75%: 1246, 90%: 1409 (818)
  - all, 37.4% (2,188): 400-500: 0.0% (23); 600-700: 3.6% (28); 700-800: 0.0% (30); 800-900: 0.0% (22); 900-1000: 0.0% (33); 1000-1100: 1.9% (53); 1100-1200: 7.1% (42); 1200-1300: 7.8% (51); 1300-1400: 13.3% (60); 1400-1500: 7.5% (67); 1500-1600: 12.5% (56); 1600-1700: 19.3% (88); 1700-1800: 26.4% (110); 1800-1900: 36.4% (132); 1900-2000: 41.8% (184); 2000-2100: 49.0% (200); 2100-2200: 51.2% (201); 2200-2300: 48.8% (201); 2300-2400: 56.1% (157); 2400-2500: 60.3% (184); 2500-2600: 63.9% (180)
  - covered, 68.6% (685): 1800-1900: 75.8% (33); 1900-2000: 78.0% (50); 2000-2100: 77.8% (81); 2100-2200: 70.8% (113); 2200-2300: 64.7% (102); 2300-2400: 66.7% (81); 2400-2500: 63.3% (98); 2500-2600: 68.9% (90)

## 6. The robots: their frames acknowledged, and those the access point gave up (passed over by a BAR)

The access point sends each of these frames after a CTS to itself. Seen: by the sniffer. An unanswered CTS may have been for another device's frame.

| Setting | Robot | Acknowledged exchanges | the CTS seen | the data frame seen | Frames given up | per minute | a try's data frame seen | BARs | with an unanswered CTS since the last acknowledgement | ms since then, median (10th-90th percentile) | Acknowledged, begun with a CF-End | BARs with only a CF-End in the 2 ms before, not the access point | by chance | The commands' frames seen | of these, sent before | with only a CF-End seen before them |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ef-quiet | esp0 | 16,401 | 91.8% | 40.2% | 303 | 60.4 | 1 | 287 | 70 | 17.5 (15.4-21.1) | 346 | 223 | 14.5 | 6,706 | 1,931 (28.8%) | 92.4% |
| ef-quiet | esp2 | 17,337 | 97.8% | 11.1% | 127 | 25.3 | 1 | 118 | 24 | 17.7 (14.8-21.5) | 36 | 88 | 6.0 | 1,947 | 357 (18.3%) | 85.7% |
| q0-quiet | esp0 | 17,365 | 94.8% | 0.0% | 65 | 13.0 | 1 | 61 | 16 | 20.2 (12.8-28.3) | 0 | 0 | 0.0 | 59 | 19 (32.2%) | 0.0% |
| q0-quiet | esp2 | 17,375 | 96.1% | 0.9% | 118 | 23.5 | 2 | 115 | 15 | 20.5 (14.2-26.7) | 0 | 0 | 0.0 | 215 | 28 (13.0%) | 0.0% |
| q0-nagle-quiet | esp0 | 11,836 | 47.5% | 1.0% | 47 | 9.4 | 0 | 47 | 9 | 18.4 (7.4-28.9) | 0 | 0 | 0.0 | 215 | 29 (13.5%) | 0.0% |
| q0-nagle-quiet | esp2 | 11,546 | 47.6% | 2.2% | 48 | 9.6 | 0 | 48 | 13 | 21.6 (12.1-39.2) | 0 | 0 | 0.0 | 410 | 49 (12.0%) | 0.0% |
| ef-nagle-quiet | esp0 | 12,047 | 55.9% | 2.7% | 28 | 5.6 | 0 | 27 | 5 | 18.4 (13.1-35.5) | 40 | 18 | 1.1 | 396 | 64 (16.2%) | 85.9% |
| ef-nagle-quiet | esp2 | 11,441 | 55.6% | 2.0% | 15 | 3.0 | 0 | 15 | 5 | 8.6 (2.9-25.6) | 13 | 9 | 0.6 | 301 | 12 (4.0%) | 41.7% |

## 7. Whose exchanges started with a CF-End

Of the exchanges that the access point began with a CTS to itself and a device's Block Ack ended, how many had started with a CF-End, and how many had waited for one, per device; and the first against the second. The access point's backoff does not know the addressee, so where this ratio is far below the other computers', the overlap cost the device the access point's frame too.

| Setting | Exchanges | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|---|
| ef-quiet | started with a CF-End | 437 (87/min) | 119 (24/min) | 46 (9/min) | 315 (63/min) | 35 (7/min) |
| ef-quiet | waited for one | 433 (86/min) | 292 (58/min) | 153 (31/min) | 3,204 (639/min) | 1,633 (326/min) |
| ef-quiet | ratio | 1.01 | 0.41 | 0.30 | 0.10 | 0.02 |
| ef-nagle-quiet | started with a CF-End | 240 (48/min) | 96 (19/min) | 30 (6/min) | 38 (8/min) | 12 (2/min) |
| ef-nagle-quiet | waited for one | 349 (70/min) | 334 (67/min) | 263 (52/min) | 462 (92/min) | 294 (59/min) |
| ef-nagle-quiet | ratio | 0.69 | 0.29 | 0.11 | 0.08 | 0.04 |

The median strength at the sniffer (dBm), of the laptop's RTS and of the others' Block Acks:

- ef-quiet: laptop -26, ap -58, opi14 -62, opi20 -64, opi21 -59, esp0 -64, esp2 -54
- ef-nagle-quiet: laptop -26, ap -58, opi14 -62, opi20 -64, opi21 -59, esp0 -64, esp2 -54

## 8. Per run

| Run | waited: share; answered | hidden exchange: share; answered | hidden first try: share; answered | hidden try to a robot: share; answered | late first try: share; answered | late: share; answered | idle: share; answered |
|---|---|---|---|---|---|---|---|
| ef-nagle-quiet-r1 | 30.5%; 97.8% (2,103) | 3.4%; 9.9% (71) | 4.4%; 58.7% (254) | 0.0%; – | 0.0%; – | 13.9%; 83.9% (929) | 46.2%; 93.3% (951) |
| ef-nagle-quiet-r2 | 29.4%; 95.6% (2,069) | 2.3%; 3.1% (64) | 4.1%; 55.0% (240) | 0.5%; 35.0% (20) | 0.1%; 80.0% (10) | 20.7%; 79.5% (1,457) | 40.7%; 85.2% (656) |
| ef-nagle-quiet-r3 | 25.1%; 97.0% (1,901) | 2.4%; 13.1% (61) | 3.3%; 63.8% (218) | 0.0%; – | 0.0%; 100.0% (2) | 14.3%; 86.8% (1,127) | 53.2%; 92.2% (1,223) |
| ef-nagle-quiet-r4 | 36.1%; 97.5% (2,465) | 3.3%; 5.2% (77) | 5.4%; 57.8% (289) | 0.1%; 50.0% (6) | 0.0%; 100.0% (1) | 12.7%; 74.0% (743) | 39.5%; 88.9% (828) |
| ef-nagle-quiet-r5 | 26.0%; 96.9% (1,831) | 0.7%; 7.1% (14) | 3.5%; 54.6% (183) | 0.0%; 0.0% (1) | 0.0%; – | 18.6%; 86.6% (1,287) | 49.8%; 91.4% (1,300) |
| ef-quiet-r1 | 28.9%; 97.1% (2,552) | 3.4%; 8.0% (113) | 1.0%; 40.0% (65) | 1.6%; 26.9% (78) | 0.2%; 83.3% (12) | 21.8%; 81.7% (2,008) | 42.0%; 90.7% (1,597) |
| ef-quiet-r2 | 40.0%; 98.0% (3,218) | 4.8%; 6.6% (152) | 2.2%; 28.8% (125) | 6.3%; 23.1% (295) | 1.8%; 92.1% (152) | 15.3%; 69.6% (1,057) | 28.5%; 89.5% (1,365) |
| ef-quiet-r3 | 32.1%; 98.1% (2,621) | 4.4%; 8.4% (131) | 1.1%; 10.7% (56) | 6.0%; 26.3% (281) | 1.8%; 95.3% (170) | 18.5%; 84.1% (1,720) | 35.0%; 92.7% (1,278) |
| ef-quiet-r4 | 39.1%; 97.2% (2,893) | 5.1%; 8.9% (169) | 1.7%; 25.7% (101) | 6.8%; 22.9% (314) | 1.2%; 88.2% (110) | 16.8%; 70.7% (1,269) | 27.9%; 85.0% (1,037) |
| ef-quiet-r5 | 27.2%; 97.1% (2,370) | 3.1%; 10.0% (100) | 1.0%; 28.8% (59) | 2.4%; 24.3% (111) | 0.7%; 93.8% (65) | 21.0%; 82.8% (1,854) | 43.9%; 93.5% (1,782) |
