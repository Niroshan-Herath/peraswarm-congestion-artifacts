## 1. Since each device joined: the TIDs the access point asked about

| Device | Joined (s) | Accepted, in order: TID (s after joining) | Declined: TID (status; times; from-to, s after joining) |
|---|---|---|---|
| opi14 | 1465 | 0 (0), 4 (7), 5 (35), 1 (337) | – |
| opi20 | 1465 | 0 (0), 4 (7), 5 (37) | – |
| opi21 | 1474 | 0 (0), 4 (2), 1 (6), 5 (28) | – |
| esp0 | 1445 | 0 (0), 5 (54) | – |
| esp2 | 1445 | 0 (0), 5 (54) | – |

## 2. Per setting: the runs in which each device had an agreement for the commands' TID

y: with an agreement (Block Acks for that TID), n: without (declined), ?: unclear; one letter per repeat, in order.

| Setting | TID | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|---|
| q0-quiet | 0 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy |
| ef-quiet | 5 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy |
| psoff-quiet | 0 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy |
| efpsoff-quiet | 5 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy |
| q0wired-quiet | 0 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy |
| efwired-quiet | 5 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy |

The access point's BARs of the commands' TID per run and device, with an agreement / without: the mean.

| Setting | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|
| q0-quiet | 4 / – | 3 / – | 3 / – | 22 / – | 17 / – |
| ef-quiet | 352 / – | 265 / – | 141 / – | 112 / – | 34 / – |
| psoff-quiet | 6 / – | 4 / – | 3 / – | 35 / – | 23 / – |
| efpsoff-quiet | 340 / – | 259 / – | 140 / – | 108 / – | 34 / – |
| q0wired-quiet | 3 / – | 3 / – | 2 / – | 22 / – | 18 / – |
| efwired-quiet | 5 / – | 2 / – | 1 / – | 89 / – | 22 / – |
