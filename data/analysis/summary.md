# Paper 2 batch: 1382 runs

## flock: Mean command age

| Link | q0 | q1 | newest | expire | fqcodel | prio | newest-fqcodel | newest-prio | sn | sn-fqcodel | sn-prio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| base | 16 ms | 16 ms | 16 ms | 16 ms |  |  | 16 ms | 16 ms | 16 ms |  |  |
| bw1 | 404 ms | 655 ms | 27 ms | 482 ms | 63 ms | 392 ms | 26 ms | 26 ms | 16 ms | 16 ms | 16 ms |
| bw05 | 11.8 s | 12.0 s | 50 ms | 1,108 ms | 8,693 ms | 11.9 s | 50 ms | 50 ms | 1,975 ms | 162 ms | 1,971 ms |
| bulk2 | 18.8 s | 19.2 s | 8,614 ms | 7,767 ms | 19 ms | 19 ms | 16 ms | 16 ms | 1,680 ms | 17 ms | 17 ms |
| bulk10 | 788 ms | 11.3 s | 1,637 ms | 976 ms | 16 ms | 16 ms | 16 ms | 16 ms | 644 ms | 16 ms | 16 ms |
| d100 | 113 ms | 113 ms | 209 ms | 113 ms |  |  | 209 ms | 209 ms | 113 ms |  |  |
| l5 | 39 ms | 26 ms | 114 ms | 26 ms |  |  | 114 ms | 115 ms | 17 ms |  |  |

## flock: 99th percentile of the age

| Link | q0 | q1 | newest | expire | fqcodel | prio | newest-fqcodel | newest-prio | sn | sn-fqcodel | sn-prio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| base | 17 ms | 20 ms | 19 ms | 20 ms |  |  | 21 ms | 21 ms | 17 ms |  |  |
| bw1 | 800 ms | 1,239 ms | 34 ms | 631 ms | 157 ms | 759 ms | 35 ms | 35 ms | 17 ms | 17 ms | 17 ms |
| bw05 | 24.6 s | 17.2 s | 67 ms | 1,165 ms | 18.3 s | 25.7 s | 66 ms | 66 ms | 4,715 ms | 305 ms | 4,729 ms |
| bulk2 | 35.9 s | 26.0 s | 18.4 s | 23.2 s | 33 ms | 33 ms | 22 ms | 22 ms | 7,375 ms | 32 ms | 32 ms |
| bulk10 | 2,471 ms | 17.2 s | 3,708 ms | 2,041 ms | 17 ms | 17 ms | 20 ms | 20 ms | 977 ms | 17 ms | 17 ms |
| d100 | 116 ms | 117 ms | 308 ms | 117 ms |  |  | 308 ms | 308 ms | 116 ms |  |  |
| l5 | 484 ms | 240 ms | 552 ms | 240 ms |  |  | 534 ms | 557 ms | 33 ms |  |  |

## flock: Share of ticks with a command over 100 ms old

| Link | q0 | q1 | newest | expire | fqcodel | prio | newest-fqcodel | newest-prio | sn | sn-fqcodel | sn-prio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| base | 0.00 | 0.00 | 0.00 | 0.00 |  |  | 0.00 | 0.00 | 0.00 |  |  |
| bw1 | 0.88 | 0.93 | 0.00 | 0.93 | 0.11 | 0.88 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| bw05 | 1.00 | 1.00 | 0.00 | 1.00 | 0.99 | 1.00 | 0.00 | 0.00 | 0.99 | 0.77 | 0.99 |
| bulk2 | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 |
| bulk10 | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 |
| d100 | 1.00 | 1.00 | 1.00 | 1.00 |  |  | 1.00 | 1.00 | 1.00 |  |  |
| l5 | 0.06 | 0.03 | 0.43 | 0.03 |  |  | 0.43 | 0.43 | 0.00 |  |  |

## flock: Obstacle contacts

| Link | q0 | q1 | newest | expire | fqcodel | prio | newest-fqcodel | newest-prio | sn | sn-fqcodel | sn-prio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| base | 0.0 | 0.0 | 0.0 | 0.0 |  |  | 0.0 | 0.0 | 0.0 |  |  |
| bw1 | 7.7 | 14.1 | 0.0 | 11.3 | 0.0 | 7.2 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| bw05 | 41.2 | 43.6 | 0.0 | 23.3 | 49.6 | 41.7 | 0.0 | 0.0 | 24.7 | 0.2 | 25.4 |
| bulk2 | 19.3 | 11.5 | 45.1 | 4.5 | 0.0 | 0.0 | 0.0 | 0.0 | 18.6 | 0.0 | 0.0 |
| bulk10 | 14.4 | 78.9 | 12.7 | 17.4 | 0.0 | 0.0 | 0.0 | 0.0 | 15.5 | 0.0 | 0.0 |
| d100 | 0.0 | 0.0 | 0.2 | 0.0 |  |  | 1.1 | 0.2 | 0.0 |  |  |
| l5 | 0.0 | 0.0 | 0.0 | 0.0 |  |  | 0.2 | 0.0 | 0.0 |  |  |

