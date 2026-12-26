20 runs (0 failed attempts)

Per setting: the mean over runs (and the range) of each receiver group's mean values.

| Load | Setting | Receivers | Runs | Mean age (ms) | 99th pct. (ms) | Over 100 ms | Delivered | Longest gap (ms) | Transfer (Mbit/s) | Queue drops |
|---|---|---|---|---|---|---|---|---|---|---|
| bulk | q0 | robot 0 | 5 | 623.5 (366–1152) | 3046.8 (1934–5517) | 0.993 | 1.000 | 3592 | 31.3 |  |
| bulk | q0 | robot 2 | 5 | 595.1 (350–864) | 2553.2 (1933–3283) | 0.993 | 1.000 | 1989 | 31.3 |  |
| bulk | q0 | opi14 | 5 | 278.3 (215–387) | 1157.5 (589–2300) | 0.991 | 1.000 | 2606 | 31.3 |  |
| bulk | q0 | opi20 | 5 | 253.6 (220–271) | 800.9 (649–911) | 0.991 | 1.000 | 1101 | 31.3 |  |
| bulk | q0 | opi21 | 5 | 253.8 (211–281) | 746.8 (574–908) | 0.992 | 1.000 | 1004 | 31.3 |  |
| bulk | fqroot | robot 0 | 5 | 617.9 (370–734) | 2899.8 (2100–3583) | 0.985 | 1.000 | 2186 | 30.9 | 0 |
| bulk | fqroot | robot 2 | 5 | 655.1 (322–1165) | 3033.4 (1534–5084) | 0.985 | 1.000 | 3059 | 30.9 | 0 |
| bulk | fqroot | opi14 | 5 | 271.1 (224–336) | 1765.6 (495–6083) | 0.979 | 1.000 | 894 | 30.9 | 0 |
| bulk | fqroot | opi20 | 5 | 334.3 (228–555) | 2621.3 (450–6056) | 0.981 | 1.000 | 3471 | 30.9 | 0 |
| bulk | fqroot | opi21 | 5 | 256.1 (229–301) | 725.9 (450–1268) | 0.982 | 1.000 | 1806 | 30.9 | 0 |
| bulk | sfifo | robot 0 | 5 | 35.5 (33–37) | 73.2 (50–100) | 0.001 | 1.000 | 89 | 18.5 | 0 |
| bulk | sfifo | robot 2 | 5 | 36.1 (34–39) | 73.8 (51–100) | 0.002 | 1.000 | 102 | 18.5 | 0 |
| bulk | sfifo | opi14 | 5 | 30.7 (29–33) | 71.2 (50–89) | 0.001 | 1.000 | 93 | 18.5 | 0 |
| bulk | sfifo | opi20 | 5 | 36.4 (34–39) | 75.1 (51–100) | 0.001 | 1.000 | 83 | 18.5 | 0 |
| bulk | sfifo | opi21 | 5 | 40.3 (39–43) | 77.7 (52–100) | 0.002 | 1.000 | 82 | 18.5 | 0 |
| bulk | fq | robot 0 | 5 | 27.0 (24–29) | 63.2 (50–83) | 0.002 | 1.000 | 211 | 18.7 | 1 |
| bulk | fq | robot 2 | 5 | 27.9 (25–30) | 63.2 (50–83) | 0.001 | 1.000 | 85 | 18.7 | 1 |
| bulk | fq | opi14 | 5 | 26.4 (24–29) | 58.0 (40–83) | 0.001 | 1.000 | 95 | 18.7 | 1 |
| bulk | fq | opi20 | 5 | 31.3 (27–34) | 63.5 (50–83) | 0.001 | 1.000 | 94 | 18.7 | 1 |
| bulk | fq | opi21 | 5 | 35.2 (30–39) | 64.0 (51–84) | 0.001 | 1.000 | 88 | 18.7 | 1 |

Fastest clock echo: 2.99 ms; median of the runs' fastest: 4.5 ms

