# The access point's frames at the laptop's CF-Ends

## 1. Timing (us, start of a frame to start of the next)

A Block Ack takes 32 us at 24 Mbit/s, a CF-End 52 us at 6 Mbit/s, each with 6 us of signal extension; one PIFS is 19 us. So a CF-End one PIFS after the Block Ack starts 57 us after it, and a station that waits one PIFS and k slots after the CF-End starts 77 + 9k us after it.

- ef-quiet
  - the access point's Block Ack to the CF-End: 56: 9, 57: 2428, 58: 3617, 59: 13, 68: 1, 69: 127, 70: 98, 74: 1, 110: 1 (of 6295)
  - the CF-End to the access point's next frame, where that is the first seen: 77: 48, 78: 786, 86: 49, 87: 900, 95: 52, 96: 706, 104: 41, 105: 442, 114: 257, 123: 244, 132: 187, 141: 79 (of 4176)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 124: 95, 131: 3504, 132: 1523, 134: 63, 135: 76, 138: 234, 139: 246, 145: 117, 146: 275, 160: 201, 167: 77, 175: 67 (of 6849)
  - the CF-End to a computer's Block Ack, nothing seen between them: 125: 3, 131: 158, 132: 108, 134: 8, 135: 10, 137: 3, 138: 5, 139: 15, 145: 3, 146: 9, 150: 3, 175: 5 (of 346)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them: 127: 585, 128: 3166, 129: 602, 130: 1032, 131: 378, 132: 14, 133: 161, 134: 70, 136: 7, 137: 49, 138: 21, 148: 11 (of 6162)
  - the CF-End to a robot's Block Ack, nothing seen between them: 128: 13, 129: 15, 130: 29, 131: 23, 132: 8, 133: 16, 134: 15, 137: 16, 138: 14, 139: 7, 140: 7, 146: 7 (of 197)
  - the access point's CTS to itself to a device's ACK, only its data frame between them:  (of 0)
  - the CF-End to a device's ACK, nothing seen between them:  (of 0)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 79, 10%: 80, 25%: 97, 50%: 116, 75%: 142, 90%: 191 (1485)
  - the CF-End to the second try, the first not seen: 5%: 115, 10%: 117, 25%: 143, 50%: 174, 75%: 229, 90%: 254 (181)
- sncs6~-bulk
  - the access point's Block Ack to the CF-End: 56: 1, 57: 1957, 58: 4334, 59: 26, 68: 1, 69: 76, 70: 97, 73: 2, 75: 1, 76: 1, 111: 1, 113: 1 (of 6499)
  - the CF-End to the access point's next frame, where that is the first seen: 77: 16, 78: 238, 87: 136, 95: 27, 96: 289, 104: 20, 105: 272, 113: 14, 114: 184, 123: 141, 132: 132, 141: 68 (of 1598)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 116: 1, 117: 19, 124: 80, 125: 15, 131: 1, 132: 1, 138: 1, 139: 2, 146: 1, 155: 1 (of 122)
  - the CF-End to a computer's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them:  (of 0)
  - the CF-End to a robot's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a device's ACK, only its data frame between them: 116: 35, 117: 163, 124: 50267, 125: 6291, 127: 2621, 128: 4782, 129: 350, 130: 946, 131: 116, 133: 81, 134: 28, 137: 37 (of 66006)
  - the CF-End to a device's ACK, nothing seen between them: 117: 1, 119: 1, 123: 1, 124: 66, 125: 12, 126: 1, 127: 9, 128: 28, 137: 1 (of 120)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 97, 10%: 106, 25%: 124, 50%: 178, 75%: 259, 90%: 331 (247)
  - the CF-End to the second try, the first not seen: 5%: 96, 10%: 96, 25%: 105, 50%: 132, 75%: 172, 90%: 252 (343)
- sncs6~-pibulk
  - the access point's Block Ack to the CF-End: 56: 3, 57: 2133, 58: 4874, 59: 46, 69: 11, 70: 11, 77: 1, 100: 1, 105: 1, 106: 1 (of 7082)
  - the CF-End to the access point's next frame, where that is the first seen: 78: 171, 87: 72, 96: 227, 105: 137, 107: 15, 113: 18, 114: 114, 123: 80, 132: 58, 134: 21, 141: 36, 143: 16 (of 1125)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 116: 22, 117: 131, 118: 10, 119: 5, 124: 63, 125: 13, 131: 33, 132: 9, 134: 2, 145: 10, 146: 10, 153: 3 (of 322)
  - the CF-End to a computer's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them:  (of 0)
  - the CF-End to a robot's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a device's ACK, only its data frame between them: 117: 174, 121: 71, 123: 92, 124: 36331, 125: 4678, 126: 7159, 127: 7527, 128: 1763, 129: 125, 130: 437, 131: 77, 137: 62 (of 59189)
  - the CF-End to a device's ACK, nothing seen between them: 123: 4, 124: 86, 125: 11, 126: 2, 127: 5, 128: 2 (of 110)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 106, 10%: 115, 25%: 134, 50%: 178, 75%: 278, 90%: 349 (121)
  - the CF-End to the second try, the first not seen: 5%: 96, 10%: 105, 25%: 114, 50%: 142, 75%: 195, 90%: 263 (228)
- ef-bulk
  - the access point's Block Ack to the CF-End: 57: 1851, 58: 4286, 59: 25, 69: 144, 70: 147, 74: 1 (of 6454)
  - the CF-End to the access point's next frame, where that is the first seen: 78: 160, 87: 117, 95: 22, 96: 215, 105: 175, 107: 24, 114: 137, 116: 27, 123: 82, 132: 52, 134: 26, 141: 29 (of 1217)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 117: 35, 124: 113, 131: 4532, 132: 1955, 134: 23, 135: 34, 138: 51, 139: 43, 146: 41, 153: 26, 160: 31, 175: 24 (of 7036)
  - the CF-End to a computer's Block Ack, nothing seen between them: 116: 1, 130: 1, 131: 42, 132: 25, 138: 1, 153: 1, 167: 1 (of 72)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them: 120: 18, 127: 1262, 128: 5837, 129: 846, 130: 320, 131: 81, 134: 17, 137: 30, 138: 13, 149: 15, 156: 13, 157: 13 (of 8585)
  - the CF-End to a robot's Block Ack, nothing seen between them: 127: 8, 128: 20, 129: 2, 130: 3 (of 33)
  - the access point's CTS to itself to a device's ACK, only its data frame between them:  (of 0)
  - the CF-End to a device's ACK, nothing seen between them:  (of 0)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 79, 10%: 80, 25%: 97, 50%: 116, 75%: 159, 90%: 249 (484)
  - the CF-End to the second try, the first not seen: 5%: 96, 10%: 96, 25%: 105, 50%: 132, 75%: 159, 90%: 244 (271)
- newest-ef-quiet
  - the access point's Block Ack to the CF-End: 56: 7, 57: 2805, 58: 3830, 59: 17, 69: 1, 70: 2, 75: 2, 107: 1, 110: 1, 115: 1 (of 6667)
  - the CF-End to the access point's next frame, where that is the first seen: 77: 30, 78: 757, 86: 52, 87: 1172, 95: 53, 96: 670, 104: 47, 105: 354, 114: 224, 123: 214, 132: 162, 141: 101 (of 4059)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 116: 66, 117: 804, 118: 16, 119: 16, 124: 100, 125: 16, 131: 5219, 132: 2331, 134: 175, 135: 157, 153: 7, 175: 14 (of 8951)
  - the CF-End to a computer's Block Ack, nothing seen between them: 116: 10, 117: 39, 118: 12, 119: 5, 120: 2, 131: 243, 132: 153, 133: 4, 134: 13, 135: 14, 136: 2, 137: 3 (of 503)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them: 119: 72, 120: 81, 121: 17, 127: 381, 128: 2087, 129: 417, 130: 511, 131: 178, 133: 51, 134: 19, 137: 12, 138: 8 (of 3844)
  - the CF-End to a robot's Block Ack, nothing seen between them: 122: 4, 127: 3, 128: 6, 129: 4, 130: 12, 131: 12, 133: 8, 135: 3, 137: 4, 138: 5, 139: 7, 140: 4 (of 82)
  - the access point's CTS to itself to a device's ACK, only its data frame between them:  (of 0)
  - the CF-End to a device's ACK, nothing seen between them:  (of 0)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 79, 10%: 80, 25%: 97, 50%: 124, 75%: 151, 90%: 214 (1150)
  - the CF-End to the second try, the first not seen: 5%: 122, 10%: 126, 25%: 151, 50%: 188, 75%: 223, 90%: 248 (195)
- cs6~-pibulk
  - the access point's Block Ack to the CF-End: 56: 1, 57: 2041, 58: 4595, 59: 28, 69: 39, 70: 47, 71: 1, 113: 1, 117: 1 (of 6754)
  - the CF-End to the access point's next frame, where that is the first seen: 78: 162, 87: 113, 95: 13, 96: 253, 104: 19, 105: 175, 113: 10, 114: 119, 122: 12, 123: 95, 132: 70, 141: 50 (of 1148)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 116: 33, 117: 311, 124: 71, 125: 6, 131: 49, 132: 22, 145: 9, 146: 26, 152: 3, 153: 13, 160: 3, 167: 3 (of 563)
  - the CF-End to a computer's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them:  (of 0)
  - the CF-End to a robot's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a device's ACK, only its data frame between them: 124: 20190, 125: 2266, 126: 948, 127: 2376, 128: 2453, 130: 932, 131: 11545, 132: 4998, 134: 1565, 135: 1515, 138: 472, 139: 464 (of 52874)
  - the CF-End to a device's ACK, nothing seen between them: 123: 3, 124: 69, 125: 8, 126: 2, 127: 7, 128: 9, 130: 6, 131: 33, 132: 20, 138: 4, 139: 4, 146: 2 (of 173)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 106, 10%: 106, 25%: 133, 50%: 170, 75%: 246, 90%: 322 (195)
  - the CF-End to the second try, the first not seen: 5%: 96, 10%: 96, 25%: 105, 50%: 132, 75%: 186, 90%: 264 (238)
- cs6~-quiet
  - the access point's Block Ack to the CF-End: 56: 7, 57: 2001, 58: 2988, 59: 16, 69: 10, 70: 4, 73: 1 (of 5027)
  - the CF-End to the access point's next frame, where that is the first seen: 77: 54, 78: 968, 86: 48, 87: 1010, 94: 30, 95: 55, 96: 868, 104: 51, 105: 233, 113: 28, 114: 85, 123: 47 (of 3720)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 116: 8, 117: 45, 124: 108, 125: 10, 131: 2 (of 173)
  - the CF-End to a computer's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them:  (of 0)
  - the CF-End to a robot's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a device's ACK, only its data frame between them: 124: 28355, 125: 3344, 127: 643, 128: 1374, 129: 509, 130: 2056, 131: 16651, 132: 7518, 133: 1163, 137: 1341, 145: 1072, 169: 610 (of 66650)
  - the CF-End to a device's ACK, nothing seen between them: 124: 183, 125: 76, 127: 12, 131: 83, 132: 73, 133: 12, 137: 35, 138: 23, 145: 28, 146: 20, 169: 11, 170: 10 (of 639)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 170, 10%: 170, 25%: 170, 50%: 170, 75%: 170, 90%: 170 (1)
  - the CF-End to the second try, the first not seen: –
- newest-ef-bulk
  - the access point's Block Ack to the CF-End: 57: 522, 58: 1095, 59: 2 (of 1619)
  - the CF-End to the access point's next frame, where that is the first seen: 77: 11, 78: 126, 87: 63, 95: 13, 96: 106, 104: 4, 105: 80, 113: 4, 114: 73, 123: 40, 132: 32, 141: 15 (of 591)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 116: 7, 117: 104, 124: 88, 125: 10, 131: 1444, 132: 635, 134: 17, 135: 14, 139: 2, 153: 2, 169: 4, 175: 3 (of 2340)
  - the CF-End to a computer's Block Ack, nothing seen between them: 116: 1, 117: 2, 131: 26, 132: 2, 135: 2 (of 33)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them: 118: 2, 119: 170, 120: 160, 127: 135, 128: 734, 129: 111, 130: 24, 131: 7, 134: 1, 137: 1 (of 1345)
  - the CF-End to a robot's Block Ack, nothing seen between them: 120: 1, 122: 1, 128: 1 (of 3)
  - the access point's CTS to itself to a device's ACK, only its data frame between them:  (of 0)
  - the CF-End to a device's ACK, nothing seen between them:  (of 0)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 85, 10%: 97, 25%: 115, 50%: 151, 75%: 232, 90%: 323 (254)
  - the CF-End to the second try, the first not seen: 5%: 96, 10%: 105, 25%: 114, 50%: 141, 75%: 168, 90%: 196 (61)
- snef-quiet
  - the access point's Block Ack to the CF-End: 56: 1, 57: 2068, 58: 4585, 59: 32, 69: 6, 70: 5, 72: 1, 76: 1 (of 6699)
  - the CF-End to the access point's next frame, where that is the first seen: 78: 730, 87: 785, 95: 43, 96: 736, 105: 441, 114: 182, 116: 56, 123: 150, 125: 41, 132: 93, 134: 54, 141: 47 (of 3807)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 116: 9, 117: 109, 124: 2861, 125: 372, 126: 7, 127: 5, 138: 3, 139: 9, 153: 9, 154: 6, 155: 13, 169: 8 (of 3433)
  - the CF-End to a computer's Block Ack, nothing seen between them: 116: 2, 123: 8, 124: 228, 125: 53, 126: 7, 127: 3 (of 301)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them: 120: 6, 127: 363, 128: 1779, 129: 333, 130: 1011, 131: 331, 132: 24, 133: 229, 134: 82, 136: 7, 137: 85, 138: 16 (of 4313)
  - the CF-End to a robot's Block Ack, nothing seen between them: 128: 17, 129: 8, 130: 12, 131: 8, 133: 9, 134: 5, 137: 14, 138: 11, 140: 7, 146: 6, 169: 9, 170: 7 (of 134)
  - the access point's CTS to itself to a device's ACK, only its data frame between them:  (of 0)
  - the CF-End to a device's ACK, nothing seen between them:  (of 0)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 79, 10%: 80, 25%: 97, 50%: 116, 75%: 144, 90%: 229 (1535)
  - the CF-End to the second try, the first not seen: 5%: 115, 10%: 124, 25%: 152, 50%: 192, 75%: 228, 90%: 251 (240)
- ef-pibulk
  - the access point's Block Ack to the CF-End: 57: 2006, 58: 4711, 59: 25, 69: 103, 70: 132, 73: 1, 106: 1 (of 6979)
  - the CF-End to the access point's next frame, where that is the first seen: 78: 142, 87: 79, 95: 11, 96: 250, 104: 8, 105: 218, 114: 133, 123: 106, 132: 68, 140: 8, 141: 52, 149: 8 (of 1145)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 116: 41, 117: 300, 124: 73, 131: 4267, 132: 1856, 134: 198, 135: 197, 138: 108, 139: 87, 145: 44, 146: 104, 160: 47 (of 7558)
  - the CF-End to a computer's Block Ack, nothing seen between them: 131: 21, 132: 13, 134: 1, 135: 1, 138: 1, 142: 1, 160: 1 (of 39)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them: 119: 24, 120: 27, 127: 901, 128: 4261, 129: 594, 130: 237, 131: 58, 137: 64, 138: 21, 148: 22, 149: 29, 166: 27 (of 6478)
  - the CF-End to a robot's Block Ack, nothing seen between them: 127: 6, 128: 9, 129: 1, 130: 4 (of 20)
  - the access point's CTS to itself to a device's ACK, only its data frame between them:  (of 0)
  - the CF-End to a device's ACK, nothing seen between them:  (of 0)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 79, 10%: 88, 25%: 105, 50%: 133, 75%: 187, 90%: 285 (438)
  - the CF-End to the second try, the first not seen: 5%: 96, 10%: 96, 25%: 105, 50%: 132, 75%: 186, 90%: 249 (228)
- ef-nagle-quiet
  - the access point's Block Ack to the CF-End: 56: 7, 57: 1515, 58: 2375, 59: 10, 68: 3, 69: 92, 70: 97, 75: 1, 119: 1 (of 4101)
  - the CF-End to the access point's next frame, where that is the first seen: 77: 27, 78: 609, 86: 27, 87: 506, 95: 41, 96: 526, 104: 28, 105: 326, 114: 264, 123: 195, 132: 187, 141: 48 (of 2959)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 117: 66, 124: 112, 131: 2598, 132: 1135, 138: 165, 139: 201, 145: 52, 146: 165, 153: 31, 160: 104, 167: 36, 175: 26 (of 4868)
  - the CF-End to a computer's Block Ack, nothing seen between them: 125: 2, 131: 96, 132: 65, 133: 4, 134: 7, 138: 3, 139: 15, 145: 5, 146: 11, 147: 2, 160: 3, 167: 4 (of 225)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them: 119: 4, 127: 886, 128: 4337, 129: 609, 130: 273, 131: 80, 133: 19, 134: 8, 137: 19, 138: 7, 165: 9, 174: 4 (of 6288)
  - the CF-End to a robot's Block Ack, nothing seen between them: 127: 4, 128: 17, 129: 7, 130: 7, 131: 5 (of 40)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 79, 10%: 80, 25%: 97, 50%: 116, 75%: 152, 90%: 214 (750)
  - the CF-End to the second try, the first not seen: 5%: 95, 10%: 105, 25%: 132, 50%: 170, 75%: 215, 90%: 251 (390)
- cs4-quiet
  - the access point's Block Ack to the CF-End: 56: 399, 57: 20798, 58: 16951, 59: 40, 68: 3, 69: 125, 70: 90, 72: 2, 74: 7, 75: 2, 106: 2, 108: 3 (of 38431)
  - the CF-End to the access point's next frame, where that is the first seen: 78: 6413, 79: 388, 87: 3256, 88: 191, 96: 3205, 97: 189, 104: 198, 105: 2078, 114: 1725, 123: 1502, 132: 1337, 141: 704 (of 22704)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 124: 692, 131: 32639, 132: 8334, 138: 2263, 139: 1536, 145: 1316, 146: 2003, 160: 2752, 167: 1217, 174: 830, 175: 556, 189: 505 (of 56875)
  - the CF-End to a computer's Block Ack, nothing seen between them: 131: 1905, 132: 1508, 134: 46, 138: 69, 139: 114, 145: 35, 146: 92, 160: 45, 167: 42, 168: 43, 174: 35, 175: 54 (of 4155)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them:  (of 0)
  - the CF-End to a robot's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a device's ACK, only its data frame between them: 127: 9494, 128: 16199, 129: 2349, 130: 6983, 131: 632, 132: 1873, 133: 4771, 136: 1966, 137: 5831, 145: 4165, 146: 849, 169: 2820 (of 61764)
  - the CF-End to a device's ACK, nothing seen between them: 127: 68, 128: 424, 129: 211, 130: 233, 131: 142, 133: 159, 134: 109, 137: 257, 138: 215, 139: 67, 145: 174, 146: 212 (of 2667)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 79, 10%: 80, 25%: 97, 50%: 115, 75%: 133, 90%: 143 (21863)
  - the CF-End to the second try, the first not seen: 5%: 115, 10%: 124, 25%: 145, 50%: 187, 75%: 223, 90%: 250 (620)
- cs6~-bulk
  - the access point's Block Ack to the CF-End: 56: 1, 57: 1925, 58: 4414, 59: 19, 69: 22, 70: 30 (of 6411)
  - the CF-End to the access point's next frame, where that is the first seen: 77: 13, 78: 175, 87: 81, 95: 18, 96: 255, 104: 14, 105: 182, 114: 135, 122: 12, 123: 97, 132: 70, 141: 59 (of 1156)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 116: 3, 117: 23, 124: 82, 125: 12, 131: 3, 138: 3, 139: 1, 155: 1 (of 128)
  - the CF-End to a computer's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them:  (of 0)
  - the CF-End to a robot's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a device's ACK, only its data frame between them: 117: 111, 124: 26620, 125: 2969, 126: 465, 127: 2860, 128: 3858, 129: 232, 130: 625, 131: 15179, 132: 6539, 134: 385, 135: 396 (of 61208)
  - the CF-End to a device's ACK, nothing seen between them: 123: 2, 124: 63, 125: 10, 126: 2, 127: 9, 128: 8, 131: 26, 132: 7, 138: 3, 139: 1, 145: 1 (of 132)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 106, 10%: 115, 25%: 133, 50%: 168, 75%: 219, 90%: 277 (187)
  - the CF-End to the second try, the first not seen: 5%: 96, 10%: 96, 25%: 105, 50%: 132, 75%: 168, 90%: 222 (270)
- cs6-bulk
  - the access point's Block Ack to the CF-End: 56: 17, 57: 11468, 58: 15073, 59: 13, 69: 20, 70: 12, 71: 2, 73: 2, 76: 2, 104: 1, 105: 1, 115: 1 (of 26613)
  - the CF-End to the access point's next frame, where that is the first seen: 78: 1276, 79: 86, 87: 706, 96: 1505, 97: 92, 105: 1015, 106: 64, 114: 655, 115: 64, 123: 445, 132: 352, 141: 233 (of 6831)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 117: 119, 124: 422, 131: 21038, 132: 5133, 138: 396, 139: 289, 145: 163, 146: 250, 160: 230, 167: 127, 174: 79, 191: 118 (of 28991)
  - the CF-End to a computer's Block Ack, nothing seen between them: 117: 2, 130: 2, 131: 199, 132: 80, 133: 1, 134: 6, 138: 11, 139: 14, 145: 3, 146: 9, 160: 2, 168: 3 (of 338)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them: 126: 1, 127: 450, 128: 2445, 129: 474, 130: 217, 131: 66, 132: 5, 133: 36, 134: 8, 135: 2, 137: 7, 138: 4 (of 3725)
  - the CF-End to a robot's Block Ack, nothing seen between them: 128: 1, 130: 3 (of 4)
  - the access point's CTS to itself to a device's ACK, only its data frame between them: 127: 14559, 128: 20620, 129: 1336, 130: 2443, 131: 131, 132: 103, 133: 240, 134: 88, 136: 62, 137: 262, 148: 56, 156: 53 (of 40683)
  - the CF-End to a device's ACK, nothing seen between them: 127: 97, 128: 252, 129: 37, 130: 58, 131: 12, 132: 1, 133: 4, 136: 3, 137: 6, 138: 4, 148: 1, 173: 1 (of 477)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 79, 10%: 79, 25%: 88, 50%: 97, 75%: 106, 90%: 115 (16264)
  - the CF-End to the second try, the first not seen: 5%: 96, 10%: 96, 25%: 105, 50%: 123, 75%: 150, 90%: 222 (935)
- ef~-pibulk
  - the access point's Block Ack to the CF-End: 56: 7, 57: 10324, 58: 13979, 59: 16, 69: 3, 70: 2, 71: 3, 72: 3, 73: 2, 74: 1, 101: 1, 112: 1 (of 24343)
  - the CF-End to the access point's next frame, where that is the first seen: 78: 698, 79: 50, 87: 334, 96: 1251, 97: 86, 105: 1122, 106: 92, 114: 836, 115: 66, 123: 636, 132: 484, 141: 334 (of 6260)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 116: 387, 117: 1208, 123: 17, 124: 337, 131: 174, 132: 47, 138: 12, 145: 41, 146: 76, 153: 41, 167: 24, 182: 13 (of 2500)
  - the CF-End to a computer's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them:  (of 0)
  - the CF-End to a robot's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a device's ACK, only its data frame between them: 116: 118, 117: 241, 122: 90, 123: 953, 124: 24732, 125: 497, 127: 17324, 128: 23854, 129: 580, 130: 834, 131: 160064, 132: 38053 (of 268206)
  - the CF-End to a device's ACK, nothing seen between them: 116: 2, 123: 2, 124: 26, 125: 5, 127: 18, 128: 51, 129: 8, 130: 6, 131: 140, 132: 57, 133: 1, 134: 1 (of 325)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 106, 10%: 107, 25%: 133, 50%: 169, 75%: 223, 90%: 304 (1093)
  - the CF-End to the second try, the first not seen: 5%: 96, 10%: 96, 25%: 105, 50%: 132, 75%: 195, 90%: 256 (1163)