## flock: Robot time stopped by the watchdog (s, of 600)

| Link | q0 | q1 | newest | expire | fqcodel | prio | newest-fqcodel | newest-prio | sn | sn-fqcodel | sn-prio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| base | 0 | 0 | 0 | 0 |  |  | 0 | 0 | 0 |  |  |
| bw1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| bw05 | 193 | 0 | 0 | 0 | 91 | 197 | 0 | 0 | 35 | 0 | 33 |
| bulk2 | 411 | 464 | 311 | 414 | 0 | 0 | 0 | 0 | 18 | 0 | 0 |
| bulk10 | 28 | 157 | 280 | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| d100 | 0 | 0 | 0 | 0 |  |  | 0 | 0 | 0 |  |  |
| l5 | 4 | 1 | 4 | 1 |  |  | 4 | 5 | 0 |  |  |

## walk: Mean command age

| Link | q0 | q1 | newest | expire | fqcodel | prio | newest-fqcodel | newest-prio | sn | sn-fqcodel | sn-prio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| base | 16 ms | 16 ms | 16 ms | 16 ms |  |  | 16 ms | 16 ms | 16 ms |  |  |
| bw1 | 439 ms | 653 ms | 26 ms | 485 ms | 57 ms | 430 ms | 26 ms | 26 ms | 16 ms | 16 ms | 16 ms |
| bw05 | 12.3 s | 12.1 s | 50 ms | 1,108 ms | 8,721 ms | 12.2 s | 50 ms | 51 ms | 1,959 ms | 162 ms | 1,973 ms |
| bulk2 | 16.8 s | 19.7 s | 8,751 ms | 7,437 ms | 19 ms | 19 ms | 16 ms | 16 ms | 1,675 ms | 17 ms | 17 ms |
| bulk10 | 783 ms | 11.0 s | 1,614 ms | 976 ms | 16 ms | 16 ms | 16 ms | 16 ms | 643 ms | 16 ms | 16 ms |
| d100 | 113 ms | 113 ms | 209 ms | 113 ms |  |  | 209 ms | 209 ms | 113 ms |  |  |
| l5 | 38 ms | 25 ms | 115 ms | 25 ms |  |  | 114 ms | 116 ms | 17 ms |  |  |

## walk: 99th percentile of the age

| Link | q0 | q1 | newest | expire | fqcodel | prio | newest-fqcodel | newest-prio | sn | sn-fqcodel | sn-prio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| base | 17 ms | 20 ms | 21 ms | 20 ms |  |  | 21 ms | 20 ms | 17 ms |  |  |
| bw1 | 854 ms | 1,238 ms | 35 ms | 632 ms | 156 ms | 837 ms | 35 ms | 35 ms | 17 ms | 17 ms | 17 ms |
| bw05 | 26.1 s | 17.2 s | 66 ms | 1,167 ms | 18.3 s | 26.5 s | 67 ms | 67 ms | 4,288 ms | 305 ms | 4,563 ms |
| bulk2 | 31.6 s | 26.9 s | 17.2 s | 19.4 s | 33 ms | 33 ms | 21 ms | 21 ms | 7,283 ms | 32 ms | 32 ms |
| bulk10 | 2,349 ms | 17.1 s | 3,500 ms | 2,084 ms | 17 ms | 17 ms | 19 ms | 21 ms | 991 ms | 17 ms | 17 ms |
| d100 | 116 ms | 117 ms | 308 ms | 117 ms |  |  | 308 ms | 308 ms | 116 ms |  |  |
| l5 | 466 ms | 238 ms | 567 ms | 234 ms |  |  | 553 ms | 584 ms | 33 ms |  |  |

## walk: Share of ticks with a command over 100 ms old

| Link | q0 | q1 | newest | expire | fqcodel | prio | newest-fqcodel | newest-prio | sn | sn-fqcodel | sn-prio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| base | 0.00 | 0.00 | 0.00 | 0.00 |  |  | 0.00 | 0.00 | 0.00 |  |  |
| bw1 | 0.88 | 0.93 | 0.00 | 0.93 | 0.09 | 0.88 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| bw05 | 1.00 | 1.00 | 0.00 | 1.00 | 0.99 | 1.00 | 0.00 | 0.00 | 0.99 | 0.77 | 0.99 |
| bulk2 | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 |
| bulk10 | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 |
| d100 | 1.00 | 1.00 | 1.00 | 1.00 |  |  | 1.00 | 1.00 | 1.00 |  |  |
| l5 | 0.06 | 0.03 | 0.43 | 0.03 |  |  | 0.43 | 0.43 | 0.00 |  |  |

