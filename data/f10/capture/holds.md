## 1. The access point's RTS and the NAV of its Block Acks to the laptop

The Duration of the access point's Block Acks to the laptop (the NAV they set, us), by TID: how many, the median and the 10th-90th percentiles.

| Setting | TID 0 | TID 5 | TID 6 |
|---|---|---|---|
| q0-quiet | 25003: 0 (0-0) | – | – |
| ef-quiet | 44: 0 (0-0) | 28806: 2710 (2404-2797) | – |
| q0wired-quiet | – | – | – |
| efwired-quiet | 23: 0 (0-0) | – | – |

The Duration of the laptop's RTS to the access point (us: the time its TXOP reserves): how many, the median and the 10th-90th percentiles.

| Setting | Laptop's RTS |
|---|---|
| q0-quiet | 43431: 202 (159-278) |
| ef-quiet | 45364: 2978 (199-2979) |
| q0wired-quiet | 531: 156 (156-159) |
| efwired-quiet | 580: 156 (155-163) |

Per setting: the share of the access point's RTS to the devices answered with a CTS, for those inside the NAV of the access point's last Block Ack to the laptop and those outside it (in brackets: how many); first attempts (not a retry within 3 ms) and all.

| Setting | Pis, first: inside | outside | Pis, all: inside | outside | Robots, all: inside | outside |
|---|---|---|---|---|---|---|
| q0-quiet | – | 0.969 (41029) | – | 0.967 (42812) | – | 0.997 (7322) |
| ef-quiet | 0.766 (25338) | 0.971 (5249) | 0.378 (59659) | 0.866 (7712) | 1.000 (6315) | 0.998 (1787) |
| q0wired-quiet | – | 0.979 (41149) | – | 0.977 (42476) | – | 0.998 (7828) |
| efwired-quiet | – | 0.988 (45100) | – | 0.987 (46164) | – | 1.000 (4229) |

## 2. The frames the access point gave up

Per setting, device kind and TID: frames acknowledged; sequence numbers skipped (never acknowledged though later ones were) per device-minute and per 1,000 frames; of those, moved past by a BAR (median ms from the BAR to the first later frame acknowledged; negative: the BAR came first), or by nothing seen.

| Setting | Devices | TID | Acknowledged | Skipped/min | Skipped per 1,000 | Moved by a BAR | BAR, median (ms) | No BAR seen |
|---|---|---|---|---|---|---|---|---|
| q0-quiet | Pi | 0 | 144963 | 0.0 | 0.0 | 0 | nan | 0 |
| q0-quiet | robot | 0 | 36688 | 0.0 | 0.0 | 0 | nan | 0 |
| ef-quiet | Pi | 0 | 1189 | 0.0 | 0.0 | 0 | nan | 0 |
| ef-quiet | Pi | 5 | 117848 | 262.1 | 33.4 | 3941 | -1.0 | 0 |
| ef-quiet | robot | 5 | 36579 | 0.2 | 0.1 | 2 | -3.5 | 0 |
| q0wired-quiet | Pi | 0 | 145021 | 0.0 | 0.0 | 0 | nan | 0 |
| q0wired-quiet | robot | 0 | 36693 | 0.0 | 0.0 | 0 | nan | 0 |
| efwired-quiet | Pi | 0 | 1172 | 0.0 | 0.0 | 0 | nan | 0 |
| efwired-quiet | Pi | 5 | 143870 | 0.0 | 0.0 | 0 | nan | 0 |
| efwired-quiet | robot | 5 | 36580 | 0.1 | 0.0 | 1 | -1.8 | 0 |

The access point's BARs: per setting, device kind and TID, how many; the RTS to the device in the chain just before each (each within 3 ms of the next): the median and the 10th-90th percentiles, and the share of them answered; the BARs' rates (Mbit/s: count).

| Setting | Devices | TID | BARs | RTS before, median (10th-90th) | Answered | Rates |
|---|---|---|---|---|---|---|
| q0-quiet | Pi | 0 | 24 | 0 (0-0) | 1.000 | 1: 24 |
| q0-quiet | Pi | 5 | 22 | 0 (0-0) | 0.000 | 1: 22 |
| ef-quiet | Pi | 5 | 3844 | 8 (7-8) | 0.013 | 1: 3844 |
| efwired-quiet | Pi | 0 | 20 | 0 (0-2) | 1.000 | 1: 20 |

