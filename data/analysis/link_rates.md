# The laptop's link rate and the frames given up at the computers

Per minute and computer, on the quiet network, in the runs with an agreement for the commands' class: the median over the runs (the range). Fast: the laptop sent at under 80 Mbit/s in less than a tenth of the run's seconds; slow: in at least half. Spearman: the share of such seconds against the frames given up.

| Class | Experiments | Fast: runs | given up | Between: runs | given up | Slow: runs | given up | Spearman |
|---|---|---|---|---|---|---|---|---|
| video | F13 | 8 | 377 (318-431) | 0 | – | 4 | 256 (179-266) | -0.87, p 2.1e-04 |
| video | F14 | 2 | 367 (356-379) | 8 | 320 (282-354) | 10 | 294 (249-351) | -0.69, p 8.5e-04 |
| video | F16 | 9 | 368 (322-420) | 0 | – | 1 | 141 (141-141) | – |
| video | F17 | 29 | 382 (282-451) | 1 | 374 (374-374) | 0 | – | – |
| video | F18 | 2 | 264 (213-315) | 5 | 292 (227-327) | 3 | 265 (235-286) | -0.26, p 4.8e-01 |
| video | All | 50 | 375 (213-451) | 14 | 318 (227-374) | 18 | 272 (141-351) | -0.74, p 2.7e-15 |
| voice | F13 | 8 | 189 (154-276) | 0 | – | 0 | – | – |
| voice | F18 | 3 | 135 (127-172) | 0 | – | 7 | 66 (25-109) | -0.94, p 3.9e-05 |
| voice | All | 11 | 178 (127-276) | 0 | – | 7 | 66 (25-109) | -0.90, p 3.3e-07 |

# The rate per experiment

| Experiment | Load | Runs | Sending, median of the runs (range) | Runs with a tenth of the seconds or more under 80 Mbit/s |
|---|---|---|---|---|
| F13 | quiet | 140 | 144 (65-144) | 40 |
| F13 | bulk | 120 | 116 (43-144) | 75 |
| F13 | pibulk | 60 | 144 (72-144) | 16 |
| F14 | quiet | 60 | 78 (52-144) | 48 |
| F16 | quiet | 20 | 144 (72-144) | 1 |
| F17 | quiet | 62 | 144 (72-144) | 5 |
| F17 | bulk | 40 | 116 (72-144) | 21 |
| F17 | pibulk | 40 | 144 (72-144) | 9 |
| F18 | quiet | 50 | 72 (65-144) | 41 |
