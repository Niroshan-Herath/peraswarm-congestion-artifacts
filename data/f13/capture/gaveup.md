## 1. The agreements that a computer's driver gave up

The driver gives one up at more than 60 timeouts in a row. Seconds since the capture began; the row and its length from the replay; the seconds from the last Block Ack to the first new request; the data frames that the computer still sent after that request; its last RTS of its own in seconds after it, and the seconds without one from then on, until it joined again or the capture ended.

| Computer | TID | At (s) | Run | Timeouts in a row | Over (s) | Since its last Block Ack (s) | Asked again | Answered | Own frames after | Last own RTS (s) | Then silent (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| opi14 | 5 | 7809 | snef-quiet-r3 | 60 | 9.1 | -0.6 | 58 | 0 | 807 | 64 | 35089 |
| opi20 | 6 | 55304 | cs1-quiet-r4 | 0 | 0.0 | 2401.6 | 1 | 1 | - | 23542 | 1 |
| opi21 | 6 | 55304 | cs1-quiet-r4 | 0 | 0.0 | 2401.7 | 1 | 1 | - | 23540 | 2 |

## 2. The longest row of timeouts in a finished run

| Setting | Computers' runs | Longest | Where | Median |
|---|---|---|---|---|
| newest-ef-quiet | 6 | 3 | opi20, r1 | 2 |
| ef-quiet | 6 | 6 | opi14, r2 | 5 |
| cs4-quiet | 30 | 17 | opi14, r4 | 5 |
| cs6-quiet | 24 | 7 | opi14, r6 | 3 |
| snef-quiet | 6 | 28 | opi14, r2 | 6.5 |
| ef-nagle-quiet | 6 | 5 | opi20, r1 | 4 |
| newest-ef-bulk | 6 | 2 | opi21, r1 | 1 |
| ef-bulk | 6 | 3 | opi14, r1 | 2 |
| cs6-bulk | 24 | 6 | opi14, r4 | 2 |
| sncs6-bulk | 24 | 9 | opi14, r8 | 1 |
| ef-pibulk | 6 | 4 | opi20, r2 | 2 |
| cs6-pibulk | 24 | 4 | opi14, r3 | 2 |
| sncs6-pibulk | 24 | 5 | opi20, r10 | 1 |

## 3. The runs with an agreement given up, by period

The place in the tick among the computers that then had an agreement; the commands at all of a computer's receivers, late over 60 ms after they were sent; the stream's last second left out.

| Run | From (s) | To (s) | Computer | Place | Receivers | Lost (%) | Mean (ms) | Median | 99th percentile | Late (%) | BARs/s | A tick's first RTS answered (%) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| none |  |  |  |  |  |  |  |  |  |  |  |  |
