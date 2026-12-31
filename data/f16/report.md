20 runs (0 failed attempts)

Per setting: the mean over runs (and the range) of each receiver group's mean values.

| Load | Setting | Receivers | Runs | Mean age (ms) | 99th pct. (ms) | Over 100 ms | Delivered | Longest gap (ms) | Transfer (Mbit/s) | Queue drops |
|---|---|---|---|---|---|---|---|---|---|---|
| quiet | q0 | robot 0 | 10 | 16.8 (17–17) | 18.5 (18–19) | 0.000 | 1.000 | 228 |  |  |
| quiet | q0 | robot 2 | 10 | 16.7 (17–17) | 18.6 (18–19) | 0.000 | 1.000 | 126 |  |  |
| quiet | q0 | opi14 | 10 | 16.7 (17–17) | 18.4 (18–19) | 0.000 | 1.000 | 224 |  |  |
| quiet | q0 | opi20 | 10 | 16.7 (17–17) | 18.5 (18–19) | 0.000 | 1.000 | 56 |  |  |
| quiet | q0 | opi21 | 10 | 16.7 (17–17) | 18.5 (18–19) | 0.000 | 1.000 | 124 |  |  |
| quiet | ef | robot 0 | 10 | 39.0 (27–99) | 428.3 (200–2050) | 0.060 | 1.000 | 1457 |  |  |
| quiet | ef | robot 2 | 10 | 19.2 (17–30) | 103.6 (19–583) | 0.004 | 1.000 | 1093 |  |  |
| quiet | ef | opi14 | 10 | 101.8 (59–122) | 423.7 (311–577) | 0.388 | 1.000 | 1061 |  |  |
| quiet | ef | opi20 | 10 | 87.6 (46–110) | 368.3 (306–578) | 0.322 | 1.000 | 1060 |  |  |
| quiet | ef | opi21 | 10 | 61.1 (40–67) | 291.8 (258–342) | 0.197 | 1.000 | 754 |  |  |

Fastest clock echo: 2.5 ms; median of the runs' fastest: 3.62 ms

The broker's TCP to each device over the stream (ss in its namespace, from F8d on): segments retransmitted per connection (the mean over runs, and the range); the share of the data segments retransmitted; the smoothed round trip at the stream's end.

| Load | Setting | Marking | esp0 | esp2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|---|
| quiet | q0 | none | 0.7 (0.0–2.0); 0.02%; 22 ms | 0.1 (0.0–1.0); 0.00%; 22 ms | 0.5 (0.0–1.7); 0.01%; 20 ms | 0.3 (0.0–0.7); 0.01%; 22 ms | 0.5 (0.0–1.5); 0.01%; 22 ms |
| quiet | ef | EF | 79.6 (44.0–115.0); 2.35%; 24 ms | 6.5 (0.0–16.0); 0.18%; 24 ms | 122.5 (59.3–138.7); 4.96%; 40 ms | 111.5 (42.7–133.3); 4.25%; 37 ms | 124.3 (48.5–147.5); 4.12%; 19 ms |

Late commands at the Pis on the quiet network (over 100 ms): of the ticks at which a Pi's receiver got its command late, the share at which another receiver got its command late too (on the same Pi, another Pi, a robot), against that receiver's own share of late ticks (base). Holds: the episodes of commands over 60 ms late in a row at a Pi's receiver, and the largest delay in each.

| Setting | Late ticks | Same Pi | Other Pi | Robot | Base, Pis | Episodes | Median hold (ms) | Holds 100–140 ms | 180–240 ms | 280–340 ms |
|---|---|---|---|---|---|---|---|---|---|---|
| q0 | 234 | 0.940 | 0.103 | 0.000 | 0.000 | 51 | 116 | 0.43 | 0.12 | 0.00 |
| ef | 166000 | 0.914 | 0.328 | 0.035 | 0.313 | 16840 | 114 | 0.51 | 0.25 | 0.08 |

Each setting less q0, paired by repeat: the mean difference [Student-t 95 % interval]; * where the paired t-test's Holm-adjusted p (over the settings on each load, group and measure) is below 0.05.

ageMean (ms)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | +22 [+7, +38]* | +3 [-1, +6] | +85 [+72, +98]* | +71 [+58, +84]* | +44 [+38, +51]* |

ageP99 (ms)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | +410 [+1, +818]* | +85 [-38, +208] | +405 [+344, +466]* | +350 [+293, +407]* | +273 [+253, +294]* |

over100 (share)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | +0.060 [+0.048, +0.072]* | +0.004 [-0.000, +0.009] | +0.388 [+0.330, +0.446]* | +0.322 [+0.261, +0.383]* | +0.197 [+0.167, +0.227]* |

delivered (share)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] |

maxGapMs (ms)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | +402 [+182, +622]* | +218 [+17, +419]* | +676 [+502, +850]* | +605 [+464, +746]* | +474 [+387, +561]* |

ageMean: the paired ratio to q0 [95 % interval]; * where the log ratio's Holm-adjusted p is below 0.05

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | 2.14 [1.65, 2.78]* | 1.13 [0.99, 1.30] | 5.98 [5.15, 6.94]* | 5.12 [4.29, 6.11]* | 3.61 [3.21, 4.07]* |

ageP99: the paired ratio to q0 [95 % interval]; * where the log ratio's Holm-adjusted p is below 0.05

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | 16.41 [10.10, 26.65]* | 2.87 [1.38, 5.97]* | 22.58 [19.32, 26.39]* | 19.61 [17.03, 22.59]* | 15.71 [14.61, 16.89]* |
