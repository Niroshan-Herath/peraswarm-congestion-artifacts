20 runs (0 failed attempts)

Per setting: the mean over runs (and the range) of each receiver group's mean values.

| Load | Setting | Receivers | Runs | Mean age (ms) | 99th pct. (ms) | Over 100 ms | Delivered | Longest gap (ms) | Transfer (Mbit/s) | Queue drops |
|---|---|---|---|---|---|---|---|---|---|---|
| quiet | q0 | robot 0 | 5 | 25.5 (23–29) | 68.2 (35–133) | 0.007 | 1.000 | 166 |  |  |
| quiet | q0 | robot 2 | 5 | 26.1 (24–30) | 67.8 (35–133) | 0.007 | 1.000 | 164 |  |  |
| quiet | q0 | opi14 | 5 | 27.5 (26–30) | 65.1 (40–123) | 0.005 | 1.000 | 158 |  |  |
| quiet | q0 | opi20 | 5 | 32.9 (30–36) | 73.8 (51–133) | 0.006 | 1.000 | 157 |  |  |
| quiet | q0 | opi21 | 5 | 37.7 (35–41) | 74.2 (51–134) | 0.006 | 1.000 | 157 |  |  |
| quiet | ef | robot 0 | 5 | 24.2 (24–25) | 44.8 (36–66) | 0.001 | 1.000 | 196 |  |  |
| quiet | ef | robot 2 | 5 | 24.9 (24–26) | 44.4 (35–66) | 0.000 | 1.000 | 137 |  |  |
| quiet | ef | opi14 | 5 | 65.6 (59–74) | 282.3 (233–344) | 0.203 | 1.000 | 630 |  |  |
| quiet | ef | opi20 | 5 | 65.6 (62–70) | 278.0 (267–289) | 0.191 | 1.000 | 457 |  |  |
| quiet | ef | opi21 | 5 | 57.4 (54–60) | 218.3 (200–234) | 0.131 | 1.000 | 356 |  |  |
| quiet | psoff | robot 0 | 5 | 24.7 (24–26) | 48.2 (35–83) | 0.001 | 1.000 | 169 |  |  |
| quiet | psoff | robot 2 | 5 | 25.5 (25–26) | 47.8 (36–81) | 0.001 | 1.000 | 148 |  |  |
| quiet | psoff | opi14 | 5 | 27.1 (27–28) | 45.5 (40–67) | 0.001 | 1.000 | 139 |  |  |
| quiet | psoff | opi20 | 5 | 32.7 (32–33) | 54.0 (51–67) | 0.001 | 1.000 | 159 |  |  |
| quiet | psoff | opi21 | 5 | 37.6 (37–38) | 57.5 (51–83) | 0.001 | 1.000 | 140 |  |  |
| quiet | efpsoff | robot 0 | 5 | 24.4 (24–25) | 44.4 (35–66) | 0.001 | 1.000 | 228 |  |  |
| quiet | efpsoff | robot 2 | 5 | 25.1 (25–26) | 41.4 (35–66) | 0.000 | 1.000 | 96 |  |  |
| quiet | efpsoff | opi14 | 5 | 63.6 (60–71) | 281.1 (261–317) | 0.193 | 1.000 | 460 |  |  |
| quiet | efpsoff | opi20 | 5 | 63.6 (61–67) | 280.8 (266–295) | 0.178 | 1.000 | 562 |  |  |
| quiet | efpsoff | opi21 | 5 | 55.1 (53–57) | 215.4 (200–234) | 0.113 | 1.000 | 458 |  |  |

Fastest clock echo: 2.61 ms; median of the runs' fastest: 4.44 ms

Late commands at the Pis on the quiet network (over 100 ms): of the ticks at which a Pi's receiver got its command late, the share at which another receiver got its command late too (on the same Pi, another Pi, a robot), against that receiver's own share of late ticks (base). Holds: the episodes of commands over 60 ms late in a row at a Pi's receiver, and the largest delay in each.

| Setting | Late ticks | Same Pi | Other Pi | Robot | Base, Pis | Episodes | Median hold (ms) | Holds 100–140 ms | 180–240 ms | 280–340 ms |
|---|---|---|---|---|---|---|---|---|---|---|
| q0 | 1625 | 0.975 | 0.822 | 0.722 | 0.006 | 358 | 133 | 0.57 | 0.01 | 0.00 |
| ef | 46821 | 0.881 | 0.195 | 0.001 | 0.179 | 6264 | 129 | 0.59 | 0.13 | 0.03 |
| psoff | 230 | 0.965 | 0.632 | 0.566 | 0.001 | 249 | 70 | 0.18 | 0.01 | 0.00 |
| efpsoff | 43784 | 0.884 | 0.169 | 0.001 | 0.166 | 5766 | 130 | 0.58 | 0.13 | 0.03 |

Each setting less q0, paired by repeat: the mean difference [Student-t 95 % interval]; * where the paired t-test's Holm-adjusted p (over the settings on each load, group and measure) is below 0.05.

ageMean (ms)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | -1 [-4, +2] | -1 [-4, +2] | +38 [+30, +47]* | +33 [+27, +38]* | +20 [+15, +24]* |
| quiet | psoff | -1 [-4, +2] | -1 [-4, +3] | -0 [-3, +2] | -0 [-3, +2] | -0 [-3, +3] |
| quiet | efpsoff | -1 [-4, +2] | -1 [-4, +2] | +36 [+31, +41]* | +31 [+26, +35]* | +17 [+15, +20]* |

