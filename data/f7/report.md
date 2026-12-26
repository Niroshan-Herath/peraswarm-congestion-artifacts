20 runs; 40 of 40 robot-runs analysed (console captures of robots ['0', '2'])

Age: of the sensing message the robot acts on, every millisecond from 1 s after the start to the stop.
First use: a message's age when the robot first acted on it (its delay, plus the wait for a 50 ms tick).
Used: the share of the messages sent that the robot acted on. Loop: the longest silence of its USB console.

| Load | Setting | Robot | Runs | Age, mean (ms) | 99th pct. (ms) | Max (ms) | Over 100 ms | Over 1 s | First use, mean (ms) | Used | Loop silence, max (ms) | Dropped ticks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| quiet | q0 | 0 | 5 | 65 (62–72) | 135 | 413 | 0.149 | 0.000 | 15 | 0.997 | 49 | 0 |
| quiet | q0 | 2 | 5 | 90 (88–93) | 168 | 503 | 0.394 | 0.000 | 39 | 0.996 | 50 | 0 |
| quiet | ef | 0 | 5 | 64 (62–66) | 124 | 417 | 0.135 | 0.000 | 14 | 0.999 | 46 | 0 |
| quiet | ef | 2 | 5 | 90 (87–96) | 191 | 678 | 0.389 | 0.000 | 39 | 0.996 | 44 | 0 |
| bulk | q0 | 0 | 5 | 317 (203–512) | 1312 | 3585 | 0.965 | 0.022 | 218 | 0.909 | 2674 | 66 |
| bulk | q0 | 2 | 5 | 285 (222–332) | 716 | 1255 | 0.975 | 0.003 | 220 | 0.903 | 63 | 0 |
| bulk | ef | 0 | 5 | 128 (81–264) | 900 | 3232 | 0.357 | 0.020 | 39 | 0.968 | 2485 | 96 |
| bulk | ef | 2 | 5 | 100 (95–105) | 307 | 931 | 0.464 | 0.000 | 46 | 0.974 | 63 | 0 |

EF less QoS 0, paired by repeat: mean difference [95% t-interval]

| Load | Robot | Pairs | Age, mean (ms) | 99th pct. (ms) | Over 100 ms |
|---|---|---|---|---|---|
| quiet | 0 | 5 | -1 [-5, +2] | -10 [-51, +30] | -0.014 [-0.043, +0.016] |
| quiet | 2 | 5 | -0 [-5, +5] | +22 [-66, +111] | -0.005 [-0.033, +0.023] |
| bulk | 0 | 5 | -189 [-377, -1] | -412 [-2704, +1880] | -0.608 [-0.686, -0.529] |
| bulk | 2 | 5 | -185 [-244, -125] | -409 [-866, +49] | -0.510 [-0.533, -0.487] |

Timing checks: the clock readings around each log line were 56.5 ms apart at most (99th percentile per run); the fastest clock echo took 7.9–15.9 ms; the earliest first use came -0.5 ms after its message was sent; the capture paused 73 times; restarts: 0.
On the quiet network, robot 0's first uses timed on its console less the same timed from its MQTT log messages (envelope spread 1.1–2.1 ms): mean -1.9 ms over 10 runs (from -3.6 to +0.3).
On the quiet network, robot 2's first uses timed on its console less the same timed from its MQTT log messages (envelope spread 0.4–1.7 ms): mean -1.7 ms over 10 runs (from -2.5 to -0.9).
