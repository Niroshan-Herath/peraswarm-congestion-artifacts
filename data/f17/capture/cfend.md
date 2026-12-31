# The access point's frames at the laptop's CF-Ends

## 1. Timing (us, start of a frame to start of the next)

A Block Ack takes 32 us at 24 Mbit/s, a CF-End 52 us at 6 Mbit/s, each with 6 us of signal extension; one PIFS is 19 us. So a CF-End one PIFS after the Block Ack starts 57 us after it, and a station that waits one PIFS and k slots after the CF-End starts 77 + 9k us after it.

- ef-quiet
  - the access point's Block Ack to the CF-End: 56: 278, 57: 21237, 58: 18394, 59: 22, 69: 2, 72: 2, 74: 2, 75: 2, 76: 2, 103: 3, 106: 1, 108: 2 (of 39949)
  - the CF-End to the access point's next frame, where that is the first seen: 78: 7377, 79: 153, 87: 3617, 95: 223, 96: 3751, 104: 221, 105: 2625, 114: 2413, 123: 1323, 131: 146, 132: 972, 141: 545 (of 24599)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 124: 1145, 131: 34807, 132: 8985, 138: 2512, 139: 1780, 145: 1407, 146: 2383, 160: 3321, 167: 1507, 174: 981, 175: 639, 189: 615 (of 61925)
  - the CF-End to a computer's Block Ack, nothing seen between them: 131: 2942, 132: 2129, 133: 50, 134: 62, 138: 91, 139: 126, 145: 39, 146: 130, 160: 51, 167: 54, 168: 38, 175: 50 (of 5989)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them: 119: 8, 127: 1330, 128: 8185, 129: 1436, 130: 2132, 131: 773, 132: 23, 133: 292, 134: 138, 137: 147, 138: 51, 157: 8 (of 14595)
  - the CF-End to a robot's Block Ack, nothing seen between them: 128: 62, 129: 52, 130: 76, 131: 100, 133: 39, 138: 50, 145: 34, 146: 92, 169: 137, 170: 285, 171: 73, 172: 107 (of 1364)
  - the access point's CTS to itself to a device's ACK, only its data frame between them:  (of 0)
  - the CF-End to a device's ACK, nothing seen between them:  (of 0)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 79, 10%: 79, 25%: 96, 50%: 114, 75%: 133, 90%: 142 (12217)
  - the CF-End to the second try, the first not seen: 5%: 115, 10%: 123, 25%: 142, 50%: 179, 75%: 224, 90%: 251 (943)
- ef-bulk
  - the access point's Block Ack to the CF-End: 56: 25, 57: 12752, 58: 19206, 59: 22, 69: 86, 70: 74, 73: 3, 76: 1, 106: 2, 108: 1, 109: 2, 117: 1 (of 32180)
  - the CF-End to the access point's next frame, where that is the first seen: 78: 1394, 87: 571, 95: 54, 96: 1583, 104: 42, 105: 1293, 113: 40, 114: 961, 123: 705, 132: 491, 141: 284, 149: 36 (of 7783)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 124: 602, 131: 26520, 132: 6708, 134: 83, 138: 332, 139: 225, 145: 116, 146: 187, 153: 81, 160: 174, 167: 84, 175: 92 (of 35751)
  - the CF-End to a computer's Block Ack, nothing seen between them: 117: 2, 130: 3, 131: 243, 132: 66, 134: 3, 138: 9, 139: 5, 145: 3, 146: 2, 160: 5, 167: 2, 168: 1 (of 355)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them: 127: 5742, 128: 28227, 129: 4360, 130: 1786, 131: 461, 133: 121, 134: 118, 135: 48, 137: 104, 148: 48, 149: 63, 157: 51 (of 41518)
  - the CF-End to a robot's Block Ack, nothing seen between them: 127: 28, 128: 119, 129: 37, 130: 67, 131: 22, 133: 5, 137: 3, 178: 1 (of 282)
  - the access point's CTS to itself to a device's ACK, only its data frame between them:  (of 0)
  - the CF-End to a device's ACK, nothing seen between them:  (of 0)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 79, 10%: 87, 25%: 97, 50%: 116, 75%: 151, 90%: 233 (2501)
  - the CF-End to the second try, the first not seen: 5%: 96, 10%: 96, 25%: 105, 50%: 123, 75%: 159, 90%: 238 (1227)
- ef-pibulk
  - the access point's Block Ack to the CF-End: 56: 22, 57: 11884, 58: 18870, 59: 24, 69: 18, 70: 8, 73: 2, 74: 3, 102: 3, 103: 2, 104: 2, 106: 2 (of 30849)
  - the CF-End to the access point's next frame, where that is the first seen: 78: 1004, 87: 421, 95: 40, 96: 1452, 104: 43, 105: 1323, 113: 26, 114: 988, 123: 717, 132: 559, 141: 387, 149: 36 (of 7272)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 116: 444, 117: 2106, 124: 453, 131: 28511, 132: 7491, 138: 372, 139: 240, 145: 213, 146: 358, 153: 157, 160: 220, 167: 153 (of 41568)
  - the CF-End to a computer's Block Ack, nothing seen between them: 117: 3, 131: 122, 132: 37, 134: 7, 135: 3, 138: 8, 139: 9, 141: 1, 145: 2, 146: 4, 160: 2, 167: 5 (of 211)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them: 119: 67, 120: 65, 123: 51, 127: 5744, 128: 27628, 129: 4065, 130: 1192, 131: 318, 134: 97, 135: 41, 137: 65, 157: 33 (of 39705)
  - the CF-End to a robot's Block Ack, nothing seen between them: 127: 15, 128: 74, 129: 13, 130: 11, 131: 9, 132: 1, 133: 3, 134: 1, 177: 1 (of 128)
  - the access point's CTS to itself to a device's ACK, only its data frame between them:  (of 0)
  - the CF-End to a device's ACK, nothing seen between them:  (of 0)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 80, 10%: 88, 25%: 106, 50%: 133, 75%: 188, 90%: 271 (2372)
  - the CF-End to the second try, the first not seen: 5%: 96, 10%: 96, 25%: 105, 50%: 132, 75%: 177, 90%: 244 (1492)
- cs6~-quiet
  - the access point's Block Ack to the CF-End: 56: 201, 57: 15937, 58: 14450, 59: 12, 73: 3, 74: 3, 75: 2, 102: 1, 103: 2, 104: 2, 107: 1, 111: 2 (of 30618)
  - the CF-End to the access point's next frame, where that is the first seen: 77: 140, 78: 7382, 79: 121, 87: 4212, 95: 247, 96: 4180, 104: 200, 105: 1433, 114: 438, 123: 260, 132: 162, 141: 171 (of 19801)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 116: 50, 117: 170, 123: 19, 124: 1070, 125: 37, 131: 6 (of 1352)
  - the CF-End to a computer's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them:  (of 0)
  - the CF-End to a robot's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a device's ACK, only its data frame between them: 124: 30403, 128: 3393, 130: 4870, 131: 193332, 132: 52941, 133: 4179, 137: 6513, 145: 3259, 169: 12331, 170: 2460, 185: 4156, 186: 2056 (of 331795)
  - the CF-End to a device's ACK, nothing seen between them: 124: 697, 125: 264, 131: 3247, 132: 2522, 133: 133, 134: 129, 137: 77, 138: 82, 169: 433, 170: 553, 171: 108, 172: 140 (of 8891)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 120, 10%: 126, 25%: 134, 50%: 142, 75%: 205, 90%: 278 (7)
  - the CF-End to the second try, the first not seen: –
- ef-r2first-quiet
  - the access point's Block Ack to the CF-End: 56: 262, 57: 21024, 58: 18720, 59: 17, 69: 2, 70: 3, 73: 1, 74: 2, 76: 2, 88: 1, 109: 2, 114: 1 (of 40045)
  - the CF-End to the access point's next frame, where that is the first seen: 77: 132, 78: 7366, 87: 3535, 95: 227, 96: 3449, 104: 183, 105: 2632, 114: 2432, 123: 1257, 131: 133, 132: 992, 141: 496 (of 24007)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 124: 1167, 131: 35100, 132: 9349, 138: 2568, 139: 1804, 145: 1547, 146: 2309, 160: 3549, 167: 1622, 174: 1026, 175: 727, 189: 749 (of 63496)
  - the CF-End to a computer's Block Ack, nothing seen between them: 131: 3195, 132: 2321, 134: 55, 138: 77, 139: 147, 145: 48, 146: 112, 160: 48, 167: 73, 168: 48, 175: 59, 189: 53 (of 6454)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them: 119: 9, 127: 1188, 128: 4229, 129: 582, 130: 1413, 131: 342, 132: 35, 133: 284, 134: 80, 136: 14, 137: 132, 138: 58 (of 8414)
  - the CF-End to a robot's Block Ack, nothing seen between them: 128: 56, 129: 38, 130: 101, 131: 85, 133: 40, 138: 37, 146: 58, 169: 119, 170: 364, 171: 147, 172: 200, 173: 83 (of 1504)
  - the access point's CTS to itself to a device's ACK, only its data frame between them:  (of 0)
  - the CF-End to a device's ACK, nothing seen between them:  (of 0)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 79, 10%: 79, 25%: 89, 50%: 114, 75%: 133, 90%: 142 (12366)
  - the CF-End to the second try, the first not seen: 5%: 116, 10%: 125, 25%: 143, 50%: 180, 75%: 224, 90%: 251 (1013)
- sncs6~-pibulk
  - the access point's Block Ack to the CF-End: 56: 15, 57: 13231, 58: 19595, 59: 15, 71: 2, 72: 2, 73: 2, 74: 7, 75: 2, 106: 2, 110: 2, 113: 1 (of 32882)
  - the CF-End to the access point's next frame, where that is the first seen: 78: 890, 87: 538, 95: 66, 96: 1808, 97: 39, 104: 47, 105: 1508, 113: 36, 114: 1039, 123: 890, 132: 719, 141: 541 (of 8494)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 116: 405, 117: 1875, 124: 342, 131: 293, 132: 94, 145: 45, 146: 144, 153: 73, 167: 51, 168: 32, 182: 42, 196: 21 (of 3547)
  - the CF-End to a computer's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them:  (of 0)
  - the CF-End to a robot's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a device's ACK, only its data frame between them: 116: 217, 117: 704, 123: 5811, 124: 267445, 125: 8935, 127: 17894, 128: 29818, 129: 1063, 130: 1280, 131: 174, 134: 131, 137: 69 (of 334265)
  - the CF-End to a device's ACK, nothing seen between them: 117: 5, 123: 15, 124: 199, 125: 41, 126: 4, 127: 14, 128: 23, 129: 5, 130: 3, 131: 1, 166: 1, 187: 1 (of 312)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 98, 10%: 106, 25%: 133, 50%: 184, 75%: 250, 90%: 322 (808)
  - the CF-End to the second try, the first not seen: 5%: 96, 10%: 96, 25%: 114, 50%: 140, 75%: 186, 90%: 249 (1679)
- sncs6~-bulk
  - the access point's Block Ack to the CF-End: 56: 9, 57: 12938, 58: 19995, 59: 16, 69: 96, 70: 75, 72: 4, 73: 3, 76: 3, 108: 5, 110: 6, 113: 4 (of 33171)
  - the CF-End to the access point's next frame, where that is the first seen: 78: 1619, 87: 913, 95: 90, 96: 2004, 97: 41, 104: 93, 105: 1707, 113: 46, 114: 1131, 123: 863, 132: 663, 141: 481 (of 10136)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 116: 6, 117: 33, 123: 17, 124: 498, 125: 13, 131: 4, 132: 4, 138: 11, 139: 6, 146: 1, 152: 3, 155: 2 (of 598)
  - the CF-End to a computer's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them:  (of 0)
  - the CF-End to a robot's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a device's ACK, only its data frame between them: 117: 588, 123: 5265, 124: 263488, 125: 8920, 127: 16277, 128: 28521, 129: 1948, 130: 3791, 131: 286, 132: 247, 133: 648, 137: 304 (of 331714)
  - the CF-End to a device's ACK, nothing seen between them: 117: 6, 123: 15, 124: 356, 125: 72, 126: 10, 127: 50, 128: 66, 129: 12, 130: 26, 131: 8, 133: 5, 134: 2 (of 635)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 106, 10%: 114, 25%: 133, 50%: 187, 75%: 259, 90%: 322 (630)
  - the CF-End to the second try, the first not seen: 5%: 96, 10%: 96, 25%: 105, 50%: 123, 75%: 168, 90%: 240 (1067)
- snef-quiet
  - the access point's Block Ack to the CF-End: 57: 2943, 58: 4592, 59: 4, 73: 1, 75: 1 (of 7541)
  - the CF-End to the access point's next frame, where that is the first seen: 77: 34, 78: 1333, 87: 775, 95: 40, 96: 715, 104: 34, 105: 476, 114: 410, 123: 194, 131: 19, 132: 132, 141: 63 (of 4418)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 116: 17, 117: 98, 123: 39, 124: 3534, 125: 186, 139: 5, 146: 5, 153: 3, 154: 6, 155: 22, 169: 20, 170: 6 (of 3950)
  - the CF-End to a computer's Block Ack, nothing seen between them: 109: 1, 117: 2, 119: 1, 123: 34, 124: 905, 125: 150, 126: 11, 127: 12 (of 1116)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them: 119: 2, 120: 2, 127: 27, 128: 111, 129: 31, 130: 88, 131: 34, 132: 3, 133: 28, 134: 5, 137: 87, 138: 31 (of 455)
  - the CF-End to a robot's Block Ack, nothing seen between them: 131: 6, 137: 26, 138: 19, 139: 7, 145: 13, 146: 18, 169: 31, 170: 33, 171: 12, 172: 37, 173: 7, 192: 9 (of 243)
  - the access point's CTS to itself to a device's ACK, only its data frame between them: 116: 5, 117: 25, 123: 289, 124: 11240, 125: 495, 139: 1, 140: 1 (of 12056)
  - the CF-End to a device's ACK, nothing seen between them: 123: 27, 124: 748, 125: 192, 126: 68, 127: 48, 174: 1 (of 1084)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 79, 10%: 79, 25%: 89, 50%: 114, 75%: 133, 90%: 142 (5688)
  - the CF-End to the second try, the first not seen: 5%: 116, 10%: 121, 25%: 144, 50%: 180, 75%: 215, 90%: 242 (242)
