20 runs (0 failed attempts)

Per setting: the mean over runs (and the range) of each receiver group's mean values.

| Load | Setting | Receivers | Runs | Mean age (ms) | 99th pct. (ms) | Over 100 ms | Delivered | Longest gap (ms) | Transfer (Mbit/s) | Queue drops |
|---|---|---|---|---|---|---|---|---|---|---|
| quiet | q0 | robot 0 | 5 | 32.3 (17–84) | 433.8 (34–1767) | 0.023 | 1.000 | 1611 |  |  |
| quiet | q0 | robot 2 | 5 | 22.8 (18–28) | 150.2 (52–233) | 0.020 | 1.000 | 470 |  |  |
| quiet | q0 | opi14 | 5 | 17.6 (17–19) | 40.9 (19–84) | 0.002 | 1.000 | 157 |  |  |
| quiet | q0 | opi20 | 5 | 17.8 (17–19) | 45.8 (33–95) | 0.003 | 1.000 | 154 |  |  |
| quiet | q0 | opi21 | 5 | 19.2 (17–21) | 83.2 (33–116) | 0.008 | 1.000 | 338 |  |  |
| quiet | ef | robot 0 | 5 | 34.4 (24–43) | 330.2 (183–484) | 0.060 | 1.000 | 752 |  |  |
| quiet | ef | robot 2 | 5 | 22.9 (18–28) | 153.2 (67–250) | 0.020 | 1.000 | 295 |  |  |
| quiet | ef | opi14 | 5 | 62.6 (51–82) | 321.1 (278–417) | 0.208 | 1.000 | 814 |  |  |
| quiet | ef | opi20 | 5 | 51.2 (38–61) | 304.3 (228–333) | 0.155 | 1.000 | 753 |  |  |
| quiet | ef | opi21 | 5 | 32.6 (28–40) | 223.2 (200–266) | 0.069 | 1.000 | 446 |  |  |
| quiet | q0-nagle | robot 0 | 5 | 31.5 (28–36) | 153.6 (51–267) | 0.018 | 1.000 | 656 |  |  |
| quiet | q0-nagle | robot 2 | 5 | 55.5 (28–103) | 756.8 (67–1700) | 0.036 | 1.000 | 1333 |  |  |
| quiet | q0-nagle | opi14 | 5 | 27.8 (28–28) | 55.5 (50–66) | 0.002 | 1.000 | 221 |  |  |
| quiet | q0-nagle | opi20 | 5 | 33.2 (33–34) | 55.1 (51–66) | 0.002 | 1.000 | 162 |  |  |
| quiet | q0-nagle | opi21 | 5 | 38.5 (38–39) | 68.4 (51–92) | 0.004 | 1.000 | 176 |  |  |
| quiet | ef-nagle | robot 0 | 5 | 44.4 (28–103) | 620.2 (134–2300) | 0.029 | 1.000 | 2566 |  |  |
| quiet | ef-nagle | robot 2 | 5 | 391.5 (26–1844) | 2793.2 (83–13483) | 0.084 | 1.000 | 12119 |  |  |
| quiet | ef-nagle | opi14 | 5 | 42.3 (37–49) | 217.7 (194–261) | 0.082 | 1.000 | 433 |  |  |
| quiet | ef-nagle | opi20 | 5 | 49.9 (45–52) | 235.7 (206–284) | 0.104 | 1.000 | 450 |  |  |
| quiet | ef-nagle | opi21 | 5 | 50.1 (47–55) | 218.4 (175–283) | 0.080 | 1.000 | 640 |  |  |

Fastest clock echo: 2.74 ms; median of the runs' fastest: 4.42 ms

The broker's TCP to each device over the stream (ss in its namespace, from F8d on): segments retransmitted per connection (the mean over runs, and the range); the share of the data segments retransmitted; the smoothed round trip at the stream's end.

| Load | Setting | Marking | esp0 | esp2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|---|
| quiet | q0 | none | 15.6 (4.0–25.0); 0.45%; 25 ms | 25.0 (7.0–35.0); 0.71%; 26 ms | 0.9 (0.0–2.7); 0.02%; 18 ms | 1.5 (0.7–3.0); 0.04%; 17 ms | 5.1 (0.5–11.0); 0.14%; 16 ms |
| quiet | ef | EF | 57.0 (38.0–71.0); 1.70%; 24 ms | 25.0 (13.0–40.0); 0.71%; 24 ms | 77.9 (65.3–95.3); 2.57%; 26 ms | 61.8 (48.0–75.3); 1.93%; 34 ms | 49.6 (32.0–67.5); 1.45%; 19 ms |
| quiet | q0-nagle | none | 13.4 (6.0–20.0); 0.38%; 28 ms | 14.8 (5.0–22.0); 0.43%; 30 ms | 8.9 (6.3–12.7); 0.25%; 15 ms | 7.8 (3.0–13.3); 0.22%; 12 ms | 11.7 (8.5–14.0); 0.33%; 13 ms |
| quiet | ef-nagle | EF | 9.5 (4.0–19.0); 0.28%; 26 ms | 9.8 (5.0–17.0); 0.33%; 24 ms | 73.8 (52.7–90.3); 2.13%; 17 ms | 67.1 (50.3–75.7); 1.96%; 17 ms | 69.7 (58.5–79.5); 2.00%; 12 ms |

