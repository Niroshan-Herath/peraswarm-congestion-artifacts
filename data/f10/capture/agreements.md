## 1. Since each device joined: the TIDs the access point asked about

| Device | Joined (s) | Accepted, in order: TID (s after joining) | Declined: TID (status; times; from-to, s after joining) |
|---|---|---|---|

## 2. Per setting: the runs in which each device had an agreement for the commands' TID

y: with an agreement (Block Acks for that TID), n: without (declined), ?: unclear; one letter per repeat, in order.

| Setting | TID | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|---|
| q0-quiet | 0 | yyyyy | yyyyy | yyyyy | yyyyy | yyyyy |
| ef-quiet | 5 | yyyyy | yyyyy | yyyyy | yyyyy | yyyyy |
| q0wired-quiet | 0 | yyyyy | yyyyy | yyyyy | yyyyy | yyyyy |
| efwired-quiet | 5 | yyyyy | yyyyy | yyyyy | yyyyy | yyyyy |

The access point's BARs of the commands' TID per run and device, with an agreement / without: the mean.

| Setting | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|
| q0-quiet | 1 / – | 2 / – | 2 / – | 0 / – | 0 / – |
| ef-quiet | 277 / – | 307 / – | 185 / – | 0 / – | 0 / – |
| q0wired-quiet | 1 / – | 1 / – | 1 / – | 0 / – | 0 / – |
| efwired-quiet | 1 / – | 2 / – | 1 / – | 0 / – | 0 / – |