- cs6~-bulk
  - the access point's Block Ack to the CF-End: 56: 16, 57: 12768, 58: 19613, 59: 17, 68: 1, 69: 32, 70: 13, 72: 1, 100: 1, 101: 1, 107: 2, 117: 1 (of 32470)
  - the CF-End to the access point's next frame, where that is the first seen: 78: 1427, 87: 655, 95: 47, 96: 1646, 97: 38, 104: 65, 105: 1282, 113: 41, 114: 806, 123: 563, 132: 410, 141: 293 (of 7607)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 116: 6, 117: 28, 123: 15, 124: 546, 125: 12, 126: 1, 131: 11, 132: 1, 138: 12, 139: 6, 146: 1, 153: 3 (of 646)
  - the CF-End to a computer's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them:  (of 0)
  - the CF-End to a robot's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a device's ACK, only its data frame between them: 123: 657, 124: 28243, 125: 927, 127: 16133, 128: 27988, 129: 1828, 130: 3812, 131: 181709, 132: 48747, 133: 710, 134: 846, 138: 656 (of 316781)
  - the CF-End to a device's ACK, nothing seen between them: 117: 4, 123: 6, 124: 54, 125: 8, 127: 41, 128: 56, 129: 14, 130: 23, 131: 270, 132: 97, 133: 8, 139: 8 (of 611)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 98, 10%: 106, 25%: 133, 50%: 169, 75%: 214, 90%: 286 (734)
  - the CF-End to the second try, the first not seen: 5%: 96, 10%: 96, 25%: 105, 50%: 123, 75%: 159, 90%: 238 (1026)
- cs4-quiet
  - the access point's Block Ack to the CF-End: 56: 276, 57: 20986, 58: 18089, 59: 8, 71: 1, 73: 2, 74: 2, 75: 2, 76: 2, 109: 1, 110: 1, 116: 1 (of 39371)
  - the CF-End to the access point's next frame, where that is the first seen: 78: 7349, 79: 147, 87: 3591, 95: 252, 96: 3634, 104: 231, 105: 2265, 113: 125, 114: 1882, 123: 1596, 132: 1216, 141: 721 (of 24204)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 124: 1164, 131: 35109, 132: 9319, 138: 2400, 139: 1635, 145: 1355, 146: 2151, 160: 3120, 167: 1349, 174: 929, 175: 606, 189: 616 (of 61824)
  - the CF-End to a computer's Block Ack, nothing seen between them: 131: 2389, 132: 1814, 133: 33, 134: 32, 138: 90, 139: 156, 146: 121, 160: 46, 167: 53, 168: 47, 174: 44, 175: 57 (of 5084)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them:  (of 0)
  - the CF-End to a robot's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a device's ACK, only its data frame between them: 127: 5405, 128: 11367, 129: 2636, 130: 10254, 133: 3842, 136: 1406, 137: 4691, 145: 3765, 168: 1497, 169: 8799, 170: 1432, 185: 2176 (of 63436)
  - the CF-End to a device's ACK, nothing seen between them: 128: 90, 129: 40, 130: 93, 131: 71, 137: 69, 138: 66, 145: 70, 146: 90, 169: 221, 170: 233, 171: 62, 172: 63 (of 1355)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 79, 10%: 79, 25%: 96, 50%: 115, 75%: 133, 90%: 142 (22163)
  - the CF-End to the second try, the first not seen: 5%: 116, 10%: 124, 25%: 143, 50%: 181, 75%: 224, 90%: 250 (575)
- newest-ef-quiet
  - the access point's Block Ack to the CF-End: 56: 314, 57: 21435, 58: 18342, 59: 22, 72: 3, 73: 4, 74: 4, 75: 2, 76: 2, 107: 3, 109: 1, 110: 2 (of 40139)
  - the CF-End to the access point's next frame, where that is the first seen: 78: 8132, 79: 154, 87: 3432, 95: 255, 96: 3624, 104: 279, 105: 2503, 113: 156, 114: 2202, 123: 1020, 132: 732, 141: 434 (of 24210)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 116: 1335, 117: 5764, 123: 23, 124: 1178, 125: 35, 131: 45225, 132: 12085, 153: 82, 154: 12, 169: 46, 174: 10, 175: 19 (of 65870)
  - the CF-End to a computer's Block Ack, nothing seen between them: 116: 90, 117: 708, 118: 115, 119: 11, 120: 8, 124: 2, 130: 19, 131: 2754, 132: 2125, 133: 72, 134: 98, 135: 3 (of 6011)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them: 119: 151, 120: 150, 127: 950, 128: 5877, 129: 1137, 130: 1292, 131: 459, 132: 30, 133: 411, 134: 158, 137: 194, 138: 93 (of 10962)
  - the CF-End to a robot's Block Ack, nothing seen between them: 128: 41, 129: 32, 130: 46, 131: 70, 133: 38, 134: 34, 137: 57, 138: 86, 146: 56, 169: 36, 170: 102, 172: 43 (of 893)
  - the access point's CTS to itself to a device's ACK, only its data frame between them:  (of 0)
  - the CF-End to a device's ACK, nothing seen between them:  (of 0)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 79, 10%: 79, 25%: 89, 50%: 114, 75%: 133, 90%: 142 (8785)
  - the CF-End to the second try, the first not seen: 5%: 111, 10%: 117, 25%: 144, 50%: 181, 75%: 223, 90%: 245 (854)
- cs6~-pibulk
  - the access point's Block Ack to the CF-End: 56: 20, 57: 13507, 58: 20037, 59: 12, 70: 1, 73: 1, 76: 1, 97: 1, 101: 2, 104: 2, 107: 1, 109: 1 (of 33588)
  - the CF-End to the access point's next frame, where that is the first seen: 78: 930, 87: 430, 95: 59, 96: 1659, 97: 33, 104: 32, 105: 1310, 114: 880, 123: 704, 132: 576, 141: 399, 149: 46 (of 7340)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 116: 342, 117: 1593, 123: 17, 124: 465, 131: 283, 132: 112, 139: 19, 145: 54, 146: 122, 153: 88, 167: 26, 182: 24 (of 3288)
  - the CF-End to a computer's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them:  (of 0)
  - the CF-End to a robot's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a device's ACK, only its data frame between them: 117: 331, 123: 773, 124: 29117, 125: 957, 127: 18457, 128: 31005, 129: 1114, 130: 1324, 131: 186532, 132: 50043, 134: 1645, 135: 1162 (of 325005)
  - the CF-End to a device's ACK, nothing seen between them: 124: 22, 125: 5, 127: 12, 128: 29, 129: 5, 131: 152, 132: 74, 133: 2, 134: 2, 138: 1, 139: 1, 146: 2 (of 310)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 106, 10%: 107, 25%: 133, 50%: 170, 75%: 223, 90%: 303 (1116)
  - the CF-End to the second try, the first not seen: 5%: 96, 10%: 96, 25%: 106, 50%: 132, 75%: 186, 90%: 265 (1415)

## 2. What the access point did at each CF-End inside a reservation, and the computers' answers after it

Waited: its next frame came 66-145 us after the CF-End, the first frame seen. Hidden exchange: the first frame seen was a device's Block Ack or ACK 118-200 us after it. Hidden first try: its first frame seen, within 300 us, was an RTS to a computer at the retries' rate; to it: the answers of that computer. Hidden try to a robot: its first frame seen came later than its backoff before a first try can last, up to 400 us, and was a robot's sent again, no earlier try of it seen. Late first try: as late, a robot's sent for the first time. Late: as late, another frame (after a hidden exchange that failed, or with nothing to send until then). Idle: later still, or none. Answered: its first RTS to each computer in the rest of the reservation (how many).