ageP99 (ms)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | -23 [-91, +44] | -23 [-92, +45] | +217 [+129, +305]* | +204 [+149, +259]* | +144 [+89, +200]* |
| quiet | psoff | -20 [-88, +48] | -20 [-88, +48] | -20 [-73, +34] | -20 [-68, +29] | -17 [-71, +37] |
| quiet | efpsoff | -24 [-87, +39] | -26 [-92, +39] | +216 [+173, +259]* | +207 [+154, +260]* | +141 [+95, +187]* |

over100 (share)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | -0.006 [-0.021, +0.008] | -0.007 [-0.020, +0.007] | +0.198 [+0.156, +0.240]* | +0.185 [+0.156, +0.214]* | +0.124 [+0.091, +0.158]* |
| quiet | psoff | -0.006 [-0.021, +0.009] | -0.006 [-0.021, +0.009] | -0.005 [-0.015, +0.006] | -0.005 [-0.017, +0.007] | -0.006 [-0.019, +0.008] |
| quiet | efpsoff | -0.006 [-0.021, +0.008] | -0.007 [-0.020, +0.007] | +0.188 [+0.164, +0.212]* | +0.172 [+0.148, +0.196]* | +0.106 [+0.090, +0.122]* |

delivered (share)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] |
| quiet | psoff | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] |
| quiet | efpsoff | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] |

maxGapMs (ms)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | +8 [-80, +95] | -6 [-71, +59] | +342 [+191, +494]* | +317 [+220, +413]* | +201 [+109, +294]* |
| quiet | psoff | -16 [-121, +88] | -22 [-127, +84] | -25 [-123, +72] | -17 [-118, +83] | -31 [-136, +74] |
| quiet | efpsoff | +7 [-117, +131] | -25 [-90, +41] | +305 [+261, +349]* | +371 [+301, +442]* | +259 [+184, +334]* |

ageMean: the paired ratio to q0 [95 % interval]; * where the log ratio's Holm-adjusted p is below 0.05

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | 0.95 [0.85, 1.07] | 0.96 [0.85, 1.08] | 2.38 [2.02, 2.79]* | 1.99 [1.79, 2.23]* | 1.52 [1.37, 1.69]* |
| quiet | psoff | 0.97 [0.86, 1.09] | 0.98 [0.88, 1.10] | 0.99 [0.90, 1.08] | 0.99 [0.92, 1.08] | 1.00 [0.92, 1.08] |
| quiet | efpsoff | 0.96 [0.85, 1.08] | 0.97 [0.86, 1.08] | 2.31 [2.11, 2.53]* | 1.93 [1.74, 2.15]* | 1.46 [1.37, 1.56]* |

ageP99: the paired ratio to q0 [95 % interval]; * where the log ratio's Holm-adjusted p is below 0.05

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | ef | 0.76 [0.26, 2.16] | 0.76 [0.26, 2.22] | 4.82 [2.25, 10.33]* | 4.08 [2.30, 7.25]* | 3.19 [1.79, 5.68]* |
| quiet | psoff | 0.79 [0.30, 2.11] | 0.80 [0.29, 2.18] | 0.77 [0.34, 1.71] | 0.79 [0.43, 1.45] | 0.82 [0.41, 1.64] |
| quiet | efpsoff | 0.75 [0.30, 1.90] | 0.70 [0.26, 1.91] | 4.84 [2.63, 8.91]* | 4.13 [2.36, 7.21]* | 3.15 [1.85, 5.36]* |

## efpsoff against psoff

Each setting less psoff, paired by repeat: the mean difference [Student-t 95 % interval]; * where the paired t-test's Holm-adjusted p (over the settings on each load, group and measure) is below 0.05.

ageMean (ms)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | efpsoff | -0 [-2, +1] | -0 [-1, +1] | +36 [+31, +42]* | +31 [+28, +34]* | +17 [+15, +20]* |

ageP99 (ms)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | efpsoff | -4 [-39, +31] | -6 [-40, +28] | +236 [+203, +268]* | +227 [+210, +244]* | +158 [+131, +185]* |

over100 (share)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | efpsoff | -0.001 [-0.004, +0.003] | -0.001 [-0.003, +0.001] | +0.192 [+0.166, +0.219]* | +0.177 [+0.160, +0.194]* | +0.112 [+0.099, +0.125]* |

delivered (share)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | efpsoff | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] |

maxGapMs (ms)

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | efpsoff | +23 [-93, +139] | -3 [-69, +63] | +330 [+227, +433]* | +389 [+296, +482]* | +291 [+164, +417]* |

ageMean: the paired ratio to psoff [95 % interval]; * where the log ratio's Holm-adjusted p is below 0.05

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | efpsoff | 0.99 [0.94, 1.04] | 0.98 [0.95, 1.02] | 2.34 [2.14, 2.56]* | 1.94 [1.85, 2.05]* | 1.46 [1.39, 1.54]* |

ageP99: the paired ratio to psoff [95 % interval]; * where the log ratio's Holm-adjusted p is below 0.05

| Load | Setting | robot 0 | robot 2 | opi14 | opi20 | opi21 |
|---|---|---|---|---|---|---|
| quiet | efpsoff | 0.95 [0.49, 1.82] | 0.88 [0.46, 1.70] | 6.32 [4.60, 8.66]* | 5.23 [4.42, 6.18]* | 3.82 [2.83, 5.15]* |
