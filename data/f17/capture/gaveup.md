## 1. The agreements that a computer's driver gave up

The driver gives one up at more than 60 timeouts in a row. Seconds since the capture began; the row and its length from the replay; the seconds from the last Block Ack to the first new request; the data frames that the computer still sent after that request; its last RTS of its own in seconds after it, and the seconds without one from then on, until it joined again or the capture ended.

| Computer | TID | At (s) | Run | Timeouts in a row | Over (s) | Since its last Block Ack (s) | Asked again | Answered | Own frames after | Last own RTS (s) | Then silent (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| opi14 | 5 | 1125 | snef-quiet-r1 | 57 | 13.7 | 2.9 | 198 | 0 | 795 | 83 | 5404 |
| opi14 | 5 | 7516 | snef-quiet-r2 | 58 | 19.6 | 2.4 | 107 | 0 | 787 | 127 | 26416 |
| opi20 | 5 | 7545 | snef-quiet-r2 | 57 | 24.0 | 2.4 | 95 | 0 | 790 | 88 | 26430 |

## 2. The longest row of timeouts in a finished run

| Setting | Computers' runs | Longest | Where | Median |
|---|---|---|---|---|
| newest-ef-quiet | 30 | 3 | opi20, r4 | 1 |
| ef-quiet | 30 | 21 | opi14, r3 | 6 |
| ef-r2first-quiet | 30 | 23 | opi14, r7 | 5 |
| cs4-quiet | 30 | 12 | opi14, r7 | 6 |
| snef-quiet | 6 | 58 | opi14, r2 | 56 |
| ef-bulk | 30 | 5 | opi21, r1 | 1 |
| ef-pibulk | 30 | 4 | opi20, r1 | 1 |

## 3. The runs with an agreement given up, by period

The place in the tick among the computers that then had an agreement; the commands at all of a computer's receivers, late over 60 ms after they were sent; the stream's last second left out.

| Run | From (s) | To (s) | Computer | Place | Receivers | Lost (%) | Mean (ms) | Median | 99th percentile | Late (%) | BARs/s | A tick's first RTS answered (%) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| snef-quiet-r1 | 0.0 | 35.6 | opi14 | 1 | 3 | 10.25 | 284.3 | 306.2 | 357.9 | 97.5 | 16.99 | 53.7 |
| snef-quiet-r1 | 0.0 | 35.6 | opi20 | 2 | 3 | 3.72 | 94.6 | 75.9 | 339.7 | 54.7 | 6.67 | 86.7 |
| snef-quiet-r1 | 0.0 | 35.6 | opi21 | 3 | 2 | 1.73 | 19.7 | 6.7 | 133.5 | 12.4 | 2.08 | 95.8 |
| snef-quiet-r1 | 35.6 | 59.0 | opi14 | - | 3 | 0.0 | 4.7 | 4.4 | 8.5 | 0.0 | 0.0 | - |
| snef-quiet-r1 | 35.6 | 59.0 | opi20 | 1 | 3 | 12.59 | 320.9 | 336.7 | 358.3 | 100.0 | 22.61 | 12.7 |
| snef-quiet-r1 | 35.6 | 59.0 | opi21 | 2 | 2 | 2.77 | 30.9 | 7.4 | 188.1 | 20.8 | 3.33 | 61.8 |
| snef-quiet-r2 | 0.0 | 20.6 | opi14 | 1 | 3 | 10.76 | 290.1 | 320.9 | 357.7 | 95.7 | 19.24 | 48.7 |
| snef-quiet-r2 | 0.0 | 20.6 | opi20 | 2 | 3 | 3.74 | 78.6 | 45.5 | 341.1 | 45.8 | 6.1 | 88.9 |
| snef-quiet-r2 | 0.0 | 20.6 | opi21 | 3 | 2 | 0.97 | 14.5 | 6.5 | 122.4 | 7.0 | 1.26 | 98.0 |
| snef-quiet-r2 | 20.6 | 48.7 | opi14 | - | 3 | 0.0 | 4.8 | 4.5 | 8.4 | 0.0 | 0.0 | - |
| snef-quiet-r2 | 20.6 | 48.7 | opi20 | 1 | 3 | 12.76 | 309.3 | 324.5 | 358.5 | 97.8 | 21.83 | 16.0 |
| snef-quiet-r2 | 20.6 | 48.7 | opi21 | 2 | 2 | 3.18 | 38.2 | 7.4 | 491.1 | 21.8 | 3.35 | 64.5 |
| snef-quiet-r2 | 48.7 | 59.0 | opi14 | - | 3 | 0.0 | 4.7 | 4.6 | 7.9 | 0.0 | 0.0 | - |
| snef-quiet-r2 | 48.7 | 59.0 | opi20 | - | 3 | 0.0 | 5.5 | 5.3 | 8.9 | 0.0 | 0.1 | - |
| snef-quiet-r2 | 48.7 | 59.0 | opi21 | 1 | 2 | 18.46 | 500.0 | 506.2 | 541.7 | 100.0 | 22.81 | 3.4 |