## 3. The Pis' late commands against the skipped frames

Each run's clocks aligned by the laptop's uplink of each tick: ef-quiet-r1: 1365/3600 ticks, spread 3.0 ms, drift 73 ppm; ef-quiet-r2: 1506/3600 ticks, spread 3.1 ms, drift 70 ppm; ef-quiet-r3: 1530/3600 ticks, spread 2.9 ms, drift 72 ppm; ef-quiet-r4: 1471/3600 ticks, spread 3.1 ms, drift 70 ppm; ef-quiet-r5: 1518/3600 ticks, spread 3.4 ms, drift 68 ppm.

Per setting: of the commands over 60 ms late at a Pi's receivers (and of all its commands), the share that arrived 95-125 ms after a frame the access point skipped for that Pi, against the same with the skips moved 25 ms; the share of skips followed 95-125 ms later by a late command at the Pi.

| Setting | Late commands | After a skip | Skips moved | All commands | After a skip | Skips moved | Skips followed by a late command |
|---|---|---|---|---|---|---|---|
| ef-quiet | 59110 | 0.297 | 0.069 | 144000 | 0.188 | 0.063 | 0.392 (3804) |

The late commands' arrival less every skip on their Pi in the 300 ms before it, in 2 ms bins from 80 ms (count; with the skips moved in brackets):

- ef-quiet: 80: 1208 (2611), 82: 710 (4112), 84: 486 (3238), 86: 392 (2213), 88: 372 (1266), 90: 345 (609), 92: 342 (390), 94: 370 (311), 96: 461 (213), 98: 730 (217), 100: 591 (220), 102: 285 (230), 104: 1254 (212), 106: 3670 (180), 108: 3901 (147), 110: 2664 (151), 112: 1721 (182), 114: 860 (209), 116: 470 (307), 118: 349 (394), 120: 254 (541), 122: 208 (484), 124: 201 (482), 126: 249 (432), 128: 225 (361), 130: 195 (288), 132: 157 (249), 134: 146 (311), 136: 178 (404), 138: 177 (502)

## 4. Over the air: pauses in the frames newly acknowledged

Per setting and device kind, in the TID that carried each device's commands: frames newly acknowledged per device-minute; the pauses between them over 60 ms per device-minute; their count by length (ms).

| Setting | Devices | TID | Frames/min | Pauses > 60 ms/min | 60-80 | 80-100 | 100-120 | 120-140 | 140-180 | 180-240 | 240-300 | > 300 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q0-quiet | Pi | 0 | 9637 | 0.9 | 10 | 1 | 1 | 0 | 1 | 0 | 0 | 0 |
| q0-quiet | robot | 0 | 3659 | 2.6 | 21 | 0 | 2 | 0 | 1 | 2 | 0 | 0 |
| ef-quiet | Pi | 5 | 7837 | 69.2 | 644 | 305 | 79 | 8 | 3 | 1 | 0 | 0 |
| ef-quiet | robot | 5 | 3649 | 14.6 | 132 | 12 | 0 | 1 | 1 | 0 | 0 | 0 |
| q0wired-quiet | Pi | 0 | 9644 | 0.5 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| q0wired-quiet | robot | 0 | 3660 | 1.1 | 10 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| efwired-quiet | Pi | 5 | 9565 | 0.5 | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| efwired-quiet | robot | 5 | 3648 | 1.2 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## 5. Block Ack agreements the access point tried to set up

Per setting and device, per minute of stream: the access point's ADDBA requests by TID; the device's answers by (TID, status): 0 accepted, 1 unspecified failure, 37 declined; the frames by rate (Mbit/s); and the time these frames and the ACKs that answer them took on the air, in ms per second of stream. Settings with none are left out.


## 6. CF-End frames (kept from the F10 capture on)

A CF-End ends a TXOP early and resets the NAV of every station that hears it. Per setting: CF-End and CF-End+CF-Ack frames whose BSSID (TA) is listed, per minute of stream; by that address (a non-AP station that ends its TXOP puts the BSSID there too); how many fell inside the NAV of the access point's last Block Ack to the laptop, and the median time after that Block Ack (ms); their signal (dBm, median) against the laptop's own RTS, and rates; the share of the Block Acks to the laptop with a Duration that a CF-End followed inside their NAV, and the time to the first (us, median and 10th-90th percentiles).

