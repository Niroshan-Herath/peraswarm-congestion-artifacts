40 runs; 80 of 80 robot-runs analysed (console captures of robots ['0', '2'])

Age: of the sensing message the robot acts on, every millisecond from 1 s after the start to the stop.
First use: a message's age when the robot first acted on it (its delay, plus the wait for a 50 ms tick).
Used: the share of the messages sent that the robot acted on. Loop: the longest silence of its USB console.

| Load | Setting | Robot | Runs | Age, mean (ms) | 99th pct. (ms) | Max (ms) | Over 100 ms | Over 1 s | First use, mean (ms) | Used | Loop silence, max (ms) | Dropped ticks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| quiet | q0 | 0 | 10 | 73 (64–96) | 233 | 899 | 0.205 | 0.000 | 19 | 0.985 | 62 | 0 |
| quiet | q0 | 2 | 10 | 73 (64–95) | 212 | 894 | 0.208 | 0.000 | 20 | 0.993 | 58 | 0 |
| quiet | ef | 0 | 10 | 67 (64–80) | 198 | 934 | 0.156 | 0.000 | 15 | 0.993 | 60 | 0 |
| quiet | ef | 2 | 10 | 66 (63–71) | 148 | 610 | 0.148 | 0.000 | 15 | 0.996 | 47 | 0 |
| bulk | q0 | 0 | 10 | 478 (413–721) | 1588 | 4375 | 0.999 | 0.051 | 356 | 0.849 | 1699 | 64 |
| bulk | q0 | 2 | 10 | 482 (414–560) | 1605 | 3202 | 0.999 | 0.057 | 357 | 0.834 | 1262 | 33 |
| bulk | ef | 0 | 10 | 95 (86–104) | 285 | 1059 | 0.415 | 0.000 | 41 | 0.988 | 58 | 0 |
| bulk | ef | 2 | 10 | 95 (86–110) | 299 | 1347 | 0.414 | 0.001 | 41 | 0.988 | 56 | 0 |

EF less QoS 0, paired by repeat: mean difference [95% t-interval]

| Load | Robot | Pairs | Age, mean (ms) | 99th pct. (ms) | Over 100 ms |
|---|---|---|---|---|---|
| quiet | 0 | 10 | -6 [-15, +3] | -35 [-153, +83] | -0.049 [-0.124, +0.026] |
| quiet | 2 | 10 | -7 [-16, +2] | -64 [-160, +33] | -0.060 [-0.141, +0.022] |
| bulk | 0 | 10 | -383 [-447, -320] | -1304 [-1826, -781] | -0.584 [-0.620, -0.548] |
| bulk | 2 | 10 | -387 [-418, -357] | -1306 [-1606, -1006] | -0.585 [-0.619, -0.550] |

Timing checks: the clock readings around each log line were 58.1 ms apart at most (99th percentile per run); the fastest clock echo took 7.3–10.0 ms; the earliest first use came 4.8 ms after its message was sent; the capture paused 2 times; restarts: 0.
On the quiet network, robot 0's first uses timed on its console less the same timed from its MQTT log messages (envelope spread 0.8–3.3 ms): mean -0.9 ms over 20 runs (from -2.1 to +1.2).
On the quiet network, robot 2's first uses timed on its console less the same timed from its MQTT log messages (envelope spread 0.7–2.4 ms): mean -1.3 ms over 20 runs (from -2.7 to +0.3).