| Setting | At the CF-End | CF-Ends | per minute | Share | opi14 | opi20 | opi21 | All |
|---|---|---|---|---|---|---|---|---|
| ef-quiet | waited | 24,534 | 2444 | 45.5% | 98.6% (6,941) | 99.5% (8,012) | 99.9% (8,964) | 99.4% (23,917) |
| ef-quiet | hidden exchange | 7,345 | 732 | 13.6% | 4.6% (1,529) | 11.3% (2,108) | 28.7% (1,825) | 15.3% (5,462) |
| ef-quiet | hidden first try | 943 | 94 | 1.8% | 11.7% (666) | 40.7% (403) | 75.7% (173) | 30.0% (1,242) |
| ef-quiet | hidden try to a robot | 5,772 | 575 | 10.7% | 3.0% (2,416) | 7.0% (1,510) | 15.6% (764) | 6.4% (4,690) |
| ef-quiet | late first try | 812 | 81 | 1.5% | 60.8% (209) | 74.5% (192) | 85.1% (161) | 72.4% (562) |
| ef-quiet | late | 4,067 | 405 | 7.6% | 20.8% (1,227) | 33.9% (1,332) | 44.7% (1,131) | 32.8% (3,690) |
| ef-quiet | idle | 8,447 | 842 | 15.7% | 41.8% (704) | 66.1% (551) | 82.6% (478) | 60.8% (1,733) |
| ef-quiet | hidden first try, to it | 943 | 94 | 1.8% | 9.3% (648) | 4.8% (250) | 6.7% (45) | 8.0% (943) |
| ef-quiet | in a chain | 1,437 | 143 | 2.7% | 88.4% (1,094) | 95.8% (839) | 99.7% (941) | 94.3% (2,874) |
| ef-quiet | unclear | 508 | 51 | 0.9% | 5.0% (179) | 13.6% (118) | 22.6% (62) | 10.9% (359) |
| ef-bulk | waited | 7,738 | 771 | 21.3% | 98.4% (3,324) | 99.4% (3,111) | 97.6% (6,032) | 98.3% (12,467) |
| ef-bulk | hidden exchange | 635 | 63 | 1.7% | 1.1% (367) | 34.0% (144) | 53.5% (340) | 27.6% (851) |
| ef-bulk | hidden first try | 1,227 | 122 | 3.4% | 55.2% (87) | 93.5% (62) | 92.0% (1,209) | 89.7% (1,358) |
| ef-bulk | hidden try to a robot | 421 | 42 | 1.2% | 6.3% (317) | 64.3% (84) | 57.0% (244) | 33.0% (645) |
| ef-bulk | late first try | 97 | 10 | 0.3% | 80.3% (71) | 98.0% (49) | 92.9% (56) | 89.2% (176) |
| ef-bulk | late | 3,802 | 379 | 10.5% | 53.2% (1,589) | 89.3% (1,059) | 89.0% (2,715) | 78.5% (5,363) |
| ef-bulk | idle | 21,737 | 2167 | 59.8% | 81.0% (1,354) | 95.7% (1,196) | 92.3% (4,947) | 90.8% (7,497) |
| ef-bulk | hidden first try, to it | 1,227 | 122 | 3.4% | 51.4% (70) | 63.6% (11) | 92.7% (1,146) | 90.1% (1,227) |
| ef-bulk | in a chain | 315 | 31 | 0.9% | 81.1% (74) | 98.5% (67) | 91.6% (299) | 90.9% (440) |
| ef-bulk | unclear | 362 | 36 | 1.0% | 98.4% (257) | 99.6% (249) | 97.1% (243) | 98.4% (749) |
| ef-pibulk | waited | 7,226 | 720 | 20.3% | 97.3% (2,381) | 98.2% (2,535) | 96.7% (5,456) | 97.2% (10,372) |
| ef-pibulk | hidden exchange | 336 | 33 | 0.9% | 1.8% (167) | 32.7% (98) | 57.3% (227) | 33.5% (492) |
| ef-pibulk | hidden first try | 1,492 | 149 | 4.2% | 72.5% (138) | 90.0% (211) | 88.8% (1,388) | 87.7% (1,737) |
| ef-pibulk | hidden try to a robot | 85 | 8 | 0.2% | 9.3% (54) | 84.0% (25) | 64.2% (53) | 45.5% (132) |
| ef-pibulk | late first try | 27 | 3 | 0.1% | 78.6% (14) | 100.0% (10) | 100.0% (16) | 92.5% (40) |
| ef-pibulk | late | 4,137 | 412 | 11.6% | 57.0% (1,433) | 86.4% (1,278) | 87.1% (3,089) | 79.5% (5,800) |
| ef-pibulk | idle | 21,541 | 2147 | 60.4% | 85.6% (1,504) | 94.0% (1,786) | 91.0% (6,783) | 90.8% (10,073) |
| ef-pibulk | hidden first try, to it | 1,492 | 149 | 4.2% | 37.3% (59) | 89.5% (171) | 87.8% (1,262) | 86.0% (1,492) |
| ef-pibulk | in a chain | 447 | 45 | 1.3% | 76.9% (108) | 93.8% (128) | 87.7% (407) | 87.1% (643) |
| ef-pibulk | unclear | 377 | 38 | 1.1% | 92.6% (242) | 97.4% (233) | 96.1% (256) | 95.3% (731) |
| cs6~-quiet | waited | 19,775 | 1971 | 37.6% | – | – | – | – |
| cs6~-quiet | hidden exchange | 8,881 | 885 | 16.9% | – | – | – | – |
| cs6~-quiet | hidden first try | 0 | 0 | 0.0% | – | – | – | – |
| cs6~-quiet | hidden try to a robot | 8,296 | 827 | 15.8% | – | – | 0.0% (1) | 0.0% (1) |
| cs6~-quiet | late first try | 1,630 | 162 | 3.1% | – | – | – | – |
| cs6~-quiet | late | 3,201 | 319 | 6.1% | – | – | – | – |
| cs6~-quiet | idle | 10,222 | 1019 | 19.4% | – | – | – | – |
| cs6~-quiet | hidden first try, to it | 0 | 0 | 0.0% | – | – | – | – |
| cs6~-quiet | in a chain | 0 | 0 | 0.0% | – | – | – | – |
| cs6~-quiet | unclear | 551 | 55 | 1.0% | – | – | – | – |
| ef-r2first-quiet | waited | 23,945 | 2386 | 44.8% | 98.7% (6,651) | 99.6% (7,776) | 99.9% (8,418) | 99.4% (22,845) |
| ef-r2first-quiet | hidden exchange | 7,949 | 792 | 14.9% | 3.8% (1,529) | 11.1% (2,172) | 27.8% (1,974) | 14.9% (5,675) |
| ef-r2first-quiet | hidden first try | 1,013 | 101 | 1.9% | 11.8% (685) | 35.2% (440) | 73.8% (172) | 28.0% (1,297) |
| ef-r2first-quiet | hidden try to a robot | 6,278 | 626 | 11.7% | 2.7% (2,575) | 7.7% (1,619) | 14.8% (922) | 6.4% (5,116) |
| ef-r2first-quiet | late first try | 894 | 89 | 1.7% | 56.1% (237) | 70.0% (223) | 83.6% (195) | 69.0% (655) |
| ef-r2first-quiet | late | 3,681 | 367 | 6.9% | 22.5% (1,014) | 30.2% (1,167) | 41.0% (1,052) | 31.3% (3,233) |
| ef-r2first-quiet | idle | 8,333 | 830 | 15.6% | 44.2% (642) | 63.9% (574) | 77.7% (479) | 60.4% (1,695) |
| ef-r2first-quiet | hidden first try, to it | 1,013 | 101 | 1.9% | 9.0% (664) | 6.0% (301) | 6.2% (48) | 8.0% (1,013) |
| ef-r2first-quiet | in a chain | 1,314 | 131 | 2.5% | 88.7% (989) | 96.3% (747) | 98.7% (836) | 94.1% (2,572) |
| ef-r2first-quiet | unclear | 32 | 3 | 0.1% | 91.7% (12) | 92.3% (13) | 100.0% (14) | 94.9% (39) |
| sncs6~-pibulk | waited | 8,451 | 842 | 22.7% | 100.0% (4) | 99.2% (634) | 99.4% (5,126) | 99.4% (5,764) |
| sncs6~-pibulk | hidden exchange | 307 | 31 | 0.8% | – | 0.0% (7) | 42.5% (40) | 36.2% (47) |
| sncs6~-pibulk | hidden first try | 1,679 | 167 | 4.5% | 100.0% (4) | 95.1% (142) | 92.0% (1,556) | 92.3% (1,702) |
| sncs6~-pibulk | hidden try to a robot | 18 | 2 | 0.0% | – | 0.0% (1) | 0.0% (3) | 0.0% (4) |
| sncs6~-pibulk | late first try | 1 | 0 | 0.0% | – | – | – | – |
| sncs6~-pibulk | late | 4,633 | 462 | 12.5% | 100.0% (4) | 98.8% (401) | 96.9% (3,119) | 97.1% (3,524) |
| sncs6~-pibulk | idle | 21,714 | 2165 | 58.4% | 66.7% (9) | 94.1% (406) | 93.5% (3,662) | 93.5% (4,077) |
| sncs6~-pibulk | hidden first try, to it | 1,679 | 167 | 4.5% | 100.0% (4) | 95.1% (142) | 91.9% (1,533) | 92.2% (1,679) |
| sncs6~-pibulk | in a chain | 284 | 28 | 0.8% | – | 96.7% (30) | 95.8% (262) | 95.9% (292) |
| sncs6~-pibulk | unclear | 120 | 12 | 0.3% | – | 100.0% (4) | 84.0% (25) | 86.2% (29) |
| sncs6~-bulk | waited | 10,091 | 1006 | 27.0% | 100.0% (7) | 100.0% (2) | 99.5% (4,713) | 99.5% (4,722) |
| sncs6~-bulk | hidden exchange | 629 | 63 | 1.7% | – | – | 32.6% (43) | 32.6% (43) |
| sncs6~-bulk | hidden first try | 1,067 | 106 | 2.9% | – | 100.0% (2) | 98.2% (1,065) | 98.2% (1,067) |
| sncs6~-bulk | hidden try to a robot | 235 | 23 | 0.6% | – | – | 40.0% (10) | 40.0% (10) |
| sncs6~-bulk | late first try | 48 | 5 | 0.1% | – | – | 100.0% (6) | 100.0% (6) |
| sncs6~-bulk | late | 4,110 | 410 | 11.0% | – | 100.0% (2) | 97.9% (2,078) | 97.9% (2,080) |
| sncs6~-bulk | idle | 20,810 | 2074 | 55.7% | 75.0% (4) | 100.0% (3) | 90.9% (2,024) | 90.8% (2,031) |
| sncs6~-bulk | hidden first try, to it | 1,067 | 106 | 2.9% | – | 100.0% (2) | 98.2% (1,065) | 98.2% (1,067) |
| sncs6~-bulk | in a chain | 127 | 13 | 0.3% | – | – | 97.6% (127) | 97.6% (127) |
| sncs6~-bulk | unclear | 248 | 25 | 0.7% | – | – | 100.0% (49) | 100.0% (49) |
| snef-quiet | waited | 4,410 | 2196 | 38.7% | 99.7% (1,186) | 60.5% (2,362) | 72.7% (2,431) | 73.2% (5,979) |
| snef-quiet | hidden exchange | 2,440 | 1215 | 21.4% | 11.1% (476) | 20.3% (1,584) | 38.6% (843) | 24.1% (2,903) |
| snef-quiet | hidden first try | 242 | 121 | 2.1% | 16.7% (216) | 66.3% (101) | 95.1% (41) | 39.7% (358) |
| snef-quiet | hidden try to a robot | 1,403 | 699 | 12.3% | 2.1% (584) | 5.3% (374) | 7.4% (94) | 3.7% (1,052) |
| snef-quiet | late first try | 93 | 46 | 0.8% | 82.4% (17) | 66.7% (21) | 76.5% (17) | 74.5% (55) |
| snef-quiet | late | 342 | 170 | 3.0% | 9.9% (101) | 20.7% (140) | 40.7% (81) | 22.4% (322) |
| snef-quiet | idle | 1,759 | 876 | 15.4% | 31.2% (128) | 36.8% (136) | 55.9% (93) | 39.8% (357) |
| snef-quiet | hidden first try, to it | 242 | 121 | 2.1% | 12.6% (206) | 5.6% (36) | – | 11.6% (242) |
| snef-quiet | in a chain | 598 | 298 | 5.2% | 88.0% (391) | 98.1% (529) | 83.6% (519) | 90.1% (1,439) |
| snef-quiet | unclear | 116 | 58 | 1.0% | 100.0% (1) | 1.9% (52) | 25.0% (4) | 5.3% (57) |
| cs6~-bulk | waited | 7,557 | 753 | 20.6% | 100.0% (5) | 100.0% (2) | 97.0% (3,032) | 97.0% (3,039) |
| cs6~-bulk | hidden exchange | 606 | 60 | 1.7% | – | – | 33.3% (36) | 33.3% (36) |
| cs6~-bulk | hidden first try | 1,026 | 102 | 2.8% | – | – | 90.8% (1,026) | 90.8% (1,026) |
| cs6~-bulk | hidden try to a robot | 225 | 22 | 0.6% | – | – | 71.4% (7) | 71.4% (7) |
| cs6~-bulk | late first try | 27 | 3 | 0.1% | – | – | 100.0% (2) | 100.0% (2) |
| cs6~-bulk | late | 3,491 | 348 | 9.5% | 100.0% (1) | 100.0% (1) | 93.8% (1,333) | 93.8% (1,335) |
| cs6~-bulk | idle | 23,152 | 2308 | 63.2% | 100.0% (2) | 100.0% (3) | 91.9% (3,231) | 91.9% (3,236) |
| cs6~-bulk | hidden first try, to it | 1,026 | 102 | 2.8% | – | – | 90.8% (1,026) | 90.8% (1,026) |
| cs6~-bulk | in a chain | 172 | 17 | 0.5% | – | 100.0% (2) | 92.9% (168) | 92.9% (170) |
| cs6~-bulk | unclear | 388 | 39 | 1.1% | – | – | 90.0% (20) | 90.0% (20) |
| cs4-quiet | waited | 24,132 | 2405 | 44.0% | 41.0% (7,531) | 68.0% (8,512) | 88.2% (9,942) | 67.9% (25,985) |
| cs4-quiet | hidden exchange | 6,429 | 641 | 11.7% | 4.4% (1,345) | 11.0% (1,926) | 28.4% (1,538) | 14.7% (4,809) |
| cs4-quiet | hidden first try | 575 | 57 | 1.0% | 10.7% (382) | 30.4% (247) | 57.1% (105) | 24.0% (734) |
| cs4-quiet | hidden try to a robot | 5,717 | 570 | 10.4% | 1.4% (2,556) | 6.8% (1,676) | 14.7% (823) | 5.3% (5,055) |
| cs4-quiet | late first try | 1,855 | 185 | 3.4% | 18.5% (346) | 47.4% (289) | 74.5% (282) | 44.8% (917) |
| cs4-quiet | late | 3,890 | 388 | 7.1% | 17.1% (1,291) | 27.2% (1,229) | 42.8% (954) | 27.7% (3,474) |
| cs4-quiet | idle | 11,085 | 1105 | 20.2% | 33.6% (441) | 49.8% (492) | 77.0% (482) | 54.0% (1,415) |
| cs4-quiet | hidden first try, to it | 575 | 57 | 1.0% | 8.9% (370) | 6.7% (165) | 7.5% (40) | 8.2% (575) |
| cs4-quiet | in a chain | 1,212 | 121 | 2.2% | 81.5% (910) | 76.1% (741) | 89.3% (755) | 82.3% (2,406) |
| cs4-quiet | unclear | 10 | 1 | 0.0% | 33.3% (3) | 100.0% (1) | 0.0% (3) | 28.6% (7) |
| newest-ef-quiet | waited | 24,139 | 2405 | 47.9% | 99.4% (5,389) | 99.7% (6,077) | 99.9% (5,528) | 99.7% (16,994) |
| newest-ef-quiet | hidden exchange | 6,103 | 608 | 12.1% | 3.4% (939) | 7.5% (1,491) | 19.3% (1,182) | 10.3% (3,612) |
| newest-ef-quiet | hidden first try | 854 | 85 | 1.7% | 20.1% (562) | 39.4% (444) | 82.9% (211) | 38.0% (1,217) |
| newest-ef-quiet | hidden try to a robot | 4,548 | 453 | 9.0% | 1.9% (2,408) | 11.4% (906) | 25.1% (339) | 6.4% (3,653) |
| newest-ef-quiet | late first try | 778 | 78 | 1.5% | 46.8% (203) | 61.1% (95) | 74.2% (66) | 55.5% (364) |
| newest-ef-quiet | late | 4,527 | 451 | 9.0% | 21.2% (991) | 36.5% (1,020) | 48.2% (820) | 34.5% (2,831) |
| newest-ef-quiet | idle | 7,393 | 737 | 14.7% | 54.8% (403) | 71.0% (338) | 92.5% (253) | 69.9% (994) |
| newest-ef-quiet | hidden first try, to it | 854 | 85 | 1.7% | 15.9% (534) | 5.0% (281) | 7.7% (39) | 11.9% (854) |
| newest-ef-quiet | in a chain | 1,981 | 197 | 3.9% | 90.1% (1,651) | 97.7% (1,285) | 99.8% (1,199) | 95.3% (4,135) |
| newest-ef-quiet | unclear | 24 | 2 | 0.0% | 0.0% (7) | 0.0% (1) | 0.0% (1) | 0.0% (9) |
| cs6~-pibulk | waited | 7,284 | 726 | 18.9% | 100.0% (8) | 97.3% (441) | 97.0% (3,392) | 97.0% (3,841) |
| cs6~-pibulk | hidden exchange | 309 | 31 | 0.8% | – | 0.0% (5) | 31.8% (44) | 28.6% (49) |
| cs6~-pibulk | hidden first try | 1,415 | 141 | 3.7% | – | 89.1% (156) | 87.2% (1,273) | 87.4% (1,429) |
| cs6~-pibulk | hidden try to a robot | 13 | 1 | 0.0% | – | – | – | – |
| cs6~-pibulk | late first try | 4 | 0 | 0.0% | – | – | 50.0% (2) | 50.0% (2) |
| cs6~-pibulk | late | 3,830 | 382 | 9.9% | 0.0% (1) | 91.8% (244) | 91.0% (1,763) | 91.1% (2,008) |
| cs6~-pibulk | idle | 25,092 | 2502 | 65.1% | 100.0% (1) | 91.6% (510) | 90.8% (4,381) | 90.8% (4,892) |
| cs6~-pibulk | hidden first try, to it | 1,415 | 141 | 3.7% | – | 89.1% (156) | 87.1% (1,259) | 87.3% (1,415) |
| cs6~-pibulk | in a chain | 242 | 24 | 0.6% | – | 89.5% (38) | 89.9% (207) | 89.8% (245) |
| cs6~-pibulk | unclear | 350 | 35 | 0.9% | – | 100.0% (2) | 87.0% (23) | 88.0% (25) |

The same answers by what the computer could overhear since the CF-End: no RTS to another computer (first asked), only answered ones, or one left unanswered; apart from these, the RTS sent in time that another station's answer to the access point had just reserved (its Duration), which sets the computer's NAV anew.

