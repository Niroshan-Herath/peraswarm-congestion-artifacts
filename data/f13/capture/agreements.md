## 1. Since each device joined: the TIDs the access point asked about

| Device | Joined (s) | Accepted, in order: TID (s after joining) | Declined: TID (status; times; from-to, s after joining) |
|---|---|---|---|
| opi14 | before the capture | – | 6 (37; 312; 476-7321) |
| opi14 | 42972 | 0 (0) | – |
| opi14 | 45023 | 0 (0), 1 (7), 4 (7), 6 (1906) | 5 (37; 220; 2004-6934) |
| opi14 | 54749 | 0 (0), 4 (1), 1 (4), 6 (556) | 5 (37; 1129; 1358-23975) |
| opi20 | before the capture | – | 6 (37; 345; 476-8522) |
| opi20 | 42976 | 0 (0) | – |
| opi20 | 43721 | 0 (0), 1 (1), 4 (4), 6 (3208) | 5 (37; 2791; 3307-35003) |
| opi21 | before the capture | – | 6 (37; 456; 476-8522) |
| opi21 | 42979 | 0 (0), 4 (2) | – |
| opi21 | 43721 | 0 (0), 4 (1), 1 (2), 6 (3208) | 5 (37; 2243; 3307-35003) |
| esp0 | before the capture | – | 1 (1; 5758; 1280-8509); 4 (1; 4465; 3275-5162); 6 (1; 16520; 472-8296) |
| esp0 | 42945 | 0 (0) | – |
| esp0 | 43702 | 0 (0) | – |
| esp0 | 44762 | 0 (0) | – |
| esp0 | 45554 | 0 (0) | – |
| esp0 | 46405 | 0 (0) | – |
| esp0 | 46422 | 0 (0), 6 (507) | 1 (1; 7760; 1250-4015); 4 (1; 7057; 2842-4313); 5 (1; 24951; 605-5533) |
| esp0 | 54647 | 0 (0) | – |
| esp0 | 54826 | 0 (0), 1 (385) | 4 (1; 25054; 678-23579); 5 (1; 121306; 1282-23898); 6 (1; 73811; 478-22634) |
| esp2 | before the capture | – | 1 (1; 5934; 1283-8509); 4 (1; 5655; 3275-5162); 6 (1; 20560; 472-8296) |
| esp2 | 42945 | 0 (0) | – |
| esp2 | 43702 | 0 (0) | – |
| esp2 | 44762 | 0 (0) | – |
| esp2 | 45283 | 0 (0) | – |
| esp2 | 46422 | 0 (0), 6 (507) | 1 (1; 7651; 1250-4016); 4 (1; 7798; 2842-4313); 5 (1; 25103; 606-5106) |
| esp2 | 51834 | 0 (0), 6 (2) | 5 (1; 3749; 29-120) |
| esp2 | 52001 | 0 (0), 6 (2) | – |
| esp2 | 52333 | 0 (1), 6 (1) | – |
| esp2 | 52552 | 6 (0), 0 (0) | – |
| esp2 | 54647 | 0 (0) | – |
| esp2 | 54826 | 0 (0), 1 (385) | 4 (1; 26869; 679-23579); 5 (1; 134882; 1282-23898); 6 (1; 89316; 479-22635) |

## 2. Per setting: the runs in which each device had an agreement for the commands' TID

y: with an agreement (Block Acks for that TID), n: without (declined), ?: unclear; one letter per repeat, in order.

| Setting | TID | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|---|
| q0-quiet | 0 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy |
| q1-quiet | 0 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy |
| newest-quiet | 0 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy |
| expire-quiet | 0 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy |
| newest-ef-quiet | 5 | yynnnnnnnn | yynnnnnnnn | yynnnnnnnn | yynnnnnnnn | yynnnnnnnn |
| ef-quiet | 5 | yynnnnnnnn | yynnnnnnnn | yynnnnnnnn | yynnnnnnnn | yynnnnnnnn |
| cs1-quiet | 1 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | nnnyyyyyyy | nnnyyyyyyy |
| cs4-quiet | 4 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | nnnnnnnnnn | nnnnnnnnnn |
| cs6-quiet | 6 | nnyyyyyyyy | nnyyyyyyyy | nnyyyyyyyy | nnynnnnnnn | nnynnnnnnn |
| sn-quiet | 0 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy |
| snef-quiet | 5 | yynnnnnnnn | yynnnnnnnn | yynnnnnnnn | yynnnnnnnn | yynnnnnnnn |
| q0-nagle-quiet | 0 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy |
| ef-nagle-quiet | 5 | yynnnnnnnn | yynnnnnnnn | yynnnnnnnn | yynnnnnnnn | yynnnnnnnn |
| fq-quiet | 0 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy |
| q0-bulk | 0 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy |
| q1-bulk | 0 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy |
| newest-bulk | 0 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy |
| expire-bulk | 0 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy |
| newest-ef-bulk | 5 | yynnnnnnnn | yynnnnnnnn | yynnnnnnnn | yynnnnnnnn | yynnnnnnnn |
| ef-bulk | 5 | yynnnnnnnn | yynnnnnnnn | yynnnnnnnn | yynnnnnnnn | yynnnnnnnn |
| cs6-bulk | 6 | nnyyyyyyyy | nnyyyyyyyy | nnyyyyyyyy | nnynnnnnnn | nnynnnnnnn |
| sn-bulk | 0 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy |
| sncs6-bulk | 6 | nnyyyyyyyy | nnyyyyyyyy | nnyyyyyyyy | nnynnnnnnn | nnynnnnnnn |
| fqroot-bulk | 0 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy |
| sfifo-bulk | 0 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy |
| fq-bulk | 0 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy |
| q0-pibulk | 0 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy |
| ef-pibulk | 5 | yynnnnnnnn | yynnnnnnnn | yynnnnnnnn | yynnnnnnnn | yynnnnnnnn |
| cs6-pibulk | 6 | nnyyyyyyyy | nnyyyyyyyy | nnyyyyyyyy | nnynnnnnnn | nnynnnnnnn |
| sn-pibulk | 0 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy |
| sncs6-pibulk | 6 | nnyyyyyyyy | nnyyyyyyyy | nnyyyyyyyy | nnynnnnnnn | nnynnnnnnn |
| fq-pibulk | 0 | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy | yyyyyyyyyy |