## walk: Obstacle contacts

| Link | q0 | q1 | newest | expire | fqcodel | prio | newest-fqcodel | newest-prio | sn | sn-fqcodel | sn-prio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| base | 2.9 | 2.9 | 2.9 | 2.9 |  |  | 2.9 | 2.9 | 2.9 |  |  |
| bw1 | 13.2 | 18.9 | 2.9 | 16.4 | 8.4 | 12.9 | 3.5 | 2.8 | 2.9 | 2.9 | 2.9 |
| bw05 | 43.8 | 36.3 | 12.3 | 36.4 | 54.6 | 45.8 | 12.1 | 9.6 | 41.1 | 14.4 | 43.0 |
| bulk2 | 17.4 | 13.5 | 51.6 | 2.3 | 3.8 | 4.0 | 3.3 | 3.0 | 33.8 | 3.3 | 3.0 |
| bulk10 | 18.4 | 94.9 | 7.2 | 19.6 | 2.9 | 3.0 | 2.9 | 2.9 | 14.9 | 2.9 | 2.9 |
| d100 | 14.6 | 15.1 | 13.8 | 14.7 |  |  | 10.7 | 12.6 | 14.5 |  |  |
| l5 | 4.1 | 4.1 | 12.4 | 3.1 |  |  | 10.6 | 8.1 | 3.5 |  |  |

## walk: Robot time stopped by the watchdog (s, of 600)

| Link | q0 | q1 | newest | expire | fqcodel | prio | newest-fqcodel | newest-prio | sn | sn-fqcodel | sn-prio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| base | 0 | 0 | 0 | 0 |  |  | 0 | 0 | 0 |  |  |
| bw1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| bw05 | 214 | 0 | 0 | 0 | 88 | 206 | 0 | 0 | 30 | 0 | 32 |
| bulk2 | 406 | 446 | 321 | 421 | 0 | 0 | 0 | 0 | 18 | 0 | 0 |
| bulk10 | 27 | 158 | 277 | 35 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| d100 | 0 | 0 | 0 | 0 |  |  | 0 | 0 | 0 |  |  |
| l5 | 4 | 1 | 5 | 1 |  |  | 5 | 5 | 0 |  |  |

## Bulk throughput during the run (Mbit/s), both behaviours

| Link | q0 | q1 | newest | expire | fqcodel | prio | newest-fqcodel | newest-prio | sn | sn-fqcodel | sn-prio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| base |  |  |  |  |  |  |  |  |  |  |  |
| bw1 |  |  |  |  |  |  |  |  |  |  |  |
| bw05 |  |  |  |  |  |  |  |  |  |  |  |
| bulk2 | 1.57 | 1.81 | 1.89 | 1.82 | 0.95 | 0.91 | 0.98 | 0.91 | 1.50 | 1.31 | 1.28 |
| bulk10 | 8.77 | 8.96 | 9.49 | 9.01 | 8.64 | 8.66 | 8.62 | 8.63 | 9.01 | 8.97 | 8.99 |
| d100 |  |  |  |  |  |  |  |  |  |  |  |
| l5 |  |  |  |  |  |  |  |  |  |  |  |

## The sampler's own effect (observer)

| Behaviour | Link | Mechanism | Sampler | Runs | Mean age |
|---|---|---|---|---|---|
| walk | bw1 | q0 | off | 10 | 429 ms |
| walk | bw1 | q0 | on | 10 | 429 ms |
| walk | bulk2 | q0 | off | 10 | 18.0 s |
| walk | bulk2 | q0 | on | 10 | 21.8 s |

## Platform check: QoS 0 in F3 (its image and brokers) and in F1, same seeds

| Behaviour | Link | Runs | Mean age, F3 | Mean age, F1 |
|---|---|---|---|---|
| flock | base | 3 | 16 ms | 16 ms |
| flock | bw1 | 3 | 394 ms | 404 ms |
| flock | bw05 | 3 | 12.0 s | 11.8 s |
| flock | bulk2 | 3 | 22.7 s | 18.8 s |
| flock | bulk10 | 3 | 814 ms | 788 ms |
| flock | d100 | 3 | 113 ms | 113 ms |
| flock | l5 | 3 | 40 ms | 39 ms |
| walk | base | 3 | 16 ms | 16 ms |
| walk | bw1 | 3 | 422 ms | 439 ms |
| walk | bw05 | 3 | 12.5 s | 12.3 s |
| walk | bulk2 | 3 | 17.2 s | 16.8 s |
| walk | bulk10 | 3 | 796 ms | 783 ms |
| walk | d100 | 3 | 113 ms | 113 ms |
| walk | l5 | 3 | 35 ms | 38 ms |