| Setting | At the CF-End | first asked | after others' answered RTS | after another's unanswered RTS | in time another's answer reserved | first asked: opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|---|---|
| ef-quiet | waited | 99.2% (15,109) | 99.9% (8,731) | 90.0% (70) | 100.0% (7) | 98.6% (6,506) | 99.4% (4,936) | 99.8% (3,667) |
| ef-quiet | hidden exchange | 0.7% (4,653) | 0.0% (3) | 99.8% (804) | 0.0% (2) | 1.0% (1,472) | 0.4% (1,872) | 0.6% (1,309) |
| ef-quiet | hidden first try | 8.0% (943) | 100.0% (102) | 99.5% (197) | – | 9.3% (648) | 4.8% (250) | 6.7% (45) |
| ef-quiet | hidden try to a robot | 2.6% (4,494) | 76.4% (55) | 100.0% (141) | – | 2.2% (2,396) | 2.9% (1,438) | 3.2% (660) |
| ef-quiet | late first try | 58.5% (369) | 100.0% (168) | 92.0% (25) | – | 59.0% (200) | 58.4% (113) | 57.1% (56) |
| ef-quiet | late | 19.1% (3,042) | 96.4% (332) | 99.0% (314) | 50.0% (2) | 17.2% (1,172) | 22.7% (1,129) | 16.5% (741) |
| ef-quiet | idle | 47.4% (1,253) | 96.3% (436) | 94.4% (36) | 62.5% (8) | 41.0% (678) | 53.8% (381) | 57.2% (194) |
| ef-bulk | waited | 97.7% (6,903) | 99.1% (5,503) | 86.4% (59) | 50.0% (2) | 98.5% (3,052) | 98.9% (545) | 96.8% (3,306) |
| ef-bulk | hidden exchange | 4.6% (525) | 0.0% (5) | 65.9% (320) | 0.0% (1) | 0.0% (363) | 1.1% (91) | 32.4% (71) |
| ef-bulk | hidden first try | 90.1% (1,226) | 95.6% (91) | 65.0% (40) | 0.0% (1) | 51.4% (70) | 70.0% (10) | 92.7% (1,146) |
| ef-bulk | hidden try to a robot | 9.2% (371) | 100.0% (28) | 61.4% (246) | – | 5.1% (313) | 0.0% (29) | 62.1% (29) |
| ef-bulk | late first try | 81.9% (83) | 98.8% (82) | 72.7% (11) | – | 80.0% (70) | 83.3% (6) | 100.0% (7) |
| ef-bulk | late | 71.2% (3,312) | 98.1% (1,444) | 71.6% (605) | 50.0% (2) | 51.5% (1,484) | 66.7% (306) | 91.2% (1,522) |
| ef-bulk | idle | 89.0% (5,548) | 97.9% (1,769) | 76.3% (173) | 71.4% (7) | 80.0% (1,222) | 91.6% (346) | 91.5% (3,980) |
| ef-pibulk | waited | 96.8% (6,385) | 98.2% (3,909) | 82.9% (76) | 50.0% (2) | 97.3% (2,023) | 97.5% (874) | 96.4% (3,488) |
| ef-pibulk | hidden exchange | 11.0% (290) | 0.0% (5) | 67.5% (197) | – | 0.0% (161) | 0.0% (55) | 43.2% (74) |
| ef-pibulk | hidden first try | 86.0% (1,491) | 98.6% (211) | 94.1% (34) | 100.0% (1) | 37.3% (59) | 89.5% (171) | 87.8% (1,261) |
| ef-pibulk | hidden try to a robot | 21.9% (73) | 100.0% (10) | 69.4% (49) | – | 7.5% (53) | 50.0% (8) | 66.7% (12) |
| ef-pibulk | late first try | 86.4% (22) | 100.0% (16) | 100.0% (2) | – | 75.0% (12) | 100.0% (4) | 100.0% (6) |
| ef-pibulk | late | 75.0% (3,630) | 95.1% (1,476) | 69.8% (692) | 50.0% (2) | 52.1% (1,229) | 79.7% (531) | 88.8% (1,870) |
| ef-pibulk | idle | 89.6% (7,711) | 96.5% (2,162) | 74.5% (196) | 50.0% (4) | 83.1% (1,150) | 91.6% (950) | 90.6% (5,611) |
| cs6~-quiet | waited | – | – | – | – | – | – | – |
| cs6~-quiet | hidden exchange | – | – | – | – | – | – | – |
| cs6~-quiet | hidden first try | – | – | – | – | – | – | – |
| cs6~-quiet | hidden try to a robot | 0.0% (1) | – | – | – | – | – | 0.0% (1) |
| cs6~-quiet | late first try | – | – | – | – | – | – | – |
| cs6~-quiet | late | – | – | – | – | – | – | – |
| cs6~-quiet | idle | – | – | – | – | – | – | – |
| ef-r2first-quiet | waited | 99.3% (14,483) | 99.8% (8,287) | 91.8% (73) | 50.0% (2) | 98.7% (6,273) | 99.6% (4,871) | 99.8% (3,339) |
| ef-r2first-quiet | hidden exchange | 0.7% (4,858) | 66.7% (3) | 100.0% (813) | 0.0% (1) | 0.8% (1,482) | 0.8% (1,946) | 0.3% (1,430) |
| ef-r2first-quiet | hidden first try | 8.0% (1,013) | 99.0% (97) | 99.5% (187) | – | 9.0% (664) | 6.0% (301) | 6.2% (48) |
| ef-r2first-quiet | hidden try to a robot | 2.2% (4,882) | 90.2% (51) | 96.7% (183) | – | 2.1% (2,557) | 2.3% (1,524) | 2.2% (801) |
| ef-r2first-quiet | late first try | 56.6% (449) | 99.3% (152) | 87.0% (54) | – | 55.4% (231) | 58.6% (145) | 56.2% (73) |
| ef-r2first-quiet | late | 17.4% (2,664) | 95.5% (221) | 96.8% (348) | – | 19.2% (970) | 17.9% (970) | 14.4% (724) |
| ef-r2first-quiet | idle | 47.3% (1,253) | 97.8% (409) | 90.6% (32) | 100.0% (1) | 42.1% (618) | 53.0% (419) | 51.4% (216) |
| sncs6~-pibulk | waited | 99.4% (5,630) | 97.0% (134) | – | – | 100.0% (4) | 99.2% (633) | 99.4% (4,993) |
| sncs6~-pibulk | hidden exchange | 36.2% (47) | – | – | – | – | 0.0% (7) | 42.5% (40) |
| sncs6~-pibulk | hidden first try | 92.2% (1,678) | 100.0% (23) | – | 100.0% (1) | 100.0% (4) | 95.1% (142) | 91.9% (1,532) |
| sncs6~-pibulk | hidden try to a robot | 0.0% (4) | – | – | – | – | 0.0% (1) | 0.0% (3) |
| sncs6~-pibulk | late first try | – | – | – | – | – | – | – |
| sncs6~-pibulk | late | 97.0% (3,419) | 99.0% (105) | – | – | 100.0% (3) | 98.8% (401) | 96.8% (3,015) |
| sncs6~-pibulk | idle | 93.4% (3,992) | 100.0% (84) | 100.0% (1) | – | 66.7% (9) | 94.1% (406) | 93.4% (3,577) |
| sncs6~-bulk | waited | 99.5% (4,721) | 100.0% (1) | – | – | 100.0% (7) | 100.0% (2) | 99.5% (4,712) |
| sncs6~-bulk | hidden exchange | 32.6% (43) | – | – | – | – | – | 32.6% (43) |
| sncs6~-bulk | hidden first try | 98.2% (1,066) | – | – | 100.0% (1) | – | 100.0% (2) | 98.2% (1,064) |
| sncs6~-bulk | hidden try to a robot | 40.0% (10) | – | – | – | – | – | 40.0% (10) |
| sncs6~-bulk | late first try | 100.0% (6) | – | – | – | – | – | 100.0% (6) |
| sncs6~-bulk | late | 97.9% (2,080) | – | – | – | – | 100.0% (2) | 97.9% (2,078) |
| sncs6~-bulk | idle | 90.8% (2,029) | 100.0% (2) | – | – | 75.0% (4) | 100.0% (3) | 90.9% (2,022) |
| snef-quiet | waited | 99.7% (1,724) | 100.0% (2,076) | 100.0% (582) | 0.3% (1,597) | 99.7% (1,098) | 99.5% (412) | 99.5% (214) |
| snef-quiet | hidden exchange | 0.5% (1,265) | 0.0% (4) | 99.7% (689) | 0.6% (945) | 0.2% (423) | 0.5% (631) | 0.9% (211) |
| snef-quiet | hidden first try | 11.6% (242) | 100.0% (50) | 100.0% (64) | 0.0% (2) | 12.6% (206) | 5.6% (36) | – |
| snef-quiet | hidden try to a robot | 1.0% (621) | 80.0% (5) | 100.0% (28) | 0.3% (398) | 0.9% (577) | 2.4% (42) | 0.0% (2) |
| snef-quiet | late first try | 83.3% (18) | 100.0% (23) | 100.0% (3) | 0.0% (11) | 81.2% (16) | 100.0% (2) | – |
| snef-quiet | late | 23.2% (151) | 95.8% (24) | 100.0% (14) | 0.0% (133) | 8.1% (99) | 42.9% (35) | 70.6% (17) |
| snef-quiet | idle | 32.7% (156) | 100.0% (78) | 100.0% (13) | 0.0% (110) | 30.7% (127) | 45.5% (22) | 28.6% (7) |
| cs6~-bulk | waited | 97.0% (3,038) | 100.0% (1) | – | – | 100.0% (5) | 100.0% (2) | 97.0% (3,031) |
| cs6~-bulk | hidden exchange | 33.3% (36) | – | – | – | – | – | 33.3% (36) |
| cs6~-bulk | hidden first try | 90.8% (1,026) | – | – | – | – | – | 90.8% (1,026) |
| cs6~-bulk | hidden try to a robot | 71.4% (7) | – | – | – | – | – | 71.4% (7) |
| cs6~-bulk | late first try | 100.0% (2) | – | – | – | – | – | 100.0% (2) |
| cs6~-bulk | late | 93.8% (1,335) | – | – | – | 100.0% (1) | 100.0% (1) | 93.8% (1,333) |
| cs6~-bulk | idle | 91.9% (3,235) | – | – | 0.0% (1) | 100.0% (2) | 100.0% (3) | 91.9% (3,230) |
| cs4-quiet | waited | 99.2% (9,543) | 99.8% (3,113) | 99.9% (5,051) | 0.3% (8,278) | 98.1% (2,802) | 99.6% (3,355) | 99.6% (3,386) |
| cs4-quiet | hidden exchange | 0.5% (3,027) | 0.0% (2) | 99.9% (693) | 0.2% (1,087) | 1.1% (633) | 0.3% (1,388) | 0.3% (1,006) |
| cs4-quiet | hidden first try | 8.2% (575) | 100.0% (22) | 99.1% (108) | 0.0% (29) | 8.9% (370) | 6.7% (165) | 7.5% (40) |
| cs4-quiet | hidden try to a robot | 6.4% (884) | 72.7% (22) | 100.0% (185) | 0.3% (3,964) | 19.0% (42) | 6.6% (442) | 5.0% (400) |
| cs4-quiet | late first try | 79.0% (200) | 98.7% (75) | 99.4% (177) | 0.6% (465) | 91.5% (59) | 77.1% (83) | 69.0% (58) |
| cs4-quiet | late | 27.4% (1,641) | 97.3% (148) | 99.7% (363) | 0.6% (1,322) | 36.8% (454) | 25.0% (647) | 22.2% (540) |
| cs4-quiet | idle | 63.1% (620) | 99.4% (165) | 97.2% (213) | 0.5% (417) | 60.3% (209) | 60.0% (235) | 70.5% (176) |
| newest-ef-quiet | waited | 99.6% (12,573) | 99.7% (4,370) | 95.0% (20) | 96.8% (31) | 99.4% (5,202) | 99.7% (4,232) | 99.9% (3,139) |
| newest-ef-quiet | hidden exchange | 0.3% (3,246) | 0.0% (1) | 99.7% (363) | 0.0% (2) | 0.7% (912) | 0.1% (1,378) | 0.2% (956) |
| newest-ef-quiet | hidden first try | 11.9% (854) | 100.0% (129) | 99.1% (234) | – | 15.9% (534) | 5.0% (281) | 7.7% (39) |
| newest-ef-quiet | hidden try to a robot | 1.9% (3,482) | 93.8% (32) | 99.3% (139) | – | 1.4% (2,397) | 2.3% (820) | 4.5% (265) |
| newest-ef-quiet | late first try | 46.5% (303) | 100.0% (53) | 100.0% (7) | 100.0% (1) | 46.3% (201) | 44.8% (67) | 51.4% (35) |
| newest-ef-quiet | late | 24.2% (2,435) | 96.8% (220) | 100.0% (174) | 0.0% (2) | 19.6% (969) | 27.0% (879) | 27.8% (587) |
| newest-ef-quiet | idle | 60.8% (761) | 100.0% (226) | 100.0% (6) | 0.0% (1) | 53.6% (392) | 60.2% (244) | 84.8% (125) |
| cs6~-pibulk | waited | 97.1% (3,797) | 90.9% (44) | – | – | 100.0% (8) | 97.3% (441) | 97.0% (3,348) |
| cs6~-pibulk | hidden exchange | 28.6% (49) | – | – | – | – | 0.0% (5) | 31.8% (44) |
| cs6~-pibulk | hidden first try | 87.3% (1,415) | 100.0% (14) | – | – | – | 89.1% (156) | 87.1% (1,259) |
| cs6~-pibulk | hidden try to a robot | – | – | – | – | – | – | – |
| cs6~-pibulk | late first try | 50.0% (2) | – | – | – | – | – | 50.0% (2) |
| cs6~-pibulk | late | 91.1% (1,988) | 89.5% (19) | 100.0% (1) | – | 0.0% (1) | 91.8% (244) | 91.0% (1,743) |
| cs6~-pibulk | idle | 90.9% (4,859) | 84.8% (33) | – | – | 100.0% (1) | 91.6% (510) | 90.8% (4,348) |

## 3. The tries seen in the chains that a BAR of the commands' TID ended, by the rate of the first one seen

| Setting | First seen at | Chains | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Others |
|---|---|---|---|---|---|---|---|---|---|---|
| ef-quiet | 24 Mbit/s | 9851 | 2 | 12 | 55 | 376 | 9377 | 1 | 1 | 27 |
| ef-quiet | 6 Mbit/s | 927 | 1 | 4 | 32 | 881 | 0 | 0 | 0 | 9 |
| ef-bulk | 24 Mbit/s | 266 | 0 | 1 | 12 | 66 | 169 | 2 | 8 | 8 |
| ef-bulk | 6 Mbit/s | 27 | 6 | 2 | 3 | 9 | 0 | 1 | 0 | 6 |
| ef-pibulk | 24 Mbit/s | 242 | 0 | 1 | 5 | 16 | 136 | 23 | 31 | 30 |
| ef-pibulk | 6 Mbit/s | 44 | 1 | 3 | 9 | 14 | 3 | 0 | 0 | 14 |
| ef-r2first-quiet | 24 Mbit/s | 10252 | 3 | 18 | 61 | 408 | 9728 | 0 | 0 | 34 |
| ef-r2first-quiet | 6 Mbit/s | 994 | 2 | 9 | 34 | 938 | 0 | 0 | 0 | 11 |
| snef-quiet | 24 Mbit/s | 2834 | 1 | 4 | 26 | 147 | 2647 | 0 | 0 | 9 |
| snef-quiet | 6 Mbit/s | 220 | 1 | 3 | 10 | 204 | 0 | 0 | 0 | 2 |
| cs4-quiet | 24 Mbit/s | 9884 | 1 | 10 | 58 | 463 | 9332 | 0 | 0 | 20 |
| cs4-quiet | 6 Mbit/s | 594 | 2 | 7 | 22 | 551 | 0 | 0 | 0 | 12 |
| newest-ef-quiet | 24 Mbit/s | 6231 | 2 | 12 | 99 | 458 | 5646 | 0 | 0 | 14 |
| newest-ef-quiet | 6 Mbit/s | 758 | 1 | 5 | 40 | 710 | 0 | 0 | 0 | 2 |

## 4. The same chains by what the access point did at the last CF-End before their first try (3 ms)