The transfer and the laptop's queue: the mean over runs (and the range). TCP: the transfer's sender, from iperf3's 1 s intervals. Queue: the queue under test (handle 10:), the frames it sent per second over the stream (the commands' included) and its drops per run. Backlog: the root qdisc of WSL's Wi-Fi interface, sampled ten times a second (from F8b on).

| Load | Setting | Runs | Transfer (Mbit/s) | TCP RTT (ms) | TCP window (kB) | Retransmissions | Queue sent (Mbit/s) | Queue drops | Backlog, mean (kB) | Backlog, 99th pct. (kB) |
|---|---|---|---|---|---|---|---|---|---|---|
| bulk | q0 | 5 | 31.3 (30.5–32.0) | 380.6 (310.5–419.2) | 1542 (1267–1672) | 509 (143–953) |  |  | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) |
| bulk | fqroot | 5 | 30.9 (30.7–31.0) | 381.2 (349.1–403.1) | 1544 (1353–1669) | 716 (590–886) | 32.7 (32.3–33.0) | 0 (0–0) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) |
| bulk | sfifo | 5 | 18.5 (18.4–18.6) | 28.7 (25.9–33.7) | 289 (215–406) | 0 (0–1) | 20.0 (19.9–20.0) | 0 (0–0) | 8.9 (6.6–11.9) | 16.0 (13.2–22.2) |
| bulk | fq | 5 | 18.7 (18.5–19.0) | 26.3 (24.5–28.5) | 239 (152–331) | 1 (0–2) | 20.0 (19.9–20.0) | 1 (0–2) | 7.6 (5.0–10.0) | 11.4 (9.1–13.6) |

Behind the laptop's download, the shaper (20 Mbit/s) sent 19.9–20.0 Mbit/s of frames, the commands included, and the download's TCP payload ran at 18.4–19.0 Mbit/s; so the shaper was the bottleneck.

Each setting less q0, paired by repeat: the mean difference [Student-t 95 % interval]; * where the paired t-test's Holm-adjusted p (over the settings on each load, group and measure) is below 0.05.

ageMean (ms)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| bulk | fqroot | -6 [-392, +381] | +60 [-397, +517] | -7 [-43, +29] | +81 [-77, +239] | +2 [-42, +47] |
| bulk | sfifo | -588 [-987, -189]* | -559 [-833, -285]* | -248 [-326, -169]* | -217 [-242, -192]* | -214 [-245, -182]* |
| bulk | fq | -596 [-995, -198]* | -567 [-842, -292]* | -252 [-334, -170]* | -222 [-251, -193]* | -219 [-255, -182]* |

ageP99 (ms)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| bulk | fqroot | -147 [-1524, +1230] | +480 [-1591, +2551] | +608 [-1613, +2829] | +1820 [-1360, +5001] | -21 [-350, +308] |
| bulk | sfifo | -2974 [-4852, -1096]* | -2479 [-3286, -1673]* | -1086 [-1926, -247] | -726 [-829, -623]* | -669 [-859, -479]* |
| bulk | fq | -2984 [-4839, -1128]* | -2490 [-3298, -1682]* | -1100 [-1954, -245] | -737 [-857, -617]* | -683 [-885, -480]* |

over100 (share)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| bulk | fqroot | -0.008 [-0.029, +0.013] | -0.008 [-0.031, +0.014] | -0.013 [-0.039, +0.014] | -0.010 [-0.029, +0.009] | -0.010 [-0.030, +0.010] |
| bulk | sfifo | -0.991 [-1.010, -0.973]* | -0.991 [-1.008, -0.974]* | -0.990 [-1.005, -0.976]* | -0.990 [-1.006, -0.974]* | -0.990 [-1.006, -0.974]* |
| bulk | fq | -0.991 [-1.010, -0.972]* | -0.992 [-1.010, -0.974]* | -0.990 [-1.005, -0.976]* | -0.990 [-1.007, -0.973]* | -0.991 [-1.007, -0.975]* |

delivered (share)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| bulk | fqroot | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] |
| bulk | sfifo | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] |
| bulk | fq | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] |