- ef-nagle~-quiet
  - the access point's Block Ack to the CF-End: 56: 97, 57: 8193, 58: 7751, 59: 7, 70: 1, 71: 1, 72: 3, 73: 2, 75: 1, 102: 1, 104: 1, 110: 1 (of 16059)
  - the CF-End to the access point's next frame, where that is the first seen: 78: 3540, 79: 225, 87: 2159, 88: 131, 96: 2061, 97: 129, 105: 1236, 106: 89, 114: 861, 123: 658, 132: 503, 141: 140 (of 12339)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 116: 48, 117: 177, 123: 22, 124: 546, 125: 13, 131: 2, 139: 1, 169: 1 (of 810)
  - the CF-End to a computer's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them:  (of 0)
  - the CF-End to a robot's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a device's ACK, only its data frame between them: 123: 678, 124: 23853, 125: 564, 127: 20827, 128: 28575, 129: 1431, 130: 2697, 131: 154511, 132: 37552, 138: 453, 139: 241, 145: 401 (of 272980)
  - the CF-End to a device's ACK, nothing seen between them: 124: 447, 125: 335, 126: 47, 127: 159, 128: 512, 129: 162, 130: 82, 131: 2009, 132: 2466, 133: 207, 134: 260, 145: 20 (of 6852)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 187, 10%: 187, 25%: 187, 50%: 187, 75%: 187, 90%: 187 (1)
  - the CF-End to the second try, the first not seen: –
- snef~-quiet
  - the access point's Block Ack to the CF-End: 56: 29, 57: 14373, 58: 16225, 59: 19, 71: 1, 72: 3, 73: 2, 74: 2, 75: 2, 76: 1, 114: 1 (of 30658)
  - the CF-End to the access point's next frame, where that is the first seen: 78: 5661, 79: 381, 87: 3225, 88: 253, 96: 2926, 97: 200, 104: 186, 105: 1902, 114: 1446, 123: 1308, 132: 1038, 141: 600 (of 20342)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 116: 53, 117: 176, 123: 21, 124: 537, 125: 9, 139: 1 (of 797)
  - the CF-End to a computer's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them:  (of 0)
  - the CF-End to a robot's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a device's ACK, only its data frame between them: 123: 6604, 124: 211152, 125: 4671, 127: 6266, 128: 10369, 129: 2117, 130: 6821, 133: 3588, 136: 1983, 137: 5776, 145: 2900, 169: 2281 (of 270522)
  - the CF-End to a device's ACK, nothing seen between them: 123: 156, 124: 4733, 125: 1263, 126: 188, 127: 299, 128: 444, 129: 200, 130: 347, 131: 211, 133: 174, 137: 277, 138: 160 (of 9054)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: –
  - the CF-End to the second try, the first not seen: –
- sncs6-pibulk
  - the access point's Block Ack to the CF-End: 56: 21, 57: 11364, 58: 14094, 59: 5, 70: 1, 73: 1, 74: 2, 77: 2, 105: 1, 114: 1, 116: 1, 118: 1 (of 25497)
  - the CF-End to the access point's next frame, where that is the first seen: 78: 748, 79: 42, 87: 455, 96: 1497, 97: 94, 105: 1204, 106: 85, 114: 884, 115: 69, 123: 693, 132: 573, 141: 462 (of 7140)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 116: 480, 117: 1504, 123: 858, 124: 23225, 125: 461, 126: 56, 131: 219, 132: 64, 145: 48, 146: 93, 153: 59, 169: 80 (of 27439)
  - the CF-End to a computer's Block Ack, nothing seen between them: 106: 1, 116: 1, 117: 3, 118: 2, 119: 1, 123: 6, 124: 94, 125: 15, 126: 9, 127: 9, 186: 1 (of 142)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them: 119: 4, 127: 583, 128: 2802, 129: 425, 130: 170, 131: 41, 133: 5, 134: 10, 137: 15, 138: 7, 157: 4, 166: 4 (of 4095)
  - the CF-End to a robot's Block Ack, nothing seen between them: 127: 1, 129: 1, 137: 1 (of 3)
  - the access point's CTS to itself to a device's ACK, only its data frame between them: 116: 47, 117: 53, 122: 42, 123: 105, 127: 14502, 128: 20026, 129: 658, 130: 1097, 131: 87, 134: 86, 137: 54, 148: 38 (of 37206)
  - the CF-End to a device's ACK, nothing seen between them: 127: 13, 128: 45, 129: 20, 130: 10, 131: 3, 132: 1, 133: 2 (of 94)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 79, 10%: 79, 25%: 88, 50%: 97, 75%: 106, 90%: 115 (12570)
  - the CF-End to the second try, the first not seen: 5%: 96, 10%: 96, 25%: 114, 50%: 141, 75%: 195, 90%: 265 (1291)
- cs6-quiet
  - the access point's Block Ack to the CF-End: 56: 341, 57: 16187, 58: 11564, 59: 10, 71: 2, 72: 1, 73: 3, 74: 3, 75: 2, 102: 1, 109: 1, 118: 1 (of 28117)
  - the CF-End to the access point's next frame, where that is the first seen: 78: 6042, 79: 342, 87: 2967, 88: 187, 95: 168, 96: 3189, 97: 176, 104: 132, 105: 1222, 114: 400, 123: 247, 132: 118 (of 15830)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 117: 247, 124: 589, 131: 26907, 132: 6362, 138: 1712, 139: 1093, 145: 768, 146: 1094, 160: 854, 167: 226, 174: 183, 191: 191 (of 41160)
  - the CF-End to a computer's Block Ack, nothing seen between them: 131: 2563, 132: 2115, 133: 41, 134: 53, 138: 68, 139: 100, 145: 31, 146: 84, 160: 15, 167: 24, 175: 14, 189: 12 (of 5205)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them: 127: 40, 128: 201, 129: 51, 130: 73, 131: 25, 133: 13, 134: 3, 136: 2, 137: 37, 138: 16, 145: 2, 146: 2 (of 471)
  - the CF-End to a robot's Block Ack, nothing seen between them: 134: 1, 146: 1, 155: 1, 170: 4, 171: 3, 172: 1, 173: 1 (of 12)
  - the access point's CTS to itself to a device's ACK, only its data frame between them: 127: 5968, 128: 10380, 129: 1416, 130: 4401, 132: 889, 133: 2376, 136: 868, 137: 2565, 145: 1661, 168: 1189, 169: 5619, 185: 1544 (of 42090)
  - the CF-End to a device's ACK, nothing seen between them: 128: 394, 129: 228, 130: 241, 131: 186, 133: 101, 137: 163, 138: 174, 146: 133, 169: 526, 170: 720, 171: 116, 172: 106 (of 3606)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 79, 10%: 79, 25%: 88, 50%: 97, 75%: 106, 90%: 107 (24223)
  - the CF-End to the second try, the first not seen: 5%: 115, 10%: 116, 25%: 133, 50%: 151, 75%: 170, 90%: 181 (1125)
- sncs6-bulk
  - the access point's Block Ack to the CF-End: 56: 27, 57: 11724, 58: 14698, 59: 5, 69: 30, 70: 29, 71: 4, 72: 4, 74: 2, 76: 2, 77: 1, 106: 2 (of 26533)
  - the CF-End to the access point's next frame, where that is the first seen: 78: 1535, 79: 108, 87: 818, 96: 1850, 97: 142, 105: 1394, 106: 109, 114: 859, 115: 69, 123: 644, 132: 471, 141: 367 (of 8789)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 116: 66, 117: 201, 123: 907, 124: 24149, 125: 534, 126: 28, 138: 23, 139: 32, 153: 36, 155: 30, 169: 182, 170: 26 (of 26316)
  - the CF-End to a computer's Block Ack, nothing seen between them: 116: 2, 117: 9, 118: 1, 119: 1, 123: 10, 124: 311, 125: 59, 126: 5, 127: 12 (of 410)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them: 119: 3, 123: 9, 124: 2, 127: 43, 128: 243, 129: 52, 130: 77, 131: 34, 133: 43, 134: 14, 137: 20, 138: 8 (of 554)
  - the CF-End to a robot's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a device's ACK, only its data frame between them: 127: 14600, 128: 20082, 129: 1444, 130: 3014, 131: 181, 132: 354, 133: 954, 134: 116, 136: 254, 137: 697, 145: 122, 148: 43 (of 42492)
  - the CF-End to a device's ACK, nothing seen between them: 127: 86, 128: 182, 129: 36, 130: 65, 131: 19, 132: 8, 133: 15, 134: 2, 136: 11, 137: 14, 139: 2, 145: 3 (of 451)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 79, 10%: 79, 25%: 88, 50%: 97, 75%: 106, 90%: 114 (17033)
  - the CF-End to the second try, the first not seen: 5%: 96, 10%: 96, 25%: 105, 50%: 123, 75%: 151, 90%: 222 (865)
- newest-ef~-bulk
  - the access point's Block Ack to the CF-End: 56: 15, 57: 3020, 58: 3654, 59: 5, 69: 3, 70: 6, 72: 1, 76: 1 (of 6705)
  - the CF-End to the access point's next frame, where that is the first seen: 78: 472, 79: 46, 87: 232, 96: 477, 97: 21, 105: 481, 106: 41, 114: 322, 123: 276, 124: 20, 132: 160, 141: 116 (of 2813)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 116: 22, 117: 93, 123: 21, 124: 433, 125: 13, 131: 10, 132: 2, 138: 5, 139: 4, 155: 2 (of 605)
  - the CF-End to a computer's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them:  (of 0)
  - the CF-End to a robot's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a device's ACK, only its data frame between them: 116: 1006, 117: 1442, 119: 13, 120: 41, 124: 147, 127: 1707, 128: 2448, 129: 60, 130: 80, 131: 20699, 132: 4866, 138: 8 (of 32546)
  - the CF-End to a device's ACK, nothing seen between them: 116: 10, 117: 12, 118: 2, 124: 3, 125: 1, 128: 4, 130: 3, 131: 292, 132: 115, 133: 5, 134: 5, 137: 1 (of 455)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 106, 10%: 106, 25%: 133, 50%: 179, 75%: 250, 90%: 331 (409)
  - the CF-End to the second try, the first not seen: 5%: 96, 10%: 105, 25%: 114, 50%: 132, 75%: 159, 90%: 218 (116)
- ef~-quiet
  - the access point's Block Ack to the CF-End: 56: 255, 57: 13132, 58: 11100, 59: 14, 72: 1, 73: 1, 74: 1, 75: 1, 76: 1, 101: 1, 105: 1, 107: 1 (of 24511)
  - the CF-End to the access point's next frame, where that is the first seen: 78: 4386, 79: 308, 87: 2709, 88: 187, 96: 2469, 97: 180, 104: 129, 105: 1596, 114: 1417, 123: 1216, 132: 1027, 141: 494 (of 17146)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 116: 46, 117: 178, 123: 27, 124: 548, 125: 9, 131: 2, 139: 1 (of 811)
  - the CF-End to a computer's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them:  (of 0)
  - the CF-End to a robot's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a device's ACK, only its data frame between them: 124: 24345, 127: 7089, 128: 11660, 129: 1541, 130: 5030, 131: 158260, 132: 37457, 133: 2093, 136: 1325, 137: 4044, 145: 4753, 169: 3782 (of 268762)
  - the CF-End to a device's ACK, nothing seen between them: 124: 317, 128: 381, 129: 183, 130: 245, 131: 1571, 132: 1226, 137: 200, 138: 212, 145: 267, 146: 446, 169: 174, 170: 191 (of 6321)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: –
  - the CF-End to the second try, the first not seen: –
- ef~-bulk
  - the access point's Block Ack to the CF-End: 56: 21, 57: 10744, 58: 14214, 59: 13, 69: 22, 70: 15, 71: 2, 73: 2, 100: 2, 103: 2, 104: 2, 119: 1 (of 25046)
  - the CF-End to the access point's next frame, where that is the first seen: 78: 1058, 79: 80, 87: 476, 96: 1257, 97: 75, 105: 1133, 106: 79, 114: 761, 115: 49, 123: 578, 132: 426, 141: 269 (of 6561)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 116: 13, 117: 81, 123: 18, 124: 419, 125: 3, 131: 15, 132: 3, 138: 5, 139: 6, 147: 1, 154: 2, 155: 1 (of 569)
  - the CF-End to a computer's Block Ack, nothing seen between them: 118: 1 (of 1)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them:  (of 0)
  - the CF-End to a robot's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a device's ACK, only its data frame between them: 123: 795, 124: 23972, 125: 467, 127: 16388, 128: 22850, 129: 1535, 130: 3605, 131: 155651, 132: 37152, 133: 555, 138: 266, 145: 347 (of 265631)
  - the CF-End to a device's ACK, nothing seen between them: 117: 4, 124: 44, 125: 9, 127: 110, 128: 238, 129: 42, 130: 80, 131: 231, 132: 93, 133: 13, 139: 4, 145: 8 (of 909)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 97, 10%: 106, 25%: 124, 50%: 160, 75%: 214, 90%: 291 (652)
  - the CF-End to the second try, the first not seen: 5%: 96, 10%: 96, 25%: 105, 50%: 123, 75%: 150, 90%: 213 (875)
- newest-ef~-quiet
  - the access point's Block Ack to the CF-End: 56: 342, 57: 18016, 58: 13494, 59: 13, 69: 52, 70: 24, 72: 2, 73: 5, 74: 1, 103: 1, 104: 2, 108: 2 (of 31958)
  - the CF-End to the access point's next frame, where that is the first seen: 78: 6565, 79: 450, 87: 3518, 88: 232, 96: 3450, 97: 247, 104: 230, 105: 2038, 114: 1535, 123: 1222, 132: 1061, 141: 572 (of 22402)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 116: 49, 117: 175, 123: 12, 124: 536, 125: 5, 131: 8, 132: 3, 139: 1 (of 789)
  - the CF-End to a computer's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them:  (of 0)
  - the CF-End to a robot's Block Ack, nothing seen between them:  (of 0)
  - the access point's CTS to itself to a device's ACK, only its data frame between them: 124: 1196, 127: 7028, 128: 11806, 129: 1768, 130: 4779, 131: 172878, 132: 40666, 133: 1436, 136: 1473, 137: 3870, 145: 3023, 169: 2238 (of 257649)
  - the CF-End to a device's ACK, nothing seen between them: 127: 78, 128: 467, 129: 261, 130: 261, 131: 3418, 132: 2846, 133: 260, 134: 251, 137: 161, 138: 122, 145: 102, 146: 122 (of 8763)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: –
  - the CF-End to the second try, the first not seen: –
- cs6-pibulk
  - the access point's Block Ack to the CF-End: 56: 24, 57: 12189, 58: 14949, 59: 3, 70: 1, 71: 3, 73: 1, 74: 1, 75: 2, 76: 1, 115: 1 (of 27175)
  - the CF-End to the access point's next frame, where that is the first seen: 78: 894, 79: 78, 87: 409, 96: 1427, 97: 111, 105: 1054, 106: 77, 114: 717, 115: 44, 123: 539, 132: 389, 141: 327 (of 6359)
  - the access point's CTS to itself to a computer's Block Ack, nothing between them: 116: 408, 117: 1398, 124: 371, 131: 27889, 132: 6368, 138: 434, 139: 252, 145: 204, 146: 317, 153: 101, 160: 241, 167: 182 (of 38862)
  - the CF-End to a computer's Block Ack, nothing seen between them: 116: 2, 131: 109, 132: 43, 133: 2, 138: 3, 139: 8, 146: 5, 160: 1, 161: 1, 167: 7, 189: 1, 196: 2 (of 187)
  - the access point's CTS to itself to a robot's Block Ack, nothing between them: 119: 7, 120: 4, 122: 9, 123: 19, 124: 4, 127: 438, 128: 2085, 129: 268, 130: 149, 131: 47, 134: 5, 137: 5 (of 3057)
  - the CF-End to a robot's Block Ack, nothing seen between them: 130: 1 (of 1)
  - the access point's CTS to itself to a device's ACK, only its data frame between them: 116: 41, 117: 38, 122: 69, 123: 136, 127: 15235, 128: 21276, 129: 551, 130: 651, 131: 31, 133: 25, 134: 74, 137: 30 (of 38395)
  - the CF-End to a device's ACK, nothing seen between them: 127: 15, 128: 65, 129: 11, 130: 8, 134: 1 (of 100)
  - a first try (24 Mbit/s) to the second (6 Mbit/s), both seen: 5%: 79, 10%: 79, 25%: 88, 50%: 97, 75%: 106, 90%: 116 (13956)
  - the CF-End to the second try, the first not seen: 5%: 96, 10%: 96, 25%: 105, 50%: 132, 75%: 186, 90%: 254 (1099)

## 2. What the access point did at each CF-End inside a reservation, and the computers' answers after it

Waited: its next frame came 66-145 us after the CF-End, the first frame seen. Hidden exchange: the first frame seen was a device's Block Ack or ACK 118-200 us after it. Hidden first try: its first frame seen, within 300 us, was an RTS to a computer at the retries' rate; to it: the answers of that computer. Hidden try to a robot: its first frame seen came later than its backoff before a first try can last, up to 400 us, and was a robot's sent again, no earlier try of it seen. Late first try: as late, a robot's sent for the first time. Late: as late, another frame (after a hidden exchange that failed, or with nothing to send until then). Idle: later still, or none. Answered: its first RTS to each computer in the rest of the reservation (how many).