Late commands at the Pis on the quiet network (over 100 ms): of the ticks at which a Pi's receiver got its command late, the share at which another receiver got its command late too (on the same Pi, another Pi, a robot), against that receiver's own share of late ticks (base). Holds: the episodes of commands over 60 ms late in a row at a Pi's receiver, and the largest delay in each.

| Setting | Late ticks | Same Pi | Other Pi | Robot | Base, Pis | Episodes | Median hold (ms) | Holds 100–140 ms | 180–240 ms | 280–340 ms |
|---|---|---|---|---|---|---|---|---|---|---|
| q0 | 998 | 0.854 | 0.205 | 0.197 | 0.005 | 299 | 116 | 0.74 | 0.01 | 0.00 |
| ef | 41250 | 0.893 | 0.222 | 0.038 | 0.152 | 4691 | 114 | 0.59 | 0.21 | 0.05 |
| q0-nagle | 937 | 0.933 | 0.092 | 0.008 | 0.004 | 248 | 127 | 0.28 | 0.07 | 0.00 |
| ef-nagle | 22804 | 0.868 | 0.141 | 0.071 | 0.089 | 3103 | 134 | 0.48 | 0.09 | 0.02 |

Each setting less q0, paired by repeat: the mean difference [Student-t 95 % interval]; * where the paired t-test's Holm-adjusted p (over the settings on each load, group and measure) is below 0.05.

ageMean (ms)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | +2 [-31, +35] | +0 [-6, +6] | +45 [+29, +61]* | +33 [+24, +43]* | +13 [+8, +19]* |
| quiet | q0-nagle | -1 [-34, +32] | +33 [-11, +76] | +10 [+9, +11]* | +15 [+14, +16]* | +19 [+17, +21]* |
| quiet | ef-nagle | +12 [-50, +75] | +369 [-635, +1373] | +25 [+19, +31]* | +32 [+28, +36]* | +31 [+25, +36]* |

ageP99 (ms)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | -104 [-993, +785] | +3 [-99, +105] | +280 [+233, +327]* | +258 [+200, +317]* | +140 [+104, +176]* |
| quiet | q0-nagle | -280 [-1137, +577] | +607 [-413, +1626] | +15 [-20, +49] | +9 [-28, +47] | -15 [-66, +37] |
| quiet | ef-nagle | +186 [-1535, +1907] | +2643 [-4721, +10007] | +177 [+136, +217]* | +190 [+127, +253]* | +135 [+57, +213]* |

over100 (share)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | +0.037 [-0.001, +0.076] | -0.000 [-0.023, +0.023] | +0.206 [+0.135, +0.276]* | +0.153 [+0.106, +0.199]* | +0.062 [+0.037, +0.086]* |
| quiet | q0-nagle | -0.006 [-0.040, +0.028] | +0.016 [-0.033, +0.065] | +0.000 [-0.004, +0.004] | -0.001 [-0.004, +0.003] | -0.003 [-0.010, +0.004] |
| quiet | ef-nagle | +0.005 [-0.056, +0.067] | +0.064 [-0.120, +0.248] | +0.080 [+0.047, +0.113]* | +0.102 [+0.079, +0.124]* | +0.072 [+0.047, +0.097]* |

delivered (share)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] |
| quiet | q0-nagle | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] |
| quiet | ef-nagle | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] |

maxGapMs (ms)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | +48 [-605, +701] | -10 [-146, +125] | +388 [+174, +603]* | +389 [+226, +552]* | +162 [+49, +274]* |
| quiet | q0-nagle | -138 [-891, +615] | +501 [-153, +1155] | +17 [-19, +53] | +1 [-17, +19] | -75 [-174, +24] |
| quiet | ef-nagle | +311 [-1373, +1994] | +2471 [-3902, +8844] | +224 [+138, +309]* | +256 [+206, +306]* | +225 [-37, +486] |

