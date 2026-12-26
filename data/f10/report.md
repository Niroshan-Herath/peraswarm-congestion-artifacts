20 runs (0 failed attempts)

Per setting: the mean over runs (and the range) of each receiver group's mean values.

| Load | Setting | Receivers | Runs | Mean age (ms) | 99th pct. (ms) | Over 100 ms | Delivered | Longest gap (ms) | Transfer (Mbit/s) | Queue drops |
|---|---|---|---|---|---|---|---|---|---|---|
| quiet | q0 | robot 0 | 5 | 24.0 (22–25) | 38.0 (35–50) | 0.001 | 1.000 | 197 |  |  |
| quiet | q0 | robot 2 | 5 | 24.6 (23–25) | 35.0 (34–36) | 0.000 | 1.000 | 95 |  |  |
| quiet | q0 | opi14 | 5 | 26.6 (24–27) | 44.8 (45–45) | 0.000 | 1.000 | 53 |  |  |
| quiet | q0 | opi20 | 5 | 31.8 (28–33) | 50.7 (50–51) | 0.000 | 1.000 | 54 |  |  |
| quiet | q0 | opi21 | 5 | 36.3 (31–38) | 51.0 (51–51) | 0.000 | 1.000 | 50 |  |  |
| quiet | ef | robot 0 | 5 | 24.7 (24–26) | 47.8 (35–67) | 0.000 | 1.000 | 138 |  |  |
| quiet | ef | robot 2 | 5 | 25.6 (25–27) | 47.4 (34–67) | 0.000 | 1.000 | 152 |  |  |
| quiet | ef | opi14 | 5 | 76.2 (73–80) | 309.9 (283–350) | 0.265 | 1.000 | 676 |  |  |
| quiet | ef | opi20 | 5 | 96.7 (94–100) | 396.9 (361–423) | 0.349 | 1.000 | 665 |  |  |
| quiet | ef | opi21 | 5 | 66.1 (63–71) | 255.1 (242–276) | 0.181 | 1.000 | 487 |  |  |
| quiet | q0wired | robot 0 | 5 | 24.0 (24–24) | 34.6 (34–35) | 0.000 | 1.000 | 80 |  |  |
| quiet | q0wired | robot 2 | 5 | 24.9 (25–25) | 34.6 (34–35) | 0.000 | 1.000 | 136 |  |  |
| quiet | q0wired | opi14 | 5 | 27.2 (27–27) | 44.9 (45–45) | 0.000 | 1.000 | 50 |  |  |
| quiet | q0wired | opi20 | 5 | 32.7 (33–33) | 50.8 (51–51) | 0.000 | 1.000 | 71 |  |  |
| quiet | q0wired | opi21 | 5 | 37.6 (38–38) | 51.0 (51–51) | 0.000 | 1.000 | 47 |  |  |
| quiet | efwired | robot 0 | 5 | 23.3 (22–24) | 34.4 (34–35) | 0.000 | 1.000 | 165 |  |  |
| quiet | efwired | robot 2 | 5 | 24.0 (22–25) | 34.4 (34–35) | 0.000 | 1.000 | 48 |  |  |
| quiet | efwired | opi14 | 5 | 26.3 (23–27) | 44.8 (45–45) | 0.000 | 1.000 | 51 |  |  |
| quiet | efwired | opi20 | 5 | 31.4 (27–33) | 50.7 (50–51) | 0.000 | 1.000 | 54 |  |  |
| quiet | efwired | opi21 | 5 | 35.8 (30–38) | 51.0 (51–51) | 0.000 | 1.000 | 54 |  |  |

Fastest clock echo: 3.01 ms; median of the runs' fastest: 4.18 ms

The broker's TCP to each device over the stream (ss in its namespace, from F8d on): segments retransmitted per connection (the mean over runs, and the range); the share of the data segments retransmitted; the smoothed round trip at the stream's end.

| Load | Setting | Marking | esp0 | esp2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|---|
| quiet | q0 | none | 1.4 (1.0–3.0); 0.04%; 24 ms | 1.4 (0.0–4.0); 0.04%; 21 ms | 1.0 (0.0–2.3); 0.03%; 21 ms | 1.2 (0.3–2.7); 0.03%; 24 ms | 1.8 (1.0–2.5); 0.05%; 22 ms |
| quiet | ef | EF | 0.4 (0.0–1.0); 0.01%; 25 ms | 0.2 (0.0–1.0); 0.01%; 23 ms | 131.5 (122.7–138.0); 4.31%; 18 ms | 129.9 (121.7–135.3); 4.53%; 19 ms | 151.4 (149.0–152.5); 4.59%; 12 ms |
| quiet | q0wired | none | 0.4 (0.0–2.0); 0.01%; 21 ms | 1.0 (0.0–2.0); 0.03%; 23 ms | 0.5 (0.0–2.3); 0.01%; 21 ms | 0.6 (0.0–2.0); 0.02%; 25 ms | 0.4 (0.0–0.5); 0.01%; 26 ms |
| quiet | efwired | EF | 0.2 (0.0–1.0); 0.01%; 20 ms | 0.0 (0.0–0.0); 0.00%; 22 ms | 0.9 (0.0–2.0); 0.03%; 17 ms | 1.1 (0.3–1.7); 0.03%; 17 ms | 0.7 (0.0–2.5); 0.02%; 24 ms |