- ef-quiet: 10778 chains; hidden exchange: 3793 (35%), hidden try to a robot: 3302 (31%), late: 1933 (18%), hidden first try: 776 (7%), idle: 541 (5%), unclear: 232 (2%), late first try: 86 (1%), no CF-End in the 3 ms before: 85 (1%), waited: 26 (0%), in a chain: 4 (0%)
- ef-bulk: 293 chains; late: 108 (37%), hidden exchange: 64 (22%), hidden try to a robot: 56 (19%), idle: 27 (9%), no CF-End in the 3 ms before: 24 (8%), hidden first try: 6 (2%), late first try: 3 (1%), waited: 3 (1%), in a chain: 2 (1%)
- ef-pibulk: 286 chains; late: 120 (42%), no CF-End in the 3 ms before: 52 (18%), idle: 45 (16%), hidden exchange: 36 (13%), waited: 11 (4%), hidden try to a robot: 9 (3%), hidden first try: 9 (3%), unclear: 3 (1%), in a chain: 1 (0%)
- cs6~-quiet: 0 chains; 
- ef-r2first-quiet: 11246 chains; hidden exchange: 4004 (36%), hidden try to a robot: 3753 (33%), late: 1810 (16%), hidden first try: 842 (7%), idle: 594 (5%), late first try: 123 (1%), no CF-End in the 3 ms before: 81 (1%), waited: 32 (0%), in a chain: 6 (0%), unclear: 1 (0%)
- sncs6~-pibulk: 0 chains; 
- sncs6~-bulk: 0 chains; 
- snef-quiet: 3054 chains; hidden exchange: 1902 (62%), hidden try to a robot: 663 (22%), hidden first try: 202 (7%), late: 119 (4%), idle: 107 (4%), unclear: 30 (1%), waited: 17 (1%), no CF-End in the 3 ms before: 10 (0%), late first try: 4 (0%)
- cs6~-bulk: 0 chains; 
- cs4-quiet: 10478 chains; hidden try to a robot: 3783 (36%), hidden exchange: 3386 (32%), late: 1980 (19%), hidden first try: 467 (4%), idle: 427 (4%), late first try: 178 (2%), waited: 160 (2%), no CF-End in the 3 ms before: 90 (1%), in a chain: 6 (0%), unclear: 1 (0%)
- newest-ef-quiet: 6989 chains; hidden exchange: 2389 (34%), hidden try to a robot: 2005 (29%), late: 1324 (19%), hidden first try: 630 (9%), idle: 409 (6%), no CF-End in the 3 ms before: 135 (2%), late first try: 73 (1%), waited: 19 (0%), unclear: 4 (0%), in a chain: 1 (0%)
- cs6~-pibulk: 0 chains; 

## 5. The chains whose first RTS stayed unanswered after a CF-End, by the time left in the reservation at that RTS

The share of them that ended in a BAR, not an answer (how many chains), in steps of 100 us of the time left; and, for the chains that did, the time from the first RTS to the BAR and to the last try, and what was left of the reservation at the last try (us). Covered: only the computer asked first after a hidden exchange, first try or try to a robot.

- ef-quiet: 13,324 chains, 77.7% ended in a BAR, after 5%: 1479, 10%: 1522, 25%: 1598, 50%: 1689, 75%: 1789, 90%: 1893 (10359)
  - to the last try: 5%: 950, 10%: 994, 25%: 1066, 50%: 1149, 75%: 1238, 90%: 1328 (10359); left at it: 5%: 395, 10%: 598, 25%: 863, 50%: 1151, 75%: 1358, 90%: 1481 (10359)
  - all, 77.7% (13,324): 400-500: 0.0% (27); 600-700: 0.0% (29); 800-900: 3.0% (33); 900-1000: 0.0% (27); 1000-1100: 15.0% (40); 1100-1200: 37.1% (62); 1200-1300: 58.9% (95); 1300-1400: 71.0% (155); 1400-1500: 77.6% (161); 1500-1600: 85.5% (165); 1600-1700: 77.7% (206); 1700-1800: 79.7% (390); 1800-1900: 78.1% (565); 1900-2000: 73.4% (1,062); 2000-2100: 71.7% (1,158); 2100-2200: 72.2% (1,201); 2200-2300: 71.7% (1,535); 2300-2400: 83.7% (1,897); 2400-2500: 76.5% (1,096); 2500-2600: 89.3% (3,295); 2600-2700: 75.5% (53)
  - covered, 80.0% (9,719): 1400-1500: 86.4% (22); 1500-1600: 100.0% (44); 1600-1700: 87.1% (124); 1700-1800: 80.4% (281); 1800-1900: 80.3% (471); 1900-2000: 74.0% (889); 2000-2100: 73.0% (932); 2100-2200: 74.5% (859); 2200-2300: 71.1% (1,119); 2300-2400: 85.3% (1,390); 2400-2500: 78.5% (839); 2500-2600: 89.6% (2,613); 2600-2700: 87.1% (31)
- ef-bulk: 1,468 chains, 16.5% ended in a BAR, after 5%: 1478, 10%: 1525, 25%: 1648, 50%: 1838, 75%: 2202, 90%: 2734 (242)
  - to the last try: 5%: 945, 10%: 968, 25%: 1075, 50%: 1270, 75%: 1578, 90%: 1897 (242); left at it: 5%: -212, 10%: 172, 25%: 492, 50%: 820, 75%: 1053, 90%: 1252 (242)
  - all, 16.5% (1,468): 300-400: 0.0% (22); 700-800: 0.0% (31); 900-1000: 0.0% (20); 1000-1100: 4.2% (24); 1100-1200: 3.2% (31); 1200-1300: 21.1% (38); 1300-1400: 2.6% (39); 1400-1500: 5.4% (56); 1500-1600: 3.8% (53); 1600-1700: 12.2% (49); 1700-1800: 5.8% (69); 1800-1900: 15.3% (72); 1900-2000: 16.2% (99); 2000-2100: 26.8% (138); 2100-2200: 34.4% (180); 2200-2300: 20.6% (131); 2300-2400: 18.8% (133); 2400-2500: 23.5% (102); 2500-2600: 15.8% (76)
  - covered, 29.9% (381): 1900-2000: 30.4% (23); 2000-2100: 38.9% (36); 2100-2200: 37.5% (72); 2200-2300: 29.3% (58); 2300-2400: 33.3% (60); 2400-2500: 22.8% (57); 2500-2600: 21.4% (42)
- ef-pibulk: 1,593 chains, 12.2% ended in a BAR, after 5%: 1484, 10%: 1565, 25%: 1690, 50%: 1903, 75%: 2166, 90%: 2573 (195)
  - to the last try: 5%: 967, 10%: 1016, 25%: 1155, 50%: 1347, 75%: 1562, 90%: 1936 (195); left at it: 5%: -958, 10%: -573, 25%: 140, 50%: 672, 75%: 967, 90%: 1208 (195)
  - all, 12.2% (1,593): 200-300: 9.5% (21); 300-400: 14.3% (21); 400-500: 0.0% (24); 500-600: 3.4% (29); 600-700: 10.0% (30); 700-800: 2.9% (35); 800-900: 11.8% (34); 900-1000: 15.6% (32); 1000-1100: 14.7% (34); 1100-1200: 6.7% (30); 1200-1300: 13.9% (36); 1300-1400: 8.0% (50); 1400-1500: 6.1% (49); 1500-1600: 5.4% (56); 1600-1700: 9.5% (74); 1700-1800: 10.6% (66); 1800-1900: 5.1% (78); 1900-2000: 15.2% (105); 2000-2100: 14.0% (107); 2100-2200: 23.2% (181); 2200-2300: 15.8% (101); 2300-2400: 15.0% (140); 2400-2500: 13.9% (101); 2500-2600: 8.9% (112)
  - covered, 19.4% (253): 2100-2200: 33.3% (21); 2200-2300: 27.3% (22); 2300-2400: 17.8% (45); 2400-2500: 20.7% (58); 2500-2600: 13.0% (54)
- ef-r2first-quiet: 13,513 chains, 80.2% ended in a BAR, after 5%: 1477, 10%: 1523, 25%: 1598, 50%: 1688, 75%: 1785, 90%: 1888 (10835)
  - to the last try: 5%: 951, 10%: 994, 25%: 1066, 50%: 1147, 75%: 1237, 90%: 1327 (10835); left at it: 5%: 412, 10%: 610, 25%: 868, 50%: 1163, 75%: 1365, 90%: 1488 (10835)
  - all, 80.2% (13,513): 800-900: 7.1% (28); 1000-1100: 5.0% (40); 1100-1200: 33.8% (74); 1200-1300: 52.2% (92); 1300-1400: 70.4% (213); 1400-1500: 70.9% (151); 1500-1600: 80.9% (157); 1600-1700: 82.1% (207); 1700-1800: 81.3% (395); 1800-1900: 77.9% (602); 1900-2000: 76.0% (1,030); 2000-2100: 74.7% (1,147); 2100-2200: 76.6% (1,117); 2200-2300: 74.4% (1,436); 2300-2400: 87.4% (1,937); 2400-2500: 79.7% (1,207); 2500-2600: 89.7% (3,520); 2600-2700: 76.1% (46)
  - covered, 81.7% (10,414): 1500-1600: 84.1% (44); 1600-1700: 83.6% (134); 1700-1800: 84.0% (318); 1800-1900: 79.7% (538); 1900-2000: 76.2% (920); 2000-2100: 74.9% (1,007); 2100-2200: 77.8% (938); 2200-2300: 74.0% (1,136); 2300-2400: 88.4% (1,534); 2400-2500: 79.9% (943); 2500-2600: 89.6% (2,764); 2600-2700: 90.5% (21)
- sncs6~-pibulk: 236 chains, 0.0% ended in a BAR, after –
  - to the last try: –; left at it: –
  - all, 0.0% (236): 300-400: 0.0% (26); 400-500: 0.0% (26); 500-600: 0.0% (33); 600-700: 0.0% (27); 700-800: 0.0% (23); 900-1000: 0.0% (22); 1000-1100: 0.0% (31)
  - covered, 0.0% (72): 1000-1100: 0.0% (26)
- sncs6~-bulk: 86 chains, 0.0% ended in a BAR, after –
  - to the last try: –; left at it: –
  - all, 0.0% (86): 
  - covered, 0.0% (20): 
- snef-quiet: 5,600 chains, 53.4% ended in a BAR, after 5%: 1478, 10%: 1524, 25%: 1598, 50%: 1688, 75%: 1788, 90%: 1880 (2991)
  - to the last try: 5%: 951, 10%: 994, 25%: 1059, 50%: 1147, 75%: 1237, 90%: 1327 (2991); left at it: 5%: 314, 10%: 497, 25%: 858, 50%: 1172, 75%: 1361, 90%: 1485 (2991)
  - all, 53.4% (5,600): 100-200: 0.0% (21); 700-800: 0.0% (27); 800-900: 3.3% (30); 900-1000: 2.5% (40); 1000-1100: 8.0% (50); 1100-1200: 11.4% (79); 1200-1300: 22.6% (106); 1300-1400: 39.9% (138); 1400-1500: 42.3% (182); 1500-1600: 35.1% (151); 1600-1700: 34.3% (216); 1700-1800: 38.0% (313); 1800-1900: 39.5% (306); 1900-2000: 37.8% (362); 2000-2100: 44.0% (391); 2100-2200: 36.2% (425); 2200-2300: 63.2% (611); 2300-2400: 57.6% (521); 2400-2500: 76.2% (638); 2500-2600: 89.0% (855); 2600-2700: 81.4% (70)
  - covered, 80.4% (2,079): 1800-1900: 56.8% (44); 1900-2000: 52.5% (101); 2000-2100: 56.6% (143); 2100-2200: 64.3% (98); 2200-2300: 66.2% (228); 2300-2400: 82.5% (189); 2400-2500: 88.5% (357); 2500-2600: 92.4% (805); 2600-2700: 82.6% (69)
- cs6~-bulk: 267 chains, 0.0% ended in a BAR, after –
  - to the last try: –; left at it: –
  - all, 0.0% (267): 300-400: 0.0% (21); 400-500: 0.0% (23); 500-600: 0.0% (28); 600-700: 0.0% (28); 700-800: 0.0% (34); 900-1000: 0.0% (37); 1000-1100: 0.0% (38)
  - covered, 0.0% (45): 
- cs4-quiet: 21,100 chains, 47.3% ended in a BAR, after 5%: 1488, 10%: 1532, 25%: 1612, 50%: 1704, 75%: 1811, 90%: 1919 (9984)
  - to the last try: 5%: 959, 10%: 1003, 25%: 1075, 50%: 1165, 75%: 1255, 90%: 1355 (9984); left at it: 5%: 553, 10%: 663, 25%: 843, 50%: 1064, 75%: 1301, 90%: 1449 (9984)
  - all, 47.3% (21,100): 0-100: 3.6% (28); 100-200: 0.0% (33); 300-400: 0.0% (34); 400-500: 3.6% (28); 500-600: 4.0% (50); 600-700: 0.0% (40); 700-800: 0.0% (47); 800-900: 0.0% (45); 900-1000: 0.0% (55); 1000-1100: 0.0% (53); 1100-1200: 7.2% (69); 1200-1300: 8.0% (50); 1300-1400: 15.2% (66); 1400-1500: 12.6% (119); 1500-1600: 23.5% (196); 1600-1700: 30.1% (362); 1700-1800: 48.3% (567); 1800-1900: 54.6% (966); 1900-2000: 60.7% (1,734); 2000-2100: 52.9% (2,516); 2100-2200: 34.6% (3,389); 2200-2300: 31.6% (3,734); 2300-2400: 48.3% (2,552); 2400-2500: 45.1% (1,476); 2500-2600: 82.2% (2,826); 2600-2700: 65.2% (46)
  - covered, 86.1% (4,344): 1500-1600: 80.0% (20); 1600-1700: 83.8% (80); 1700-1800: 86.5% (170); 1800-1900: 84.9% (252); 1900-2000: 89.0% (210); 2000-2100: 83.6% (177); 2100-2200: 86.4% (118); 2200-2300: 87.3% (166); 2300-2400: 87.3% (569); 2400-2500: 81.3% (476); 2500-2600: 88.2% (2,047)
- newest-ef-quiet: 9,707 chains, 67.5% ended in a BAR, after 5%: 1471, 10%: 1524, 25%: 1604, 50%: 1697, 75%: 1809, 90%: 1940 (6554)
  - to the last try: 5%: 949, 10%: 994, 25%: 1066, 50%: 1156, 75%: 1255, 90%: 1365 (6554); left at it: 5%: 552, 10%: 747, 25%: 990, 50%: 1217, 75%: 1384, 90%: 1494 (6554)
  - all, 67.5% (9,707): 1300-1400: 67.3% (55); 1400-1500: 68.4% (57); 1500-1600: 82.3% (62); 1600-1700: 67.7% (62); 1700-1800: 84.1% (88); 1800-1900: 65.9% (135); 1900-2000: 56.3% (453); 2000-2100: 51.6% (866); 2100-2200: 57.2% (824); 2200-2300: 54.8% (1,596); 2300-2400: 77.2% (1,647); 2400-2500: 64.9% (1,360); 2500-2600: 84.2% (2,269); 2600-2700: 85.0% (113)
  - covered, 67.9% (7,351): 1700-1800: 76.3% (38); 1800-1900: 67.8% (115); 1900-2000: 55.2% (402); 2000-2100: 53.6% (729); 2100-2200: 57.5% (668); 2200-2300: 54.6% (1,249); 2300-2400: 77.9% (1,292); 2400-2500: 66.9% (983); 2500-2600: 84.2% (1,756); 2600-2700: 84.8% (46)