ageMean: the paired ratio to q0 [95 % interval]; * where the log ratio's Holm-adjusted p is below 0.05

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | 1.30 [0.61, 2.74] | 1.01 [0.77, 1.33] | 3.50 [2.81, 4.37]* | 2.84 [2.37, 3.42]* | 1.68 [1.43, 1.99]* |
| quiet | q0-nagle | 1.21 [0.58, 2.52] | 2.13 [0.97, 4.68] | 1.59 [1.51, 1.67]* | 1.87 [1.77, 1.98]* | 2.01 [1.82, 2.21]* |
| quiet | ef-nagle | 1.46 [0.41, 5.27] | 2.92 [0.33, 25.58] | 2.40 [2.09, 2.74]* | 2.80 [2.52, 3.12]* | 2.61 [2.25, 3.02]* |

ageP99: the paired ratio to q0 [95 % interval]; * where the log ratio's Holm-adjusted p is below 0.05

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | 2.06 [0.38, 11.13] | 1.09 [0.47, 2.53] | 8.79 [5.14, 15.03]* | 7.30 [4.12, 12.91]* | 3.04 [1.58, 5.86]* |
| quiet | q0-nagle | 0.84 [0.16, 4.47] | 2.91 [0.54, 15.79] | 1.53 [0.76, 3.08] | 1.33 [0.70, 2.51] | 0.92 [0.42, 2.01] |
| quiet | ef-nagle | 2.06 [0.10, 43.70] | 2.25 [0.20, 25.70] | 5.99 [3.17, 11.32]* | 5.67 [2.88, 11.15]* | 2.96 [1.28, 6.82]* |

## ef-nagle against q0-nagle

Each setting less q0-nagle, paired by repeat: the mean difference [Student-t 95 % interval]; * where the paired t-test's Holm-adjusted p (over the settings on each load, group and measure) is below 0.05.

ageMean (ms)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef-nagle | +13 [-30, +56] | +336 [-688, +1361] | +14 [+8, +21]* | +17 [+13, +20]* | +12 [+6, +17]* |

ageP99 (ms)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef-nagle | +467 [-768, +1701] | +2036 [-5833, +9905] | +162 [+133, +191]* | +181 [+150, +212]* | +150 [+85, +215]* |

over100 (share)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef-nagle | +0.011 [-0.025, +0.047] | +0.048 [-0.167, +0.263] | +0.080 [+0.044, +0.115]* | +0.102 [+0.080, +0.124]* | +0.075 [+0.050, +0.100]* |

delivered (share)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef-nagle | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] |

maxGapMs (ms)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef-nagle | +449 [-888, +1786] | +1971 [-4629, +8570] | +207 [+113, +301]* | +255 [+215, +295]* | +300 [+91, +509]* |

ageMean: the paired ratio to q0-nagle [95 % interval]; * where the log ratio's Holm-adjusted p is below 0.05

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef-nagle | 1.21 [0.56, 2.64] | 1.37 [0.10, 19.55] | 1.51 [1.30, 1.76]* | 1.50 [1.38, 1.62]* | 1.30 [1.17, 1.45]* |

ageP99: the paired ratio to q0-nagle [95 % interval]; * where the log ratio's Holm-adjusted p is below 0.05

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef-nagle | 2.46 [0.31, 19.70] | 0.77 [0.02, 24.63] | 3.93 [3.35, 4.61]* | 4.28 [3.83, 4.78]* | 3.21 [2.04, 5.03]* |

## ef against ef-nagle

Each setting less ef-nagle, paired by repeat: the mean difference [Student-t 95 % interval]; * where the paired t-test's Holm-adjusted p (over the settings on each load, group and measure) is below 0.05.

ageMean (ms)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | -10 [-58, +38] | -369 [-1378, +641] | +20 [+8, +32]* | +1 [-10, +13] | -18 [-26, -9]* |

ageP99 (ms)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | -290 [-1569, +989] | -2640 [-10086, +4806] | +103 [+34, +173]* | +69 [+8, +129]* | +5 [-61, +70] |

over100 (share)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | +0.032 [-0.021, +0.085] | -0.064 [-0.269, +0.141] | +0.126 [+0.080, +0.171]* | +0.051 [-0.006, +0.107] | -0.011 [-0.045, +0.024] |

delivered (share)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] |

maxGapMs (ms)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | -262 [-1641, +1117] | -2482 [-8981, +4017] | +164 [-82, +410] | +133 [-45, +312] | -63 [-298, +172] |

ageMean: the paired ratio to ef-nagle [95 % interval]; * where the log ratio's Holm-adjusted p is below 0.05

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | 0.89 [0.35, 2.26] | 0.35 [0.03, 3.75] | 1.46 [1.26, 1.70]* | 1.02 [0.80, 1.30] | 0.65 [0.51, 0.81]* |

ageP99: the paired ratio to ef-nagle [95 % interval]; * where the log ratio's Holm-adjusted p is below 0.05

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | 1.00 [0.15, 6.45] | 0.48 [0.02, 9.58] | 1.47 [1.19, 1.81]* | 1.29 [1.02, 1.63]* | 1.03 [0.77, 1.38] |