| Setting | At the CF-End | CF-Ends | per minute | Share | opi14 | opi20 | opi21 | All |
|---|---|---|---|---|---|---|---|---|
| ef-quiet | waited | 4,164 | 2075 | 42.4% | 97.5% (2,034) | 99.1% (2,220) | 99.3% (2,305) | 98.7% (6,559) |
| ef-quiet | hidden exchange | 540 | 269 | 5.5% | 2.1% (144) | 8.8% (114) | 14.8% (88) | 7.5% (346) |
| ef-quiet | hidden first try | 181 | 90 | 1.8% | 14.3% (112) | 30.5% (82) | 65.8% (38) | 28.4% (232) |
| ef-quiet | hidden try to a robot | 673 | 335 | 6.9% | 14.5% (332) | 28.4% (197) | 57.5% (106) | 26.0% (635) |
| ef-quiet | late first try | 192 | 96 | 2.0% | 83.2% (107) | 96.0% (99) | 97.0% (101) | 91.9% (307) |
| ef-quiet | late | 1,072 | 534 | 10.9% | 57.4% (439) | 53.2% (549) | 68.1% (414) | 58.9% (1,402) |
| ef-quiet | idle | 2,854 | 1422 | 29.1% | 90.0% (778) | 94.3% (751) | 94.7% (682) | 92.9% (2,211) |
| ef-quiet | hidden first try, to it | 181 | 90 | 1.8% | 8.7% (104) | 9.5% (63) | 7.1% (14) | 8.8% (181) |
| ef-quiet | in a chain | 133 | 66 | 1.4% | 86.6% (112) | 98.9% (95) | 99.0% (104) | 94.5% (311) |
| ef-quiet | unclear | 1 | 0 | 0.0% | – | 100.0% (1) | – | 100.0% (1) |
| sncs6~-bulk | waited | 1,590 | 792 | 22.1% | 100.0% (2) | 100.0% (1) | 99.7% (893) | 99.7% (896) |
| sncs6~-bulk | hidden exchange | 119 | 59 | 1.7% | – | – | 64.3% (14) | 64.3% (14) |
| sncs6~-bulk | hidden first try | 343 | 171 | 4.8% | – | – | 99.4% (343) | 99.4% (343) |
| sncs6~-bulk | hidden try to a robot | 23 | 11 | 0.3% | – | – | 66.7% (3) | 66.7% (3) |
| sncs6~-bulk | late first try | 3 | 1 | 0.0% | – | – | – | – |
| sncs6~-bulk | late | 717 | 357 | 9.9% | 100.0% (1) | – | 97.7% (428) | 97.7% (429) |
| sncs6~-bulk | idle | 4,329 | 2157 | 60.0% | 100.0% (1) | – | 94.7% (434) | 94.7% (435) |
| sncs6~-bulk | hidden first try, to it | 343 | 171 | 4.8% | – | – | 99.4% (343) | 99.4% (343) |
| sncs6~-bulk | in a chain | 42 | 21 | 0.6% | – | – | 100.0% (42) | 100.0% (42) |
| sncs6~-bulk | unclear | 43 | 21 | 0.6% | – | – | 85.7% (7) | 85.7% (7) |
| sncs6~-pibulk | waited | 1,110 | 553 | 14.0% | – | 100.0% (83) | 99.6% (524) | 99.7% (607) |
| sncs6~-pibulk | hidden exchange | 110 | 55 | 1.4% | – | 0.0% (2) | 62.5% (16) | 55.6% (18) |
| sncs6~-pibulk | hidden first try | 228 | 114 | 2.9% | – | 87.5% (16) | 89.8% (216) | 89.7% (232) |
| sncs6~-pibulk | hidden try to a robot | 1 | 0 | 0.0% | – | – | – | – |
| sncs6~-pibulk | late first try | 2 | 1 | 0.0% | – | – | – | – |
| sncs6~-pibulk | late | 694 | 346 | 8.8% | 100.0% (1) | 95.5% (66) | 96.9% (413) | 96.7% (480) |
| sncs6~-pibulk | idle | 5,694 | 2839 | 72.0% | – | 96.3% (81) | 94.2% (606) | 94.5% (687) |
| sncs6~-pibulk | hidden first try, to it | 228 | 114 | 2.9% | – | 87.5% (16) | 89.6% (212) | 89.5% (228) |
| sncs6~-pibulk | in a chain | 55 | 27 | 0.7% | – | 100.0% (9) | 95.9% (49) | 96.6% (58) |
| sncs6~-pibulk | unclear | 9 | 4 | 0.1% | – | – | – | – |
| ef-bulk | waited | 1,212 | 604 | 16.5% | 99.1% (535) | 99.0% (514) | 99.1% (917) | 99.1% (1,966) |
| ef-bulk | hidden exchange | 104 | 52 | 1.4% | 1.8% (56) | 35.5% (31) | 65.2% (66) | 35.9% (153) |
| ef-bulk | hidden first try | 271 | 135 | 3.7% | 65.0% (20) | 88.2% (17) | 92.5% (265) | 90.4% (302) |
| ef-bulk | hidden try to a robot | 11 | 5 | 0.1% | 0.0% (2) | 0.0% (4) | 50.0% (6) | 25.0% (12) |
| ef-bulk | late first try | 2 | 1 | 0.0% | 100.0% (1) | 100.0% (1) | – | 100.0% (2) |
| ef-bulk | late | 730 | 364 | 9.9% | 54.7% (342) | 87.7% (227) | 85.5% (543) | 76.4% (1,112) |
| ef-bulk | idle | 4,918 | 2452 | 66.8% | 92.2% (334) | 95.8% (309) | 95.5% (1,200) | 95.0% (1,843) |
| ef-bulk | hidden first try, to it | 271 | 135 | 3.7% | 36.4% (11) | 83.3% (6) | 92.9% (254) | 90.4% (271) |
| ef-bulk | in a chain | 65 | 32 | 0.9% | 100.0% (12) | 85.7% (14) | 92.1% (63) | 92.1% (89) |
| ef-bulk | unclear | 54 | 27 | 0.7% | 100.0% (33) | 85.3% (34) | 97.1% (34) | 94.1% (101) |
| newest-ef-quiet | waited | 4,038 | 2012 | 45.7% | 96.4% (1,665) | 94.6% (1,501) | 97.3% (1,214) | 96.0% (4,380) |
| newest-ef-quiet | hidden exchange | 534 | 266 | 6.0% | 3.1% (97) | 9.9% (91) | 22.6% (53) | 10.0% (241) |
| newest-ef-quiet | hidden first try | 195 | 97 | 2.2% | 14.3% (119) | 29.8% (94) | 66.7% (45) | 29.1% (258) |
| newest-ef-quiet | hidden try to a robot | 364 | 181 | 4.1% | 5.1% (158) | 17.5% (63) | 20.0% (35) | 10.2% (256) |
| newest-ef-quiet | late first try | 48 | 24 | 0.5% | 87.5% (16) | 100.0% (2) | 50.0% (4) | 81.8% (22) |
| newest-ef-quiet | late | 1,407 | 701 | 15.9% | 60.8% (475) | 49.0% (561) | 62.0% (421) | 56.6% (1,457) |
| newest-ef-quiet | idle | 2,118 | 1055 | 23.9% | 89.5% (524) | 85.0% (574) | 93.7% (411) | 88.9% (1,509) |
| newest-ef-quiet | hidden first try, to it | 195 | 97 | 2.2% | 11.5% (113) | 2.9% (68) | 0.0% (14) | 7.7% (195) |
| newest-ef-quiet | in a chain | 139 | 69 | 1.6% | 87.2% (117) | 93.8% (80) | 100.0% (92) | 93.1% (289) |
| newest-ef-quiet | unclear | 2 | 1 | 0.0% | 50.0% (2) | 100.0% (1) | 100.0% (1) | 75.0% (4) |
| cs6~-pibulk | waited | 1,139 | 568 | 15.0% | 100.0% (1) | 98.5% (66) | 96.5% (457) | 96.8% (524) |
| cs6~-pibulk | hidden exchange | 173 | 86 | 2.3% | – | 0.0% (4) | 54.8% (31) | 48.6% (35) |
| cs6~-pibulk | hidden first try | 238 | 119 | 3.1% | – | 81.5% (27) | 91.2% (215) | 90.1% (242) |
| cs6~-pibulk | hidden try to a robot | 41 | 20 | 0.5% | – | – | 66.7% (3) | 66.7% (3) |
| cs6~-pibulk | late first try | 2 | 1 | 0.0% | – | – | – | – |
| cs6~-pibulk | late | 677 | 337 | 8.9% | – | 82.0% (50) | 86.5% (281) | 85.8% (331) |
| cs6~-pibulk | idle | 5,205 | 2594 | 68.7% | – | 89.5% (105) | 90.5% (767) | 90.4% (872) |
| cs6~-pibulk | hidden first try, to it | 238 | 119 | 3.1% | – | 81.5% (27) | 91.0% (211) | 89.9% (238) |
| cs6~-pibulk | in a chain | 44 | 22 | 0.6% | – | 100.0% (5) | 84.6% (39) | 86.4% (44) |
| cs6~-pibulk | unclear | 55 | 27 | 0.7% | – | – | 100.0% (5) | 100.0% (5) |
| cs6~-quiet | waited | 3,698 | 1843 | 41.3% | – | – | – | – |
| cs6~-quiet | hidden exchange | 638 | 318 | 7.1% | – | – | – | – |
| cs6~-quiet | hidden first try | 0 | 0 | 0.0% | – | – | – | – |
| cs6~-quiet | hidden try to a robot | 1,100 | 548 | 12.3% | – | – | – | – |
| cs6~-quiet | late first try | 126 | 63 | 1.4% | – | – | – | – |
| cs6~-quiet | late | 834 | 416 | 9.3% | – | – | – | – |
| cs6~-quiet | idle | 2,558 | 1275 | 28.6% | – | – | – | – |
| cs6~-quiet | hidden first try, to it | 0 | 0 | 0.0% | – | – | – | – |
| cs6~-quiet | in a chain | 0 | 0 | 0.0% | – | – | – | – |
| cs6~-quiet | unclear | 1 | 0 | 0.0% | – | – | – | – |
| newest-ef-bulk | waited | 587 | 293 | 35.1% | 97.0% (135) | 100.0% (145) | 99.5% (402) | 99.1% (682) |
| newest-ef-bulk | hidden exchange | 33 | 16 | 2.0% | 0.0% (8) | 7.7% (13) | 66.7% (18) | 33.3% (39) |
| newest-ef-bulk | hidden first try | 61 | 30 | 3.6% | 14.3% (7) | 33.3% (3) | 92.9% (56) | 81.8% (66) |
| newest-ef-bulk | hidden try to a robot | 0 | 0 | 0.0% | – | – | – | – |
| newest-ef-bulk | late first try | 0 | 0 | 0.0% | – | – | – | – |
| newest-ef-bulk | late | 207 | 103 | 12.4% | 55.6% (45) | 35.4% (48) | 79.9% (144) | 66.2% (237) |
| newest-ef-bulk | idle | 766 | 382 | 45.8% | 76.9% (13) | 75.0% (12) | 91.7% (109) | 88.8% (134) |
| newest-ef-bulk | hidden first try, to it | 61 | 30 | 3.6% | 0.0% (6) | 33.3% (3) | 96.2% (52) | 83.6% (61) |
| newest-ef-bulk | in a chain | 16 | 8 | 1.0% | 100.0% (1) | 66.7% (3) | 93.3% (15) | 89.5% (19) |
| newest-ef-bulk | unclear | 3 | 1 | 0.2% | 100.0% (1) | 100.0% (1) | 100.0% (1) | 100.0% (3) |
| snef-quiet | waited | 3,790 | 1890 | 36.5% | 98.2% (2,539) | 97.6% (2,426) | 99.1% (2,164) | 98.3% (7,129) |
| snef-quiet | hidden exchange | 433 | 216 | 4.2% | 5.8% (191) | 24.5% (184) | 43.8% (64) | 19.1% (439) |
| snef-quiet | hidden first try | 240 | 120 | 2.3% | 14.6% (206) | 60.4% (106) | 100.0% (31) | 36.4% (343) |
| snef-quiet | hidden try to a robot | 803 | 400 | 7.7% | 14.6% (630) | 83.2% (113) | 93.8% (81) | 31.8% (824) |
| snef-quiet | late first try | 202 | 101 | 1.9% | 93.1% (145) | 95.1% (123) | 97.2% (108) | 94.9% (376) |
| snef-quiet | late | 852 | 425 | 8.2% | 60.0% (523) | 71.5% (453) | 76.5% (434) | 68.8% (1,410) |
| snef-quiet | idle | 3,809 | 1899 | 36.7% | 87.9% (892) | 93.1% (782) | 95.0% (696) | 91.7% (2,370) |
| snef-quiet | hidden first try, to it | 240 | 120 | 2.3% | 9.7% (195) | 4.5% (44) | 100.0% (1) | 9.2% (240) |
| snef-quiet | in a chain | 255 | 127 | 2.5% | 88.2% (237) | 97.0% (231) | 100.0% (218) | 94.9% (686) |
| snef-quiet | unclear | 2 | 1 | 0.0% | 100.0% (2) | 100.0% (2) | 100.0% (2) | 100.0% (6) |
| ef-pibulk | waited | 1,131 | 564 | 13.7% | 97.3% (441) | 98.5% (472) | 97.4% (801) | 97.7% (1,714) |
| ef-pibulk | hidden exchange | 59 | 29 | 0.7% | 10.0% (20) | 26.9% (26) | 55.9% (34) | 35.0% (80) |
| ef-pibulk | hidden first try | 228 | 114 | 2.8% | 65.6% (32) | 93.2% (44) | 93.1% (204) | 90.0% (280) |
| ef-pibulk | hidden try to a robot | 10 | 5 | 0.1% | 11.1% (9) | 100.0% (1) | 66.7% (6) | 37.5% (16) |
| ef-pibulk | late first try | 1 | 0 | 0.0% | – | – | – | – |
| ef-pibulk | late | 722 | 360 | 8.8% | 67.2% (271) | 78.3% (263) | 88.3% (511) | 80.3% (1,045) |
| ef-pibulk | idle | 5,971 | 2975 | 72.5% | 93.4% (334) | 93.2% (474) | 92.6% (1,326) | 92.9% (2,134) |
| ef-pibulk | hidden first try, to it | 228 | 114 | 2.8% | 54.5% (22) | 92.6% (27) | 92.7% (179) | 89.0% (228) |
| ef-pibulk | in a chain | 80 | 40 | 1.0% | 95.2% (21) | 88.9% (27) | 94.4% (72) | 93.3% (120) |
| ef-pibulk | unclear | 32 | 16 | 0.4% | 100.0% (16) | 100.0% (18) | 88.9% (18) | 96.2% (52) |
| ef-nagle-quiet | waited | 2,940 | 1466 | 40.2% | 98.0% (1,981) | 97.4% (2,010) | 98.7% (1,808) | 98.0% (5,799) |
| ef-nagle-quiet | hidden exchange | 264 | 132 | 3.6% | 3.9% (76) | 6.1% (66) | 12.2% (41) | 6.6% (183) |
| ef-nagle-quiet | hidden first try | 390 | 194 | 5.3% | 51.9% (206) | 54.0% (211) | 59.8% (204) | 55.2% (621) |
| ef-nagle-quiet | hidden try to a robot | 34 | 17 | 0.5% | 5.3% (19) | 16.7% (6) | 0.0% (2) | 7.4% (27) |
| ef-nagle-quiet | late first try | 3 | 1 | 0.0% | 100.0% (2) | 100.0% (3) | 100.0% (3) | 100.0% (8) |
| ef-nagle-quiet | late | 954 | 476 | 13.1% | 73.3% (499) | 60.7% (514) | 73.6% (428) | 68.9% (1,441) |
| ef-nagle-quiet | idle | 2,512 | 1252 | 34.4% | 92.0% (578) | 86.4% (574) | 93.6% (528) | 90.6% (1,680) |
| ef-nagle-quiet | hidden first try, to it | 390 | 194 | 5.3% | 25.0% (132) | 32.6% (144) | 28.9% (114) | 29.0% (390) |
| ef-nagle-quiet | in a chain | 195 | 97 | 2.7% | 89.5% (152) | 93.3% (149) | 93.8% (146) | 92.2% (447) |
| ef-nagle-quiet | unclear | 14 | 7 | 0.2% | 90.0% (10) | 62.5% (8) | 70.0% (10) | 75.0% (28) |
| cs4-quiet | waited | 22,607 | 2253 | 41.8% | 37.1% (7,494) | 69.6% (8,369) | 89.2% (9,569) | 67.4% (25,432) |
| cs4-quiet | hidden exchange | 6,810 | 679 | 12.6% | 3.4% (1,821) | 9.4% (2,003) | 26.0% (1,481) | 12.0% (5,305) |
| cs4-quiet | hidden first try | 620 | 62 | 1.1% | 12.0% (400) | 27.5% (280) | 64.2% (106) | 24.6% (786) |
| cs4-quiet | hidden try to a robot | 4,267 | 425 | 7.9% | 0.8% (1,898) | 7.1% (1,227) | 16.1% (694) | 5.6% (3,819) |
| cs4-quiet | late first try | 1,427 | 142 | 2.6% | 16.2% (277) | 47.9% (236) | 78.4% (245) | 46.2% (758) |
| cs4-quiet | late | 4,933 | 492 | 9.1% | 19.0% (1,645) | 27.9% (1,745) | 49.5% (1,359) | 31.0% (4,749) |
| cs4-quiet | idle | 12,255 | 1221 | 22.7% | 40.3% (957) | 66.1% (944) | 78.2% (920) | 61.3% (2,821) |
| cs4-quiet | hidden first try, to it | 620 | 62 | 1.1% | 9.5% (380) | 10.0% (201) | 12.8% (39) | 9.8% (620) |
| cs4-quiet | in a chain | 1,117 | 111 | 2.1% | 80.7% (834) | 81.0% (705) | 88.2% (710) | 83.1% (2,249) |
| cs4-quiet | unclear | 14 | 1 | 0.0% | 66.7% (3) | 60.0% (5) | 66.7% (6) | 64.3% (14) |
| cs6~-bulk | waited | 1,150 | 573 | 16.1% | – | – | 97.1% (512) | 97.1% (512) |
| cs6~-bulk | hidden exchange | 132 | 66 | 1.9% | – | – | 50.0% (18) | 50.0% (18) |
| cs6~-bulk | hidden first try | 270 | 135 | 3.8% | – | – | 92.6% (270) | 92.6% (270) |
| cs6~-bulk | hidden try to a robot | 16 | 8 | 0.2% | – | – | 0.0% (2) | 0.0% (2) |
| cs6~-bulk | late first try | 4 | 2 | 0.1% | – | – | 0.0% (1) | 0.0% (1) |
| cs6~-bulk | late | 652 | 325 | 9.1% | – | – | 92.0% (250) | 92.0% (250) |
| cs6~-bulk | idle | 4,812 | 2398 | 67.5% | 100.0% (1) | – | 93.3% (689) | 93.3% (690) |
| cs6~-bulk | hidden first try, to it | 270 | 135 | 3.8% | – | – | 92.6% (270) | 92.6% (270) |
| cs6~-bulk | in a chain | 31 | 15 | 0.4% | – | – | 93.3% (30) | 93.3% (30) |
| cs6~-bulk | unclear | 62 | 31 | 0.9% | – | – | 100.0% (4) | 100.0% (4) |
| cs6-bulk | waited | 6,803 | 848 | 22.9% | 45.1% (2,529) | 77.8% (2,073) | 93.6% (3,698) | 74.9% (8,300) |
| cs6-bulk | hidden exchange | 817 | 102 | 2.8% | 0.2% (462) | 5.8% (154) | 28.1% (167) | 7.3% (783) |
| cs6-bulk | hidden first try | 935 | 117 | 3.2% | 37.5% (64) | 67.3% (49) | 91.9% (879) | 87.2% (992) |
| cs6-bulk | hidden try to a robot | 278 | 35 | 0.9% | 4.7% (191) | 17.6% (51) | 57.1% (35) | 13.7% (277) |
| cs6-bulk | late first try | 37 | 5 | 0.1% | 47.1% (17) | 73.3% (15) | 90.0% (10) | 66.7% (42) |
| cs6-bulk | late | 2,905 | 362 | 9.8% | 16.2% (948) | 48.5% (373) | 85.5% (1,199) | 54.0% (2,520) |
| cs6-bulk | idle | 17,327 | 2159 | 58.4% | 35.8% (274) | 61.2% (103) | 91.0% (2,332) | 84.3% (2,709) |
| cs6-bulk | hidden first try, to it | 935 | 117 | 3.2% | 32.8% (58) | 53.3% (30) | 92.4% (847) | 87.5% (935) |
| cs6-bulk | in a chain | 267 | 33 | 0.9% | 70.8% (72) | 75.3% (77) | 87.8% (221) | 81.9% (370) |
| cs6-bulk | unclear | 283 | 35 | 1.0% | 55.4% (130) | 72.4% (76) | 81.4% (43) | 65.1% (249) |
| ef~-pibulk | waited | 6,229 | 776 | 22.1% | 100.0% (6) | 94.5% (477) | 93.5% (3,767) | 93.7% (4,250) |
| ef~-pibulk | hidden exchange | 322 | 40 | 1.1% | – | 7.7% (13) | 55.8% (138) | 51.7% (151) |
| ef~-pibulk | hidden first try | 1,163 | 145 | 4.1% | – | 91.3% (149) | 92.9% (1,037) | 92.7% (1,186) |
| ef~-pibulk | hidden try to a robot | 3 | 0 | 0.0% | – | – | 100.0% (2) | 100.0% (2) |
| ef~-pibulk | late first try | 2 | 0 | 0.0% | – | – | 100.0% (2) | 100.0% (2) |
| ef~-pibulk | late | 2,862 | 357 | 10.1% | 100.0% (3) | 83.8% (228) | 88.5% (1,624) | 88.0% (1,855) |
| ef~-pibulk | idle | 17,038 | 2123 | 60.4% | 100.0% (5) | 91.7% (577) | 90.4% (4,974) | 90.6% (5,556) |
| ef~-pibulk | hidden first try, to it | 1,163 | 145 | 4.1% | – | 91.3% (149) | 93.0% (1,014) | 92.8% (1,163) |
| ef~-pibulk | in a chain | 289 | 36 | 1.0% | – | 94.4% (36) | 93.8% (258) | 93.9% (294) |
| ef~-pibulk | unclear | 323 | 40 | 1.1% | – | 100.0% (11) | 95.8% (48) | 96.6% (59) |
| ef-nagle~-quiet | waited | 12,322 | 1535 | 41.8% | – | – | – | – |
| ef-nagle~-quiet | hidden exchange | 6,845 | 853 | 23.2% | – | – | – | – |
| ef-nagle~-quiet | hidden first try | 0 | 0 | 0.0% | – | – | – | – |
| ef-nagle~-quiet | hidden try to a robot | 251 | 31 | 0.9% | – | – | – | – |
| ef-nagle~-quiet | late first try | 41 | 5 | 0.1% | – | – | – | – |
| ef-nagle~-quiet | late | 4,392 | 547 | 14.9% | – | – | – | – |
| ef-nagle~-quiet | idle | 5,612 | 699 | 19.0% | – | – | – | – |
| ef-nagle~-quiet | hidden first try, to it | 0 | 0 | 0.0% | – | – | – | – |
| ef-nagle~-quiet | in a chain | 0 | 0 | 0.0% | – | – | – | – |
| ef-nagle~-quiet | unclear | 12 | 1 | 0.0% | – | – | – | – |
| snef~-quiet | waited | 20,291 | 2527 | 43.3% | 100.0% (3) | 100.0% (1) | – | 100.0% (4) |
| snef~-quiet | hidden exchange | 9,045 | 1126 | 19.3% | – | – | – | – |
| snef~-quiet | hidden first try | 0 | 0 | 0.0% | – | – | – | – |
| snef~-quiet | hidden try to a robot | 3,202 | 399 | 6.8% | – | – | – | – |
| snef~-quiet | late first try | 1,379 | 172 | 2.9% | – | – | – | – |
| snef~-quiet | late | 2,493 | 310 | 5.3% | – | – | – | – |
| snef~-quiet | idle | 10,469 | 1304 | 22.3% | 100.0% (2) | – | – | 100.0% (2) |
| snef~-quiet | hidden first try, to it | 0 | 0 | 0.0% | – | – | – | – |
| snef~-quiet | in a chain | 0 | 0 | 0.0% | – | – | – | – |
| snef~-quiet | unclear | 1 | 0 | 0.0% | – | – | – | – |
| sncs6-pibulk | waited | 7,122 | 888 | 24.3% | 58.0% (1,575) | 96.7% (1,395) | 99.0% (4,760) | 90.2% (7,730) |
| sncs6-pibulk | hidden exchange | 234 | 29 | 0.8% | 1.9% (103) | 5.1% (39) | 44.6% (65) | 15.9% (207) |
| sncs6-pibulk | hidden first try | 1,291 | 161 | 4.4% | 41.4% (70) | 96.5% (144) | 95.0% (1,172) | 92.4% (1,386) |
| sncs6-pibulk | hidden try to a robot | 98 | 12 | 0.3% | 1.6% (64) | 11.1% (9) | 69.6% (23) | 18.8% (96) |
| sncs6-pibulk | late first try | 13 | 2 | 0.0% | 80.0% (5) | 100.0% (4) | 100.0% (3) | 91.7% (12) |
| sncs6-pibulk | late | 3,372 | 420 | 11.5% | 29.4% (422) | 93.3% (406) | 96.5% (2,312) | 87.0% (3,140) |
| sncs6-pibulk | idle | 16,646 | 2074 | 56.9% | 33.7% (92) | 92.6% (326) | 93.6% (2,820) | 91.8% (3,238) |
| sncs6-pibulk | hidden first try, to it | 1,291 | 161 | 4.4% | 41.4% (29) | 97.0% (132) | 95.1% (1,130) | 94.1% (1,291) |
| sncs6-pibulk | in a chain | 394 | 49 | 1.3% | 68.3% (101) | 90.7% (118) | 90.6% (340) | 86.6% (559) |
| sncs6-pibulk | unclear | 97 | 12 | 0.3% | 57.9% (19) | 81.2% (16) | 82.4% (17) | 73.1% (52) |
| cs6-quiet | waited | 15,812 | 1969 | 35.8% | 39.3% (7,587) | 78.4% (7,098) | 94.0% (5,514) | 68.0% (20,199) |
| cs6-quiet | hidden exchange | 8,817 | 1098 | 20.0% | 0.1% (3,425) | 0.3% (2,314) | 0.1% (1,097) | 0.2% (6,836) |
| cs6-quiet | hidden first try | 1,125 | 140 | 2.6% | 5.8% (908) | 14.9% (235) | 46.5% (71) | 10.0% (1,214) |
| cs6-quiet | hidden try to a robot | 4,899 | 610 | 11.1% | 0.3% (3,400) | 2.6% (837) | 9.0% (167) | 1.1% (4,404) |
| cs6-quiet | late first try | 850 | 106 | 1.9% | 14.1% (283) | 51.2% (127) | 82.0% (50) | 31.7% (460) |
| cs6-quiet | late | 3,472 | 432 | 7.9% | 4.8% (1,505) | 11.0% (992) | 22.0% (437) | 9.4% (2,934) |
| cs6-quiet | idle | 8,409 | 1047 | 19.1% | 32.7% (211) | 62.2% (156) | 78.0% (91) | 51.7% (458) |
| cs6-quiet | hidden first try, to it | 1,125 | 140 | 2.6% | 5.1% (898) | 6.2% (193) | 11.8% (34) | 5.5% (1,125) |
| cs6-quiet | in a chain | 619 | 77 | 1.4% | 73.7% (521) | 78.5% (381) | 91.6% (356) | 80.2% (1,258) |
| cs6-quiet | unclear | 106 | 13 | 0.2% | 13.2% (53) | 18.8% (16) | 0.0% (1) | 14.3% (70) |
| sncs6-bulk | waited | 8,773 | 1093 | 29.8% | 35.1% (3,245) | 93.3% (2,368) | 99.1% (5,466) | 79.1% (11,079) |
| sncs6-bulk | hidden exchange | 849 | 106 | 2.9% | 0.4% (487) | 3.7% (135) | 24.8% (218) | 7.3% (840) |
| sncs6-bulk | hidden first try | 865 | 108 | 2.9% | 25.5% (47) | 66.7% (18) | 98.4% (829) | 94.0% (894) |
| sncs6-bulk | hidden try to a robot | 667 | 83 | 2.3% | 1.8% (570) | 34.5% (29) | 52.4% (164) | 13.9% (763) |
| sncs6-bulk | late first try | 59 | 7 | 0.2% | 14.3% (35) | 87.5% (16) | 75.0% (12) | 44.4% (63) |
| sncs6-bulk | late | 2,924 | 364 | 9.9% | 11.4% (843) | 82.8% (192) | 93.8% (1,571) | 66.3% (2,606) |
| sncs6-bulk | idle | 14,866 | 1852 | 50.4% | 20.5% (161) | 76.2% (42) | 94.1% (1,280) | 85.6% (1,483) |
| sncs6-bulk | hidden first try, to it | 865 | 108 | 2.9% | 24.4% (45) | 28.6% (7) | 99.1% (813) | 94.7% (865) |
| sncs6-bulk | in a chain | 271 | 34 | 0.9% | 74.0% (127) | 86.6% (119) | 93.8% (227) | 86.7% (473) |
| sncs6-bulk | unclear | 200 | 25 | 0.7% | 27.9% (68) | 85.7% (35) | 95.3% (43) | 61.6% (146) |
| newest-ef~-bulk | waited | 2,808 | 350 | 40.9% | 100.0% (1) | – | 99.2% (1,714) | 99.2% (1,715) |
| newest-ef~-bulk | hidden exchange | 433 | 54 | 6.3% | – | – | 59.2% (120) | 59.2% (120) |
| newest-ef~-bulk | hidden first try | 116 | 14 | 1.7% | – | – | 99.1% (116) | 99.1% (116) |
| newest-ef~-bulk | hidden try to a robot | 1 | 0 | 0.0% | – | – | – | – |
| newest-ef~-bulk | late first try | 0 | 0 | 0.0% | – | – | – | – |
| newest-ef~-bulk | late | 865 | 108 | 12.6% | – | – | 96.8% (503) | 96.8% (503) |
| newest-ef~-bulk | idle | 2,605 | 325 | 38.0% | – | – | 91.2% (419) | 91.2% (419) |
| newest-ef~-bulk | hidden first try, to it | 116 | 14 | 1.7% | – | – | 99.1% (116) | 99.1% (116) |
| newest-ef~-bulk | in a chain | 19 | 2 | 0.3% | – | – | 100.0% (19) | 100.0% (19) |
| newest-ef~-bulk | unclear | 11 | 1 | 0.2% | – | – | 100.0% (3) | 100.0% (3) |
| ef~-quiet | waited | 17,094 | 2129 | 41.5% | 100.0% (2) | – | – | 100.0% (2) |
| ef~-quiet | hidden exchange | 6,314 | 786 | 15.3% | – | – | – | – |
| ef~-quiet | hidden first try | 0 | 0 | 0.0% | – | – | – | – |
| ef~-quiet | hidden try to a robot | 4,147 | 516 | 10.1% | – | – | – | – |
| ef~-quiet | late first try | 1,181 | 147 | 2.9% | – | – | – | – |
| ef~-quiet | late | 3,138 | 391 | 7.6% | – | – | – | – |
| ef~-quiet | idle | 9,302 | 1158 | 22.6% | – | – | – | – |
| ef~-quiet | hidden first try, to it | 0 | 0 | 0.0% | – | – | – | – |
| ef~-quiet | in a chain | 0 | 0 | 0.0% | – | – | – | – |
| ef~-quiet | unclear | 17 | 2 | 0.0% | – | – | – | – |
| ef~-bulk | waited | 6,528 | 813 | 23.0% | 100.0% (6) | – | 95.2% (3,141) | 95.2% (3,147) |
| ef~-bulk | hidden exchange | 905 | 113 | 3.2% | 0.0% (3) | – | 46.8% (173) | 46.0% (176) |
| ef~-bulk | hidden first try | 875 | 109 | 3.1% | – | – | 94.7% (875) | 94.7% (875) |
| ef~-bulk | hidden try to a robot | 221 | 28 | 0.8% | – | – | 51.3% (39) | 51.3% (39) |
| ef~-bulk | late first try | 56 | 7 | 0.2% | – | – | 88.9% (9) | 88.9% (9) |
| ef~-bulk | late | 2,806 | 350 | 9.9% | 50.0% (2) | 100.0% (1) | 86.6% (1,229) | 86.5% (1,232) |
| ef~-bulk | idle | 16,550 | 2062 | 58.2% | 50.0% (2) | 100.0% (3) | 91.2% (2,975) | 91.2% (2,980) |
| ef~-bulk | hidden first try, to it | 875 | 109 | 3.1% | – | – | 94.7% (875) | 94.7% (875) |
| ef~-bulk | in a chain | 129 | 16 | 0.5% | – | – | 91.5% (129) | 91.5% (129) |
| ef~-bulk | unclear | 368 | 46 | 1.3% | – | – | 90.2% (51) | 90.2% (51) |
| newest-ef~-quiet | waited | 22,337 | 2783 | 46.4% | 100.0% (5) | 100.0% (1) | – | 100.0% (6) |
| newest-ef~-quiet | hidden exchange | 8,718 | 1086 | 18.1% | – | – | – | – |
| newest-ef~-quiet | hidden first try | 0 | 0 | 0.0% | – | – | – | – |
| newest-ef~-quiet | hidden try to a robot | 2,604 | 324 | 5.4% | – | – | – | – |
| newest-ef~-quiet | late first try | 691 | 86 | 1.4% | – | – | – | – |
| newest-ef~-quiet | late | 4,654 | 580 | 9.7% | – | – | – | – |
| newest-ef~-quiet | idle | 9,134 | 1138 | 19.0% | – | – | – | – |
| newest-ef~-quiet | hidden first try, to it | 0 | 0 | 0.0% | – | – | – | – |
| newest-ef~-quiet | in a chain | 0 | 0 | 0.0% | – | – | – | – |
| newest-ef~-quiet | unclear | 53 | 7 | 0.1% | – | – | – | – |
| cs6-pibulk | waited | 6,322 | 787 | 20.7% | 59.2% (1,641) | 90.2% (1,587) | 95.6% (3,504) | 85.4% (6,732) |
| cs6-pibulk | hidden exchange | 286 | 36 | 0.9% | 1.0% (99) | 3.8% (53) | 37.9% (66) | 12.8% (218) |
| cs6-pibulk | hidden first try | 1,099 | 137 | 3.6% | 40.3% (67) | 87.1% (140) | 92.1% (972) | 88.5% (1,179) |
| cs6-pibulk | hidden try to a robot | 20 | 2 | 0.1% | 9.1% (11) | 33.3% (3) | 57.1% (7) | 28.6% (21) |
| cs6-pibulk | late first try | 6 | 1 | 0.0% | 100.0% (5) | 100.0% (2) | 100.0% (2) | 100.0% (9) |
| cs6-pibulk | late | 3,125 | 389 | 10.2% | 34.5% (699) | 75.0% (512) | 89.4% (1,639) | 73.3% (2,850) |
| cs6-pibulk | idle | 19,074 | 2375 | 62.3% | 57.6% (262) | 85.9% (490) | 89.9% (3,574) | 87.5% (4,326) |
| cs6-pibulk | hidden first try, to it | 1,099 | 137 | 3.6% | 36.1% (36) | 90.8% (120) | 92.4% (943) | 90.4% (1,099) |
| cs6-pibulk | in a chain | 384 | 48 | 1.3% | 63.0% (100) | 77.7% (112) | 88.5% (304) | 81.2% (516) |
| cs6-pibulk | unclear | 276 | 34 | 0.9% | 45.3% (128) | 77.6% (76) | 92.6% (54) | 64.7% (258) |

