## 1. Since each device joined: the TIDs the access point asked about

| Device | Joined (s) | Accepted, in order: TID (s after joining) | Declined: TID (status; times; from-to, s after joining) |
|---|---|---|---|
| opi14 | before the capture | – | 6 (37; 82; 444-1172) |
| opi14 | 6613 | 0 (0), 1 (7), 4 (8), 5 (52) | 6 (37; 89; 247-1630) |
| opi14 | 34061 | 0 (0), 1 (16), 4 (16), 5 (17) | 6 (37; 1205; 193-13372) |
| opi20 | before the capture | 1 (62) | 6 (37; 311; 444-8250) |
| opi20 | 34064 | 0 (0), 4 (2), 1 (3), 5 (14) | 6 (37; 1666; 192-13369) |
| opi21 | before the capture | – | 6 (37; 357; 444-8428) |
| opi21 | 34075 | 0 (0), 4 (2), 1 (4), 5 (5) | 6 (37; 1550; 179-13359) |
| esp0 | before the capture | – | 4 (1; 34622; 1749-47114); 6 (1; 95547; 444-47433) |
| esp2 | before the capture | – | 4 (1; 39176; 1749-47114); 6 (1; 126635; 443-47433) |

## 2. Per setting: the runs in which each device had an agreement for the commands' TID

y: with an agreement (Block Acks for that TID), n: without (declined), ?: unclear; one letter per repeat, in order.

| Setting | TID | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|---|
| q0-quiet | 0 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy |
| newest-ef-quiet | 5 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy |
| ef-quiet | 5 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy |
| ef-r2first-quiet | 5 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy |
| cs4-quiet | 4 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | nnnnnnnnnn | nnnnnnnnnn |
| cs6-quiet | 6 | nnnnnnnnnn | nnnnnnnnnn | nnnnnnnnnn | nnnnnnnnnn | nnnnnnnnnn |
| snef-quiet | 5 | yy | yy | yy | yy | yy |
| q0-bulk | 0 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy |
| ef-bulk | 5 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy |
| cs6-bulk | 6 | nnnnnnnnnn | nnnnnnnnnn | nnnnnnnnnn | nnnnnnnnnn | nnnnnnnnnn |
| sncs6-bulk | 6 | nnnnnnnnnn | nnnnnnnnnn | nnnnnnnnnn | nnnnnnnnnn | nnnnnnnnnn |
| q0-pibulk | 0 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyy? | yyyyyyyyyy |
| ef-pibulk | 5 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy |
| cs6-pibulk | 6 | nnnnnnnnnn | nnnnnnnnnn | nnnnnnnnnn | nnnnnnnnnn | nnnnnnnnnn |
| sncs6-pibulk | 6 | nnnnnnnnnn | nnnnnnnnnn | nnnnnnnnnn | nnnnnnnnnn | nnnnnnnnnn |

The access point's BARs of the commands' TID per run and device, with an agreement / without: the mean.

| Setting | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|
| q0-quiet | 1 / – | 2 / – | 2 / – | 1 / – | 1 / – |
| newest-ef-quiet | 285 / – | 270 / – | 155 / – | 38 / – | 7 / – |
| ef-quiet | 444 / – | 395 / – | 250 / – | 97 / – | 8 / – |
| ef-r2first-quiet | 449 / – | 408 / – | 274 / – | 8 / – | 92 / – |
| cs4-quiet | 439 / – | 387 / – | 227 / – | – / 0 | – / 0 |
| cs6-quiet | – / 0 | – / 0 | – / 0 | – / 0 | – / 0 |
| snef-quiet | 500 / – | 766 / – | 268 / – | 172 / – | 38 / – |
| q0-bulk | 7 / – | 11 / – | 3 / – | 0 / – | 0 / – |
| ef-bulk | 39 / – | 10 / – | 5 / – | 5 / – | 3 / – |
| cs6-bulk | – / 0 | – / 0 | – / 0 | – / 0 | – / 0 |
| sncs6-bulk | – / 0 | – / 0 | – / 0 | – / 0 | – / 0 |
| q0-pibulk | 27 / – | 0 / – | 4 / – | 0 / – | 0 / – |
| ef-pibulk | 30 / – | 9 / – | 10 / – | 4 / – | 3 / – |
| cs6-pibulk | – / 0 | – / 0 | – / 0 | – / 0 | – / 0 |
| sncs6-pibulk | – / 0 | – / 0 | – / 0 | – / 0 | – / 0 |
