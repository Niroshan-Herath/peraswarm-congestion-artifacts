Callback time less rx time (the least, us): 129264; runs: 2
Callback time less rx time (the least, us): 129270; runs: 2
Callback time less rx time (the least, us): 129268; runs: 2
Callback time less rx time (the least, us): 129268; runs: 2
Callback time less rx time (the least, us): 129269; runs: 2
Callback time less rx time (the least, us): 129271; runs: 2
Callback time less rx time (the least, us): 129270; runs: 2
Callback time less rx time (the least, us): 129268; runs: 2
Callback time less rx time (the least, us): 129267; runs: 2
Callback time less rx time (the least, us): 129267; runs: 2

Per run and device, over the stream: the access point's RTS to the device per second and the share answered; the bursts of 3 or more unanswered RTS in a row; the device's Block Acks per second, by TID; the access point's BARs, by TID; the gaps that opened, and how they ended (filled / given up / passed), with their lengths (median, 90th percentile, largest, ms); the longest silence between two of the device's Block Acks (ms).

| Run | Device | RTS/s | Answered | Bursts | Block Acks/s (TID) | BARs (TID) | Gaps | Filled | Given up | Passed | Length median / p90 / max (ms) | Longest silence (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q0-quiet-r1 | opi14 | 58 | 0.99 | 0 | 83 (0), 0 (4), 0 (5) | 1 (0), 1 (4), 1 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 34 |
| q0-quiet-r1 | opi20 | 59 | 1.00 | 0 | 69 (0), 0 (1), 0 (4), 0 (5) | 3 (0), 3 (1), 3 (4), 3 (5) | 5 | 5 | 0 | 0 | 0 / 0 / 0 | 202 |
| q0-quiet-r1 | opi21 | 59 | 0.99 | 0 | 62 (0), 0 (4), 0 (5) | 1 (4), 1 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 214 |
| q0-quiet-r1 | esp0 | 0 | 1.00 | 0 | 60 (0) |  | 0 | 0 | 0 | 0 | nan / nan / nan | 40 |
| q0-quiet-r1 | esp2 | 0 | 1.00 | 0 | 60 (0) |  | 0 | 0 | 0 | 0 | nan / nan / nan | 34 |
| ef-quiet-r1 | opi14 | 92 | 0.28 | 433 | 1 (0), 0 (4), 83 (5) | 426 (5) | 1 | 0 | 1 | 0 | 116 / 116 / 116 | 106 |
| ef-quiet-r1 | opi20 | 89 | 0.36 | 378 | 1 (0), 0 (1), 0 (4), 83 (5) | 1 (0), 1 (1), 1 (4), 366 (5) | 3 | 3 | 0 | 0 | 0 / 0 / 0 | 106 |
| ef-quiet-r1 | opi21 | 70 | 0.41 | 252 | 1 (0), 0 (1), 0 (4), 69 (5) | 1 (0), 1 (1), 1 (4), 290 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 165 |
| ef-quiet-r1 | esp0 | 0 | 1.00 | 0 | 49 (5) | 118 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 317 |
| ef-quiet-r1 | esp2 | 0 | 1.00 | 0 | 59 (5) | 5 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 118 |
| q0-quiet-r2 | opi14 | 58 | 0.99 | 0 | 81 (0), 0 (4) | 1 (4), 1 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 37 |
| q0-quiet-r2 | opi20 | 59 | 1.00 | 0 | 67 (0), 0 (1), 0 (4), 0 (5) | 1 (0), 2 (1), 2 (4), 1 (5) | 2 | 2 | 0 | 0 | 0 / 0 / 0 | 208 |
| q0-quiet-r2 | opi21 | 58 | 0.99 | 0 | 62 (0), 0 (1), 0 (4), 0 (5) | 2 (0), 2 (1), 2 (4), 2 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 201 |
| q0-quiet-r2 | esp0 | 0 | nan | 0 | 60 (0) |  | 0 | 0 | 0 | 0 | nan / nan / nan | 84 |
| q0-quiet-r2 | esp2 | 0 | nan | 0 | 60 (0) |  | 0 | 0 | 0 | 0 | nan / nan / nan | 90 |
| ef-quiet-r2 | opi14 | 95 | 0.29 | 477 | 1 (0), 0 (4), 84 (5) | 2 (0), 2 (4), 416 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 216 |
| ef-quiet-r2 | opi20 | 90 | 0.35 | 405 | 1 (0), 0 (1), 0 (4), 83 (5) | 2 (0), 2 (1), 1 (4), 377 (5) | 5 | 5 | 0 | 0 | 0 / 0 / 0 | 306 |
| ef-quiet-r2 | opi21 | 70 | 0.43 | 233 | 1 (0), 0 (1), 0 (4), 64 (5) | 1 (0), 1 (1), 1 (4), 285 (5) | 2 | 0 | 2 | 0 | 211 / 295 / 316 | 156 |
| ef-quiet-r2 | esp0 | 0 | 1.00 | 0 | 48 (5) | 84 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 298 |
| ef-quiet-r2 | esp2 | 0 | 1.00 | 0 | 60 (5) | 5 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 144 |
| q0-quiet-r3 | opi14 | 58 | 0.99 | 0 | 82 (0), 0 (4) |  | 1 | 1 | 0 | 0 | 3 / 3 / 3 | 40 |
| q0-quiet-r3 | opi20 | 59 | 1.00 | 0 | 68 (0), 0 (1), 0 (4), 0 (5) | 3 (0), 3 (1), 3 (4), 3 (5) | 9 | 9 | 0 | 0 | 0 / 4 / 18 | 201 |
| q0-quiet-r3 | opi21 | 59 | 1.00 | 0 | 62 (0), 0 (1), 0 (4), 0 (5) | 2 (0), 2 (1), 2 (4), 2 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 199 |
| q0-quiet-r3 | esp0 | 0 | 1.00 | 0 | 59 (0) |  | 0 | 0 | 0 | 0 | nan / nan / nan | 38 |
| q0-quiet-r3 | esp2 | 0 | 1.00 | 0 | 60 (0) |  | 0 | 0 | 0 | 0 | nan / nan / nan | 37 |
| ef-quiet-r3 | opi14 | 94 | 0.28 | 458 | 1 (0), 0 (4), 81 (5) | 1 (0), 1 (4), 421 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 157 |
| ef-quiet-r3 | opi20 | 88 | 0.34 | 379 | 1 (0), 0 (1), 0 (4), 82 (5) | 2 (0), 2 (1), 1 (4), 388 (5) | 1 | 1 | 0 | 0 | 0 / 0 / 0 | 202 |
| ef-quiet-r3 | opi21 | 68 | 0.44 | 227 | 1 (0), 0 (1), 0 (4), 71 (5) | 1 (0), 1 (1), 1 (4), 276 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 135 |
| ef-quiet-r3 | esp0 | 0 | 1.00 | 0 | 56 (5) | 69 (5) | 2 | 0 | 2 | 0 | 627 / 726 / 751 | 453 |
| ef-quiet-r3 | esp2 | 0 | nan | 0 | 59 (5) | 7 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 209 |
| q0-quiet-r4 | opi14 | 59 | 0.99 | 0 | 77 (0), 0 (4), 0 (5) | 1 (0), 1 (4), 1 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 34 |
| q0-quiet-r4 | opi20 | 59 | 1.00 | 0 | 68 (0), 0 (1), 0 (4), 0 (5) | 2 (0), 2 (1), 1 (4), 2 (5) | 1 | 1 | 0 | 0 | 1 / 1 / 1 | 209 |
| q0-quiet-r4 | opi21 | 59 | 0.99 | 0 | 62 (0), 0 (1), 0 (4), 0 (5) | 1 (0), 1 (1), 1 (4), 1 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 104 |
| q0-quiet-r4 | esp0 | 0 | 1.00 | 0 | 39 (0) | 1 (0) | 0 | 0 | 0 | 0 | nan / nan / nan | 14134 |
| q0-quiet-r4 | esp2 | 0 | 1.00 | 0 | 60 (0) |  | 0 | 0 | 0 | 0 | nan / nan / nan | 34 |
| ef-quiet-r4 | opi14 | 95 | 0.28 | 475 | 1 (0), 0 (4), 86 (5) | 425 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 154 |
| ef-quiet-r4 | opi20 | 90 | 0.37 | 384 | 1 (0), 0 (1), 0 (4), 80 (5) | 1 (4), 366 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 206 |
| ef-quiet-r4 | opi21 | 70 | 0.42 | 263 | 1 (0), 0 (1), 0 (4), 74 (5) | 285 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 123 |
| ef-quiet-r4 | esp0 | 0 | 1.00 | 0 | 56 (5) | 76 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 233 |
| ef-quiet-r4 | esp2 | 0 | 1.00 | 0 | 60 (5) | 4 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 119 |
| q0-quiet-r5 | opi14 | 58 | 0.99 | 0 | 80 (0), 0 (4), 0 (5) | 3 (0), 2 (4), 2 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 205 |
| q0-quiet-r5 | opi20 | 59 | 1.00 | 0 | 69 (0), 0 (1), 0 (4), 0 (5) | 2 (0), 2 (1), 2 (4), 2 (5) | 5 | 5 | 0 | 0 | 0 / 0 / 0 | 190 |
| q0-quiet-r5 | opi21 | 58 | 1.00 | 0 | 62 (0), 0 (1), 0 (4) |  | 0 | 0 | 0 | 0 | nan / nan / nan | 35 |
| q0-quiet-r5 | esp0 | 0 | nan | 0 | 39 (0) |  | 0 | 0 | 0 | 0 | nan / nan / nan | 3267 |
| q0-quiet-r5 | esp2 | 0 | nan | 0 | 60 (0) |  | 0 | 0 | 0 | 0 | nan / nan / nan | 38 |
| ef-quiet-r5 | opi14 | 92 | 0.32 | 445 | 1 (0), 0 (4), 88 (5) | 2 (0), 2 (4), 397 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 207 |
| ef-quiet-r5 | opi20 | 87 | 0.42 | 354 | 1 (0), 0 (1), 0 (4), 84 (5) | 1 (1), 1 (4), 328 (5) | 2 | 2 | 0 | 0 | 0 / 0 / 0 | 131 |
| ef-quiet-r5 | opi21 | 66 | 0.54 | 210 | 1 (0), 0 (1), 0 (4), 69 (5) | 1 (0), 1 (1), 1 (4), 211 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 151 |
| ef-quiet-r5 | esp0 | 0 | 1.00 | 0 | 57 (5) | 95 (5) | 1 | 0 | 0 | 1 | 1283 / 1283 / 1283 | 230 |
| ef-quiet-r5 | esp2 | 0 | nan | 0 | 59 (5) | 10 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 192 |
| ef-quiet-r6 | opi14 | 95 | 0.24 | 492 | 1 (0), 0 (4), 78 (5) | 1 (0), 1 (4), 454 (5) | 1 | 1 | 0 | 0 | 0 / 0 / 0 | 203 |
| ef-quiet-r6 | opi20 | 91 | 0.32 | 415 | 1 (0), 0 (1), 0 (4), 81 (5) | 2 (1), 1 (4), 409 (5) | 3 | 2 | 1 | 0 | 0 / 282 / 353 | 201 |
| ef-quiet-r6 | opi21 | 71 | 0.39 | 264 | 1 (0), 0 (1), 0 (4), 72 (5) | 2 (0), 1 (1), 1 (4), 308 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 143 |
| ef-quiet-r6 | esp0 | 0 | nan | 0 | 57 (5) | 70 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 225 |
| ef-quiet-r6 | esp2 | 0 | nan | 0 | 60 (5) | 4 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 154 |
| q0-quiet-r6 | opi14 | 58 | 0.99 | 0 | 79 (0), 0 (4), 0 (5) | 1 (0), 2 (4), 1 (5) | 2 | 2 | 0 | 0 | 0 / 0 / 0 | 192 |
| q0-quiet-r6 | opi20 | 59 | 1.00 | 0 | 65 (0), 0 (1), 0 (4), 0 (5) | 1 (0), 2 (1), 2 (4), 2 (5) | 2 | 2 | 0 | 0 | 1 / 1 / 1 | 100 |
| q0-quiet-r6 | opi21 | 58 | 1.00 | 0 | 62 (0), 0 (1), 0 (4), 0 (5) | 1 (1), 2 (4), 1 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 408 |
| q0-quiet-r6 | esp0 | 0 | nan | 0 | 32 (0) |  | 0 | 0 | 0 | 0 | nan / nan / nan | 18484 |
| q0-quiet-r6 | esp2 | 0 | 1.00 | 0 | 60 (0) |  | 0 | 0 | 0 | 0 | nan / nan / nan | 35 |
| ef-quiet-r7 | opi14 | 94 | 0.23 | 460 | 1 (0), 0 (4), 81 (5) | 2 (0), 2 (4), 458 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 306 |
| ef-quiet-r7 | opi20 | 94 | 0.27 | 445 | 1 (0), 0 (1), 0 (4), 79 (5) | 1 (0), 1 (4), 446 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 107 |
| ef-quiet-r7 | opi21 | 71 | 0.37 | 260 | 1 (0), 0 (1), 0 (4), 75 (5) | 2 (0), 2 (1), 2 (4), 321 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 151 |
| ef-quiet-r7 | esp0 | 0 | 1.00 | 0 | 58 (5) | 88 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 230 |
| ef-quiet-r7 | esp2 | 0 | 1.00 | 0 | 60 (5) |  | 0 | 0 | 0 | 0 | nan / nan / nan | 35 |
| q0-quiet-r7 | opi14 | 58 | 0.99 | 0 | 76 (0), 0 (4), 0 (5) | 2 (0), 2 (4), 2 (5) | 1 | 1 | 0 | 0 | 0 / 0 / 0 | 202 |
| q0-quiet-r7 | opi20 | 59 | 1.00 | 0 | 66 (0), 0 (1), 0 (4), 0 (5) | 1 (0), 1 (1), 1 (4), 1 (5) | 2 | 2 | 0 | 0 | 0 / 0 / 0 | 105 |
| q0-quiet-r7 | opi21 | 58 | 1.00 | 0 | 63 (0), 0 (1), 0 (4), 0 (5) | 1 (0), 1 (1), 3 (4), 3 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 211 |
| q0-quiet-r7 | esp0 | 0 | nan | 0 | 44 (0) |  | 0 | 0 | 0 | 0 | nan / nan / nan | 1717 |
| q0-quiet-r7 | esp2 | 0 | nan | 0 | 60 (0) |  | 0 | 0 | 0 | 0 | nan / nan / nan | 42 |
| ef-quiet-r8 | opi14 | 91 | 0.30 | 432 | 1 (0), 0 (4), 82 (5) | 1 (0), 1 (4), 402 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 190 |
| ef-quiet-r8 | opi20 | 88 | 0.35 | 389 | 1 (0), 0 (1), 0 (4), 70 (5) | 2 (0), 2 (1), 2 (4), 363 (5) | 9 | 8 | 1 | 0 | 0 / 7 / 32 | 1010 |
| ef-quiet-r8 | opi21 | 69 | 0.45 | 219 | 1 (0), 0 (1), 0 (4), 66 (5) | 2 (0), 2 (1), 270 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 302 |
| ef-quiet-r8 | esp0 | 1 | 1.00 | 0 | 55 (5) | 78 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 233 |
| ef-quiet-r8 | esp2 | 1 | 1.00 | 0 | 57 (5) | 5 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 1070 |
| q0-quiet-r8 | opi14 | 59 | 0.98 | 12 | 79 (0), 0 (4), 0 (5) | 5 (0), 2 (4), 2 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 201 |
| q0-quiet-r8 | opi20 | 60 | 0.99 | 1 | 67 (0), 0 (1), 0 (4), 0 (5) | 2 (0), 2 (1), 2 (4), 2 (5) | 3 | 3 | 0 | 0 | 0 / 2 / 2 | 201 |
| q0-quiet-r8 | opi21 | 59 | 0.99 | 2 | 62 (0), 0 (1), 0 (4), 0 (5) | 3 (0), 2 (1), 2 (4), 2 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 303 |
| q0-quiet-r8 | esp0 | 0 | nan | 0 | 60 (0) |  | 0 | 0 | 0 | 0 | nan / nan / nan | 41 |
| q0-quiet-r8 | esp2 | 0 | nan | 0 | 60 (0) |  | 0 | 0 | 0 | 0 | nan / nan / nan | 124 |
| q0-quiet-r9 | opi14 | 57 | 0.99 | 0 | 80 (0), 0 (4), 0 (5) | 1 (0), 1 (4), 1 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 112 |
| q0-quiet-r9 | opi20 | 59 | 1.00 | 0 | 66 (0), 0 (1), 0 (5) | 1 (0), 1 (1), 1 (5) | 4 | 4 | 0 | 0 | 0 / 0 / 0 | 34 |
| q0-quiet-r9 | opi21 | 59 | 1.00 | 0 | 62 (0), 0 (1), 0 (4), 0 (5) | 1 (0), 2 (1), 1 (4), 2 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 204 |
| q0-quiet-r9 | esp0 | 0 | nan | 0 | 36 (0) | 1 (0) | 0 | 0 | 0 | 0 | nan / nan / nan | 10669 |
| q0-quiet-r9 | esp2 | 0 | nan | 0 | 60 (0) |  | 0 | 0 | 0 | 0 | nan / nan / nan | 111 |
| ef-quiet-r9 | opi14 | 83 | 0.54 | 247 | 1 (0), 0 (4), 65 (5) | 3 (0), 1 (4), 187 (5) | 3 | 2 | 1 | 0 | 0 / 13 / 16 | 272 |
| ef-quiet-r9 | opi20 | 76 | 0.73 | 141 | 1 (0), 0 (1), 0 (4), 64 (5) | 2 (0), 3 (1), 3 (4), 129 (5) | 2 | 2 | 0 | 0 | 0 / 0 / 0 | 274 |
| ef-quiet-r9 | opi21 | 65 | 0.76 | 92 | 1 (0), 0 (1), 0 (4), 58 (5) | 3 (0), 1 (1), 1 (4), 102 (5) | 1 | 1 | 0 | 0 | 0 / 0 / 0 | 278 |
| ef-quiet-r9 | esp0 | 2 | 1.00 | 0 | 52 (5) | 40 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 1490 |
| ef-quiet-r9 | esp2 | 2 | 1.00 | 0 | 0 (0), 55 (5) | 1 (0), 18 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 335 |
| ef-quiet-r10 | opi14 | 94 | 0.24 | 492 | 1 (0), 0 (4), 81 (5) | 1 (0), 1 (4), 461 (5) | 2 | 1 | 1 | 0 | 15 / 16 / 16 | 308 |
| ef-quiet-r10 | opi20 | 93 | 0.32 | 422 | 1 (0), 0 (1), 0 (4), 81 (5) | 2 (0), 3 (1), 3 (4), 400 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 220 |
| ef-quiet-r10 | opi21 | 72 | 0.42 | 250 | 1 (0), 0 (1), 0 (4), 65 (5) | 1 (0), 1 (1), 1 (4), 296 (5) | 1 | 1 | 0 | 0 | 0 / 0 / 0 | 161 |
| ef-quiet-r10 | esp0 | 0 | 1.00 | 0 | 52 (5) | 113 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 767 |
| ef-quiet-r10 | esp2 | 0 | nan | 0 | 60 (5) | 4 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 182 |
| q0-quiet-r10 | opi14 | 58 | 0.99 | 0 | 80 (0), 0 (4), 0 (5) | 2 (0), 2 (4), 2 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 195 |
| q0-quiet-r10 | opi20 | 59 | 1.00 | 0 | 65 (0), 0 (1), 0 (4), 0 (5) | 1 (0), 2 (1), 1 (4), 1 (5) | 5 | 5 | 0 | 0 | 1 / 1 / 1 | 306 |
| q0-quiet-r10 | opi21 | 58 | 1.00 | 0 | 63 (0), 0 (1), 0 (4), 0 (5) | 1 (0), 1 (1), 1 (4), 1 (5) | 0 | 0 | 0 | 0 | nan / nan / nan | 36 |
| q0-quiet-r10 | esp0 | 0 | nan | 0 | 60 (0) |  | 0 | 0 | 0 | 0 | nan / nan / nan | 36 |
| q0-quiet-r10 | esp2 | 0 | 1.00 | 0 | 60 (0) |  | 0 | 0 | 0 | 0 | nan / nan / nan | 34 |

Per setting and device kind (all runs): the RTS answered; bursts of 3 or more unanswered RTS per device-minute; the gaps per device-minute and how they ended, by length (ms); the median length of those given up and of those passed.

| Setting | Devices | RTS answered | Bursts/min | Gaps/min | Filled < 20 | Filled 20-80 | Filled ≥ 80 | Given up | Passed | Given up: median (ms) | Passed: median (ms) | Passed: 10th-90th pct. (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ef-quiet | Pi | 0.370 (150747) | 345.3 | 1.2 | 29 | 0 | 0 | 7 | 0 | 107 | nan | nan-nan |
| ef-quiet | robot | 1.000 (432) | 0.0 | 0.1 | 0 | 0 | 0 | 2 | 1 | 627 | 1283 | 1283-1283 |
| q0-quiet | Pi | 0.995 (105840) | 0.5 | 1.4 | 42 | 0 | 0 | 0 | 0 | nan | nan | nan-nan |
| q0-quiet | robot | 1.000 (11) | 0.0 | 0.0 | 0 | 0 | 0 | 0 | 0 | nan | nan | nan-nan |