The same answers by what the computer could overhear since the CF-End: no RTS to another computer (first asked), only answered ones, or one left unanswered; apart from these, the RTS sent in time that another station's answer to the access point had just reserved (its Duration), which sets the computer's NAV anew.

| Setting | At the CF-End | first asked | after others' answered RTS | after another's unanswered RTS | in time another's answer reserved | first asked: opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|---|---|
| ef-quiet | waited | 98.2% (3,213) | 99.2% (3,289) | 98.2% (57) | – | 97.7% (1,829) | 98.7% (991) | 99.5% (393) |
| ef-quiet | hidden exchange | 0.9% (322) | 0.0% (1) | 100.0% (23) | – | 1.4% (142) | 1.0% (105) | 0.0% (75) |
| ef-quiet | hidden first try | 8.8% (181) | 94.1% (17) | 100.0% (34) | – | 8.7% (104) | 9.5% (63) | 7.1% (14) |
| ef-quiet | hidden try to a robot | 12.5% (536) | 98.8% (86) | 100.0% (13) | – | 12.9% (326) | 9.7% (155) | 18.2% (55) |
| ef-quiet | late first try | 84.0% (144) | 98.7% (156) | 100.0% (7) | – | 82.1% (95) | 88.9% (36) | 84.6% (13) |
| ef-quiet | late | 38.9% (916) | 96.6% (439) | 97.9% (47) | – | 53.5% (391) | 29.8% (366) | 23.9% (159) |
| ef-quiet | idle | 88.8% (1,040) | 96.5% (1,118) | 100.0% (48) | 80.0% (5) | 89.6% (709) | 87.0% (246) | 87.1% (85) |
| sncs6~-bulk | waited | 99.7% (895) | 100.0% (1) | – | – | 100.0% (2) | 100.0% (1) | 99.7% (892) |
| sncs6~-bulk | hidden exchange | 64.3% (14) | – | – | – | – | – | 64.3% (14) |
| sncs6~-bulk | hidden first try | 99.4% (343) | – | – | – | – | – | 99.4% (343) |
| sncs6~-bulk | hidden try to a robot | 66.7% (3) | – | – | – | – | – | 66.7% (3) |
| sncs6~-bulk | late first try | – | – | – | – | – | – | – |
| sncs6~-bulk | late | 97.7% (428) | 100.0% (1) | – | – | 100.0% (1) | – | 97.7% (427) |
| sncs6~-bulk | idle | 94.7% (435) | – | – | – | 100.0% (1) | – | 94.7% (434) |
| sncs6~-pibulk | waited | 99.7% (588) | 100.0% (19) | – | – | – | 100.0% (83) | 99.6% (505) |
| sncs6~-pibulk | hidden exchange | 55.6% (18) | – | – | – | – | 0.0% (2) | 62.5% (16) |
| sncs6~-pibulk | hidden first try | 89.5% (228) | 100.0% (4) | – | – | – | 87.5% (16) | 89.6% (212) |
| sncs6~-pibulk | hidden try to a robot | – | – | – | – | – | – | – |
| sncs6~-pibulk | late first try | – | – | – | – | – | – | – |
| sncs6~-pibulk | late | 96.7% (461) | 100.0% (18) | – | 0.0% (1) | 100.0% (1) | 96.9% (65) | 96.7% (395) |
| sncs6~-pibulk | idle | 94.3% (672) | 100.0% (15) | – | – | – | 96.3% (81) | 94.1% (591) |
| ef-bulk | waited | 98.8% (1,034) | 99.4% (928) | 100.0% (4) | – | 99.0% (497) | 97.2% (71) | 98.9% (466) |
| ef-bulk | hidden exchange | 10.2% (88) | 100.0% (2) | 69.8% (63) | – | 1.8% (56) | 0.0% (20) | 66.7% (12) |
| ef-bulk | hidden first try | 90.4% (271) | 96.0% (25) | 66.7% (6) | – | 36.4% (11) | 83.3% (6) | 92.9% (254) |
| ef-bulk | hidden try to a robot | 30.0% (10) | – | 0.0% (2) | – | 0.0% (2) | 0.0% (4) | 75.0% (4) |
| ef-bulk | late first try | 100.0% (1) | 100.0% (1) | – | – | 100.0% (1) | – | – |
| ef-bulk | late | 68.5% (655) | 98.4% (313) | 64.6% (144) | – | 53.4% (326) | 49.0% (51) | 89.9% (278) |
| ef-bulk | idle | 94.3% (1,343) | 98.1% (479) | 66.7% (21) | – | 91.9% (296) | 91.1% (79) | 95.2% (968) |
| newest-ef-quiet | waited | 96.2% (2,740) | 95.8% (1,583) | 93.6% (47) | 100.0% (10) | 96.2% (1,549) | 95.1% (748) | 98.2% (443) |
| newest-ef-quiet | hidden exchange | 0.9% (217) | – | 91.7% (24) | – | 0.0% (94) | 1.2% (83) | 2.5% (40) |
| newest-ef-quiet | hidden first try | 7.7% (195) | 87.5% (16) | 97.9% (47) | – | 11.5% (113) | 2.9% (68) | 0.0% (14) |
| newest-ef-quiet | hidden try to a robot | 6.1% (245) | 100.0% (4) | 100.0% (7) | – | 4.5% (157) | 10.3% (58) | 6.7% (30) |
| newest-ef-quiet | late first try | 83.3% (18) | 75.0% (4) | – | – | 87.5% (16) | 100.0% (1) | 0.0% (1) |
| newest-ef-quiet | late | 42.4% (1,047) | 92.2% (345) | 98.4% (63) | 50.0% (2) | 57.4% (434) | 32.0% (388) | 31.6% (225) |
| newest-ef-quiet | idle | 88.4% (852) | 90.3% (616) | 84.2% (38) | 33.3% (3) | 88.5% (469) | 87.4% (269) | 90.4% (114) |
| cs6~-pibulk | waited | 96.7% (518) | 100.0% (6) | – | – | 100.0% (1) | 98.5% (66) | 96.5% (451) |
| cs6~-pibulk | hidden exchange | 48.6% (35) | – | – | – | – | 0.0% (4) | 54.8% (31) |
| cs6~-pibulk | hidden first try | 89.9% (238) | 100.0% (4) | – | – | – | 81.5% (27) | 91.0% (211) |
| cs6~-pibulk | hidden try to a robot | 66.7% (3) | – | – | – | – | – | 66.7% (3) |
| cs6~-pibulk | late first try | – | – | – | – | – | – | – |
| cs6~-pibulk | late | 85.6% (326) | 100.0% (5) | – | – | – | 82.0% (50) | 86.2% (276) |
| cs6~-pibulk | idle | 90.3% (869) | 100.0% (3) | – | – | – | 89.5% (105) | 90.4% (764) |
| cs6~-quiet | waited | – | – | – | – | – | – | – |
| cs6~-quiet | hidden exchange | – | – | – | – | – | – | – |
| cs6~-quiet | hidden first try | – | – | – | – | – | – | – |
| cs6~-quiet | hidden try to a robot | – | – | – | – | – | – | – |
| cs6~-quiet | late first try | – | – | – | – | – | – | – |
| cs6~-quiet | late | – | – | – | – | – | – | – |
| cs6~-quiet | idle | – | – | – | – | – | – | – |
| newest-ef-bulk | waited | 99.0% (484) | 99.5% (196) | 100.0% (2) | – | 96.9% (97) | 100.0% (91) | 99.3% (296) |
| newest-ef-bulk | hidden exchange | 21.4% (28) | 0.0% (2) | 77.8% (9) | – | 0.0% (8) | 0.0% (10) | 60.0% (10) |
| newest-ef-bulk | hidden first try | 83.6% (61) | 100.0% (1) | 50.0% (4) | – | 0.0% (6) | 33.3% (3) | 96.2% (52) |
| newest-ef-bulk | hidden try to a robot | – | – | – | – | – | – | – |
| newest-ef-bulk | late first try | – | – | – | – | – | – | – |
| newest-ef-bulk | late | 63.7% (179) | 86.7% (30) | 60.7% (28) | – | 47.4% (38) | 28.9% (38) | 82.5% (103) |
| newest-ef-bulk | idle | 87.9% (124) | 100.0% (8) | 100.0% (2) | – | 66.7% (9) | 70.0% (10) | 91.4% (105) |
| snef-quiet | waited | 98.2% (2,849) | 98.3% (4,192) | 97.7% (87) | 100.0% (1) | 98.3% (2,277) | 97.4% (420) | 99.3% (152) |
| snef-quiet | hidden exchange | 0.6% (357) | – | 100.0% (82) | – | 0.6% (181) | 0.7% (140) | 0.0% (36) |
| snef-quiet | hidden first try | 9.2% (240) | 100.0% (41) | 100.0% (62) | – | 9.7% (195) | 4.5% (44) | 100.0% (1) |
| snef-quiet | hidden try to a robot | 13.7% (649) | 98.8% (161) | 100.0% (14) | – | 13.5% (622) | 17.4% (23) | 25.0% (4) |
| snef-quiet | late first try | 91.2% (147) | 97.3% (223) | 100.0% (6) | – | 92.7% (137) | 70.0% (10) | – |
| snef-quiet | late | 46.3% (761) | 94.8% (561) | 97.7% (88) | – | 55.5% (467) | 36.0% (178) | 25.0% (116) |
| snef-quiet | idle | 87.3% (998) | 95.0% (1,316) | 94.0% (50) | 83.3% (6) | 87.6% (846) | 84.1% (107) | 88.9% (45) |
| ef-pibulk | waited | 97.7% (958) | 97.8% (742) | 85.7% (14) | – | 97.8% (361) | 98.2% (166) | 97.4% (431) |
| ef-pibulk | hidden exchange | 19.6% (51) | 0.0% (1) | 64.3% (28) | – | 0.0% (18) | 0.0% (16) | 58.8% (17) |
| ef-pibulk | hidden first try | 89.0% (228) | 100.0% (42) | 70.0% (10) | – | 54.5% (22) | 92.6% (27) | 92.7% (179) |
| ef-pibulk | hidden try to a robot | 10.0% (10) | 100.0% (2) | 75.0% (4) | – | 11.1% (9) | – | 0.0% (1) |
| ef-pibulk | late first try | – | – | – | – | – | – | – |
| ef-pibulk | late | 76.8% (633) | 94.0% (299) | 63.7% (113) | – | 62.6% (227) | 69.4% (111) | 90.5% (295) |
| ef-pibulk | idle | 92.0% (1,595) | 96.5% (508) | 78.6% (28) | 100.0% (3) | 92.8% (250) | 91.8% (269) | 91.8% (1,076) |
| ef-nagle-quiet | waited | 98.2% (2,576) | 97.8% (3,161) | 96.7% (60) | 100.0% (2) | 98.1% (1,232) | 98.2% (792) | 98.6% (552) |
| ef-nagle-quiet | hidden exchange | 0.0% (171) | – | 100.0% (12) | – | 0.0% (73) | 0.0% (62) | 0.0% (36) |
| ef-nagle-quiet | hidden first try | 29.0% (390) | 99.5% (186) | 100.0% (45) | – | 25.0% (132) | 32.6% (144) | 28.9% (114) |
| ef-nagle-quiet | hidden try to a robot | 0.0% (25) | – | 100.0% (2) | – | 0.0% (18) | 0.0% (5) | 0.0% (2) |
| ef-nagle-quiet | late first try | 100.0% (3) | 100.0% (5) | – | – | 100.0% (2) | 100.0% (1) | – |
| ef-nagle-quiet | late | 54.9% (836) | 88.0% (574) | 93.3% (30) | 100.0% (1) | 64.0% (364) | 46.2% (264) | 50.0% (208) |
| ef-nagle-quiet | idle | 88.6% (780) | 92.3% (862) | 94.4% (36) | 50.0% (2) | 89.9% (387) | 88.1% (202) | 86.4% (191) |
| cs4-quiet | waited | 98.8% (8,784) | 99.4% (3,156) | 99.6% (5,338) | 0.1% (8,154) | 97.6% (2,499) | 99.0% (3,389) | 99.7% (2,896) |
| cs4-quiet | hidden exchange | 0.2% (2,925) | 0.0% (3) | 100.0% (620) | 0.5% (1,757) | 0.2% (660) | 0.4% (1,304) | 0.1% (961) |
| cs4-quiet | hidden first try | 9.8% (620) | 100.0% (25) | 99.1% (108) | 0.0% (33) | 9.5% (380) | 10.0% (201) | 12.8% (39) |
| cs4-quiet | hidden try to a robot | 4.7% (720) | 75.0% (20) | 97.0% (168) | 0.1% (2,911) | 11.5% (26) | 6.0% (335) | 3.1% (359) |
| cs4-quiet | late first try | 79.2% (144) | 100.0% (40) | 100.0% (193) | 0.8% (381) | 87.9% (33) | 69.1% (55) | 83.9% (56) |
| cs4-quiet | late | 29.4% (2,102) | 94.7% (282) | 95.1% (608) | 0.5% (1,757) | 48.3% (513) | 24.9% (940) | 20.8% (649) |
| cs4-quiet | idle | 75.6% (1,083) | 93.8% (434) | 96.2% (520) | 0.4% (784) | 74.0% (453) | 77.1% (406) | 76.3% (224) |
| cs6~-bulk | waited | 97.1% (512) | – | – | – | – | – | 97.1% (512) |
| cs6~-bulk | hidden exchange | 50.0% (18) | – | – | – | – | – | 50.0% (18) |
| cs6~-bulk | hidden first try | 92.6% (270) | – | – | – | – | – | 92.6% (270) |
| cs6~-bulk | hidden try to a robot | 0.0% (2) | – | – | – | – | – | 0.0% (2) |
| cs6~-bulk | late first try | 0.0% (1) | – | – | – | – | – | 0.0% (1) |
| cs6~-bulk | late | 92.0% (250) | – | – | – | – | – | 92.0% (250) |
| cs6~-bulk | idle | 93.3% (690) | – | – | – | 100.0% (1) | – | 93.3% (689) |
| cs6-bulk | waited | 95.0% (4,086) | 99.5% (1,093) | 99.6% (1,253) | 0.1% (1,868) | 96.1% (1,017) | 99.0% (414) | 93.9% (2,655) |
| cs6-bulk | hidden exchange | 5.4% (315) | 0.0% (2) | 33.0% (112) | 0.8% (354) | 0.0% (167) | 5.3% (95) | 22.6% (53) |
| cs6-bulk | hidden first try | 87.5% (935) | 97.7% (44) | 40.0% (10) | 0.0% (3) | 32.8% (58) | 53.3% (30) | 92.4% (847) |
| cs6-bulk | hidden try to a robot | 12.1% (107) | 100.0% (6) | 60.0% (30) | 0.7% (134) | 8.3% (72) | 7.4% (27) | 62.5% (8) |
| cs6-bulk | late first try | 76.5% (17) | 100.0% (8) | 100.0% (7) | 0.0% (10) | 88.9% (9) | 33.3% (3) | 80.0% (5) |
| cs6-bulk | late | 81.6% (1,436) | 98.9% (88) | 59.5% (168) | 0.1% (828) | 55.6% (252) | 58.7% (155) | 91.4% (1,029) |
| cs6-bulk | idle | 90.5% (2,494) | 87.5% (16) | 100.0% (14) | 0.0% (185) | 80.5% (118) | 79.7% (59) | 91.2% (2,317) |
| ef~-pibulk | waited | 93.7% (4,175) | 94.4% (72) | 100.0% (2) | 100.0% (1) | 100.0% (6) | 94.5% (477) | 93.5% (3,692) |
| ef~-pibulk | hidden exchange | 51.7% (151) | – | – | – | – | 7.7% (13) | 55.8% (138) |
| ef~-pibulk | hidden first try | 92.8% (1,163) | 86.4% (22) | 100.0% (1) | – | – | 91.3% (149) | 93.0% (1,014) |
| ef~-pibulk | hidden try to a robot | 100.0% (2) | – | – | – | – | – | 100.0% (2) |
| ef~-pibulk | late first try | 100.0% (2) | – | – | – | – | – | 100.0% (2) |
| ef~-pibulk | late | 88.0% (1,825) | 86.2% (29) | 100.0% (1) | – | 100.0% (2) | 83.8% (228) | 88.6% (1,595) |
| ef~-pibulk | idle | 90.6% (5,477) | 88.9% (72) | 85.7% (7) | – | 100.0% (5) | 91.7% (577) | 90.5% (4,895) |
| ef-nagle~-quiet | waited | – | – | – | – | – | – | – |
| ef-nagle~-quiet | hidden exchange | – | – | – | – | – | – | – |
| ef-nagle~-quiet | hidden first try | – | – | – | – | – | – | – |
| ef-nagle~-quiet | hidden try to a robot | – | – | – | – | – | – | – |
| ef-nagle~-quiet | late first try | – | – | – | – | – | – | – |
| ef-nagle~-quiet | late | – | – | – | – | – | – | – |
| ef-nagle~-quiet | idle | – | – | – | – | – | – | – |
| snef~-quiet | waited | 100.0% (4) | – | – | – | 100.0% (3) | 100.0% (1) | – |
| snef~-quiet | hidden exchange | – | – | – | – | – | – | – |
| snef~-quiet | hidden first try | – | – | – | – | – | – | – |
| snef~-quiet | hidden try to a robot | – | – | – | – | – | – | – |
| snef~-quiet | late first try | – | – | – | – | – | – | – |
| snef~-quiet | late | – | – | – | – | – | – | – |
| snef~-quiet | idle | 100.0% (2) | – | – | – | 100.0% (2) | – | – |
| sncs6-pibulk | waited | 99.2% (5,478) | 99.5% (1,071) | 98.7% (478) | 0.4% (703) | 98.7% (795) | 99.0% (613) | 99.3% (4,070) |
| sncs6-pibulk | hidden exchange | 11.3% (124) | 0.0% (1) | 51.4% (37) | 0.0% (45) | 3.2% (62) | 3.8% (26) | 30.6% (36) |
| sncs6-pibulk | hidden first try | 94.1% (1,291) | 96.9% (65) | 50.0% (6) | 0.0% (24) | 41.4% (29) | 97.0% (132) | 95.1% (1,130) |
| sncs6-pibulk | hidden try to a robot | 5.4% (74) | 100.0% (1) | 76.5% (17) | 0.0% (4) | 1.7% (60) | 0.0% (8) | 50.0% (6) |
| sncs6-pibulk | late first try | 100.0% (6) | 100.0% (4) | 100.0% (1) | 0.0% (1) | 100.0% (4) | – | 100.0% (2) |
| sncs6-pibulk | late | 94.1% (2,578) | 96.7% (214) | 83.8% (117) | 0.4% (231) | 52.1% (163) | 95.3% (298) | 97.2% (2,117) |
| sncs6-pibulk | idle | 93.3% (3,087) | 100.0% (84) | 100.0% (9) | 0.0% (58) | 75.9% (29) | 93.2% (310) | 93.4% (2,748) |
| cs6-quiet | waited | 99.4% (5,885) | 99.9% (3,524) | 99.9% (4,356) | 0.2% (6,434) | 98.9% (2,651) | 99.7% (1,978) | 99.8% (1,256) |
| cs6-quiet | hidden exchange | 0.2% (4,048) | 0.0% (2) | – | 0.1% (2,786) | 0.3% (1,072) | 0.3% (1,937) | 0.1% (1,039) |
| cs6-quiet | hidden first try | 5.5% (1,125) | 100.0% (47) | 100.0% (12) | 0.0% (30) | 5.1% (898) | 6.2% (193) | 11.8% (34) |
| cs6-quiet | hidden try to a robot | 2.0% (947) | 70.0% (10) | 100.0% (19) | 0.1% (3,428) | 1.4% (505) | 2.4% (340) | 3.9% (102) |
| cs6-quiet | late first try | 67.1% (82) | 100.0% (34) | 100.0% (57) | 0.0% (287) | 75.0% (48) | 63.0% (27) | 28.6% (7) |
| cs6-quiet | late | 10.8% (1,579) | 96.3% (81) | 100.0% (26) | 0.2% (1,248) | 14.4% (458) | 8.8% (751) | 10.5% (370) |
| cs6-quiet | idle | 62.1% (277) | 100.0% (57) | 100.0% (8) | 0.0% (116) | 55.1% (118) | 66.1% (109) | 70.0% (50) |
| sncs6-bulk | waited | 99.5% (5,128) | 99.6% (1,260) | 99.8% (2,413) | 0.1% (2,278) | 98.8% (1,056) | 99.5% (195) | 99.7% (3,877) |
| sncs6-bulk | hidden exchange | 5.0% (383) | 0.0% (4) | 27.3% (143) | 1.0% (310) | 0.5% (189) | 0.8% (118) | 22.4% (76) |
| sncs6-bulk | hidden first try | 94.7% (865) | 94.7% (19) | 30.0% (10) | – | 24.4% (45) | 28.6% (7) | 99.1% (813) |
| sncs6-bulk | hidden try to a robot | 7.1% (312) | 85.7% (7) | 54.9% (142) | 0.0% (302) | 2.9% (275) | 0.0% (12) | 56.0% (25) |
| sncs6-bulk | late first try | 90.0% (10) | 100.0% (5) | 82.4% (17) | 0.0% (31) | 83.3% (6) | – | 100.0% (4) |
| sncs6-bulk | late | 92.2% (1,618) | 98.4% (63) | 73.1% (238) | 0.1% (687) | 49.7% (171) | 66.7% (30) | 97.8% (1,417) |
| sncs6-bulk | idle | 92.9% (1,348) | 100.0% (11) | 77.8% (9) | 0.0% (115) | 61.5% (52) | 81.8% (22) | 94.3% (1,274) |
| newest-ef~-bulk | waited | 99.2% (1,714) | – | – | 100.0% (1) | 100.0% (1) | – | 99.2% (1,713) |
| newest-ef~-bulk | hidden exchange | 59.2% (120) | – | – | – | – | – | 59.2% (120) |
| newest-ef~-bulk | hidden first try | 99.1% (116) | – | – | – | – | – | 99.1% (116) |
| newest-ef~-bulk | hidden try to a robot | – | – | – | – | – | – | – |
| newest-ef~-bulk | late first try | – | – | – | – | – | – | – |
| newest-ef~-bulk | late | 96.8% (503) | – | – | – | – | – | 96.8% (503) |
| newest-ef~-bulk | idle | 91.2% (419) | – | – | – | – | – | 91.2% (419) |
| ef~-quiet | waited | 100.0% (2) | – | – | – | 100.0% (2) | – | – |
| ef~-quiet | hidden exchange | – | – | – | – | – | – | – |
| ef~-quiet | hidden first try | – | – | – | – | – | – | – |
| ef~-quiet | hidden try to a robot | – | – | – | – | – | – | – |
| ef~-quiet | late first try | – | – | – | – | – | – | – |
| ef~-quiet | late | – | – | – | – | – | – | – |
| ef~-quiet | idle | – | – | – | – | – | – | – |
| ef~-bulk | waited | 95.2% (3,144) | 100.0% (1) | – | 50.0% (2) | 100.0% (6) | – | 95.2% (3,138) |
| ef~-bulk | hidden exchange | 46.0% (176) | – | – | – | 0.0% (3) | – | 46.8% (173) |
| ef~-bulk | hidden first try | 94.7% (875) | – | – | – | – | – | 94.7% (875) |
| ef~-bulk | hidden try to a robot | 51.3% (39) | – | – | – | – | – | 51.3% (39) |
| ef~-bulk | late first try | 88.9% (9) | – | – | – | – | – | 88.9% (9) |
| ef~-bulk | late | 86.5% (1,232) | – | – | – | 50.0% (2) | 100.0% (1) | 86.6% (1,229) |
| ef~-bulk | idle | 91.2% (2,979) | – | – | 0.0% (1) | 50.0% (2) | 100.0% (3) | 91.2% (2,974) |
| newest-ef~-quiet | waited | 100.0% (6) | – | – | – | 100.0% (5) | 100.0% (1) | – |
| newest-ef~-quiet | hidden exchange | – | – | – | – | – | – | – |
| newest-ef~-quiet | hidden first try | – | – | – | – | – | – | – |
| newest-ef~-quiet | hidden try to a robot | – | – | – | – | – | – | – |
| newest-ef~-quiet | late first try | – | – | – | – | – | – | – |
| newest-ef~-quiet | late | – | – | – | – | – | – | – |
| newest-ef~-quiet | idle | – | – | – | – | – | – | – |
| cs6-pibulk | waited | 96.6% (4,406) | 99.5% (1,104) | 99.0% (402) | 0.2% (820) | 99.5% (835) | 98.0% (655) | 95.4% (2,916) |
| cs6-pibulk | hidden exchange | 8.2% (134) | 0.0% (1) | 48.5% (33) | 2.0% (50) | 1.7% (59) | 0.0% (35) | 25.0% (40) |
| cs6-pibulk | hidden first try | 90.4% (1,099) | 95.8% (48) | 38.5% (13) | 0.0% (19) | 36.1% (36) | 90.8% (120) | 92.4% (943) |
| cs6-pibulk | hidden try to a robot | 18.2% (11) | 100.0% (2) | 50.0% (4) | 0.0% (4) | 14.3% (7) | 0.0% (2) | 50.0% (2) |
| cs6-pibulk | late first try | 100.0% (5) | 100.0% (4) | – | – | 100.0% (5) | – | – |
| cs6-pibulk | late | 85.6% (2,082) | 96.9% (196) | 79.5% (146) | 0.5% (426) | 64.8% (330) | 83.8% (272) | 90.5% (1,480) |
| cs6-pibulk | idle | 90.4% (4,113) | 89.4% (66) | 80.0% (10) | 1.5% (137) | 95.9% (147) | 90.6% (438) | 90.1% (3,528) |

