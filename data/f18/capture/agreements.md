## 1. Since each device joined: the TIDs the access point asked about

| Device | Joined (s) | Accepted, in order: TID (s after joining) | Declined: TID (status; times; from-to, s after joining) |
|---|---|---|---|
| opi14 | before the capture | – | 5 (37; 271; 261-4967); 7 (37; 263; 74-4768) |
| opi20 | before the capture | – | 5 (37; 376; 261-4967); 7 (37; 352; 74-4768) |
| opi21 | before the capture | – | 5 (37; 389; 261-4967); 7 (37; 349; 74-4768) |
| esp0 | before the capture | – | 4 (1; 28717; 361-5065); 5 (1; 26509; 258-4964); 6 (1; 25815; 62-5160); 7 (1; 25044; 74-4765) |
| esp2 | before the capture | – | 4 (1; 30572; 361-5065); 5 (1; 31058; 261-4964); 6 (1; 29659; 62-5160); 7 (1; 28064; 74-4765) |

## 2. Per setting: the runs in which each device had an agreement for the commands' TID

y: with an agreement (Block Acks for that TID), n: without (declined), ?: unclear; one letter per repeat, in order.

| Setting | TID | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|---|
| q0-quiet | 0 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy |
| ef-quiet | 5 | nnnnnnnnnn | nnnnnnnnnn | nnnnnnnnnn | nnnnnnnnnn | nnnnnnnnnn |
| cs4-quiet | 4 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | nnnnnnnnnn | nnnnnnnnnn |
| cs6-quiet | 6 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | nnnnnnnnnn | nnnnnnnnnn |
| cs7-quiet | 7 | nnnnnnnnnn | nnnnnnnnnn | nnnnnnnnnn | nnnnnnnnnn | nnnnnnnnnn |

The access point's BARs of the commands' TID per run and device, with an agreement / without: the mean.

| Setting | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|
| q0-quiet | 4 / – | 3 / – | 3 / – | 23 / – | 15 / – |
| ef-quiet | – / 0 | – / 0 | – / 0 | – / 0 | – / 0 |
| cs4-quiet | 323 / – | 244 / – | 120 / – | – / 0 | – / 0 |
| cs6-quiet | 109 / – | 78 / – | 36 / – | – / 0 | – / 0 |
| cs7-quiet | – / 0 | – / 0 | – / 0 | – / 0 | – / 0 |
