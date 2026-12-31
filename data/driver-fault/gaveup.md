## 1. The agreements that a computer's driver gave up

The driver gives one up at more than 60 timeouts in a row. Seconds since the capture began; the row and its length from the replay; the seconds from the last Block Ack to the first new request; the data frames that the computer still sent after that request; its last RTS of its own in seconds after it, and the seconds without one from then on, until it joined again or the capture ended.

| Computer | TID | At (s) | Run | Timeouts in a row | Over (s) | Since its last Block Ack (s) | Asked again | Answered | Own frames after | Last own RTS (s) | Then silent (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| opi14 | 5 | 113 | snef-quiet-r1 | 60 | 10.6 | 3.0 | 28 | 0 | 711 | 371 | 2 |

## 2. The longest row of timeouts in a finished run

| Setting | Computers' runs | Longest | Where | Median |
|---|---|---|---|---|
| snef-quiet | 3 | 60 | opi14, r1 | 59 |

## 3. The runs with an agreement given up, by period

The place in the tick among the computers that then had an agreement; the commands at all of a computer's receivers, late over 60 ms after they were sent; the stream's last second left out.

| Run | From (s) | To (s) | Computer | Place | Receivers | Lost (%) | Mean (ms) | Median | 99th percentile | Late (%) | BARs/s | A tick's first RTS answered (%) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| snef-quiet-r1 | 0.0 | 17.8 | opi14 | 1 | 3 | 8.48 | 230.4 | 247.7 | 356.4 | 92.7 | 12.92 | 62.5 |
| snef-quiet-r1 | 0.0 | 17.8 | opi20 | 2 | 3 | 1.28 | 23.7 | 5.8 | 186.8 | 15.3 | 2.3 | 93.0 |
| snef-quiet-r1 | 0.0 | 17.8 | opi21 | 3 | 2 | 0.61 | 9.8 | 5.3 | 94.0 | 4.0 | 0.73 | 96.8 |
| snef-quiet-r1 | 17.8 | 59.0 | opi14 | - | 3 | 0.03 | 4.9 | 4.1 | 9.1 | 0.4 | 0.0 | - |
| snef-quiet-r1 | 17.8 | 59.0 | opi20 | 1 | 3 | 6.25 | 212.3 | 232.6 | 356.6 | 88.6 | 11.22 | 18.9 |
| snef-quiet-r1 | 17.8 | 59.0 | opi21 | 2 | 2 | 1.03 | 13.3 | 5.5 | 112.5 | 7.0 | 1.24 | 74.1 |