## 3. The tries seen in the chains that a BAR of the commands' TID ended, by the rate of the first one seen

| Setting | First seen at | Chains | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Others |
|---|---|---|---|---|---|---|---|---|---|---|
| ef-quiet | 24 Mbit/s | 1097 | 0 | 2 | 7 | 37 | 1049 | 0 | 0 | 2 |
| ef-quiet | 6 Mbit/s | 167 | 0 | 1 | 4 | 160 | 0 | 0 | 0 | 2 |
| ef-bulk | 24 Mbit/s | 43 | 0 | 0 | 1 | 9 | 29 | 1 | 2 | 1 |
| ef-bulk | 6 Mbit/s | 10 | 1 | 1 | 2 | 2 | 1 | 0 | 0 | 3 |
| newest-ef-quiet | 24 Mbit/s | 864 | 0 | 2 | 8 | 45 | 806 | 0 | 0 | 3 |
| newest-ef-quiet | 6 Mbit/s | 172 | 0 | 1 | 8 | 163 | 0 | 0 | 0 | 0 |
| newest-ef-bulk | 24 Mbit/s | 14 | 0 | 0 | 0 | 6 | 4 | 0 | 1 | 3 |
| newest-ef-bulk | 6 Mbit/s | 3 | 0 | 0 | 1 | 2 | 0 | 0 | 0 | 0 |
| snef-quiet | 24 Mbit/s | 1044 | 1 | 2 | 13 | 53 | 968 | 0 | 0 | 7 |
| snef-quiet | 6 Mbit/s | 231 | 0 | 0 | 9 | 222 | 0 | 0 | 0 | 0 |
| ef-pibulk | 24 Mbit/s | 58 | 0 | 0 | 0 | 2 | 33 | 10 | 7 | 6 |
| ef-pibulk | 6 Mbit/s | 12 | 0 | 0 | 3 | 6 | 1 | 1 | 0 | 1 |
| ef-nagle-quiet | 24 Mbit/s | 535 | 0 | 3 | 12 | 34 | 477 | 0 | 0 | 9 |
| ef-nagle-quiet | 6 Mbit/s | 267 | 2 | 2 | 14 | 243 | 0 | 0 | 0 | 6 |
| cs4-quiet | 24 Mbit/s | 9473 | 2 | 14 | 62 | 475 | 8893 | 1 | 0 | 26 |
| cs4-quiet | 6 Mbit/s | 624 | 3 | 7 | 28 | 576 | 0 | 0 | 0 | 10 |
| cs6-bulk | 24 Mbit/s | 557 | 0 | 1 | 17 | 74 | 315 | 4 | 1 | 145 |
| cs6-bulk | 6 Mbit/s | 54 | 1 | 3 | 12 | 24 | 1 | 0 | 0 | 13 |
| sncs6-pibulk | 24 Mbit/s | 327 | 0 | 3 | 8 | 42 | 171 | 13 | 4 | 86 |
| sncs6-pibulk | 6 Mbit/s | 42 | 0 | 4 | 3 | 21 | 2 | 0 | 0 | 12 |
| cs6-quiet | 24 Mbit/s | 3569 | 4 | 13 | 123 | 230 | 3196 | 0 | 0 | 3 |
| cs6-quiet | 6 Mbit/s | 930 | 2 | 6 | 23 | 898 | 0 | 0 | 0 | 1 |
| sncs6-bulk | 24 Mbit/s | 683 | 0 | 2 | 18 | 60 | 427 | 3 | 1 | 172 |
| sncs6-bulk | 6 Mbit/s | 59 | 1 | 6 | 11 | 29 | 1 | 0 | 1 | 10 |
| cs6-pibulk | 24 Mbit/s | 436 | 0 | 3 | 14 | 55 | 255 | 18 | 3 | 88 |
| cs6-pibulk | 6 Mbit/s | 47 | 0 | 5 | 6 | 24 | 3 | 0 | 0 | 9 |

## 4. The same chains by what the access point did at the last CF-End before their first try (3 ms)

- ef-quiet: 1264 chains; late: 421 (33%), hidden try to a robot: 342 (27%), hidden exchange: 240 (19%), hidden first try: 143 (11%), no CF-End in the 3 ms before: 58 (5%), idle: 42 (3%), late first try: 12 (1%), waited: 6 (0%)
- sncs6~-bulk: 0 chains; 
- sncs6~-pibulk: 0 chains; 
- ef-bulk: 53 chains; late: 22 (42%), hidden exchange: 11 (21%), no CF-End in the 3 ms before: 7 (13%), idle: 4 (8%), hidden first try: 4 (8%), hidden try to a robot: 3 (6%), waited: 1 (2%), unclear: 1 (2%)
- newest-ef-quiet: 1036 chains; late: 442 (43%), hidden try to a robot: 182 (18%), hidden exchange: 156 (15%), hidden first try: 152 (15%), no CF-End in the 3 ms before: 55 (5%), idle: 34 (3%), waited: 12 (1%), late first try: 2 (0%), unclear: 1 (0%)
- cs6~-pibulk: 0 chains; 
- cs6~-quiet: 0 chains; 
- newest-ef-bulk: 17 chains; late: 8 (47%), idle: 3 (18%), no CF-End in the 3 ms before: 3 (18%), hidden first try: 2 (12%), hidden exchange: 1 (6%)
- snef-quiet: 1275 chains; hidden try to a robot: 342 (27%), late: 287 (23%), hidden exchange: 256 (20%), hidden first try: 203 (16%), idle: 93 (7%), no CF-End in the 3 ms before: 71 (6%), waited: 15 (1%), late first try: 6 (0%), in a chain: 2 (0%)
- ef-pibulk: 70 chains; late: 26 (37%), no CF-End in the 3 ms before: 18 (26%), hidden exchange: 9 (13%), idle: 8 (11%), hidden first try: 6 (9%), hidden try to a robot: 1 (1%), waited: 1 (1%), unclear: 1 (1%)
- ef-nagle-quiet: 802 chains; late: 272 (34%), hidden first try: 222 (28%), no CF-End in the 3 ms before: 107 (13%), hidden exchange: 104 (13%), idle: 57 (7%), hidden try to a robot: 17 (2%), in a chain: 11 (1%), waited: 7 (1%), unclear: 5 (1%)
- cs4-quiet: 10097 chains; hidden exchange: 3773 (37%), hidden try to a robot: 2795 (28%), late: 2314 (23%), hidden first try: 501 (5%), idle: 352 (3%), waited: 149 (1%), no CF-End in the 3 ms before: 125 (1%), late first try: 83 (1%), in a chain: 3 (0%), unclear: 2 (0%)
- cs6~-bulk: 0 chains; 
- cs6-bulk: 611 chains; hidden exchange: 176 (29%), no CF-End in the 3 ms before: 168 (27%), late: 126 (21%), idle: 73 (12%), hidden first try: 30 (5%), hidden try to a robot: 20 (3%), waited: 17 (3%), in a chain: 1 (0%)
- ef~-pibulk: 0 chains; 
- ef-nagle~-quiet: 0 chains; 
- snef~-quiet: 0 chains; 
- sncs6-pibulk: 369 chains; no CF-End in the 3 ms before: 230 (62%), hidden exchange: 34 (9%), idle: 32 (9%), late: 29 (8%), hidden try to a robot: 16 (4%), waited: 14 (4%), hidden first try: 11 (3%), in a chain: 3 (1%)
- cs6-quiet: 4499 chains; hidden exchange: 2574 (57%), hidden first try: 894 (20%), late: 788 (18%), idle: 101 (2%), hidden try to a robot: 82 (2%), waited: 23 (1%), no CF-End in the 3 ms before: 22 (0%), unclear: 7 (0%), in a chain: 4 (0%), late first try: 4 (0%)
- sncs6-bulk: 742 chains; hidden exchange: 224 (30%), no CF-End in the 3 ms before: 213 (29%), late: 118 (16%), hidden try to a robot: 112 (15%), hidden first try: 28 (4%), idle: 27 (4%), waited: 13 (2%), in a chain: 3 (0%), late first try: 3 (0%), unclear: 1 (0%)
- newest-ef~-bulk: 0 chains; 
- ef~-quiet: 0 chains; 
- ef~-bulk: 0 chains; 
- newest-ef~-quiet: 0 chains; 
- cs6-pibulk: 483 chains; no CF-End in the 3 ms before: 241 (50%), late: 92 (19%), idle: 54 (11%), hidden exchange: 47 (10%), hidden first try: 22 (5%), waited: 14 (3%), in a chain: 6 (1%), unclear: 4 (1%), hidden try to a robot: 3 (1%)

## 5. The chains whose first RTS stayed unanswered after a CF-End, by the time left in the reservation at that RTS

The share of them that ended in a BAR, not an answer (how many chains), in steps of 100 us of the time left; and, for the chains that did, the time from the first RTS to the BAR and to the last try, and what was left of the reservation at the last try (us). Covered: only the computer asked first after a hidden exchange, first try or try to a robot.

- ef-quiet: 1,667 chains, 69.4% ended in a BAR, after 5%: 1492, 10%: 1535, 25%: 1617, 50%: 1721, 75%: 1845, 90%: 1993 (1157)
  - to the last try: 5%: 956, 10%: 1004, 25%: 1076, 50%: 1174, 75%: 1273, 90%: 1405 (1157); left at it: 5%: 419, 10%: 536, 25%: 764, 50%: 1006, 75%: 1258, 90%: 1404 (1157)
  - all, 69.4% (1,667): 1500-1600: 21.7% (23); 1600-1700: 50.0% (34); 1700-1800: 72.4% (76); 1800-1900: 67.6% (111); 1900-2000: 72.8% (173); 2000-2100: 68.3% (189); 2100-2200: 75.1% (189); 2200-2300: 67.1% (170); 2300-2400: 83.9% (192); 2400-2500: 77.0% (183); 2500-2600: 86.1% (202)
  - covered, 79.8% (897): 1700-1800: 89.7% (39); 1800-1900: 82.1% (67); 1900-2000: 79.2% (125); 2000-2100: 70.8% (120); 2100-2200: 82.1% (117); 2200-2300: 68.5% (111); 2300-2400: 90.4% (104); 2400-2500: 81.9% (83); 2500-2600: 90.1% (101)
- sncs6~-bulk: 19 chains, 0.0% ended in a BAR, after –
  - to the last try: –; left at it: –
  - all, 0.0% (19): 
  - covered, 0.0% (5): 
- sncs6~-pibulk: 37 chains, 0.0% ended in a BAR, after –
  - to the last try: –; left at it: –
  - all, 0.0% (37): 
  - covered, 0.0% (15): 
- ef-bulk: 234 chains, 17.1% ended in a BAR, after 5%: 1549, 10%: 1598, 25%: 1778, 50%: 1882, 75%: 2054, 90%: 2299 (40)
  - to the last try: 5%: 1013, 10%: 1090, 25%: 1166, 50%: 1352, 75%: 1512, 90%: 1764 (40); left at it: 5%: -580, 10%: 52, 25%: 469, 50%: 710, 75%: 952, 90%: 1086 (40)
  - all, 17.1% (234): 1900-2000: 30.0% (20); 2000-2100: 29.2% (24); 2200-2300: 27.6% (29); 2400-2500: 28.6% (21)
  - covered, 35.6% (45): 
- newest-ef-quiet: 1,548 chains, 61.1% ended in a BAR, after 5%: 1472, 10%: 1517, 25%: 1598, 50%: 1702, 75%: 1807, 90%: 1966 (946)
  - to the last try: 5%: 931, 10%: 976, 25%: 1059, 50%: 1149, 75%: 1246, 90%: 1364 (946); left at it: 5%: 652, 10%: 788, 25%: 1009, 50%: 1208, 75%: 1368, 90%: 1475 (946)
  - all, 61.1% (1,548): 1600-1700: 20.0% (20); 1700-1800: 29.4% (34); 1800-1900: 56.7% (30); 1900-2000: 55.9% (68); 2000-2100: 58.6% (128); 2100-2200: 63.5% (126); 2200-2300: 66.0% (194); 2300-2400: 67.5% (209); 2400-2500: 63.8% (246); 2500-2600: 81.0% (342); 2600-2700: 38.9% (36)
  - covered, 79.6% (612): 1900-2000: 84.8% (33); 2000-2100: 70.6% (68); 2100-2200: 85.2% (61); 2200-2300: 76.9% (91); 2300-2400: 84.5% (110); 2400-2500: 75.0% (128); 2500-2600: 83.5% (97)
- cs6~-pibulk: 115 chains, 0.0% ended in a BAR, after –
  - to the last try: –; left at it: –
  - all, 0.0% (115): 
  - covered, 0.0% (21): 
- newest-ef-bulk: 52 chains, 21.2% ended in a BAR, after 5%: 1465, 10%: 1468, 25%: 1597, 50%: 1729, 75%: 2094, 90%: 2557 (11)
  - to the last try: 5%: 974, 10%: 990, 25%: 1097, 50%: 1246, 75%: 1551, 90%: 1669 (11); left at it: 5%: -282, 10%: 239, 25%: 599, 50%: 999, 75%: 1262, 90%: 1295 (11)
  - all, 21.2% (52): 
  - covered, 25.0% (12): 
- snef-quiet: 1,726 chains, 64.1% ended in a BAR, after 5%: 1508, 10%: 1560, 25%: 1648, 50%: 1751, 75%: 1876, 90%: 2026 (1107)
  - to the last try: 5%: 966, 10%: 1009, 25%: 1094, 50%: 1198, 75%: 1309, 90%: 1442 (1107); left at it: 5%: 430, 10%: 585, 25%: 833, 50%: 1077, 75%: 1277, 90%: 1410 (1107)
  - all, 64.1% (1,726): 1500-1600: 25.0% (24); 1600-1700: 34.5% (29); 1700-1800: 56.5% (46); 1800-1900: 46.2% (78); 1900-2000: 62.4% (125); 2000-2100: 58.3% (240); 2100-2200: 63.6% (176); 2200-2300: 64.0% (225); 2300-2400: 73.7% (205); 2400-2500: 86.0% (179); 2500-2600: 87.6% (242); 2600-2700: 88.5% (26)
  - covered, 74.4% (1,066): 1700-1800: 81.0% (21); 1800-1900: 62.8% (43); 1900-2000: 75.3% (89); 2000-2100: 62.9% (175); 2100-2200: 67.2% (128); 2200-2300: 68.1% (160); 2300-2400: 81.0% (158); 2400-2500: 86.6% (134); 2500-2600: 89.0% (127)
- ef-pibulk: 276 chains, 17.0% ended in a BAR, after 5%: 1551, 10%: 1584, 25%: 1732, 50%: 1900, 75%: 2336, 90%: 2615 (47)
  - to the last try: 5%: 940, 10%: 1020, 25%: 1158, 50%: 1357, 75%: 1622, 90%: 1884 (47); left at it: 5%: -444, 10%: -249, 25%: 391, 50%: 806, 75%: 1118, 90%: 1254 (47)
  - all, 17.0% (276): 1900-2000: 5.0% (20); 2000-2100: 16.7% (24); 2100-2200: 9.5% (21); 2200-2300: 21.9% (32); 2400-2500: 34.8% (23)
  - covered, 31.1% (45): 