Late commands at the Pis on the quiet network (over 100 ms): of the ticks at which a Pi's receiver got its command late, the share at which another receiver got its command late too (on the same Pi, another Pi, a robot), against that receiver's own share of late ticks (base). Holds: the episodes of commands over 60 ms late in a row at a Pi's receiver, and the largest delay in each.

| Setting | Late ticks | Same Pi | Other Pi | Robot | Base, Pis | Episodes | Median hold (ms) | Holds 100–140 ms | 180–240 ms | 280–340 ms |
|---|---|---|---|---|---|---|---|---|---|---|
| q0 | 94 | 1.000 | 0.178 | 0.000 | 0.000 | 18 | 125 | 0.44 | 0.17 | 0.00 |
| ef | 72203 | 0.904 | 0.266 | 0.001 | 0.273 | 7029 | 140 | 0.45 | 0.16 | 0.04 |
| q0wired | 216 | 1.000 | 0.454 | 0.000 | 0.001 | 16 | 255 | 0.12 | 0.00 | 0.00 |
| efwired | 66 | 1.000 | 0.105 | 0.000 | 0.000 | 14 | 129 | 0.43 | 0.14 | 0.00 |

Each setting less q0, paired by repeat: the mean difference [Student-t 95 % interval]; * where the paired t-test's Holm-adjusted p (over the settings on each load, group and measure) is below 0.05.

ageMean (ms)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | +1 [-1, +2] | +1 [-0, +2] | +50 [+45, +54]* | +65 [+63, +67]* | +30 [+26, +34]* |
| quiet | q0wired | -0 [-2, +1] | +0 [-1, +2] | +1 [-1, +2] | +1 [-2, +4] | +1 [-2, +5] |
| quiet | efwired | -1 [-3, +1] | -1 [-3, +2] | -0 [-3, +3] | -0 [-5, +4] | -1 [-7, +6] |

ageP99 (ms)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | +10 [-16, +36] | +12 [-10, +35] | +265 [+234, +296]* | +346 [+313, +379]* | +204 [+185, +223]* |
| quiet | q0wired | -3 [-11, +5] | -0 [-2, +1] | +0 [-0, +0] | +0 [-0, +1] | +0 [+0, +0] |
| quiet | efwired | -4 [-12, +5] | -1 [-2, +1] | +0 [-0, +0] | +0 [-1, +1] | +0 [+0, +0] |

over100 (share)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | -0.000 [-0.002, +0.001] | +0.000 [-0.001, +0.001] | +0.265 [+0.238, +0.293]* | +0.349 [+0.331, +0.366]* | +0.181 [+0.159, +0.204]* |
| quiet | q0wired | -0.001 [-0.002, +0.001] | +0.000 [-0.001, +0.001] | +0.000 [-0.000, +0.000] | +0.000 [-0.000, +0.000] | +0.000 [+0.000, +0.000] |
| quiet | efwired | -0.000 [-0.002, +0.001] | -0.000 [-0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [-0.000, +0.000] |

delivered (share)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] |
| quiet | q0wired | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] |
| quiet | efwired | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] |

maxGapMs (ms)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | -29 [-134, +76] | +9 [-43, +61] | +427 [+275, +578]* | +552 [+445, +659]* | +348 [+268, +428]* |
| quiet | q0wired | -64 [-133, +6] | +17 [-48, +81] | -4 [-12, +3] | +1 [-15, +17] | -5 [-10, +0] |
| quiet | efwired | -45 [-141, +50] | -26 [-57, +5] | -7 [-15, +1] | -3 [-13, +7] | -3 [-13, +7] |

ageMean: the paired ratio to q0 [95 % interval]; * where the log ratio's Holm-adjusted p is below 0.05

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | 1.03 [0.97, 1.09] | 1.04 [0.98, 1.10] | 2.87 [2.62, 3.13]* | 3.05 [2.85, 3.27]* | 1.82 [1.66, 2.00]* |
| quiet | q0wired | 1.00 [0.94, 1.06] | 1.01 [0.96, 1.07] | 1.03 [0.96, 1.10] | 1.03 [0.95, 1.13] | 1.04 [0.94, 1.15] |
| quiet | efwired | 0.97 [0.88, 1.06] | 0.98 [0.88, 1.08] | 0.99 [0.88, 1.12] | 0.99 [0.84, 1.15] | 0.98 [0.83, 1.18] |