- cs6~-pibulk: 560 chains, 0.0% ended in a BAR, after –
  - to the last try: –; left at it: –
  - all, 0.0% (560): 0-100: 0.0% (25); 100-200: 0.0% (27); 200-300: 0.0% (31); 300-400: 0.0% (40); 400-500: 0.0% (43); 500-600: 0.0% (56); 600-700: 0.0% (47); 700-800: 0.0% (64); 800-900: 0.0% (43); 900-1000: 0.0% (76); 1000-1100: 0.0% (92)
  - covered, 0.0% (126): 900-1000: 0.0% (34); 1000-1100: 0.0% (50)

## 6. The robots: their frames acknowledged, and those the access point gave up (passed over by a BAR)

The access point sends each of these frames after a CTS to itself. Seen: by the sniffer. An unanswered CTS may have been for another device's frame.

| Setting | Robot | Acknowledged exchanges | the CTS seen | the data frame seen | Frames given up | per minute | a try's data frame seen | BARs | with an unanswered CTS since the last acknowledgement | ms since then, median (10th-90th percentile) | Acknowledged, begun with a CF-End | BARs with only a CF-End in the 2 ms before, not the access point | by chance | The commands' frames seen | of these, sent before | with only a CF-End seen before them |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ef-quiet | esp0 | 30,107 | 50.2% | 91.2% | 1542 | 153.6 | 107 | 968 | 153 | 17.2 (15.5-32.9) | 1236 | 908 | 35.0 | 30,449 | 9,525 (31.3%) | 95.3% |
| ef-quiet | esp2 | 35,521 | 96.0% | 56.7% | 80 | 8.0 | 2 | 77 | 25 | 17.5 (12.7-22.1) | 372 | 45 | 2.8 | 20,352 | 3,459 (17.0%) | 94.3% |
| ef-bulk | esp0 | 27,244 | 91.1% | 34.2% | 278 | 27.7 | 1 | 36 | 25 | 109.5 (12.8-624.1) | 250 | 10 | 2.2 | 10,012 | 1,326 (13.2%) | 58.7% |
| ef-bulk | esp2 | 28,345 | 90.9% | 0.8% | 38 | 3.8 | 0 | 32 | 19 | 23.9 (7.3-58.2) | 33 | 9 | 2.0 | 260 | 28 (10.8%) | 32.1% |
| ef-pibulk | esp0 | 22,534 | 88.4% | 8.2% | 52 | 5.2 | 2 | 21 | 9 | 20.0 (10.7-77.2) | 105 | 10 | 1.2 | 2,515 | 277 (11.0%) | 38.3% |
| ef-pibulk | esp2 | 25,236 | 87.1% | 2.3% | 33 | 3.3 | 0 | 31 | 6 | 16.2 (6.7-31.4) | 29 | 8 | 1.8 | 672 | 52 (7.7%) | 57.7% |
| cs6~-quiet | esp0 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 27,410 | 9,663 (35.3%) | 97.0% |
| cs6~-quiet | esp2 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 28,198 | 5,172 (18.3%) | 95.7% |
| ef-r2first-quiet | esp0 | 25,697 | 95.0% | 65.6% | 162 | 16.1 | 7 | 38 | 12 | 17.4 (15.8-39.3) | 428 | 31 | 1.3 | 25,726 | 4,272 (16.6%) | 90.9% |
| ef-r2first-quiet | esp2 | 32,620 | 44.6% | 90.5% | 950 | 94.7 | 9 | 923 | 286 | 17.2 (15.7-18.4) | 1533 | 897 | 32.4 | 30,698 | 9,434 (30.7%) | 96.2% |
| sncs6~-pibulk | esp0 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 269 | 43 (16.0%) | 53.5% |
| sncs6~-pibulk | esp2 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 415 | 32 (7.7%) | 28.1% |
| q0-pibulk | esp0 | 8,526 | 30.0% | 2.8% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 708 | 74 (10.5%) | 0.0% |
| q0-pibulk | esp2 | 9,625 | 31.7% | 4.2% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 1,162 | 54 (4.6%) | 0.0% |
| q0-quiet | esp0 | 28,909 | 92.0% | 0.8% | 2 | 0.2 | 0 | 2 | 1 | 19.9 (17.9-21.8) | 0 | 0 | 0.0 | 589 | 127 (21.6%) | 0.0% |
| q0-quiet | esp2 | 35,470 | 94.5% | 0.0% | 6 | 0.6 | 0 | 6 | 2 | 24.9 (18.9-36.4) | 0 | 0 | 0.0 | 121 | 14 (11.6%) | 0.0% |
| sncs6~-bulk | esp0 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 5,426 | 668 (12.3%) | 56.4% |
| sncs6~-bulk | esp2 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 451 | 44 (9.8%) | 45.5% |
| snef-quiet | esp0 | 5,474 | 38.6% | 88.4% | 412 | 205.2 | 29 | 345 | 202 | 17.3 (15.6-32.9) | 214 | 343 | 9.7 | 5,559 | 1,743 (31.4%) | 96.8% |
| snef-quiet | esp2 | 7,012 | 87.8% | 92.1% | 75 | 37.4 | 0 | 75 | 54 | 17.2 (15.4-18.8) | 113 | 72 | 2.1 | 6,499 | 1,449 (22.3%) | 97.6% |
| q0-bulk | esp0 | 11,965 | 44.9% | 3.1% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 1,078 | 74 (6.9%) | 0.0% |
| q0-bulk | esp2 | 13,415 | 47.6% | 6.5% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 1,817 | 127 (7.0%) | 0.0% |
| cs6~-bulk | esp0 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 4,176 | 498 (11.9%) | 67.5% |
| cs6~-bulk | esp2 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 1,088 | 94 (8.6%) | 35.1% |
| cs4-quiet | esp0 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 31,854 | 9,703 (30.5%) | 96.7% |
| cs4-quiet | esp2 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 15,248 | 2,286 (15.0%) | 94.1% |
| newest-ef-quiet | esp0 | 22,929 | 68.2% | 91.4% | 856 | 85.3 | 111 | 366 | 101 | 17.4 (15.7-93.5) | 682 | 339 | 12.2 | 25,964 | 7,217 (27.8%) | 93.2% |
| newest-ef-quiet | esp2 | 31,667 | 94.1% | 65.8% | 66 | 6.6 | 1 | 65 | 17 | 17.6 (15.8-24.2) | 369 | 49 | 2.2 | 21,138 | 3,903 (18.5%) | 92.6% |
| cs6~-pibulk | esp0 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 258 | 32 (12.4%) | 43.8% |
| cs6~-pibulk | esp2 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 642 | 50 (7.8%) | 22.0% |

## 7. Whose exchanges started with a CF-End

Of the exchanges that the access point began with a CTS to itself and a device's Block Ack ended, how many had started with a CF-End, and how many had waited for one, per device; and the first against the second. The access point's backoff does not know the addressee, so where this ratio is far below the other computers', the overlap cost the device the access point's frame too.

| Setting | Exchanges | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|---|
| ef-quiet | started with a CF-End | 2,695 (269/min) | 2,303 (229/min) | 983 (98/min) | 1,012 (101/min) | 352 (35/min) |
| ef-quiet | waited for one | 2,714 (270/min) | 2,011 (200/min) | 1,302 (130/min) | 8,670 (864/min) | 3,978 (396/min) |
| ef-quiet | ratio | 0.99 | 1.15 | 0.75 | 0.12 | 0.09 |
| ef-bulk | started with a CF-End | 273 (27/min) | 59 (6/min) | 21 (2/min) | 249 (25/min) | 33 (3/min) |
| ef-bulk | waited for one | 301 (30/min) | 124 (12/min) | 52 (5/min) | 2,113 (211/min) | 539 (54/min) |
| ef-bulk | ratio | 0.91 | 0.48 | 0.40 | 0.12 | 0.06 |
| ef-pibulk | started with a CF-End | 148 (15/min) | 38 (4/min) | 22 (2/min) | 103 (10/min) | 25 (2/min) |
| ef-pibulk | waited for one | 337 (34/min) | 292 (29/min) | 56 (6/min) | 1,244 (124/min) | 585 (58/min) |
| ef-pibulk | ratio | 0.44 | 0.13 | 0.39 | 0.08 | 0.04 |
| cs6~-quiet | started with a CF-End | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) |
| cs6~-quiet | waited for one | 3 (0/min) | 2 (0/min) | 4 (0/min) | 0 (0/min) | 0 (0/min) |
| cs6~-quiet | ratio | 0.00 | 0.00 | 0.00 | – | – |
| ef-r2first-quiet | started with a CF-End | 2,903 (289/min) | 2,486 (248/min) | 1,056 (105/min) | 403 (40/min) | 1,101 (110/min) |
| ef-r2first-quiet | waited for one | 2,458 (245/min) | 1,803 (180/min) | 1,042 (104/min) | 3,286 (327/min) | 8,858 (883/min) |
| ef-r2first-quiet | ratio | 1.18 | 1.38 | 1.01 | 0.12 | 0.12 |
| sncs6~-pibulk | started with a CF-End | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) |
| sncs6~-pibulk | waited for one | 23 (2/min) | 279 (28/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) |
| sncs6~-pibulk | ratio | 0.00 | 0.00 | – | – | – |
| sncs6~-bulk | started with a CF-End | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) |
| sncs6~-bulk | waited for one | 31 (3/min) | 19 (2/min) | 3 (0/min) | 0 (0/min) | 0 (0/min) |
| sncs6~-bulk | ratio | 0.00 | 0.00 | 0.00 | – | – |
| snef-quiet | started with a CF-End | 580 (289/min) | 436 (217/min) | 97 (48/min) | 136 (68/min) | 107 (53/min) |
| snef-quiet | waited for one | 130 (65/min) | 234 (117/min) | 97 (48/min) | 1,314 (654/min) | 1,047 (521/min) |
| snef-quiet | ratio | 4.46 | 1.86 | 1.00 | 0.10 | 0.10 |
| cs6~-bulk | started with a CF-End | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) |
| cs6~-bulk | waited for one | 19 (2/min) | 18 (2/min) | 5 (0/min) | 0 (0/min) | 0 (0/min) |
| cs6~-bulk | ratio | 0.00 | 0.00 | 0.00 | – | – |
| cs4-quiet | started with a CF-End | 2,252 (224/min) | 2,044 (204/min) | 778 (78/min) | 0 (0/min) | 0 (0/min) |
| cs4-quiet | waited for one | 2,486 (248/min) | 2,058 (205/min) | 1,140 (114/min) | 0 (0/min) | 0 (0/min) |
| cs4-quiet | ratio | 0.91 | 0.99 | 0.68 | – | – |
| newest-ef-quiet | started with a CF-End | 2,182 (217/min) | 2,190 (218/min) | 838 (83/min) | 562 (56/min) | 331 (33/min) |
| newest-ef-quiet | waited for one | 2,856 (285/min) | 2,371 (236/min) | 1,737 (173/min) | 5,412 (539/min) | 4,590 (457/min) |
| newest-ef-quiet | ratio | 0.76 | 0.92 | 0.48 | 0.10 | 0.07 |
| cs6~-pibulk | started with a CF-End | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) |
| cs6~-pibulk | waited for one | 22 (2/min) | 190 (19/min) | 10 (1/min) | 0 (0/min) | 0 (0/min) |
| cs6~-pibulk | ratio | 0.00 | 0.00 | 0.00 | – | – |

The median strength at the sniffer (dBm), of the laptop's RTS and of the others' Block Acks:

- ef-quiet: laptop -38, ap -58, opi14 -68, opi20 -62, opi21 -62, esp0 -67, esp2 -56
- ef-bulk: laptop -38, ap -58, opi14 -68, opi20 -62, opi21 -62, esp0 -69, esp2 -56
- ef-pibulk: laptop -38, ap -58, opi14 -68, opi20 -62, opi21 -61, esp0 -72, esp2 -56
- cs6~-quiet: laptop -38, ap -58, opi14 -68, opi20 -62, opi21 -62, esp0 -79
- ef-r2first-quiet: laptop -38, ap -58, opi14 -68, opi20 -62, opi21 -62, esp0 -65, esp2 -56
- sncs6~-pibulk: laptop -38, ap -58, opi14 -68, opi20 -62, opi21 -61
- sncs6~-bulk: laptop -38, ap -58, opi14 -69, opi20 -62, opi21 -61
- snef-quiet: laptop -38, ap -58, opi14 -68, opi20 -63, opi21 -60, esp0 -80, esp2 -58
- cs6~-bulk: laptop -38, ap -58, opi14 -68, opi20 -62, opi21 -61
- cs4-quiet: laptop -38, ap -58, opi14 -68, opi20 -62, opi21 -61
- newest-ef-quiet: laptop -38, ap -57, opi14 -68, opi20 -61, opi21 -62, esp0 -73, esp2 -56
- cs6~-pibulk: laptop -38, ap -58, opi14 -68, opi20 -62, opi21 -62

## 8. Per run