- ef-nagle-quiet: 1,062 chains, 53.9% ended in a BAR, after 5%: 1419, 10%: 1474, 25%: 1567, 50%: 1679, 75%: 1814, 90%: 2009 (572)
  - to the last try: 5%: 879, 10%: 933, 25%: 1028, 50%: 1120, 75%: 1237, 90%: 1389 (572); left at it: 5%: 317, 10%: 500, 25%: 813, 50%: 1062, 75%: 1299, 90%: 1430 (572)
  - all, 53.9% (1,062): 1100-1200: 5.0% (20); 1200-1300: 11.1% (27); 1300-1400: 42.9% (21); 1400-1500: 52.0% (25); 1500-1600: 33.3% (21); 1700-1800: 46.7% (45); 1800-1900: 45.5% (66); 1900-2000: 70.8% (72); 2000-2100: 62.9% (105); 2100-2200: 62.6% (115); 2200-2300: 54.5% (110); 2300-2400: 61.1% (108); 2400-2500: 70.8% (113); 2500-2600: 76.4% (106)
  - covered, 74.0% (431): 1800-1900: 72.7% (22); 1900-2000: 97.1% (34); 2000-2100: 84.8% (46); 2100-2200: 71.0% (69); 2200-2300: 66.7% (57); 2300-2400: 59.7% (72); 2400-2500: 77.3% (66); 2500-2600: 78.9% (38)
- cs4-quiet: 21,328 chains, 45.0% ended in a BAR, after 5%: 1495, 10%: 1539, 25%: 1618, 50%: 1710, 75%: 1811, 90%: 1927 (9608)
  - to the last try: 5%: 967, 10%: 1005, 25%: 1080, 50%: 1165, 75%: 1263, 90%: 1362 (9608); left at it: 5%: 568, 10%: 681, 25%: 862, 50%: 1077, 75%: 1301, 90%: 1445 (9608)
  - all, 45.0% (21,328): 0-100: 0.0% (36); 100-200: 0.0% (42); 200-300: 0.0% (40); 300-400: 0.0% (40); 400-500: 0.0% (52); 500-600: 4.2% (48); 600-700: 0.0% (61); 700-800: 0.0% (50); 800-900: 0.0% (86); 900-1000: 0.0% (70); 1000-1100: 3.2% (94); 1100-1200: 7.1% (84); 1200-1300: 7.9% (101); 1300-1400: 9.9% (141); 1400-1500: 11.3% (177); 1500-1600: 14.8% (256); 1600-1700: 23.0% (357); 1700-1800: 31.6% (569); 1800-1900: 46.0% (956); 1900-2000: 52.5% (1,591); 2000-2100: 47.4% (2,690); 2100-2200: 34.1% (3,157); 2200-2300: 35.9% (3,848); 2300-2400: 46.8% (2,662); 2400-2500: 55.0% (1,511); 2500-2600: 83.6% (2,564); 2600-2700: 62.2% (45)
  - covered, 86.1% (4,114): 1500-1600: 85.2% (27); 1600-1700: 88.9% (54); 1700-1800: 91.6% (107); 1800-1900: 83.2% (214); 1900-2000: 85.1% (242); 2000-2100: 82.6% (230); 2100-2200: 77.5% (138); 2200-2300: 85.1% (202); 2300-2400: 91.7% (541); 2400-2500: 80.3% (533); 2500-2600: 89.6% (1,748); 2600-2700: 81.0% (21)
- cs6~-bulk: 50 chains, 0.0% ended in a BAR, after –
  - to the last try: –; left at it: –
  - all, 0.0% (50): 
  - covered, 0.0% (14): 
- cs6-bulk: 3,989 chains, 7.2% ended in a BAR, after 5%: 1308, 10%: 1336, 25%: 1395, 50%: 1465, 75%: 1560, 90%: 1712 (287)
  - to the last try: 5%: 780, 10%: 815, 25%: 870, 50%: 945, 75%: 1030, 90%: 1124 (287); left at it: 5%: -670, 10%: -582, 25%: -320, 50%: -101, 75%: 104, 90%: 178 (287)
  - all, 7.2% (3,989): 0-100: 0.0% (175); 100-200: 2.2% (224); 200-300: 0.4% (224); 300-400: 1.0% (315); 400-500: 2.6% (378); 500-600: 4.4% (458); 600-700: 5.9% (572); 700-800: 3.7% (821); 800-900: 9.7% (424); 900-1000: 29.5% (244); 1000-1100: 48.3% (147)
  - covered, 32.4% (386): 400-500: 13.6% (22); 500-600: 8.9% (45); 600-700: 4.2% (24); 700-800: 4.5% (22); 800-900: 13.3% (45); 900-1000: 45.7% (116); 1000-1100: 65.1% (86)
- ef~-pibulk: 698 chains, 0.0% ended in a BAR, after –
  - to the last try: –; left at it: –
  - all, 0.0% (698): 100-200: 0.0% (22); 300-400: 0.0% (20); 1500-1600: 0.0% (20); 1700-1800: 0.0% (28); 1800-1900: 0.0% (31); 1900-2000: 0.0% (34); 2000-2100: 0.0% (43); 2100-2200: 0.0% (33); 2200-2300: 0.0% (49); 2300-2400: 0.0% (35); 2400-2500: 0.0% (57); 2500-2600: 0.0% (114)
  - covered, 0.0% (94): 2400-2500: 0.0% (20); 2500-2600: 0.0% (25)
- sncs6-pibulk: 1,444 chains, 5.5% ended in a BAR, after 5%: 1263, 10%: 1334, 25%: 1392, 50%: 1488, 75%: 1584, 90%: 1701 (80)
  - to the last try: 5%: 749, 10%: 794, 25%: 884, 50%: 958, 75%: 1045, 90%: 1168 (80); left at it: 5%: -827, 10%: -736, 25%: -430, 50%: -195, 75%: 105, 90%: 150 (80)
  - all, 5.5% (1,444): 0-100: 4.9% (41); 100-200: 2.8% (72); 200-300: 1.3% (78); 300-400: 1.4% (69); 400-500: 1.5% (132); 500-600: 5.3% (150); 600-700: 5.7% (159); 700-800: 2.9% (549); 800-900: 8.8% (68); 900-1000: 19.5% (82); 1000-1100: 51.6% (31)
  - covered, 22.3% (175): 600-700: 15.4% (26); 700-800: 18.2% (22); 800-900: 13.6% (22); 900-1000: 30.0% (40); 1000-1100: 51.9% (27)
- cs6-quiet: 21,562 chains, 20.2% ended in a BAR, after 5%: 1262, 10%: 1287, 25%: 1333, 50%: 1386, 75%: 1434, 90%: 1503 (4354)
  - to the last try: 5%: 762, 10%: 789, 25%: 834, 50%: 886, 75%: 931, 90%: 977 (4354); left at it: 5%: -249, 10%: 62, 25%: 101, 50%: 154, 75%: 202, 90%: 251 (4354)
  - all, 20.2% (21,562): 0-100: 1.4% (143); 100-200: 0.0% (257); 200-300: 0.2% (560); 300-400: 1.1% (836); 400-500: 1.0% (1,844); 500-600: 1.5% (2,572); 600-700: 1.0% (3,351); 700-800: 2.1% (3,838); 800-900: 6.7% (2,564); 900-1000: 35.7% (1,579); 1000-1100: 85.5% (3,963); 1100-1200: 83.6% (55)
  - covered, 54.9% (5,931): 100-200: 0.0% (34); 200-300: 0.0% (86); 300-400: 1.2% (161); 400-500: 0.0% (192); 500-600: 2.1% (243); 600-700: 3.9% (204); 700-800: 4.6% (302); 800-900: 10.5% (856); 900-1000: 56.4% (776); 1000-1100: 87.9% (3,027); 1100-1200: 92.9% (42)
- sncs6-bulk: 4,245 chains, 9.1% ended in a BAR, after 5%: 1298, 10%: 1339, 25%: 1395, 50%: 1474, 75%: 1557, 90%: 1697 (388)
  - to the last try: 5%: 788, 10%: 831, 25%: 886, 50%: 965, 75%: 1020, 90%: 1119 (388); left at it: 5%: -561, 10%: -447, 25%: -310, 50%: -160, 75%: 105, 90%: 178 (388)
  - all, 9.1% (4,245): 0-100: 1.4% (73); 100-200: 1.1% (91); 200-300: 1.7% (119); 300-400: 0.5% (201); 400-500: 2.1% (331); 500-600: 7.2% (377); 600-700: 8.9% (621); 700-800: 3.7% (1,705); 800-900: 18.6% (404); 900-1000: 28.6% (192); 1000-1100: 78.2% (124)
  - covered, 38.4% (518): 600-700: 15.4% (26); 700-800: 14.6% (158); 800-900: 28.0% (93); 900-1000: 46.1% (102); 1000-1100: 80.2% (116)
- newest-ef~-bulk: 18 chains, 0.0% ended in a BAR, after –
  - to the last try: –; left at it: –
  - all, 0.0% (18): 
  - covered, 0.0% (4): 
- ef~-bulk: 300 chains, 0.0% ended in a BAR, after –
  - to the last try: –; left at it: –
  - all, 0.0% (300): 2200-2300: 0.0% (27); 2400-2500: 0.0% (24); 2500-2600: 0.0% (44)
  - covered, 0.0% (52): 
- cs6-pibulk: 2,209 chains, 5.4% ended in a BAR, after 5%: 1294, 10%: 1306, 25%: 1378, 50%: 1450, 75%: 1540, 90%: 1655 (120)
  - to the last try: 5%: 788, 10%: 798, 25%: 868, 50%: 940, 75%: 1020, 90%: 1144 (120); left at it: 5%: -825, 10%: -638, 25%: -284, 50%: -82, 75%: 80, 90%: 168 (120)
  - all, 5.4% (2,209): 0-100: 1.4% (146); 100-200: 3.0% (201); 200-300: 0.7% (137); 300-400: 0.8% (241); 400-500: 1.7% (240); 500-600: 3.1% (162); 600-700: 4.5% (154); 700-800: 1.4% (488); 800-900: 20.5% (171); 900-1000: 20.3% (123); 1000-1100: 21.0% (119); 1100-1200: 3.7% (27)
  - covered, 26.4% (174): 800-900: 17.2% (29); 900-1000: 32.7% (52); 1000-1100: 45.7% (46)

## 6. The robots: their frames acknowledged, and those the access point gave up (passed over by a BAR)

The access point sends each of these frames after a CTS to itself. Seen: by the sniffer. An unanswered CTS may have been for another device's frame.

| Setting | Robot | Acknowledged exchanges | the CTS seen | the data frame seen | Frames given up | per minute | a try's data frame seen | BARs | with an unanswered CTS since the last acknowledgement | ms since then, median (10th-90th percentile) | Acknowledged, begun with a CF-End | BARs with only a CF-End in the 2 ms before, not the access point | by chance | The commands' frames seen | of these, sent before | with only a CF-End seen before them |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q0-quiet | esp0 | 30,600 | 92.3% | 1.0% | 13 | 1.3 | 0 | 13 | 2 | 20.3 (16.9-29.3) | 0 | 0 | 0.0 | 620 | 92 (14.8%) | 0.0% |
| q0-quiet | esp2 | 35,484 | 94.6% | 1.2% | 20 | 2.0 | 0 | 20 | 2 | 21.9 (16.3-34.1) | 0 | 0 | 0.0 | 540 | 50 (9.3%) | 0.0% |
| ef-quiet | esp0 | 6,515 | 89.9% | 70.3% | 140 | 69.8 | 0 | 132 | 20 | 17.4 (13.2-22.6) | 216 | 84 | 7.1 | 4,659 | 1,398 (30.0%) | 90.5% |
| ef-quiet | esp2 | 6,907 | 97.9% | 30.3% | 38 | 18.9 | 0 | 38 | 6 | 18.0 (14.2-21.5) | 12 | 17 | 2.0 | 2,110 | 290 (13.7%) | 86.2% |
| expire-quiet | esp0 | 25,061 | 92.2% | 4.0% | 120 | 12.0 | 14 | 22 | 8 | 21.3 (16.8-297.1) | 0 | 0 | 0.0 | 3,505 | 632 (18.0%) | 0.0% |
| expire-quiet | esp2 | 33,935 | 94.1% | 0.8% | 10 | 1.0 | 0 | 10 | 1 | 20.9 (15.1-23.7) | 0 | 0 | 0.0 | 384 | 57 (14.8%) | 0.0% |
| q1-bulk | esp0 | 2,487 | 14.8% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 123 | 13 (10.6%) | 0.0% |
| q1-bulk | esp2 | 2,630 | 13.1% | 0.1% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 131 | 11 (8.4%) | 0.0% |
| sncs6~-bulk | esp0 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 683 | 41 (6.0%) | 48.8% |
| sncs6~-bulk | esp2 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 518 | 61 (11.8%) | 42.6% |
| expire-bulk | esp0 | 5,839 | 38.0% | 2.4% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 755 | 134 (17.7%) | 0.0% |
| expire-bulk | esp2 | 5,240 | 36.4% | 2.6% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 416 | 31 (7.5%) | 0.0% |
| sncs6~-pibulk | esp0 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 51 | 3 (5.9%) | 33.3% |
| sncs6~-pibulk | esp2 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 355 | 30 (8.5%) | 23.3% |
| fq-pibulk | esp0 | 6,926 | 30.3% | 1.1% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 318 | 16 (5.0%) | 0.0% |
| fq-pibulk | esp2 | 8,411 | 31.2% | 7.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 1,531 | 93 (6.1%) | 0.0% |
| sfifo-bulk | esp0 | 32,143 | 86.4% | 2.2% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 1,012 | 86 (8.5%) | 2.3% |
| sfifo-bulk | esp2 | 32,480 | 88.8% | 4.7% | 1 | 0.1 | 0 | 1 | 1 | 30.4 (30.4-30.4) | 0 | 0 | 0.0 | 1,806 | 160 (8.9%) | 0.0% |
| sn-bulk | esp0 | 11,528 | 44.2% | 7.9% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 2,069 | 112 (5.4%) | 0.0% |
| sn-bulk | esp2 | 12,001 | 44.0% | 1.4% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 526 | 31 (5.9%) | 0.0% |
| ef-bulk | esp0 | 5,161 | 87.8% | 5.9% | 24 | 12.0 | 0 | 24 | 6 | 16.6 (9.5-24.3) | 33 | 5 | 1.8 | 344 | 29 (8.4%) | 44.8% |
| ef-bulk | esp2 | 5,231 | 86.8% | 4.3% | 12 | 6.0 | 0 | 11 | 1 | 28.5 (8.0-36.9) | 0 | 1 | 0.8 | 270 | 17 (6.3%) | 41.2% |
| cs1-quiet | esp0 | 22,992 | 90.3% | 1.6% | 2 | 0.2 | 0 | 2 | 1 | 15.0 (14.3-15.6) | 0 | 0 | 0.0 | 446 | 76 (17.0%) | 0.0% |
| cs1-quiet | esp2 | 24,638 | 94.2% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 1 | 1 (100.0%) | 0.0% |
| q0-nagle-quiet | esp0 | 27,365 | 66.9% | 4.1% | 7 | 0.7 | 0 | 7 | 2 | 22.8 (15.4-28.3) | 0 | 0 | 0.0 | 1,644 | 182 (11.1%) | 0.0% |
| q0-nagle-quiet | esp2 | 27,796 | 68.1% | 7.5% | 11 | 1.1 | 0 | 11 | 2 | 18.0 (10.8-26.1) | 0 | 0 | 0.0 | 2,788 | 258 (9.3%) | 0.0% |
| newest-ef-quiet | esp0 | 3,775 | 90.1% | 57.1% | 53 | 26.4 | 1 | 50 | 13 | 18.6 (14.2-60.3) | 114 | 27 | 2.6 | 2,195 | 567 (25.8%) | 91.4% |
| newest-ef-quiet | esp2 | 4,014 | 96.5% | 36.1% | 52 | 25.9 | 0 | 48 | 21 | 19.9 (15.0-146.9) | 3 | 24 | 2.5 | 1,476 | 247 (16.7%) | 86.2% |
| fq-quiet | esp0 | 32,900 | 91.4% | 1.8% | 32 | 3.2 | 0 | 32 | 7 | 21.3 (17.7-29.3) | 0 | 0 | 0.0 | 775 | 121 (15.6%) | 0.0% |
| fq-quiet | esp2 | 35,086 | 94.0% | 0.0% | 26 | 2.6 | 0 | 25 | 6 | 22.9 (13.0-33.9) | 0 | 0 | 0.0 | 122 | 13 (10.7%) | 0.0% |
| cs6~-pibulk | esp0 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 189 | 23 (12.2%) | 78.3% |
| cs6~-pibulk | esp2 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 843 | 83 (9.8%) | 51.8% |
| cs6~-quiet | esp0 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 4,764 | 1,769 (37.1%) | 93.4% |
| cs6~-quiet | esp2 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 3,500 | 747 (21.3%) | 87.3% |
| newest-ef-bulk | esp0 | 755 | 88.3% | 0.0% | 10 | 5.0 | 0 | 10 | 5 | 384.8 (196.2-486.2) | 3 | 0 | 0.2 | 0 | – | – |
| newest-ef-bulk | esp2 | 756 | 91.1% | 0.0% | 6 | 3.0 | 0 | 6 | 0 | 112.1 (57.9-317.4) | 0 | 0 | 0.1 | 0 | – | – |
| fq-bulk | esp0 | 31,651 | 85.5% | 1.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 571 | 85 (14.9%) | 0.0% |
| fq-bulk | esp2 | 32,303 | 88.4% | 5.2% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 1,958 | 184 (9.4%) | 0.0% |
| snef-quiet | esp0 | 6,257 | 86.5% | 68.7% | 132 | 65.8 | 0 | 125 | 14 | 17.3 (12.5-20.4) | 169 | 111 | 7.4 | 4,414 | 1,430 (32.4%) | 89.6% |
| snef-quiet | esp2 | 6,901 | 96.4% | 58.9% | 50 | 24.9 | 1 | 49 | 7 | 17.3 (13.3-20.3) | 3 | 42 | 2.9 | 4,105 | 881 (21.5%) | 87.5% |
| ef-pibulk | esp0 | 3,881 | 82.3% | 7.6% | 43 | 21.4 | 0 | 39 | 17 | 21.5 (11.6-39.8) | 21 | 9 | 3.5 | 330 | 31 (9.4%) | 51.6% |
| ef-pibulk | esp2 | 4,257 | 83.6% | 0.5% | 41 | 20.4 | 0 | 37 | 9 | 16.5 (11.4-33.3) | 0 | 3 | 3.3 | 34 | 4 (11.8%) | 0.0% |
| newest-bulk | esp0 | 1,584 | 59.8% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 120 | 10 (8.3%) | 0.0% |
| newest-bulk | esp2 | 1,577 | 62.7% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 119 | 16 (13.4%) | 0.0% |
| sn-pibulk | esp0 | 7,506 | 29.7% | 2.2% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 531 | 34 (6.4%) | 0.0% |
| sn-pibulk | esp2 | 8,594 | 30.7% | 6.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 1,427 | 103 (7.2%) | 0.0% |
| sn-quiet | esp0 | 33,437 | 89.0% | 5.2% | 180 | 17.9 | 46 | 51 | 33 | 31.9 (16.4-134.7) | 0 | 0 | 0.0 | 2,634 | 543 (20.6%) | 0.6% |
| sn-quiet | esp2 | 35,734 | 93.9% | 0.0% | 12 | 1.2 | 0 | 12 | 8 | 19.5 (17.6-22.7) | 0 | 0 | 0.0 | 122 | 9 (7.4%) | 0.0% |
| fqroot-bulk | esp0 | 8,864 | 41.3% | 7.2% | 37 | 3.7 | 3 | 2 | 2 | 438.9 (429.5-448.4) | 0 | 0 | 0.0 | 2,873 | 528 (18.4%) | 0.0% |
| fqroot-bulk | esp2 | 9,711 | 41.9% | 11.1% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 2,284 | 161 (7.0%) | 0.0% |
| q1-quiet | esp0 | 26,707 | 91.2% | 4.3% | 26 | 2.6 | 2 | 26 | 9 | 21.0 (17.0-37.1) | 0 | 0 | 0.0 | 1,743 | 228 (13.1%) | 0.0% |
| q1-quiet | esp2 | 32,400 | 93.0% | 0.3% | 20 | 2.0 | 0 | 19 | 5 | 21.7 (11.9-33.3) | 0 | 0 | 0.0 | 240 | 36 (15.0%) | 0.0% |
| newest-quiet | esp0 | 28,497 | 93.0% | 1.8% | 16 | 1.6 | 1 | 16 | 9 | 44.3 (18.8-277.5) | 0 | 0 | 0.0 | 698 | 146 (20.9%) | 0.0% |
| newest-quiet | esp2 | 29,543 | 94.6% | 0.5% | 28 | 2.8 | 0 | 26 | 10 | 28.0 (14.4-169.5) | 0 | 0 | 0.0 | 263 | 30 (11.4%) | 0.0% |
| q0-pibulk | esp0 | 6,426 | 27.8% | 6.3% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 1,272 | 101 (7.9%) | 0.0% |
| q0-pibulk | esp2 | 7,453 | 30.2% | 1.6% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 421 | 31 (7.4%) | 0.0% |
| q0-bulk | esp0 | 9,647 | 41.6% | 3.7% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 869 | 62 (7.1%) | 0.0% |
| q0-bulk | esp2 | 9,214 | 41.7% | 15.3% | 2 | 0.2 | 0 | 2 | 2 | 119.5 (43.4-195.5) | 0 | 0 | 0.0 | 3,153 | 170 (5.4%) | 0.0% |
| ef-nagle-quiet | esp0 | 5,315 | 64.6% | 5.6% | 27 | 13.5 | 0 | 26 | 2 | 17.3 (14.2-22.0) | 40 | 22 | 1.0 | 353 | 34 (9.6%) | 91.2% |
| ef-nagle-quiet | esp2 | 5,263 | 66.5% | 8.5% | 7 | 3.5 | 0 | 7 | 2 | 16.9 (13.4-19.4) | 2 | 2 | 0.3 | 513 | 70 (13.6%) | 77.1% |
| cs4-quiet | esp0 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 28,650 | 8,164 (28.5%) | 95.8% |
| cs4-quiet | esp2 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 6,227 | 858 (13.8%) | 91.4% |
| cs6~-bulk | esp0 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 207 | 12 (5.8%) | 33.3% |
| cs6~-bulk | esp2 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 459 | 43 (9.4%) | 41.9% |
| cs6-bulk | esp0 | 3,126 | 92.8% | 73.5% | 1 | 0.1 | 0 | 1 | 1 | 4.0 (4.0-4.0) | 4 | 0 | 0.1 | 5,508 | 788 (14.3%) | 62.7% |
| cs6-bulk | esp2 | 3,252 | 91.8% | 0.0% | 1 | 0.1 | 1 | 1 | 1 | 27.7 (27.7-27.7) | 0 | 0 | 0.1 | 156 | 32 (20.5%) | 34.4% |
| ef~-pibulk | esp0 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 298 | 35 (11.7%) | 22.9% |
| ef~-pibulk | esp2 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 108 | 18 (16.7%) | 16.7% |
| ef-nagle~-quiet | esp0 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 2,602 | 423 (16.3%) | 88.7% |
| ef-nagle~-quiet | esp2 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 643 | 57 (8.9%) | 96.5% |
| snef~-quiet | esp0 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 22,173 | 6,249 (28.2%) | 96.4% |
| snef~-quiet | esp2 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 10,018 | 1,576 (15.7%) | 95.7% |
| sncs6-pibulk | esp0 | 3,232 | 91.5% | 42.1% | 0 | 0.0 | 0 | 0 | 0 | – | 3 | 0 | 0.0 | 2,206 | 228 (10.3%) | 54.8% |
| sncs6-pibulk | esp2 | 2,770 | 86.4% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 226 | 23 (10.2%) | 21.7% |
| cs6-quiet | esp0 | 2,689 | 28.3% | 88.2% | 205 | 25.5 | 11 | 190 | 20 | 17.0 (15.2-19.7) | 15 | 181 | 6.3 | 22,649 | 7,592 (33.5%) | 96.8% |
| cs6-quiet | esp2 | 3,471 | 92.0% | 86.2% | 22 | 2.7 | 1 | 22 | 0 | 17.1 (15.9-17.6) | 0 | 21 | 0.7 | 9,109 | 1,391 (15.3%) | 96.2% |
| sncs6-bulk | esp0 | 91 | 24.2% | 6.6% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 4,926 | 806 (16.4%) | 69.0% |
| sncs6-bulk | esp2 | 3,256 | 94.4% | 82.1% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 4,099 | 635 (15.5%) | 76.1% |
| newest-ef~-bulk | esp0 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 43 | 9 (20.9%) | 66.7% |
| newest-ef~-bulk | esp2 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 0 | – | – |
| ef~-quiet | esp0 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 21,886 | 6,772 (30.9%) | 94.7% |
| ef~-quiet | esp2 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 7,677 | 1,097 (14.3%) | 95.6% |
| ef~-bulk | esp0 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 4,594 | 666 (14.5%) | 57.5% |
| ef~-bulk | esp2 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 587 | 52 (8.9%) | 34.6% |
| newest-ef~-quiet | esp0 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 19,816 | 4,820 (24.3%) | 95.4% |
| newest-ef~-quiet | esp2 | 0 | 0.0% | 0.0% | 0 | 0.0 | 0 | 0 | 0 | – | 0 | 0 | 0.0 | 6,070 | 1,093 (18.0%) | 95.4% |
| cs6-pibulk | esp0 | 420 | 60.2% | 18.1% | 0 | 0.0 | 0 | 0 | 0 | – | 1 | 0 | 0.0 | 373 | 40 (10.7%) | 45.0% |
| cs6-pibulk | esp2 | 3,260 | 94.0% | 6.0% | 1 | 0.1 | 0 | 1 | 0 | 17.3 (17.3-17.3) | 0 | 1 | 0.1 | 242 | 21 (8.7%) | 52.4% |