The access point's BARs of the commands' TID per run and device, with an agreement / without: the mean.

| Setting | opi14 | opi20 | opi21 | esp0 | esp2 |
|---|---|---|---|---|---|
| q0-quiet | 2 / – | 2 / – | 2 / – | 1 / – | 2 / – |
| q1-quiet | 2 / – | 2 / – | 2 / – | 3 / – | 2 / – |
| newest-quiet | 3 / – | 3 / – | 3 / – | 2 / – | 3 / – |
| expire-quiet | 2 / – | 2 / – | 2 / – | 3 / – | 1 / – |
| newest-ef-quiet | 223 / 0 | 238 / 0 | 132 / 0 | 25 / 0 | 24 / 0 |
| ef-quiet | 296 / 0 | 239 / 0 | 118 / 0 | 66 / 0 | 19 / 0 |
| cs1-quiet | 1 / – | 1 / – | 2 / – | 0 / 0 | 0 / 0 |
| cs4-quiet | 427 / – | 378 / – | 218 / – | – / 0 | – / 0 |
| cs6-quiet | 243 / 0 | 221 / 0 | 104 / 0 | 190 / 0 | 22 / 0 |
| sn-quiet | 2 / – | 2 / – | 2 / – | 5 / – | 1 / – |
| snef-quiet | 445 / 0 | 143 / 0 | 62 / 0 | 62 / 0 | 24 / 0 |
| q0-nagle-quiet | 1 / – | 2 / – | 3 / – | 1 / – | 1 / – |
| ef-nagle-quiet | 159 / 0 | 160 / 0 | 110 / 0 | 14 / 0 | 4 / 0 |
| fq-quiet | 2 / – | 2 / – | 1 / – | 4 / – | 3 / – |
| q0-bulk | 5 / – | 14 / – | 2 / – | 0 / – | 0 / – |
| q1-bulk | 28 / – | 35 / – | 1 / – | 0 / – | 0 / – |
| newest-bulk | 54 / – | 59 / – | 2 / – | 0 / – | 0 / – |
| expire-bulk | 9 / – | 18 / – | 1 / – | 0 / – | 0 / – |
| newest-ef-bulk | 10 / 0 | 11 / 0 | 7 / 0 | 5 / 0 | 3 / 0 |
| ef-bulk | 30 / 0 | 13 / 0 | 6 / 0 | 12 / 0 | 6 / 0 |
| cs6-bulk | 60 / 0 | 26 / 0 | 7 / 0 | 1 / 0 | 1 / 0 |
| sn-bulk | 4 / – | 9 / – | 4 / – | 0 / – | 0 / – |
| sncs6-bulk | 80 / 0 | 18 / 0 | 6 / 0 | 0 / 0 | 0 / 0 |
| fqroot-bulk | 8 / – | 14 / – | 1 / – | 0 / – | 0 / – |
| sfifo-bulk | 2 / – | 3 / – | 2 / – | 0 / – | 0 / – |
| fq-bulk | 2 / – | 2 / – | 1 / – | 0 / – | 0 / – |
| q0-pibulk | 17 / – | 0 / – | 2 / – | 0 / – | 0 / – |
| ef-pibulk | 49 / 0 | 32 / 0 | 25 / 0 | 20 / 0 | 18 / 0 |
| cs6-pibulk | 35 / 0 | 8 / 0 | 20 / 0 | 0 / 0 | 1 / 0 |
| sn-pibulk | 10 / – | 0 / – | 24 / – | 0 / – | 0 / – |
| sncs6-pibulk | 38 / 0 | 7 / 0 | 9 / 0 | 0 / 0 | 0 / 0 |
| fq-pibulk | 18 / – | 0 / – | 2 / – | 0 / – | 0 / – |
