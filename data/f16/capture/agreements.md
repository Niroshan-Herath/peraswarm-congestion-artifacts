## 1. Since each device joined: the TIDs the access point asked about

| Device | Joined (s) | Accepted, in order: TID (s after joining) | Declined: TID (status; times; from-to, s after joining) |
|---|---|---|---|
| opi14 | 442 | 0 (0), 5 (23), 4 (32) | – |
| opi20 | 445 | 0 (0), 1 (1), 4 (6), 5 (20) | – |
| opi21 | 451 | 0 (0), 4 (2), 1 (3), 5 (14) | – |

## 2. Per setting: the runs in which each device had an agreement for the commands' TID

y: with an agreement (Block Acks for that TID), n: without (declined), ?: unclear; one letter per repeat, in order.

| Setting | TID | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|---|
| q0-quiet | 0 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy |
| ef-quiet | 5 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy |

The access point's BARs of the commands' TID per run and device, with an agreement / without: the mean.

| Setting | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|
| q0-quiet | 2 / – | 2 / – | 1 / – | 0 / – | 0 / – |
| ef-quiet | 405 / – | 357 / – | 264 / – | 83 / – | 6 / – |