## 7. Whose exchanges started with a CF-End

Of the exchanges that the access point began with a CTS to itself and a device's Block Ack ended, how many had started with a CF-End, and how many had waited for one, per device; and the first against the second. The access point's backoff does not know the addressee, so where this ratio is far below the other computers', the overlap cost the device the access point's frame too.

| Setting | Exchanges | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|---|
| ef-quiet | started with a CF-End | 223 (111/min) | 40 (20/min) | 80 (40/min) | 185 (92/min) | 12 (6/min) |
| ef-quiet | waited for one | 320 (159/min) | 145 (72/min) | 87 (43/min) | 1,693 (844/min) | 876 (437/min) |
| ef-quiet | ratio | 0.70 | 0.28 | 0.92 | 0.11 | 0.01 |
| sncs6~-bulk | started with a CF-End | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) |
| sncs6~-bulk | waited for one | 2 (1/min) | 2 (1/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) |
| sncs6~-bulk | ratio | 0.00 | 0.00 | – | – | – |
| sncs6~-pibulk | started with a CF-End | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) |
| sncs6~-pibulk | waited for one | 7 (3/min) | 24 (12/min) | 1 (0/min) | 0 (0/min) | 0 (0/min) |
| sncs6~-pibulk | ratio | 0.00 | 0.00 | 0.00 | – | – |
| ef-bulk | started with a CF-End | 67 (33/min) | 2 (1/min) | 2 (1/min) | 33 (16/min) | 0 (0/min) |
| ef-bulk | waited for one | 54 (27/min) | 23 (11/min) | 15 (7/min) | 303 (151/min) | 122 (61/min) |
| ef-bulk | ratio | 1.24 | 0.09 | 0.13 | 0.11 | 0.00 |
| newest-ef-quiet | started with a CF-End | 287 (143/min) | 36 (18/min) | 130 (65/min) | 78 (39/min) | 3 (1/min) |
| newest-ef-quiet | waited for one | 492 (245/min) | 331 (165/min) | 253 (126/min) | 862 (429/min) | 592 (295/min) |
| newest-ef-quiet | ratio | 0.58 | 0.11 | 0.51 | 0.09 | 0.01 |
| cs6~-pibulk | started with a CF-End | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) |
| cs6~-pibulk | waited for one | 4 (2/min) | 25 (12/min) | 2 (1/min) | 0 (0/min) | 0 (0/min) |
| cs6~-pibulk | ratio | 0.00 | 0.00 | 0.00 | – | – |
| cs6~-quiet | started with a CF-End | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) |
| cs6~-quiet | waited for one | 1 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) |
| cs6~-quiet | ratio | 0.00 | – | – | – | – |
| newest-ef-bulk | started with a CF-End | 27 (13/min) | 2 (1/min) | 1 (0/min) | 3 (1/min) | 0 (0/min) |
| newest-ef-bulk | waited for one | 72 (36/min) | 79 (39/min) | 74 (37/min) | 33 (16/min) | 37 (18/min) |
| newest-ef-bulk | ratio | 0.38 | 0.03 | 0.01 | 0.09 | 0.00 |
| snef-quiet | started with a CF-End | 261 (130/min) | 37 (18/min) | 1 (0/min) | 131 (65/min) | 3 (1/min) |
| snef-quiet | waited for one | 201 (100/min) | 113 (56/min) | 69 (34/min) | 1,257 (627/min) | 1,026 (512/min) |
| snef-quiet | ratio | 1.30 | 0.33 | 0.01 | 0.10 | 0.00 |
| ef-pibulk | started with a CF-End | 36 (18/min) | 2 (1/min) | 1 (0/min) | 20 (10/min) | 0 (0/min) |
| ef-pibulk | waited for one | 53 (26/min) | 64 (32/min) | 19 (9/min) | 196 (98/min) | 87 (43/min) |
| ef-pibulk | ratio | 0.68 | 0.03 | 0.05 | 0.10 | 0.00 |
| ef-nagle-quiet | started with a CF-End | 137 (68/min) | 22 (11/min) | 65 (32/min) | 38 (19/min) | 2 (1/min) |
| ef-nagle-quiet | waited for one | 205 (102/min) | 178 (89/min) | 192 (96/min) | 281 (140/min) | 312 (156/min) |
| ef-nagle-quiet | ratio | 0.67 | 0.12 | 0.34 | 0.14 | 0.01 |
| cs4-quiet | started with a CF-End | 1,801 (179/min) | 1,652 (165/min) | 691 (69/min) | 0 (0/min) | 0 (0/min) |
| cs4-quiet | waited for one | 1,956 (195/min) | 1,675 (167/min) | 922 (92/min) | 0 (0/min) | 0 (0/min) |
| cs4-quiet | ratio | 0.92 | 0.99 | 0.75 | – | – |
| cs6~-bulk | started with a CF-End | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) |
| cs6~-bulk | waited for one | 7 (3/min) | 2 (1/min) | 1 (0/min) | 0 (0/min) | 0 (0/min) |
| cs6~-bulk | ratio | 0.00 | 0.00 | 0.00 | – | – |
| cs6-bulk | started with a CF-End | 224 (28/min) | 76 (9/min) | 36 (4/min) | 4 (0/min) | 0 (0/min) |
| cs6-bulk | waited for one | 283 (35/min) | 131 (16/min) | 60 (7/min) | 243 (30/min) | 74 (9/min) |
| cs6-bulk | ratio | 0.79 | 0.58 | 0.60 | 0.02 | 0.00 |
| ef~-pibulk | started with a CF-End | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) |
| ef~-pibulk | waited for one | 30 (4/min) | 151 (19/min) | 3 (0/min) | 0 (0/min) | 0 (0/min) |
| ef~-pibulk | ratio | 0.00 | 0.00 | 0.00 | – | – |
| ef-nagle~-quiet | started with a CF-End | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) |
| ef-nagle~-quiet | waited for one | 4 (0/min) | 2 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) |
| ef-nagle~-quiet | ratio | 0.00 | 0.00 | – | – | – |
| snef~-quiet | started with a CF-End | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) |
| snef~-quiet | waited for one | 5 (1/min) | 2 (0/min) | 1 (0/min) | 0 (0/min) | 0 (0/min) |
| snef~-quiet | ratio | 0.00 | 0.00 | 0.00 | – | – |
| sncs6-pibulk | started with a CF-End | 117 (15/min) | 14 (2/min) | 6 (1/min) | 3 (0/min) | 0 (0/min) |
| sncs6-pibulk | waited for one | 339 (42/min) | 265 (33/min) | 21 (3/min) | 366 (46/min) | 78 (10/min) |
| sncs6-pibulk | ratio | 0.35 | 0.05 | 0.29 | 0.01 | 0.00 |
| cs6-quiet | started with a CF-End | 2,472 (308/min) | 2,034 (253/min) | 693 (86/min) | 12 (1/min) | 0 (0/min) |
| cs6-quiet | waited for one | 1,799 (224/min) | 1,308 (163/min) | 677 (84/min) | 617 (77/min) | 411 (51/min) |
| cs6-quiet | ratio | 1.37 | 1.56 | 1.02 | 0.02 | 0.00 |
| sncs6-bulk | started with a CF-End | 282 (35/min) | 84 (10/min) | 33 (4/min) | 0 (0/min) | 0 (0/min) |
| sncs6-bulk | waited for one | 282 (35/min) | 97 (12/min) | 55 (7/min) | 3 (0/min) | 317 (39/min) |
| sncs6-bulk | ratio | 1.00 | 0.87 | 0.60 | 0.00 | 0.00 |
| newest-ef~-bulk | started with a CF-End | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) |
| newest-ef~-bulk | waited for one | 9 (1/min) | 9 (1/min) | 2 (0/min) | 0 (0/min) | 0 (0/min) |
| newest-ef~-bulk | ratio | 0.00 | 0.00 | 0.00 | – | – |
| ef~-quiet | started with a CF-End | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) |
| ef~-quiet | waited for one | 7 (1/min) | 3 (0/min) | 1 (0/min) | 0 (0/min) | 0 (0/min) |
| ef~-quiet | ratio | 0.00 | 0.00 | 0.00 | – | – |
| ef~-bulk | started with a CF-End | 1 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) |
| ef~-bulk | waited for one | 20 (2/min) | 21 (3/min) | 8 (1/min) | 0 (0/min) | 0 (0/min) |
| ef~-bulk | ratio | 0.05 | 0.00 | 0.00 | – | – |
| newest-ef~-quiet | started with a CF-End | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) |
| newest-ef~-quiet | waited for one | 11 (1/min) | 3 (0/min) | 0 (0/min) | 0 (0/min) | 0 (0/min) |
| newest-ef~-quiet | ratio | 0.00 | 0.00 | – | – | – |
| cs6-pibulk | started with a CF-End | 129 (16/min) | 32 (4/min) | 24 (3/min) | 1 (0/min) | 0 (0/min) |
| cs6-pibulk | waited for one | 367 (46/min) | 218 (27/min) | 57 (7/min) | 28 (3/min) | 362 (45/min) |
| cs6-pibulk | ratio | 0.35 | 0.15 | 0.42 | 0.04 | 0.00 |

The median strength at the sniffer (dBm), of the laptop's RTS and of the others' Block Acks:

- ef-quiet: laptop -26, ap -57, opi14 -63, opi20 -64, opi21 -58, esp0 -67, esp2 -54
- sncs6~-bulk: laptop -26, ap -57, opi14 -63, opi20 -64, opi21 -58
- sncs6~-pibulk: laptop -26, ap -58, opi14 -63, opi20 -64, opi21 -58
- ef-bulk: laptop -26, ap -57, opi14 -63, opi20 -64, opi21 -58, esp0 -68, esp2 -55
- newest-ef-quiet: laptop -26, ap -57, opi14 -63, opi20 -64, opi21 -58, esp0 -68, esp2 -55
- cs6~-pibulk: laptop -26, ap -57, opi14 -63, opi20 -64, opi21 -58
- cs6~-quiet: laptop -26, ap -57, opi14 -63, opi20 -67, opi21 -58, esp0 -55
- newest-ef-bulk: laptop -26, ap -57, opi14 -63, opi20 -67, opi21 -58, esp0 -66, esp2 -55
- snef-quiet: laptop -26, ap -57, opi14 -63, opi20 -67, opi21 -58, esp0 -67, esp2 -55
- ef-pibulk: laptop -26, ap -57, opi14 -63, opi20 -66, opi21 -58, esp0 -68, esp2 -55
- ef-nagle-quiet: laptop -26, ap -57, opi14 -63, opi20 -64, opi21 -58, esp0 -66, esp2 -55
- cs4-quiet: laptop -35, ap -59, opi14 -71, opi20 -61, opi21 -61
- cs6~-bulk: laptop -26, ap -57, opi14 -63, opi20 -64, opi21 -58
- cs6-bulk: laptop -35, ap -60, opi14 -77, opi20 -61, opi21 -61, esp0 -76, esp2 -57
- ef~-pibulk: laptop -35, ap -60, opi14 -75, opi20 -60, opi21 -61
- ef-nagle~-quiet: laptop -35, ap -60, opi14 -72, opi20 -61, opi21 -61
- snef~-quiet: laptop -35, ap -60, opi14 -73, opi20 -61, opi21 -61
- sncs6-pibulk: laptop -35, ap -60, opi14 -75, opi20 -60, opi21 -61, esp0 -74, esp2 -56
- cs6-quiet: laptop -35, ap -59, opi14 -73, opi20 -61, opi21 -61, esp0 -77, esp2 -56
- sncs6-bulk: laptop -35, ap -60, opi14 -76, opi20 -61, opi21 -61, esp0 -88, esp2 -56
- newest-ef~-bulk: laptop -35, ap -60, opi14 -73, opi20 -60, opi21 -61
- ef~-quiet: laptop -35, ap -60, opi14 -77, opi20 -61, opi21 -61, esp0 -66
- ef~-bulk: laptop -35, ap -60, opi14 -72, opi20 -61, opi21 -61
- newest-ef~-quiet: laptop -35, ap -60, opi14 -77, opi20 -60, opi21 -61
- cs6-pibulk: laptop -35, ap -60, opi14 -77, opi20 -60, opi21 -61, esp0 -86, esp2 -54

## 8. Per run

