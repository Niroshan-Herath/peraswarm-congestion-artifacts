## 1. The agreements that a computer's driver gave up

The driver gives one up at more than 60 timeouts in a row. Seconds since the capture began; the row and its length from the replay; the seconds from the last Block Ack to the first new request; the data frames that the computer still sent after that request; its last RTS of its own in seconds after it, and the seconds without one from then on, until it joined again or the capture ended.

| Computer | TID | At (s) | Run | Timeouts in a row | Over (s) | Since its last Block Ack (s) | Asked again | Answered | Own frames after | Last own RTS (s) | Then silent (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| none |  |  |  |  |  |  |  |  |  |  |  |

## 2. The longest row of timeouts in a finished run

| Setting | Computers' runs | Longest | Where | Median |
|---|---|---|---|---|
| cs4-quiet | 30 | 12 | opi20, r3 | 5 |
| cs6-quiet | 30 | 4 | opi20, r6 | 2 |

## 3. The runs with an agreement given up, by period

The place in the tick among the computers that then had an agreement; the commands at all of a computer's receivers, late over 60 ms after they were sent; the stream's last second left out.

| Run | From (s) | To (s) | Computer | Place | Receivers | Lost (%) | Mean (ms) | Median | 99th percentile | Late (%) | BARs/s | A tick's first RTS answered (%) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| none |  |  |  |  |  |  |  |  |  |  |  |  |