| Setting | Minutes | CF-End | CF-End+Ack | Per minute | By address | Inside the NAV | After the BA, median (ms) | Signal | Laptop's RTS | Rates | Block Acks followed by one | First after the BA (us) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q0-quiet | 5.0 | 0 | 0 | 0.00 | – | 0 | – | – | -29 | – | – | – |
| ef-quiet | 5.0 | 32352 | 0 | 6454.10 | ap: 32352 | 21653 | 0.1 | -27 | -29 | 6: 32352 | 0.968 of 27957 | 58 (57-331) |
| q0wired-quiet | 5.0 | 0 | 0 | 0.00 | – | 0 | – | – | -29 | – | – | – |
| efwired-quiet | 5.0 | 0 | 0 | 0.00 | – | 0 | – | – | -29 | – | – | – |

## 7. The devices' NAV, modelled

Per setting and device kind: the share of the access point's RTS answered (in brackets: how many), for first attempts and retries, when the device's NAV as modelled from the kept frames was idle in both models, idle only because a CF-End reset it (freed by a CF-End), and busy in both. CTS frames are kept without their Duration and frames the sniffer cannot decode are missing, so the model sets the NAV less than the devices may.

| Setting | Devices | Attempt | Idle in both | Freed by a CF-End | Busy in both |
|---|---|---|---|---|---|
| q0-quiet | Pi | first | 0.982 (39775) | – | 0.548 (1254) |
| q0-quiet | Pi | retry | 0.950 (1635) | – | 0.608 (148) |
| q0-quiet | robot | first | 0.997 (7218) | – | 1.000 (75) |
| q0-quiet | robot | retry | 1.000 (28) | – | 1.000 (1) |
| ef-quiet | Pi | first | 0.982 (3161) | 0.794 (24789) | 0.647 (2637) |
| ef-quiet | Pi | retry | 0.960 (1606) | 0.105 (28780) | 0.024 (6398) |
| ef-quiet | robot | first | 0.997 (1175) | 1.000 (6192) | 1.000 (728) |
| ef-quiet | robot | retry | – | 1.000 (7) | – |
| q0wired-quiet | Pi | first | 0.981 (40886) | – | 0.654 (263) |
| q0wired-quiet | Pi | retry | 0.915 (1293) | – | 0.706 (34) |
| q0wired-quiet | robot | first | 0.998 (7751) | – | 1.000 (57) |
| q0wired-quiet | robot | retry | 1.000 (20) | – | – |
| efwired-quiet | Pi | first | 0.989 (44981) | – | 0.857 (119) |
| efwired-quiet | Pi | retry | 0.962 (1036) | – | 0.571 (28) |
| efwired-quiet | robot | first | 1.000 (4203) | – | 1.000 (24) |
| efwired-quiet | robot | retry | 1.000 (2) | – | – |

The Pis' first attempts freed by a CF-End: the share answered by time since the CF-End (us; how many):

- ef-quiet: 0+: 0.990 (2484), 100+: 0.466 (3753), 200+: 0.661 (5155), 400+: 0.849 (5308), 700+: 0.927 (3667), 1000+: 0.968 (3388), 1500+: 0.943 (683), 2000+: 0.712 (351)

After a Pi left a first attempt freed by a CF-End unanswered: the Pi's next answer, and the access point's next BAR to it (each within 20 ms), against the end of the NAV that the CF-End should have cleared (model B; us, the share in each band):

- ef-quiet: 5098 first attempts unanswered
  - the next answer (4480; median 22): under -1000: 32%, -1000 to -500: 5%, -500 to -200: 1%, -200 to -100: 0%, -100 to 0: 8%, 0 to 100: 17%, 100 to 200: 6%, 200 to 500: 10%, 500 to 1000: 9%, 1000 to 2000: 5%, over 2000: 8%
  - the next BAR (3251; median -611): under -1000: 6%, -1000 to -500: 56%, -500 to -200: 20%, -200 to -100: 4%, -100 to 0: 3%, 0 to 100: 3%, 100 to 200: 2%, 200 to 500: 3%, 500 to 1000: 1%, 1000 to 2000: 1%, over 2000: 3%