| Run | waited: share; answered | hidden exchange: share; answered | hidden first try: share; answered | hidden try to a robot: share; answered | late first try: share; answered | late: share; answered | idle: share; answered |
|---|---|---|---|---|---|---|---|
| cs4-quiet-r1 | 41.3%; 68.4% (3,028) | 4.5%; 9.6% (178) | 1.4%; 28.7% (87) | 7.7%; 10.5% (371) | 2.4%; 50.4% (133) | 11.6%; 43.4% (774) | 29.6%; 61.7% (801) |
| cs4-quiet-r10 | 37.5%; 67.7% (2,485) | 14.9%; 9.1% (616) | 1.0%; 34.1% (88) | 6.6%; 8.2% (319) | 2.2%; 45.0% (109) | 8.2%; 37.0% (454) | 27.0%; 51.7% (203) |
| cs4-quiet-r2 | 42.2%; 71.7% (3,127) | 4.8%; 7.8% (180) | 1.8%; 31.5% (124) | 7.9%; 16.0% (399) | 1.6%; 54.3% (92) | 12.0%; 40.0% (695) | 28.1%; 64.5% (865) |
| cs4-quiet-r3 | 44.0%; 68.6% (2,269) | 8.4%; 15.1% (332) | 0.9%; 17.9% (56) | 12.5%; 3.0% (598) | 3.4%; 46.7% (90) | 10.8%; 18.6% (527) | 18.5%; 62.3% (228) |
| cs4-quiet-r4 | 44.8%; 65.7% (2,330) | 13.1%; 12.1% (513) | 1.5%; 11.4% (88) | 12.1%; 3.3% (572) | 3.8%; 32.2% (59) | 7.6%; 20.7% (338) | 15.4%; 51.1% (88) |
| cs4-quiet-r5 | 41.8%; 66.2% (2,428) | 14.7%; 14.3% (691) | 1.0%; 15.9% (69) | 7.1%; 2.9% (347) | 2.9%; 41.5% (53) | 7.4%; 29.7% (364) | 22.8%; 61.1% (131) |
| cs4-quiet-r6 | 44.3%; 63.3% (2,463) | 15.5%; 12.1% (702) | 1.2%; 14.1% (71) | 5.8%; 2.8% (281) | 1.9%; 46.7% (30) | 10.5%; 22.1% (456) | 18.3%; 51.9% (108) |
| cs4-quiet-r7 | 42.7%; 67.4% (2,528) | 16.1%; 11.2% (681) | 1.0%; 31.9% (69) | 6.3%; 2.8% (285) | 1.8%; 52.5% (40) | 9.3%; 25.4% (393) | 20.5%; 65.5% (139) |
| cs4-quiet-r8 | 39.0%; 66.3% (2,492) | 16.1%; 12.7% (684) | 0.8%; 34.9% (63) | 5.4%; 2.8% (246) | 2.1%; 44.9% (69) | 7.9%; 28.9% (412) | 26.5%; 58.8% (119) |
| cs4-quiet-r9 | 41.2%; 67.5% (2,282) | 15.9%; 12.2% (728) | 1.0%; 19.7% (71) | 8.2%; 4.0% (401) | 4.2%; 42.2% (83) | 6.8%; 27.7% (336) | 20.5%; 63.3% (139) |
| cs6-bulk-r1 | 16.2%; 96.9% (257) | 1.5%; 66.7% (9) | 4.1%; 91.7% (145) | 0.0%; – | 0.1%; 0.0% (1) | 9.3%; 90.5% (126) | 67.5%; 93.7% (347) |
| cs6-bulk-r10 | 28.0%; 61.2% (1,438) | 6.6%; 3.4% (208) | 2.9%; 65.9% (126) | 2.7%; 6.2% (96) | 0.3%; 41.7% (12) | 10.7%; 33.8% (343) | 46.9%; 62.1% (174) |
| cs6-bulk-r2 | 16.1%; 97.3% (255) | 2.2%; 33.3% (9) | 3.5%; 93.6% (125) | 0.4%; 0.0% (2) | 0.0%; – | 9.0%; 93.5% (124) | 67.5%; 93.0% (343) |
| cs6-bulk-r3 | 20.5%; 98.2% (1,043) | 0.8%; 12.0% (25) | 4.5%; 88.6% (166) | 3.5%; 23.1% (121) | 0.5%; 85.7% (21) | 8.5%; 58.6% (273) | 59.5%; 90.8% (294) |
| cs6-bulk-r4 | 24.7%; 75.1% (1,083) | 2.6%; 6.2% (81) | 2.5%; 87.9% (99) | 0.4%; 6.7% (15) | 0.1%; 50.0% (4) | 10.1%; 54.4% (320) | 57.8%; 83.0% (393) |
| cs6-bulk-r5 | 22.6%; 69.8% (901) | 2.1%; 7.7% (78) | 2.9%; 92.9% (112) | 0.3%; 0.0% (13) | 0.0%; 0.0% (1) | 9.8%; 56.2% (324) | 60.4%; 86.0% (379) |
| cs6-bulk-r6 | 23.8%; 78.3% (1,147) | 2.3%; 6.5% (92) | 3.6%; 89.4% (141) | 0.0%; – | 0.0%; – | 9.8%; 60.8% (316) | 58.7%; 85.8% (386) |
| cs6-bulk-r7 | 20.8%; 74.7% (874) | 2.9%; 10.1% (99) | 3.0%; 95.0% (120) | 0.2%; 12.5% (8) | 0.1%; 50.0% (2) | 9.8%; 59.6% (319) | 61.5%; 88.9% (343) |
| cs6-bulk-r8 | 22.7%; 72.6% (1,036) | 2.8%; 7.8% (116) | 3.1%; 90.1% (121) | 0.5%; 0.0% (15) | 0.1%; 100.0% (2) | 10.0%; 52.4% (334) | 58.9%; 83.2% (339) |
| cs6-bulk-r9 | 21.0%; 73.0% (778) | 2.4%; 13.1% (84) | 2.8%; 88.8% (107) | 0.2%; 22.2% (9) | 0.0%; – | 9.6%; 58.8% (291) | 62.3%; 84.5% (401) |
| cs6-pibulk-r1 | 15.2%; 93.9% (261) | 1.5%; 40.0% (10) | 3.1%; 92.6% (121) | 0.9%; 100.0% (2) | 0.1%; – | 8.1%; 80.0% (150) | 69.9%; 88.5% (435) |
| cs6-pibulk-r10 | 16.2%; 78.2% (609) | 0.6%; 15.4% (13) | 2.7%; 94.8% (116) | 0.0%; – | 0.0%; – | 8.5%; 74.8% (290) | 69.5%; 86.0% (507) |
| cs6-pibulk-r2 | 14.9%; 99.6% (263) | 3.1%; 52.0% (25) | 3.2%; 87.6% (121) | 0.2%; 0.0% (1) | 0.0%; – | 9.8%; 90.6% (181) | 67.5%; 92.2% (437) |
| cs6-pibulk-r3 | 26.5%; 99.1% (1,471) | 0.9%; 6.5% (31) | 4.9%; 87.3% (189) | 0.3%; 31.2% (16) | 0.2%; 100.0% (9) | 13.5%; 73.5% (548) | 51.9%; 91.9% (629) |
| cs6-pibulk-r4 | 21.9%; 89.1% (820) | 1.5%; 19.6% (56) | 4.0%; 82.2% (163) | 0.0%; – | 0.0%; – | 10.7%; 73.6% (352) | 59.6%; 88.9% (551) |
| cs6-pibulk-r5 | 22.9%; 78.2% (894) | 0.8%; 14.3% (28) | 4.0%; 87.6% (153) | 0.0%; – | 0.0%; – | 11.2%; 75.1% (382) | 58.9%; 85.3% (573) |
| cs6-pibulk-r6 | 21.8%; 78.5% (827) | 0.7%; 5.6% (18) | 3.7%; 85.1% (148) | 0.0%; – | 0.0%; – | 10.6%; 71.3% (355) | 61.1%; 84.3% (593) |
| cs6-pibulk-r7 | 20.1%; 78.7% (734) | 0.7%; 15.8% (19) | 3.8%; 92.7% (151) | 0.0%; – | 0.0%; – | 10.9%; 73.4% (353) | 62.2%; 87.3% (581) |
| cs6-pibulk-r8 | 19.1%; 88.4% (713) | 1.5%; 11.8% (34) | 2.5%; 87.5% (112) | 0.0%; – | 0.0%; – | 8.5%; 77.3% (304) | 66.8%; 89.4% (426) |
| cs6-pibulk-r9 | 17.9%; 80.0% (664) | 0.9%; 5.3% (19) | 3.3%; 93.2% (147) | 0.2%; 20.0% (5) | 0.0%; – | 8.2%; 66.5% (266) | 67.3%; 86.9% (466) |
| cs6-quiet-r1 | 35.8%; – | 6.0%; – | 0.0%; – | 9.2%; – | 1.1%; – | 8.5%; – | 39.3%; – |
| cs6-quiet-r10 | 34.6%; 66.8% (2,467) | 19.5%; 0.3% (774) | 2.1%; 27.8% (151) | 7.3%; 1.5% (342) | 1.4%; 37.7% (69) | 8.4%; 21.1% (393) | 25.2%; 58.3% (72) |
| cs6-quiet-r2 | 46.7%; – | 8.2%; – | 0.0%; – | 15.4%; – | 1.7%; – | 10.1%; – | 17.9%; – |
| cs6-quiet-r3 | 40.3%; 99.7% (2,489) | 16.2%; 0.3% (614) | 4.3%; 6.3% (239) | 14.9%; 1.6% (691) | 2.2%; 50.0% (20) | 8.3%; 6.6% (351) | 10.2%; 52.0% (50) |
| cs6-quiet-r4 | 35.1%; 63.8% (2,770) | 15.9%; 0.3% (738) | 2.9%; 3.6% (166) | 17.1%; 0.7% (902) | 2.8%; 25.4% (114) | 6.6%; 7.3% (330) | 18.4%; 51.1% (90) |
| cs6-quiet-r5 | 35.6%; 61.8% (2,569) | 22.3%; 0.1% (975) | 2.6%; 9.4% (149) | 12.4%; 1.6% (625) | 2.4%; 28.9% (90) | 8.1%; 4.6% (366) | 15.4%; 40.0% (40) |
| cs6-quiet-r6 | 34.3%; 61.1% (2,309) | 23.0%; 0.0% (1,044) | 3.0%; 6.3% (174) | 10.6%; 0.2% (538) | 2.1%; 22.7% (44) | 8.0%; 5.8% (382) | 17.7%; 39.5% (43) |
| cs6-quiet-r7 | 35.1%; 63.0% (2,476) | 22.4%; 0.2% (1,006) | 2.2%; 10.8% (130) | 9.6%; 0.2% (471) | 1.6%; 23.1% (39) | 8.2%; 6.4% (393) | 19.4%; 56.9% (65) |
| cs6-quiet-r8 | 34.9%; 62.8% (2,488) | 21.3%; 0.2% (899) | 1.8%; 6.6% (106) | 8.9%; 0.9% (438) | 1.9%; 40.0% (45) | 6.9%; 13.2% (325) | 23.0%; 46.4% (56) |
| cs6-quiet-r9 | 37.0%; 65.2% (2,631) | 19.4%; 0.1% (786) | 1.6%; 12.1% (99) | 8.4%; 2.3% (397) | 1.2%; 46.2% (39) | 8.4%; 10.2% (394) | 22.3%; 64.3% (42) |
| ef-bulk-r1 | 16.1%; 99.2% (943) | 1.5%; 40.5% (79) | 3.3%; 88.6% (140) | 0.2%; 22.2% (9) | 0.0%; 100.0% (2) | 9.9%; 77.6% (522) | 67.5%; 95.3% (936) |
| ef-bulk-r10 | 22.9%; 93.5% (230) | 5.3%; 44.8% (29) | 2.2%; 94.3% (70) | 1.2%; 50.0% (4) | 0.6%; 50.0% (2) | 8.8%; 80.4% (92) | 57.8%; 90.1% (213) |
| ef-bulk-r2 | 16.8%; 99.0% (1,023) | 1.3%; 31.1% (74) | 4.0%; 92.0% (162) | 0.1%; 33.3% (3) | 0.0%; – | 9.9%; 75.4% (590) | 66.1%; 94.6% (907) |
| ef-bulk-r3 | 21.1%; 93.9% (412) | 1.0%; 80.0% (20) | 4.1%; 94.1% (152) | 1.4%; 47.4% (19) | 0.2%; 100.0% (4) | 9.2%; 87.3% (173) | 61.0%; 92.0% (452) |
| ef-bulk-r4 | 23.9%; 93.9% (446) | 2.5%; 27.3% (22) | 2.7%; 92.7% (96) | 0.2%; 100.0% (1) | 0.1%; – | 10.6%; 81.4% (183) | 58.0%; 91.7% (398) |
| ef-bulk-r5 | 22.9%; 94.3% (487) | 2.2%; 52.9% (17) | 3.3%; 94.8% (116) | 0.4%; 0.0% (3) | 0.1%; – | 10.6%; 84.8% (191) | 58.7%; 91.2% (410) |
| ef-bulk-r6 | 23.4%; 94.9% (396) | 3.8%; 23.5% (17) | 3.0%; 96.3% (108) | 0.3%; – | 0.1%; 100.0% (1) | 10.7%; 85.3% (163) | 57.0%; 90.5% (378) |
| ef-bulk-r7 | 21.7%; 96.1% (410) | 3.1%; 38.5% (26) | 3.4%; 94.9% (118) | 0.1%; – | 0.1%; 100.0% (2) | 10.5%; 92.6% (163) | 59.0%; 90.2% (358) |
| ef-bulk-r8 | 23.6%; 99.7% (375) | 4.4%; 53.6% (28) | 3.3%; 94.2% (121) | 0.9%; 100.0% (2) | 0.1%; – | 8.8%; 91.9% (123) | 57.6%; 91.4% (409) |
| ef-bulk-r9 | 24.2%; 95.1% (391) | 3.4%; 47.1% (17) | 2.6%; 96.8% (94) | 1.7%; 60.0% (10) | 0.3%; – | 9.8%; 88.2% (144) | 56.5%; 91.4% (362) |
| ef-nagle-quiet-r1 | 39.0%; 97.1% (2,917) | 2.5%; 6.1% (66) | 4.4%; 52.9% (255) | 0.8%; 7.7% (26) | 0.1%; 100.0% (8) | 13.0%; 68.0% (752) | 37.2%; 87.6% (885) |
| ef-nagle-quiet-r10 | 39.9%; – | 14.3%; – | 0.0%; – | 0.0%; – | 0.0%; – | 11.6%; – | 33.8%; – |
| ef-nagle-quiet-r2 | 41.5%; 98.9% (2,882) | 4.8%; 6.8% (117) | 6.3%; 56.8% (366) | 0.1%; 0.0% (1) | 0.0%; – | 13.1%; 70.0% (689) | 31.6%; 94.0% (795) |
| ef-nagle-quiet-r3 | 46.1%; – | 19.1%; – | 0.0%; – | 2.2%; – | 0.4%; – | 19.2%; – | 13.1%; – |
| ef-nagle-quiet-r4 | 42.1%; – | 23.5%; – | 0.0%; – | 1.2%; – | 0.3%; – | 18.2%; – | 14.7%; – |
| ef-nagle-quiet-r5 | 41.0%; – | 26.4%; – | 0.0%; – | 0.0%; – | 0.0%; – | 17.0%; – | 15.6%; – |
| ef-nagle-quiet-r6 | 42.4%; – | 25.7%; – | 0.0%; – | 3.6%; – | 0.5%; – | 14.4%; – | 13.4%; – |
| ef-nagle-quiet-r7 | 42.1%; – | 26.2%; – | 0.0%; – | 0.0%; – | 0.0%; – | 14.0%; – | 17.5%; – |
| ef-nagle-quiet-r8 | 41.7%; – | 24.3%; – | 0.0%; – | 0.0%; – | 0.0%; – | 13.4%; – | 20.6%; – |
| ef-nagle-quiet-r9 | 39.7%; – | 24.0%; – | 0.0%; – | 0.0%; – | 0.0%; – | 12.1%; – | 24.1%; – |
| ef-pibulk-r1 | 14.7%; 97.2% (1,001) | 0.7%; 31.0% (42) | 2.6%; 88.5% (139) | 0.2%; 37.5% (16) | 0.0%; – | 8.3%; 77.0% (527) | 72.1%; 91.6% (986) |
| ef-pibulk-r10 | 22.9%; 92.6% (557) | 0.9%; 36.4% (11) | 3.6%; 91.3% (127) | 0.0%; – | 0.0%; – | 10.1%; 86.1% (230) | 60.6%; 90.2% (733) |
| ef-pibulk-r2 | 12.7%; 98.3% (713) | 0.7%; 39.5% (38) | 3.0%; 91.5% (141) | 0.0%; – | 0.0%; – | 9.2%; 83.6% (518) | 73.0%; 94.0% (1,148) |
| ef-pibulk-r3 | 21.3%; 93.2% (517) | 1.9%; 71.4% (49) | 5.3%; 88.0% (192) | 0.1%; 100.0% (2) | 0.1%; 100.0% (2) | 11.2%; 86.6% (268) | 58.0%; 90.3% (677) |
| ef-pibulk-r4 | 22.4%; 93.3% (537) | 0.8%; 18.2% (11) | 4.0%; 92.1% (139) | 0.0%; – | 0.0%; – | 10.7%; 85.8% (240) | 59.4%; 90.3% (808) |
| ef-pibulk-r5 | 25.7%; 93.0% (632) | 1.3%; 47.8% (23) | 4.6%; 95.1% (163) | 0.0%; – | 0.0%; – | 10.8%; 86.8% (258) | 55.8%; 90.6% (689) |
| ef-pibulk-r6 | 22.9%; 94.3% (522) | 1.1%; 41.2% (17) | 3.9%; 93.2% (132) | 0.0%; – | 0.0%; – | 10.8%; 89.3% (234) | 58.8%; 89.5% (695) |
| ef-pibulk-r7 | 20.6%; 95.7% (489) | 1.1%; 56.2% (16) | 4.2%; 95.4% (152) | 0.0%; – | 0.0%; – | 9.4%; 88.5% (208) | 62.5%; 90.2% (703) |
| ef-pibulk-r8 | 19.0%; 95.4% (475) | 0.9%; 25.0% (12) | 3.5%; 93.6% (141) | 0.0%; – | 0.0%; – | 8.4%; 90.8% (206) | 66.2%; 91.0% (586) |
| ef-pibulk-r9 | 22.1%; 92.3% (521) | 1.1%; 58.3% (12) | 3.9%; 93.6% (140) | 0.0%; – | 0.0%; – | 10.1%; 91.0% (211) | 60.7%; 92.8% (665) |
| ef-quiet-r1 | 37.9%; 98.1% (3,092) | 4.5%; 6.1% (163) | 1.3%; 31.8% (85) | 5.5%; 32.4% (275) | 2.3%; 93.3% (194) | 11.4%; 69.5% (846) | 35.7%; 93.3% (1,484) |
| ef-quiet-r10 | 36.4%; 100.0% (1) | 8.1%; – | 0.0%; – | 5.3%; – | 1.2%; – | 9.1%; – | 39.5%; – |
| ef-quiet-r2 | 47.0%; 99.3% (3,467) | 6.5%; 8.7% (183) | 2.4%; 26.5% (147) | 8.2%; 21.1% (360) | 1.6%; 89.4% (113) | 10.5%; 42.8% (556) | 22.5%; 92.2% (727) |
| ef-quiet-r3 | 45.1%; – | 10.4%; – | 0.0%; – | 16.6%; – | 5.2%; – | 6.6%; – | 16.1%; – |
| ef-quiet-r4 | 42.5%; – | 16.9%; – | 0.0%; – | 13.5%; – | 2.9%; – | 6.5%; – | 17.6%; – |
| ef-quiet-r5 | 42.8%; – | 17.0%; – | 0.0%; – | 9.5%; – | 2.3%; – | 10.7%; – | 17.6%; – |
| ef-quiet-r6 | 43.9%; 100.0% (1) | 15.7%; – | 0.0%; – | 8.2%; – | 3.3%; – | 8.2%; – | 20.7%; – |
| ef-quiet-r7 | 40.0%; – | 19.8%; – | 0.0%; – | 9.2%; – | 2.2%; – | 7.5%; – | 21.3%; – |
| ef-quiet-r8 | 40.0%; – | 16.6%; – | 0.0%; – | 7.7%; – | 2.0%; – | 5.4%; – | 28.2%; – |
| ef-quiet-r9 | 40.1%; – | 16.4%; – | 0.0%; – | 9.9%; – | 3.4%; – | 7.3%; – | 22.8%; – |
| newest-ef-bulk-r1 | 33.5%; 99.0% (487) | 2.5%; 33.3% (36) | 3.8%; 78.3% (46) | 0.0%; – | 0.0%; – | 13.2%; 59.8% (179) | 45.6%; 92.5% (93) |
| newest-ef-bulk-r10 | 41.8%; 98.1% (207) | 10.1%; 68.4% (19) | 1.0%; 100.0% (11) | 0.1%; – | 0.0%; – | 14.7%; 92.2% (64) | 31.9%; 88.6% (44) |
| newest-ef-bulk-r2 | 38.2%; 99.5% (195) | 0.9%; 33.3% (3) | 3.3%; 90.0% (20) | 0.0%; – | 0.0%; – | 10.9%; 86.2% (58) | 46.1%; 80.5% (41) |
| newest-ef-bulk-r3 | 40.4%; 100.0% (186) | 5.5%; 81.8% (11) | 2.4%; 100.0% (18) | 0.0%; – | 0.0%; – | 12.1%; 100.0% (54) | 39.4%; 89.5% (57) |
| newest-ef-bulk-r4 | 45.3%; 100.0% (228) | 2.0%; 50.0% (6) | 2.5%; 94.4% (18) | 0.0%; – | 0.0%; – | 12.6%; 98.5% (65) | 37.4%; 94.0% (50) |
| newest-ef-bulk-r5 | 41.0%; 100.0% (219) | 3.1%; 100.0% (6) | 1.3%; 100.0% (10) | 0.0%; – | 0.0%; – | 13.3%; 97.2% (72) | 40.6%; 87.7% (57) |
| newest-ef-bulk-r6 | 39.6%; 99.1% (213) | 6.9%; 52.4% (21) | 1.4%; 100.0% (13) | 0.0%; – | 0.0%; – | 13.6%; 97.1% (68) | 38.1%; 89.1% (55) |
| newest-ef-bulk-r7 | 42.0%; 97.6% (246) | 6.8%; 47.6% (21) | 1.7%; 100.0% (17) | 0.0%; – | 0.0%; – | 11.2%; 95.5% (66) | 37.7%; 91.4% (58) |
| newest-ef-bulk-r8 | 38.8%; 99.0% (204) | 8.0%; 45.0% (20) | 1.6%; 100.0% (14) | 0.0%; – | 0.0%; – | 11.5%; 94.7% (57) | 39.8%; 100.0% (43) |
| newest-ef-bulk-r9 | 39.0%; 100.0% (212) | 6.1%; 62.5% (16) | 1.8%; 100.0% (15) | 0.0%; – | 0.0%; – | 11.5%; 100.0% (57) | 40.8%; 90.9% (55) |
| newest-ef-quiet-r1 | 43.9%; 94.0% (2,543) | 3.8%; 6.9% (87) | 1.7%; 28.2% (103) | 2.2%; 8.1% (62) | 0.3%; 90.9% (11) | 15.7%; 65.2% (802) | 31.0%; 88.4% (1,068) |
| newest-ef-quiet-r10 | 42.7%; 100.0% (6) | 18.7%; – | 0.0%; – | 1.1%; – | 0.5%; – | 12.2%; – | 24.6%; – |
| newest-ef-quiet-r2 | 47.5%; 98.9% (1,837) | 8.4%; 11.7% (154) | 2.7%; 29.7% (155) | 6.2%; 10.8% (194) | 0.8%; 72.7% (11) | 16.1%; 46.1% (655) | 16.5%; 90.2% (441) |
| newest-ef-quiet-r3 | 49.2%; – | 12.1%; – | 0.0%; – | 10.7%; – | 2.7%; – | 9.0%; – | 15.5%; – |
| newest-ef-quiet-r4 | 46.5%; – | 20.2%; – | 0.0%; – | 6.9%; – | 1.3%; – | 9.4%; – | 15.8%; – |
| newest-ef-quiet-r5 | 50.0%; – | 16.1%; – | 0.0%; – | 6.1%; – | 1.5%; – | 10.4%; – | 15.9%; – |
| newest-ef-quiet-r6 | 46.6%; – | 20.2%; – | 0.0%; – | 5.1%; – | 1.6%; – | 9.4%; – | 17.1%; – |
| newest-ef-quiet-r7 | 44.0%; – | 17.8%; – | 0.0%; – | 4.0%; – | 1.4%; – | 10.4%; – | 22.4%; – |
| newest-ef-quiet-r8 | 44.5%; – | 19.8%; – | 0.0%; – | 3.4%; – | 1.2%; – | 8.3%; – | 22.8%; – |
| newest-ef-quiet-r9 | 47.1%; – | 19.7%; – | 0.0%; – | 5.7%; – | 1.2%; – | 8.6%; – | 17.6%; – |
| sncs6-bulk-r1 | 22.1%; 99.8% (446) | 2.1%; 80.0% (10) | 4.7%; 99.4% (170) | 0.3%; 100.0% (2) | 0.0%; – | 10.5%; 98.3% (234) | 59.1%; 94.5% (199) |
| sncs6-bulk-r10 | 33.0%; 74.1% (1,826) | 6.8%; 4.3% (254) | 1.9%; 83.8% (74) | 5.3%; 8.5% (201) | 0.6%; 24.0% (25) | 8.8%; 51.6% (289) | 41.5%; 63.4% (142) |
| sncs6-bulk-r2 | 22.0%; 99.6% (450) | 1.2%; 25.0% (4) | 4.8%; 99.4% (173) | 0.4%; 0.0% (1) | 0.1%; – | 9.4%; 96.9% (195) | 61.0%; 94.9% (236) |
| sncs6-bulk-r3 | 24.3%; 99.3% (1,096) | 2.2%; 18.7% (75) | 3.3%; 96.7% (120) | 9.2%; 19.9% (381) | 0.3%; 90.9% (11) | 7.3%; 72.0% (232) | 52.2%; 92.4% (158) |
| sncs6-bulk-r4 | 32.2%; 77.6% (1,334) | 0.8%; 11.5% (26) | 3.3%; 97.7% (129) | 0.3%; 0.0% (11) | 0.2%; 20.0% (5) | 12.9%; 75.2% (423) | 49.1%; 90.3% (259) |
| sncs6-bulk-r5 | 30.4%; 76.6% (1,403) | 1.7%; 7.0% (71) | 3.0%; 99.2% (119) | 0.0%; 50.0% (2) | 0.0%; – | 9.9%; 65.9% (337) | 53.3%; 84.4% (179) |
| sncs6-bulk-r6 | 29.7%; 77.3% (1,338) | 2.0%; 4.3% (70) | 3.1%; 97.5% (118) | 0.1%; 20.0% (5) | 0.0%; – | 10.0%; 66.9% (326) | 53.4%; 89.4% (188) |
| sncs6-bulk-r7 | 30.6%; 76.8% (1,455) | 1.9%; 9.3% (75) | 3.0%; 95.8% (118) | 0.2%; 14.3% (7) | 0.0%; 66.7% (3) | 9.5%; 64.4% (309) | 53.2%; 86.9% (175) |
| sncs6-bulk-r8 | 28.9%; 77.5% (1,346) | 5.5%; 4.5% (179) | 3.0%; 82.8% (116) | 1.9%; 4.2% (71) | 0.2%; 57.1% (7) | 10.4%; 63.8% (354) | 48.7%; 83.8% (185) |
| sncs6-bulk-r9 | 29.0%; 79.7% (1,281) | 2.7%; 11.1% (90) | 2.7%; 94.0% (100) | 1.9%; 8.2% (85) | 0.3%; 41.7% (12) | 10.3%; 68.2% (336) | 51.2%; 88.3% (197) |
| sncs6-pibulk-r1 | 14.4%; 100.0% (328) | 1.0%; 60.0% (5) | 2.8%; 89.3% (112) | 0.0%; – | 0.1%; – | 8.1%; 96.8% (247) | 72.7%; 94.6% (352) |
| sncs6-pibulk-r10 | 23.1%; 95.1% (840) | 2.3%; 17.8% (73) | 3.8%; 84.9% (139) | 0.0%; – | 0.0%; – | 10.1%; 91.4% (290) | 59.1%; 91.7% (288) |
| sncs6-pibulk-r2 | 13.7%; 99.3% (279) | 1.7%; 53.8% (13) | 3.0%; 90.0% (120) | 0.0%; – | 0.0%; – | 9.5%; 96.6% (233) | 71.4%; 94.3% (335) |
| sncs6-pibulk-r3 | 27.7%; 99.3% (1,320) | 0.3%; 13.3% (15) | 5.8%; 90.9% (232) | 2.5%; 18.0% (89) | 0.3%; 100.0% (9) | 11.7%; 81.2% (448) | 50.2%; 92.8% (443) |
| sncs6-pibulk-r4 | 23.5%; 86.5% (896) | 0.6%; 18.8% (16) | 4.6%; 89.9% (179) | 0.0%; 100.0% (1) | 0.0%; 100.0% (1) | 11.5%; 89.5% (391) | 58.0%; 89.7% (377) |
| sncs6-pibulk-r5 | 26.6%; 84.0% (978) | 0.7%; 8.0% (25) | 4.3%; 95.0% (160) | 0.0%; – | 0.0%; – | 14.0%; 88.1% (470) | 52.6%; 94.2% (463) |
| sncs6-pibulk-r6 | 26.0%; 87.9% (1,008) | 0.6%; 27.8% (18) | 4.3%; 91.2% (170) | 0.1%; 0.0% (3) | 0.1%; 50.0% (2) | 12.6%; 89.7% (437) | 54.9%; 90.4% (490) |
| sncs6-pibulk-r7 | 26.1%; 87.6% (963) | 0.8%; 18.2% (22) | 4.7%; 95.0% (180) | 0.0%; – | 0.0%; – | 12.3%; 86.4% (396) | 54.2%; 91.8% (440) |
| sncs6-pibulk-r8 | 20.9%; 87.1% (807) | 0.7%; 18.2% (22) | 3.9%; 95.6% (158) | 0.1%; 33.3% (3) | 0.0%; – | 10.1%; 85.1% (323) | 62.6%; 92.1% (342) |
| sncs6-pibulk-r9 | 21.3%; 90.8% (918) | 0.6%; 0.0% (16) | 3.8%; 96.4% (168) | 0.0%; – | 0.0%; – | 10.0%; 86.0% (385) | 62.6%; 91.4% (395) |
| snef-quiet-r1 | 33.7%; 99.1% (3,286) | 3.9%; 22.2% (216) | 1.9%; 35.0% (140) | 6.7%; 34.0% (377) | 1.4%; 92.0% (113) | 7.5%; 70.4% (663) | 42.9%; 93.3% (1,562) |
| snef-quiet-r10 | 40.7%; 100.0% (1) | 19.8%; – | 0.0%; – | 6.0%; – | 2.2%; – | 5.6%; – | 25.6%; – |
| snef-quiet-r2 | 39.2%; 97.6% (3,843) | 4.4%; 16.1% (223) | 2.7%; 37.4% (203) | 8.7%; 30.0% (447) | 2.5%; 96.2% (263) | 8.9%; 67.3% (747) | 30.5%; 88.5% (808) |
| snef-quiet-r3 | 45.8%; – | 13.8%; – | 0.0%; – | 13.6%; – | 5.1%; – | 3.2%; – | 18.4%; – |
| snef-quiet-r4 | 49.0%; 100.0% (1) | 15.6%; – | 0.0%; – | 8.9%; – | 3.8%; – | 4.3%; – | 18.4%; – |
| snef-quiet-r5 | 44.8%; – | 17.0%; – | 0.0%; – | 4.9%; – | 2.1%; – | 6.2%; – | 24.9%; – |
| snef-quiet-r6 | 42.9%; 100.0% (1) | 22.1%; – | 0.0%; – | 6.4%; – | 3.3%; – | 6.5%; – | 18.8%; 100.0% (2) |
| snef-quiet-r7 | 40.3%; 100.0% (1) | 24.3%; – | 0.0%; – | 3.8%; – | 1.8%; – | 6.4%; – | 23.5%; – |
| snef-quiet-r8 | 40.5%; – | 22.0%; – | 0.0%; – | 4.9%; – | 1.8%; – | 6.2%; – | 24.6%; – |
| snef-quiet-r9 | 42.6%; – | 19.3%; – | 0.0%; – | 6.7%; – | 3.5%; – | 3.9%; – | 23.8%; – |
