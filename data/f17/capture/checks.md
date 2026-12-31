# What had set a computer's modelled NAV

The access point's first attempts (RTS) at a computer while the NAV was set in both models, by the frame that had set it: how many, and the share answered.

- newest-ef-quiet: 3,281, 74.7% answered; after the access point's own BAR to another computer 1,992 (61%), 99.0% answered; the rest 37.1%. The most frequent: BAR of ap to opi14 1,122, 99%; BAR of ap to opi20 746, 99%; RTS of laptop to ap 640, 40%; BAR of ap to esp0 304, 20%; BAR of ap to opi21 124, 99%; Block Ack of ap to laptop 99, 26%; BAR of ap to esp2 48, 31%; CTS to laptop 40, 22%
- ef-quiet: 5,223, 81.0% answered; after the access point's own BAR to another computer 3,577 (68%), 99.7% answered; the rest 40.2%. The most frequent: BAR of ap to opi14 1,773, 100%; BAR of ap to opi20 1,492, 100%; BAR of ap to esp0 653, 19%; RTS of laptop to ap 646, 53%; BAR of ap to opi21 312, 99%; BAR of ap to esp2 65, 71%; Block Ack of ap to laptop 65, 29%; BAR of esp0 to ap 39, 77%
- ef-r2first-quiet: 4,994, 80.3% answered; after the access point's own BAR to another computer 3,498 (70%), 99.8% answered; the rest 34.6%. The most frequent: BAR of ap to opi14 1,690, 100%; BAR of ap to opi20 1,493, 100%; BAR of ap to esp2 644, 17%; RTS of laptop to ap 566, 48%; BAR of ap to opi21 315, 99%; Block Ack of ap to laptop 66, 23%; BAR of ap to esp0 64, 28%; data or other frame of laptop to ap 32, 78%
- cs4-quiet: 15,156, 28.4% answered; after the access point's own BAR to another computer 3,992 (26%), 97.8% answered; the rest 3.6%. The most frequent: data or other frame of ap to esp2 5,289, 1%; data or other frame of ap to esp0 4,895, 1%; BAR of ap to opi14 2,024, 97%; BAR of ap to opi20 1,677, 99%; RTS of laptop to ap 736, 29%; BAR of ap to opi21 291, 100%; Block Ack of ap to laptop 59, 8%; data or other frame of laptop to ap 45, 51%
- snef-quiet: 1,890, 81.6% answered; after the access point's own BAR to another computer 1,515 (80%), 95.0% answered; the rest 27.5%. The most frequent: BAR of ap to opi20 703, 91%; BAR of ap to opi14 664, 100%; RTS of laptop to ap 162, 30%; BAR of ap to opi21 148, 91%; BAR of ap to esp0 130, 17%; BAR of ap to esp2 30, 0%; data or other frame of opi21 to ap 12, 75%; data or other frame of laptop to ap 11, 73%

# The computers' Block Acks that the sniffer saw

Of the access point's RTS that a computer answered, the share after which that computer's Block Ack was seen: over the runs together (the runs' range); and the share of the late commands that the driver's replay explains.

- newest-ef-quiet, 10 runs: 99.3% (97.4-99.8) of 35,609; replay 76.1%
- ef-quiet, 10 runs: 98.9% (96.0-99.6) of 51,780; replay 97.2%
- ef-r2first-quiet, 10 runs: 99.3% (98.4-99.6) of 48,861; replay 98.0%
- cs4-quiet, 10 runs: 99.5% (99.3-99.7) of 54,518; replay 98.1%
- snef-quiet, 2 runs: 99.5% (99.5-99.5) of 14,972; replay 98.9%

# The late commands that the replay does not explain

How many of how many, the quartiles of their delays, and the share that came 200 to 250 ms after they were sent.

- newest-ef-quiet: 3,945 of 16,501 (23.9%); 215, 218 and 224 ms; 93%
- ef-quiet: 4,197 of 148,066 (2.8%); 91, 132 and 206 ms; 9%
- ef-r2first-quiet: 3,099 of 153,019 (2.0%); 92, 136 and 219 ms; 10%
- cs4-quiet: 2,712 of 142,766 (1.9%); 93, 139 and 216 ms; 10%
- snef-quiet: 267 of 25,045 (1.1%); 114, 217 and 426 ms; 7%

# No command at any receiver for over a second

In 3 of the 40 runs behind the transfer: how long, and the Block Acks a second then (and in the rest of the run) from the access point to the laptop, and from the devices to the access point.

- cs6-pibulk-r2: 1.2 s; 9 (72); 73 (77)
- ef-pibulk-r10: 1.2 s; 20 (77); 172 (354)
- q0-pibulk-r9: 1.3 s; 11 (56); 134 (180)

# The download's packets at the access point

How many the access point still held when the last one had come from the laptop: the median over a setting's runs (their range), and at the rate of the five seconds before.

- cs6-bulk, 10 runs: 240 (95-685), 130 ms
- ef-bulk, 10 runs: 350 (176-1020), 168 ms
- q0-bulk, 10 runs: 492 (124-580), 209 ms
- sncs6-bulk, 10 runs: 394 (56-536), 179 ms