| Run | waited: share; answered | hidden exchange: share; answered | hidden first try: share; answered | hidden try to a robot: share; answered | late first try: share; answered | late: share; answered | idle: share; answered |
|---|---|---|---|---|---|---|---|
| cs4-quiet-r1 | 46.0%; 63.0% (2,618) | 11.3%; 10.5% (392) | 1.2%; 24.1% (79) | 12.8%; 6.0% (613) | 2.7%; 43.0% (86) | 8.6%; 24.1% (411) | 15.0%; 48.3% (207) |
| cs4-quiet-r10 | 40.4%; 71.5% (2,656) | 10.9%; 18.5% (465) | 0.6%; 29.4% (51) | 8.8%; 7.6% (432) | 3.7%; 46.7% (122) | 4.3%; 39.0% (251) | 29.3%; 51.4% (107) |
| cs4-quiet-r2 | 42.0%; 66.8% (2,395) | 10.8%; 14.9% (424) | 0.9%; 26.6% (64) | 13.2%; 5.4% (613) | 3.3%; 53.7% (134) | 5.5%; 32.0% (266) | 22.0%; 54.5% (132) |
| cs4-quiet-r3 | 44.7%; 67.9% (2,709) | 11.1%; 13.8% (487) | 1.0%; 17.2% (64) | 10.3%; 4.0% (503) | 3.2%; 43.3% (90) | 7.5%; 27.0% (371) | 19.9%; 58.8% (272) |
| cs4-quiet-r4 | 44.6%; 69.2% (2,597) | 12.8%; 12.3% (514) | 1.0%; 22.4% (67) | 9.4%; 4.7% (450) | 3.3%; 35.7% (42) | 7.9%; 22.5% (377) | 19.1%; 60.6% (94) |
| cs4-quiet-r5 | 46.4%; 68.8% (2,766) | 11.2%; 15.2% (473) | 1.0%; 19.0% (63) | 10.1%; 4.3% (493) | 3.6%; 36.7% (79) | 9.1%; 24.9% (433) | 16.3%; 40.8% (120) |
| cs4-quiet-r6 | 46.3%; 69.5% (2,565) | 13.1%; 15.4% (547) | 1.3%; 24.7% (89) | 10.2%; 4.3% (490) | 3.7%; 47.4% (97) | 8.9%; 24.2% (392) | 14.5%; 53.3% (137) |
| cs4-quiet-r7 | 46.6%; 69.0% (2,588) | 13.6%; 14.2% (586) | 1.6%; 24.3% (111) | 9.5%; 7.4% (485) | 4.6%; 49.2% (128) | 7.1%; 31.7% (366) | 14.3%; 46.9% (81) |
| cs4-quiet-r8 | 42.3%; 67.2% (2,596) | 11.1%; 18.0% (467) | 1.0%; 25.3% (75) | 10.6%; 4.9% (513) | 3.0%; 37.5% (80) | 6.1%; 33.8% (299) | 23.4%; 57.5% (127) |
| cs4-quiet-r9 | 40.9%; 65.5% (2,495) | 11.3%; 14.3% (454) | 1.0%; 26.8% (71) | 9.5%; 5.0% (463) | 2.6%; 39.0% (59) | 6.4%; 24.7% (308) | 26.3%; 63.0% (138) |
| cs6-bulk-r1 | 21.6%; 94.1% (357) | 1.3%; 0.0% (7) | 2.9%; 89.9% (109) | 0.0%; – | 0.1%; – | 9.8%; 92.0% (162) | 62.6%; 89.7% (368) |
| cs6-bulk-r10 | 20.5%; 98.9% (272) | 2.0%; 25.0% (4) | 2.8%; 89.0% (100) | 1.6%; 0.0% (1) | 0.1%; 100.0% (1) | 9.4%; 96.8% (126) | 61.8%; 92.1% (265) |
| cs6-bulk-r2 | 14.3%; 91.1% (179) | 1.4%; 66.7% (3) | 1.5%; 90.4% (52) | 0.0%; – | 0.0%; – | 7.1%; 94.4% (90) | 74.8%; 90.5% (210) |
| cs6-bulk-r3 | 24.3%; 95.6% (320) | 2.7%; 50.0% (4) | 3.1%; 91.3% (115) | 2.5%; 66.7% (3) | 0.3%; – | 9.6%; 92.3% (130) | 56.2%; 89.7% (301) |
| cs6-bulk-r4 | 21.3%; 95.6% (344) | 2.0%; 0.0% (1) | 3.0%; 91.1% (112) | 0.4%; – | 0.0%; – | 9.6%; 90.1% (141) | 61.7%; 90.7% (323) |
| cs6-bulk-r5 | 23.0%; 97.7% (354) | 1.0%; 33.3% (3) | 2.7%; 92.2% (102) | 0.1%; – | 0.0%; – | 10.6%; 93.5% (168) | 61.0%; 94.5% (401) |
| cs6-bulk-r6 | 22.9%; 99.2% (357) | 1.1%; 0.0% (2) | 3.6%; 90.9% (132) | 0.2%; – | 0.1%; – | 10.7%; 95.2% (145) | 59.8%; 93.1% (391) |
| cs6-bulk-r7 | 18.3%; 100.0% (251) | 1.9%; 33.3% (6) | 2.3%; 86.6% (82) | 0.5%; – | 0.1%; 100.0% (1) | 9.6%; 96.0% (126) | 66.0%; 93.8% (322) |
| cs6-bulk-r8 | 21.6%; 97.3% (301) | 1.7%; 66.7% (3) | 2.9%; 93.5% (107) | 0.3%; 100.0% (1) | 0.0%; – | 9.6%; 95.9% (123) | 62.5%; 92.1% (304) |
| cs6-bulk-r9 | 17.8%; 99.0% (304) | 1.2%; 66.7% (3) | 3.1%; 92.2% (115) | 0.6%; 100.0% (2) | 0.1%; – | 8.9%; 92.7% (124) | 66.5%; 91.7% (351) |
| cs6-pibulk-r1 | 22.9%; 97.5% (406) | 0.7%; 0.0% (1) | 4.6%; 84.2% (165) | 0.0%; – | 0.0%; – | 11.5%; 90.8% (195) | 58.9%; 92.3% (493) |
| cs6-pibulk-r10 | 14.7%; 99.4% (335) | 0.5%; 100.0% (2) | 3.1%; 95.7% (139) | 0.0%; – | 0.0%; – | 7.0%; 90.2% (163) | 73.4%; 89.7% (407) |
| cs6-pibulk-r2 | 13.6%; 93.4% (226) | 0.7%; 50.0% (4) | 2.1%; 84.9% (73) | 0.0%; – | 0.0%; – | 8.8%; 86.4% (162) | 73.2%; 89.9% (337) |
| cs6-pibulk-r3 | 21.1%; 92.1% (429) | 0.9%; 50.0% (2) | 3.6%; 88.5% (139) | 0.0%; – | 0.0%; – | 11.0%; 89.0% (209) | 61.9%; 89.4% (490) |
| cs6-pibulk-r4 | 23.1%; 97.6% (425) | 1.2%; 0.0% (5) | 4.3%; 83.5% (158) | 0.0%; – | 0.0%; – | 12.3%; 92.4% (238) | 57.4%; 91.3% (576) |
| cs6-pibulk-r5 | 22.0%; 97.4% (423) | 0.9%; 33.3% (3) | 4.1%; 87.2% (149) | 0.0%; – | 0.0%; – | 12.2%; 92.1% (240) | 58.9%; 90.6% (576) |
| cs6-pibulk-r6 | 21.2%; 98.8% (417) | 0.6%; 0.0% (4) | 4.9%; 84.3% (178) | 0.0%; – | 0.0%; 0.0% (1) | 12.6%; 93.2% (251) | 58.6%; 92.8% (611) |
| cs6-pibulk-r7 | 22.8%; 98.9% (473) | 1.3%; 26.7% (15) | 3.9%; 91.0% (144) | 0.2%; – | 0.1%; 100.0% (1) | 11.3%; 91.2% (227) | 59.0%; 90.2% (582) |
| cs6-pibulk-r8 | 14.9%; 93.7% (349) | 1.0%; 37.5% (8) | 3.2%; 86.9% (137) | 0.0%; – | 0.0%; – | 7.5%; 89.2% (166) | 71.7%; 89.0% (410) |
| cs6-pibulk-r9 | 15.1%; 99.7% (358) | 0.4%; 20.0% (5) | 3.1%; 88.4% (147) | 0.0%; – | 0.0%; – | 7.0%; 94.9% (157) | 73.1%; 92.2% (410) |
| cs6-quiet-r1 | 39.6%; – | 15.2%; – | 0.0%; – | 11.8%; – | 2.7%; – | 6.9%; – | 14.7%; – |
| cs6-quiet-r10 | 39.5%; – | 13.3%; – | 0.0%; – | 11.5%; 0.0% (1) | 2.4%; – | 4.8%; – | 28.4%; – |
| cs6-quiet-r2 | 36.2%; – | 19.6%; – | 0.0%; – | 17.6%; – | 3.1%; – | 8.4%; – | 15.1%; – |
| cs6-quiet-r3 | 35.2%; – | 17.1%; – | 0.0%; – | 16.7%; – | 2.6%; – | 6.8%; – | 21.6%; – |
| cs6-quiet-r4 | 41.2%; – | 14.8%; – | 0.0%; – | 16.9%; – | 2.1%; – | 6.2%; – | 18.6%; – |
| cs6-quiet-r5 | 37.5%; – | 16.0%; – | 0.0%; – | 15.3%; – | 4.5%; – | 6.6%; – | 17.8%; – |
| cs6-quiet-r6 | 38.7%; – | 16.3%; – | 0.0%; – | 21.0%; – | 4.0%; – | 5.1%; – | 14.9%; – |
| cs6-quiet-r7 | 35.3%; – | 22.4%; – | 0.0%; – | 18.2%; – | 3.9%; – | 6.3%; – | 13.8%; – |
| cs6-quiet-r8 | 35.0%; – | 17.5%; – | 0.0%; – | 15.6%; – | 3.0%; – | 4.8%; – | 24.0%; – |
| cs6-quiet-r9 | 38.1%; – | 16.9%; – | 0.0%; – | 13.8%; – | 2.7%; – | 5.5%; – | 23.0%; – |
| ef-bulk-r1 | 13.8%; 96.3% (731) | 1.1%; 29.8% (47) | 1.8%; 74.4% (78) | 0.1%; 20.0% (5) | 0.0%; 100.0% (1) | 8.3%; 80.1% (372) | 73.7%; 87.3% (780) |
| ef-bulk-r10 | 21.5%; 99.3% (1,336) | 1.9%; 29.2% (89) | 4.1%; 89.0% (155) | 0.9%; 29.5% (44) | 0.2%; 60.0% (10) | 10.7%; 74.3% (610) | 58.8%; 93.6% (796) |
| ef-bulk-r2 | 18.7%; 95.9% (1,063) | 1.9%; 32.5% (77) | 2.9%; 86.2% (123) | 0.6%; 24.1% (29) | 0.1%; 90.9% (11) | 12.0%; 71.8% (564) | 62.2%; 85.3% (607) |
| ef-bulk-r3 | 23.1%; 97.7% (1,450) | 1.5%; 18.2% (77) | 4.1%; 90.6% (171) | 2.5%; 28.5% (144) | 0.6%; 85.4% (41) | 9.7%; 79.9% (538) | 56.4%; 88.1% (733) |
| ef-bulk-r4 | 23.3%; 99.0% (1,338) | 1.7%; 27.7% (94) | 3.8%; 93.1% (145) | 1.2%; 31.3% (67) | 0.3%; 90.9% (11) | 9.8%; 83.1% (520) | 58.3%; 92.6% (853) |
| ef-bulk-r5 | 25.5%; 98.7% (1,571) | 1.8%; 25.3% (91) | 3.3%; 86.2% (123) | 1.7%; 38.0% (92) | 0.3%; 92.0% (25) | 11.3%; 76.6% (565) | 53.9%; 93.3% (756) |
| ef-bulk-r6 | 23.4%; 99.4% (1,336) | 2.0%; 29.1% (86) | 3.4%; 92.8% (138) | 1.8%; 37.9% (95) | 0.5%; 92.7% (41) | 10.6%; 84.0% (518) | 56.3%; 91.9% (744) |
| ef-bulk-r7 | 17.5%; 97.8% (947) | 2.3%; 34.4% (122) | 2.5%; 90.2% (112) | 0.2%; 41.7% (12) | 0.1%; 88.9% (9) | 9.9%; 78.7% (525) | 65.4%; 92.8% (696) |
| ef-bulk-r8 | 25.2%; 97.8% (1,521) | 1.8%; 18.5% (81) | 3.6%; 91.4% (152) | 1.4%; 35.9% (92) | 0.2%; 100.0% (18) | 11.8%; 80.8% (613) | 53.9%; 92.1% (799) |
| ef-bulk-r9 | 20.8%; 99.2% (1,174) | 1.7%; 28.7% (87) | 4.3%; 94.4% (161) | 1.2%; 32.3% (65) | 0.2%; 88.9% (9) | 10.7%; 77.0% (538) | 59.3%; 89.2% (733) |
| ef-pibulk-r1 | 19.3%; 94.4% (641) | 0.9%; 38.7% (31) | 3.7%; 85.2% (122) | 0.3%; 30.0% (10) | 0.1%; 100.0% (4) | 11.9%; 84.3% (351) | 61.6%; 90.8% (652) |
| ef-pibulk-r10 | 15.0%; 97.8% (762) | 1.0%; 33.9% (56) | 3.2%; 85.1% (148) | 0.0%; 50.0% (2) | 0.0%; – | 9.8%; 82.6% (471) | 69.4%; 92.7% (991) |
| ef-pibulk-r2 | 19.6%; 91.6% (1,049) | 0.6%; 22.2% (27) | 3.6%; 83.9% (155) | 0.1%; 66.7% (6) | 0.0%; 50.0% (2) | 14.6%; 69.6% (836) | 59.2%; 85.6% (1,044) |
| ef-pibulk-r3 | 24.5%; 97.8% (1,246) | 1.1%; 41.5% (53) | 4.3%; 86.6% (164) | 0.2%; 25.0% (12) | 0.1%; 100.0% (4) | 11.6%; 78.7% (595) | 54.8%; 88.8% (1,040) |
| ef-pibulk-r4 | 21.2%; 96.6% (1,132) | 0.9%; 33.3% (57) | 4.2%; 87.5% (200) | 0.6%; 53.8% (39) | 0.1%; 80.0% (5) | 10.8%; 77.9% (629) | 60.2%; 91.9% (960) |
| ef-pibulk-r5 | 22.7%; 99.2% (1,264) | 0.8%; 38.3% (47) | 4.6%; 91.2% (182) | 0.1%; 66.7% (3) | 0.0%; 100.0% (1) | 13.0%; 83.5% (674) | 56.7%; 90.1% (1,155) |
| ef-pibulk-r6 | 23.6%; 98.6% (1,249) | 1.1%; 31.7% (60) | 5.5%; 88.6% (210) | 0.0%; – | 0.0%; – | 12.2%; 82.1% (580) | 55.0%; 90.8% (1,122) |
| ef-pibulk-r7 | 23.5%; 99.0% (1,253) | 0.8%; 25.6% (43) | 4.7%; 91.6% (191) | 0.5%; 40.0% (30) | 0.3%; 100.0% (17) | 11.9%; 80.3% (624) | 56.1%; 92.7% (1,213) |
| ef-pibulk-r8 | 17.2%; 96.7% (890) | 1.2%; 32.8% (61) | 4.3%; 85.9% (191) | 0.2%; 40.0% (5) | 0.0%; – | 11.2%; 77.2% (545) | 63.7%; 92.1% (1,000) |
| ef-pibulk-r9 | 17.0%; 98.4% (886) | 1.0%; 33.3% (57) | 3.9%; 89.1% (174) | 0.4%; 48.0% (25) | 0.1%; 85.7% (7) | 9.6%; 85.9% (495) | 65.7%; 92.3% (896) |
| ef-quiet-r1 | 38.9%; 97.5% (2,596) | 10.8%; 8.4% (381) | 1.8%; 28.9% (114) | 10.4%; 8.3% (434) | 1.7%; 79.8% (109) | 8.3%; 45.2% (436) | 25.6%; 74.4% (606) |
| ef-quiet-r10 | 43.0%; 99.9% (2,543) | 12.6%; 16.6% (529) | 1.7%; 31.0% (129) | 10.1%; 5.6% (431) | 1.4%; 81.8% (55) | 6.4%; 35.1% (313) | 22.5%; 68.3% (123) |
| ef-quiet-r2 | 40.9%; 98.5% (2,114) | 10.8%; 16.3% (404) | 1.7%; 20.0% (100) | 8.0%; 10.8% (323) | 2.0%; 65.8% (79) | 9.0%; 25.4% (397) | 15.2%; 67.7% (130) |
| ef-quiet-r3 | 44.7%; 99.6% (2,197) | 15.9%; 14.9% (623) | 1.9%; 32.6% (132) | 11.4%; 4.5% (491) | 1.4%; 61.5% (39) | 7.7%; 26.9% (360) | 13.9%; 47.0% (132) |
| ef-quiet-r4 | 49.1%; 99.8% (2,523) | 14.5%; 14.6% (583) | 1.4%; 32.0% (103) | 11.3%; 7.2% (502) | 1.5%; 83.9% (56) | 7.8%; 26.3% (353) | 11.5%; 45.7% (129) |
| ef-quiet-r5 | 49.4%; 99.6% (2,394) | 13.6%; 16.2% (560) | 2.3%; 32.7% (168) | 11.0%; 8.4% (489) | 1.6%; 68.3% (60) | 7.8%; 33.9% (380) | 12.1%; 53.4% (131) |
| ef-quiet-r6 | 50.6%; 99.8% (2,419) | 14.5%; 15.7% (616) | 1.7%; 28.9% (121) | 10.8%; 7.0% (503) | 1.2%; 63.4% (41) | 8.4%; 31.4% (411) | 10.2%; 53.6% (112) |
| ef-quiet-r7 | 51.3%; 99.9% (2,559) | 13.3%; 14.6% (567) | 2.0%; 30.7% (140) | 10.0%; 3.3% (460) | 1.7%; 66.7% (36) | 7.5%; 34.6% (393) | 11.2%; 43.9% (123) |
| ef-quiet-r8 | 46.1%; 99.8% (2,453) | 13.6%; 15.6% (578) | 1.6%; 31.6% (117) | 12.6%; 5.3% (601) | 1.6%; 72.2% (54) | 6.3%; 39.0% (315) | 14.2%; 49.7% (147) |
| ef-quiet-r9 | 40.9%; 99.7% (2,119) | 16.3%; 17.4% (621) | 1.6%; 28.8% (118) | 11.1%; 4.8% (456) | 1.0%; 66.7% (33) | 6.6%; 29.2% (332) | 20.4%; 52.0% (100) |
| ef-r2first-quiet-r1 | 46.6%; 99.3% (2,569) | 14.4%; 13.5% (541) | 2.0%; 33.1% (136) | 12.9%; 8.3% (577) | 1.7%; 73.9% (69) | 6.5%; 36.2% (287) | 13.1%; 58.8% (199) |
| ef-r2first-quiet-r10 | 42.8%; 99.6% (2,611) | 13.1%; 19.9% (478) | 1.6%; 32.5% (123) | 11.3%; 5.4% (479) | 1.0%; 65.1% (43) | 5.0%; 41.3% (247) | 23.0%; 58.0% (138) |
| ef-r2first-quiet-r2 | 40.9%; 98.0% (2,194) | 13.6%; 12.5% (502) | 2.2%; 27.5% (142) | 10.7%; 9.7% (483) | 2.5%; 62.2% (148) | 8.2%; 34.5% (432) | 18.8%; 73.2% (310) |
| ef-r2first-quiet-r3 | 46.7%; 99.7% (2,352) | 16.1%; 11.3% (629) | 2.0%; 21.3% (127) | 10.7%; 5.8% (451) | 1.6%; 73.8% (65) | 7.7%; 26.1% (345) | 12.5%; 53.1% (130) |
| ef-r2first-quiet-r4 | 47.3%; 99.8% (2,147) | 15.7%; 17.9% (659) | 1.8%; 30.1% (123) | 11.5%; 5.7% (494) | 1.7%; 70.8% (48) | 7.9%; 29.9% (375) | 11.9%; 67.7% (167) |
| ef-r2first-quiet-r5 | 43.0%; 99.5% (1,730) | 18.3%; 14.9% (652) | 2.2%; 23.0% (135) | 13.4%; 4.4% (543) | 1.8%; 50.0% (50) | 8.8%; 27.8% (353) | 9.8%; 41.4% (87) |
| ef-r2first-quiet-r6 | 49.5%; 99.8% (2,403) | 15.1%; 13.5% (607) | 1.7%; 33.6% (131) | 11.4%; 5.3% (545) | 1.6%; 78.0% (41) | 6.6%; 29.4% (320) | 11.5%; 53.8% (117) |
| ef-r2first-quiet-r7 | 46.7%; 99.5% (2,215) | 15.6%; 12.6% (586) | 1.8%; 22.7% (110) | 12.1%; 6.9% (536) | 1.8%; 79.2% (53) | 7.5%; 24.0% (341) | 11.9%; 49.2% (177) |
| ef-r2first-quiet-r8 | 44.4%; 99.4% (2,454) | 13.8%; 15.0% (493) | 2.1%; 21.4% (140) | 11.6%; 5.1% (494) | 1.4%; 74.6% (67) | 5.4%; 37.9% (264) | 18.7%; 44.4% (153) |
| ef-r2first-quiet-r9 | 40.3%; 99.8% (2,170) | 13.4%; 19.1% (528) | 1.7%; 34.6% (130) | 11.8%; 7.6% (514) | 1.7%; 70.4% (71) | 5.6%; 30.1% (269) | 23.6%; 75.1% (217) |
| newest-ef-quiet-r1 | 51.1%; 99.7% (1,937) | 12.1%; 10.5% (382) | 1.6%; 27.4% (106) | 9.7%; 5.9% (410) | 1.4%; 37.1% (35) | 8.0%; 20.0% (230) | 11.6%; 59.2% (76) |
| newest-ef-quiet-r10 | 40.6%; 99.8% (1,551) | 13.0%; 10.8% (343) | 1.5%; 36.3% (113) | 9.0%; 4.5% (337) | 1.5%; 67.4% (46) | 8.2%; 26.9% (264) | 23.5%; 59.2% (71) |
| newest-ef-quiet-r2 | 46.4%; 99.7% (1,509) | 11.6%; 8.9% (336) | 1.7%; 36.7% (120) | 8.3%; 7.3% (330) | 1.3%; 41.7% (24) | 10.0%; 22.3% (314) | 16.5%; 71.8% (85) |
| newest-ef-quiet-r3 | 52.7%; 99.7% (1,804) | 11.0%; 11.9% (394) | 1.2%; 44.3% (97) | 10.5%; 5.4% (448) | 1.7%; 40.0% (30) | 7.1%; 28.2% (220) | 11.0%; 48.7% (76) |
| newest-ef-quiet-r4 | 49.6%; 99.9% (1,499) | 14.3%; 11.4% (431) | 1.9%; 33.3% (129) | 10.7%; 3.6% (417) | 1.5%; 47.6% (21) | 8.4%; 21.9% (256) | 8.8%; 42.0% (69) |
| newest-ef-quiet-r5 | 51.5%; 99.7% (1,718) | 12.2%; 9.8% (389) | 1.8%; 36.2% (130) | 8.8%; 6.6% (361) | 1.3%; 63.3% (30) | 10.2%; 25.5% (290) | 9.8%; 74.4% (121) |
| newest-ef-quiet-r6 | 50.9%; 99.9% (1,991) | 9.5%; 11.0% (336) | 1.5%; 41.1% (112) | 10.0%; 8.1% (458) | 2.6%; 53.2% (77) | 7.3%; 34.2% (219) | 13.2%; 82.2% (191) |
| newest-ef-quiet-r7 | 52.7%; 99.9% (1,831) | 12.0%; 11.0% (346) | 1.7%; 43.8% (130) | 9.4%; 7.6% (397) | 1.7%; 64.7% (34) | 9.0%; 26.9% (275) | 9.4%; 63.1% (65) |
| newest-ef-quiet-r8 | 44.7%; 98.6% (1,673) | 12.4%; 9.0% (277) | 2.7%; 35.5% (166) | 3.7%; 12.1% (140) | 0.7%; 80.0% (25) | 16.1%; 67.3% (566) | 16.8%; 85.0% (187) |
| newest-ef-quiet-r9 | 39.6%; 99.6% (1,481) | 13.0%; 8.2% (378) | 1.4%; 47.4% (114) | 9.5%; 6.5% (355) | 1.6%; 57.1% (42) | 6.7%; 34.5% (197) | 25.4%; 64.2% (53) |
| sncs6-bulk-r1 | 28.6%; 99.8% (587) | 0.8%; 25.0% (4) | 3.3%; 96.9% (129) | 0.7%; 0.0% (1) | 0.3%; 100.0% (2) | 10.4%; 98.8% (242) | 54.7%; 89.2% (240) |
| sncs6-bulk-r10 | 28.9%; 99.6% (501) | 1.3%; 33.3% (6) | 3.6%; 98.5% (130) | 0.7%; 0.0% (1) | 0.1%; 100.0% (1) | 9.4%; 97.8% (178) | 54.9%; 92.5% (173) |
| sncs6-bulk-r2 | 16.5%; 100.0% (229) | 2.4%; 42.9% (7) | 1.5%; 96.4% (56) | 0.5%; – | 0.1%; – | 12.0%; 97.6% (207) | 66.4%; 90.8% (228) |
| sncs6-bulk-r3 | 29.0%; 99.0% (584) | 0.5%; – | 2.9%; 99.1% (112) | 0.1%; – | 0.0%; – | 10.7%; 95.6% (229) | 55.7%; 86.4% (221) |
| sncs6-bulk-r4 | 27.0%; 99.6% (510) | 1.4%; 40.0% (5) | 3.8%; 100.0% (138) | 0.1%; 100.0% (1) | 0.0%; – | 10.3%; 99.0% (210) | 56.1%; 91.2% (193) |
| sncs6-bulk-r5 | 24.0%; 98.7% (389) | 2.5%; 28.6% (7) | 1.8%; 98.5% (68) | 0.8%; 100.0% (1) | 0.2%; – | 10.8%; 98.0% (197) | 58.7%; 90.9% (187) |
| sncs6-bulk-r6 | 28.9%; 99.2% (390) | 2.7%; 28.6% (7) | 2.8%; 95.4% (109) | 0.3%; 0.0% (1) | 0.1%; 100.0% (1) | 12.5%; 97.6% (206) | 52.2%; 95.1% (203) |
| sncs6-bulk-r7 | 25.9%; 99.6% (448) | 2.5%; 66.7% (3) | 2.6%; 96.9% (96) | 1.3%; 0.0% (2) | 0.2%; – | 10.3%; 97.6% (164) | 55.8%; 91.8% (182) |
| sncs6-bulk-r8 | 33.0%; 99.3% (597) | 1.2%; 0.0% (2) | 2.8%; 100.0% (105) | 0.2%; 100.0% (1) | 0.1%; – | 13.4%; 99.2% (255) | 48.4%; 92.7% (219) |
| sncs6-bulk-r9 | 28.0%; 100.0% (487) | 1.6%; 0.0% (2) | 3.4%; 99.2% (124) | 1.6%; 50.0% (2) | 0.2%; 100.0% (2) | 10.2%; 97.4% (192) | 54.0%; 88.6% (185) |
| sncs6-pibulk-r1 | 23.5%; 99.8% (433) | 1.2%; 57.1% (7) | 3.8%; 91.5% (117) | 0.3%; 0.0% (3) | 0.0%; – | 12.8%; 96.9% (293) | 57.5%; 94.1% (303) |
| sncs6-pibulk-r10 | 20.0%; 99.1% (563) | 0.7%; 50.0% (8) | 4.2%; 91.0% (177) | 0.0%; – | 0.0%; – | 10.0%; 95.4% (305) | 64.3%; 92.5% (334) |
| sncs6-pibulk-r2 | 23.9%; 99.4% (621) | 0.6%; 40.0% (5) | 5.1%; 95.8% (192) | 0.0%; – | 0.0%; – | 12.2%; 96.8% (347) | 57.1%; 92.6% (421) |
| sncs6-pibulk-r3 | 25.0%; 99.6% (528) | 1.4%; 14.3% (7) | 4.5%; 85.6% (153) | 0.2%; – | 0.0%; – | 14.6%; 97.5% (356) | 52.8%; 89.4% (387) |
| sncs6-pibulk-r4 | 21.3%; 99.7% (588) | 0.6%; 33.3% (3) | 4.9%; 95.6% (205) | 0.0%; – | 0.0%; – | 12.0%; 98.0% (399) | 59.9%; 95.0% (457) |
| sncs6-pibulk-r5 | 26.8%; 99.4% (673) | 0.4%; 50.0% (2) | 4.7%; 91.1% (168) | 0.0%; – | 0.0%; – | 15.3%; 96.2% (422) | 51.6%; 94.3% (509) |
| sncs6-pibulk-r6 | 25.1%; 99.2% (643) | 0.9%; 0.0% (2) | 5.3%; 92.8% (194) | 0.1%; 0.0% (1) | 0.0%; – | 15.4%; 97.7% (439) | 52.0%; 93.7% (474) |
| sncs6-pibulk-r7 | 28.5%; 99.0% (679) | 1.4%; 40.0% (10) | 4.7%; 91.9% (161) | 0.0%; – | 0.0%; – | 13.8%; 97.1% (374) | 50.1%; 94.1% (460) |
| sncs6-pibulk-r8 | 17.8%; 99.2% (505) | 0.5%; 0.0% (1) | 4.2%; 94.3% (174) | 0.0%; – | 0.0%; – | 10.7%; 96.8% (317) | 65.7%; 94.7% (398) |
| sncs6-pibulk-r9 | 18.1%; 99.4% (531) | 0.6%; 0.0% (2) | 3.7%; 91.3% (161) | 0.0%; – | 0.0%; – | 9.4%; 98.2% (272) | 67.4%; 94.3% (334) |
| snef-quiet-r1 | 36.7%; 81.6% (3,122) | 20.1%; 24.9% (1,415) | 2.7%; 42.3% (239) | 11.8%; 4.5% (558) | 0.9%; 84.2% (38) | 3.2%; 21.3% (169) | 16.1%; 44.4% (180) |
| snef-quiet-r2 | 40.8%; 64.1% (2,857) | 22.8%; 23.3% (1,488) | 1.5%; 34.5% (119) | 12.8%; 2.8% (494) | 0.7%; 52.9% (17) | 2.8%; 23.5% (153) | 14.7%; 35.0% (177) |