ageP99: the paired ratio to q0 [95 % interval]; * where the log ratio's Holm-adjusted p is below 0.05

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | 1.21 [0.69, 2.10] | 1.28 [0.81, 2.02] | 6.90 [6.27, 7.59]* | 7.82 [7.15, 8.56]* | 4.99 [4.64, 5.38]* |
| quiet | q0wired | 0.92 [0.76, 1.11] | 0.99 [0.96, 1.02] | 1.00 [1.00, 1.01] | 1.00 [1.00, 1.01] | 1.00 [1.00, 1.00] |
| quiet | efwired | 0.92 [0.74, 1.13] | 0.98 [0.94, 1.02] | 1.00 [0.99, 1.01] | 1.00 [0.98, 1.02] | 1.00 [1.00, 1.00] |

## efwired against q0wired

Each setting less q0wired, paired by repeat: the mean difference [Student-t 95 % interval]; * where the paired t-test's Holm-adjusted p (over the settings on each load, group and measure) is below 0.05.

ageMean (ms)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | efwired | -1 [-2, +1] | -1 [-2, +1] | -1 [-3, +1] | -1 [-4, +2] | -2 [-6, +2] |

ageP99 (ms)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | efwired | -0 [-1, +1] | -0 [-1, +1] | -0 [-0, +0] | -0 [-1, +0] | +0 [+0, +0] |

over100 (share)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | efwired | +0.000 [-0.000, +0.001] | -0.000 [-0.001, +0.000] | -0.000 [-0.000, +0.000] | -0.000 [-0.000, +0.000] | +0.000 [-0.000, +0.000] |

delivered (share)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | efwired | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] |

maxGapMs (ms)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | efwired | +18 [-55, +92] | -43 [-95, +9] | -2 [-7, +2] | -4 [-22, +14] | +2 [-6, +9] |

ageMean: the paired ratio to q0wired [95 % interval]; * where the log ratio's Holm-adjusted p is below 0.05

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | efwired | 0.97 [0.92, 1.03] | 0.97 [0.90, 1.04] | 0.97 [0.89, 1.05] | 0.96 [0.86, 1.06] | 0.95 [0.84, 1.07] |

ageP99: the paired ratio to q0wired [95 % interval]; * where the log ratio's Holm-adjusted p is below 0.05

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | efwired | 0.99 [0.96, 1.02] | 0.99 [0.96, 1.02] | 1.00 [0.99, 1.01] | 1.00 [0.99, 1.01] | 1.00 [1.00, 1.00] |

## EF's cost over the laptop's Wi-Fi against over its Ethernet (F10)

Per repeat, EF's ratio to q0 on each path; the ratio of the two (Wi-Fi / Ethernet) [Student-t 95 % interval], * where Holm's p over the groups is below 0.05. Above 1: EF costs more when the laptop's commands cross the air.

ageMean

| Group | Repeats | EF / q0, Wi-Fi | EF / q0, Ethernet | Ratio of ratios | p | p Holm |
|---|---|---|---|---|---|---|
| robot 0 | 5 | 1.03 [0.97, 1.09] | 0.97 [0.92, 1.03] | 1.06 [0.98, 1.15] | 0.115 | 0.164 |
| robot 2 | 5 | 1.04 [0.98, 1.10] | 0.97 [0.90, 1.04] | 1.08 [0.99, 1.18] | 0.0822 | 0.164 |
| opi14 | 5 | 2.87 [2.62, 3.13] | 0.97 [0.89, 1.05] | 2.97 [2.74, 3.22]* | 2.97e-06 | 1.49e-05 |
| opi20 | 5 | 3.05 [2.85, 3.27] | 0.96 [0.86, 1.06] | 3.19 [2.82, 3.61]* | 1.25e-05 | 4.98e-05 |
| opi21 | 5 | 1.82 [1.66, 2.00] | 0.95 [0.84, 1.07] | 1.92 [1.71, 2.15]* | 9.21e-05 | 0.000276 |

ageP99

| Group | Repeats | EF / q0, Wi-Fi | EF / q0, Ethernet | Ratio of ratios | p | p Holm |
|---|---|---|---|---|---|---|
| robot 0 | 5 | 1.21 [0.69, 2.10] | 0.99 [0.96, 1.02] | 1.21 [0.71, 2.09] | 0.377 | 0.382 |
| robot 2 | 5 | 1.28 [0.81, 2.02] | 0.99 [0.96, 1.02] | 1.29 [0.82, 2.02] | 0.191 | 0.382 |
| opi14 | 5 | 6.90 [6.27, 7.59] | 1.00 [0.99, 1.01] | 6.91 [6.25, 7.65]* | 7.52e-07 | 2.26e-06 |
| opi20 | 5 | 7.82 [7.15, 8.56] | 1.00 [0.99, 1.01] | 7.84 [7.20, 8.53]* | 2.92e-07 | 1.46e-06 |
| opi21 | 5 | 4.99 [4.64, 5.38] | 1.00 [1.00, 1.00] | 4.99 [4.64, 5.38]* | 4.39e-07 | 1.76e-06 |