maxGapMs (ms)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| bulk | fqroot | -141 [-1266, +985] | +313 [-638, +1264] | -531 [-1580, +517] | +484 [-1300, +2268] | -4 [-632, +625] |
| bulk | sfifo | -1742 [-3028, -456] | -1389 [-1869, -909]* | -1112 [-2154, -70] | -781 [-1056, -505]* | -745 [-1039, -451]* |
| bulk | fq | -1710 [-3013, -407] | -1399 [-1886, -911]* | -1113 [-2164, -61] | -783 [-1065, -501]* | -746 [-1042, -449]* |

ageMean: the paired ratio to q0 [95 % interval]; * where the log ratio's Holm-adjusted p is below 0.05

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| bulk | fqroot | 1.06 [0.62, 1.80] | 1.03 [0.51, 2.08] | 0.98 [0.88, 1.10] | 1.25 [0.83, 1.89] | 1.01 [0.85, 1.20] |
| bulk | sfifo | 0.06 [0.04, 0.11]* | 0.06 [0.04, 0.10]* | 0.11 [0.09, 0.14]* | 0.14 [0.13, 0.16]* | 0.16 [0.14, 0.18]* |
| bulk | fq | 0.05 [0.03, 0.08]* | 0.05 [0.03, 0.08]* | 0.10 [0.07, 0.14]* | 0.12 [0.10, 0.15]* | 0.14 [0.11, 0.18]* |

ageP99: the paired ratio to q0 [95 % interval]; * where the log ratio's Holm-adjusted p is below 0.05

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| bulk | fqroot | 1.02 [0.69, 1.49] | 1.07 [0.53, 2.18] | 1.02 [0.49, 2.13] | 2.01 [0.50, 8.10] | 0.93 [0.64, 1.35] |
| bulk | sfifo | 0.03 [0.01, 0.05]* | 0.03 [0.02, 0.05]* | 0.07 [0.04, 0.12]* | 0.09 [0.07, 0.12]* | 0.10 [0.07, 0.16]* |
| bulk | fq | 0.02 [0.01, 0.04]* | 0.02 [0.02, 0.04]* | 0.05 [0.02, 0.12]* | 0.08 [0.05, 0.11]* | 0.08 [0.05, 0.14]* |

## sfifo against fq

Each setting less fq, paired by repeat: the mean difference [Student-t 95 % interval]; * where the paired t-test's Holm-adjusted p (over the settings on each load, group and measure) is below 0.05.

ageMean (ms)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| bulk | sfifo | +9 [+4, +13]* | +8 [+3, +13]* | +4 [-0, +9] | +5 [-0, +11] | +5 [-1, +11] |

ageP99 (ms)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| bulk | sfifo | +10 [-30, +50] | +11 [-29, +50] | +13 [-19, +46] | +12 [-27, +50] | +14 [-24, +52] |

over100 (share)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| bulk | sfifo | -0.000 [-0.003, +0.002] | +0.001 [-0.002, +0.004] | +0.000 [-0.001, +0.002] | +0.000 [-0.003, +0.003] | +0.001 [-0.003, +0.004] |

delivered (share)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| bulk | sfifo | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] |

maxGapMs (ms)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| bulk | sfifo | -32 [-121, +57] | +10 [-20, +40] | +1 [-27, +29] | +3 [-25, +31] | +1 [-23, +24] |

ageMean: the paired ratio to fq [95 % interval]; * where the log ratio's Holm-adjusted p is below 0.05

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| bulk | sfifo | 1.32 [1.14, 1.53]* | 1.30 [1.10, 1.53]* | 1.16 [0.99, 1.37] | 1.17 [0.98, 1.39] | 1.15 [0.96, 1.38] |

ageP99: the paired ratio to fq [95 % interval]; * where the log ratio's Holm-adjusted p is below 0.05

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| bulk | sfifo | 1.15 [0.64, 2.07] | 1.16 [0.65, 2.07] | 1.24 [0.74, 2.06] | 1.17 [0.67, 2.05] | 1.20 [0.69, 2.08] |
