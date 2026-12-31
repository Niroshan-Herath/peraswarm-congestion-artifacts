## 1. Since each device joined: the TIDs the access point asked about

| Device | Joined (s) | Accepted, in order: TID (s after joining) | Declined: TID (status; times; from-to, s after joining) |
|---|---|---|---|
| opi14 | before the capture | – | 6 (37; 1094; 161-7959) |
| opi20 | before the capture | – | 6 (37; 706; 161-7960) |
| opi21 | before the capture | – | 6 (37; 1088; 161-7959) |
| esp0 | before the capture | – | 6 (1; 38104; 219-7951) |
| esp2 | before the capture | – | 6 (1; 45897; 219-7951) |

## 2. Per setting: the runs in which each device had an agreement for the commands' TID

y: with an agreement (Block Acks for that TID), n: without (declined), ?: unclear; one letter per repeat, in order.

| Setting | TID | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|---|
| q0-quiet | 0 | yyyyy | yyyyy | yyyyy | yyyyy | yyyyy |
| ef-quiet | 5 | yyyyy | yyyyy | yyyyy | yyyyy | yyyyy |
| sn-quiet | 0 | yyyyy | yyyyy | yyyyy | yyyyy | yyyyy |
| snef-quiet | 5 | yyyyy | yyyyy | yyyyy | yyyyy | yyyyy |
| q0-bulk | 0 | yyyyy | yyyyy | yyyyy | yyyyy | yyyyy |
| ef-bulk | 5 | yyyyy | yyyyy | yyyyy | yyyyy | yyyyy |
| cs6-bulk | 6 | nnnnn | nnnnn | nnnnn | nnnnn | nnnnn |
| sn-bulk | 0 | yyyyy | yyyyy | yyyyy | yyyyy | yyyyy |
| sncs6-bulk | 6 | nnnnn | nnnnn | nnnnn | nnnnn | nnnnn |
| q0-pibulk | 0 | yyyyy | yyyyy | yyyyy | yyyyy | yyyyy |
| ef-pibulk | 5 | yyyyy | yyyyy | yyyyy | yyyyy | yyyyy |
| cs6-pibulk | 6 | nnnnn | nnnnn | nnnnn | nnnnn | nnnnn |
| sn-pibulk | 0 | yyyyy | yyyyy | yyyyy | yyyyy | yyyyy |
| sncs6-pibulk | 6 | nnnnn | nnnnn | nnnnn | nnnnn | nnnnn |

The access point's BARs of the commands' TID per run and device, with an agreement / without: the mean.

| Setting | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|
| q0-quiet | 1 / – | 1 / – | 1 / – | 0 / – | 0 / – |
| ef-quiet | 282 / – | 229 / – | 152 / – | 1 / – | 1 / – |
| sn-quiet | 2 / – | 1 / – | 2 / – | 0 / – | 0 / – |
| snef-quiet | 277 / – | 146 / – | 104 / – | 1 / – | 2 / – |
| q0-bulk | 8 / – | 9 / – | 1 / – | 0 / – | 0 / – |
| ef-bulk | 18 / – | 13 / – | 5 / – | 0 / – | 0 / – |
| cs6-bulk | – / 0 | – / 0 | – / 0 | – / 0 | – / 0 |
| sn-bulk | 6 / – | 6 / – | 2 / – | 0 / – | 0 / – |
| sncs6-bulk | – / 0 | – / 0 | – / 0 | – / 0 | – / 0 |
| q0-pibulk | 10 / – | 0 / – | 3 / – | 0 / – | 0 / – |
| ef-pibulk | 25 / – | 12 / – | 12 / – | 0 / – | 0 / – |
| cs6-pibulk | – / 0 | – / 0 | – / 0 | – / 0 | – / 0 |
| sn-pibulk | 8 / – | 1 / – | 5 / – | 0 / – | 0 / – |
| sncs6-pibulk | – / 0 | – / 0 | – / 0 | – / 0 | – / 0 |
