# What had set a computer's modelled NAV

The access point's first attempts (RTS) at a computer while the NAV was set in both models, by the frame that had set it: how many, and the share answered.

- newest-ef-quiet: 631, 78.6% answered; after the access point's own BAR to another computer 313 (50%), 98.7% answered; the rest 58.8%. The most frequent: BAR of ap to opi14 162, 99%; BAR of ap to opi20 122, 99%; RTS of laptop to ap 119, 45%; BAR of ap to esp0 39, 92%; BAR of ap to opi21 29, 97%; CTS to laptop 28, 36%; BAR of ap to esp2 28, 96%; Block Ack of ap to laptop 22, 32%
- ef-quiet: 1,044, 83.4% answered; after the access point's own BAR to another computer 539 (52%), 99.6% answered; the rest 66.1%. The most frequent: BAR of ap to opi14 294, 100%; BAR of ap to opi20 211, 99%; RTS of laptop to ap 157, 59%; BAR of ap to esp0 95, 82%; Block Ack of ap to laptop 65, 14%; BAR of esp0 to ap 40, 98%; BAR of ap to esp2 37, 89%; BAR of ap to opi21 34, 100%
- cs1-quiet: 1,133, 75.5% answered; after the access point's own BAR to another computer 1 (0%), 100.0% answered; the rest 75.4%. The most frequent: BAR of esp0 to ap 349, 92%; RTS of laptop to ap 214, 45%; BAR of esp2 to ap 148, 91%; data or other frame of ap to esp2 88, 99%; data or other frame of laptop to ap 59, 88%; Block Ack of laptop to ap 56, 41%; data or other frame of ap to esp0 49, 96%; RTS of opi20 to ap 35, 40%
- cs4-quiet: 11,602, 35.3% answered; after the access point's own BAR to another computer 3,693 (32%), 97.7% answered; the rest 6.2%. The most frequent: data or other frame of ap to esp0 4,307, 2%; data or other frame of ap to esp2 2,544, 3%; BAR of ap to opi14 1,886, 97%; BAR of ap to opi20 1,575, 98%; RTS of laptop to ap 672, 29%; BAR of ap to opi21 232, 99%; Block Ack of ap to laptop 104, 14%; CTS to laptop 56, 16%
- cs6-quiet: 11,150, 28.0% answered; after the access point's own BAR to another computer 2,579 (23%), 98.7% answered; the rest 6.7%. The most frequent: data or other frame of ap to esp0 4,111, 1%; data or other frame of ap to esp2 3,178, 1%; BAR of ap to opi14 1,311, 99%; BAR of ap to opi20 1,022, 99%; RTS of laptop to ap 890, 33%; BAR of ap to opi21 246, 98%; BAR of ap to esp0 145, 72%; Block Ack of ap to laptop 59, 7%
- snef-quiet: 1,565, 80.6% answered; after the access point's own BAR to another computer 827 (53%), 99.6% answered; the rest 59.3%. The most frequent: BAR of ap to opi14 615, 100%; RTS of laptop to ap 270, 49%; BAR of ap to opi20 164, 99%; BAR of ap to esp0 101, 64%; BAR of esp0 to ap 75, 97%; Block Ack of ap to laptop 71, 10%; BAR of esp2 to ap 61, 93%; BAR of ap to esp2 59, 75%
- ef-nagle-quiet: 899, 71.6% answered; after the access point's own BAR to another computer 355 (39%), 98.6% answered; the rest 54.0%. The most frequent: RTS of laptop to ap 298, 58%; BAR of ap to opi14 160, 98%; BAR of ap to opi20 124, 99%; Block Ack of ap to laptop 80, 12%; BAR of ap to opi21 71, 99%; CTS to laptop 48, 38%; BAR of ap to esp0 26, 85%; BAR of esp0 to ap 21, 100%

# The computers' Block Acks that the sniffer saw

Of the access point's RTS that a computer answered, the share after which that computer's Block Ack was seen: over the runs together (the runs' range); and the share of the late commands that the driver's replay explains.

- newest-ef-quiet, 2 runs: 96.1% (95.5-97.1) of 10,302; replay 60.5%
- ef-quiet, 2 runs: 96.1% (95.3-97.1) of 16,663; replay 93.7%
- cs1-quiet, 10 runs: 99.0% (96.8-99.8) of 101,563; replay 4.9%
- cs4-quiet, 10 runs: 98.7% (96.7-99.7) of 57,266; replay 97.0%
- cs6-quiet, 8 runs: 99.4% (98.1-99.8) of 62,987; replay 97.6%
- snef-quiet, 2 runs: 97.1% (96.2-98.0) of 21,160; replay 81.6%
- ef-nagle-quiet, 2 runs: 96.8% (96.6-97.0) of 14,355; replay 94.5%

# The late commands that the replay does not explain

How many of how many, the quartiles of their delays, and the share that came 200 to 250 ms after they were sent.

- newest-ef-quiet: 1,050 of 2,658 (39.5%); 108, 216 and 226 ms; 49%
- ef-quiet: 1,119 of 17,746 (6.3%); 98, 111 and 190 ms; 8%
- cs1-quiet: 2,275 of 2,393 (95.1%); 65, 77 and 100 ms; 1%
- cs4-quiet: 4,184 of 139,636 (3.0%); 95, 129 and 199 ms; 8%
- cs6-quiet: 1,326 of 54,948 (2.4%); 82, 110 and 156 ms; 7%
- snef-quiet: 2,964 of 16,068 (18.4%); 91, 112 and 200 ms; 10%
- ef-nagle-quiet: 681 of 12,445 (5.5%); 105, 126 and 201 ms; 11%

# No command at any receiver for over a second

In 9 of the 60 runs behind the transfer: how long, and the Block Acks a second then (and in the rest of the run) from the access point to the laptop, and from the devices to the access point.

- cs6-pibulk-r8: 1.8 s; 2 (74); 140 (312)
- fq-pibulk-r2: 3.0 s; 5 (60); 111 (180)
- fq-pibulk-r3: 1.3 s; 8 (56); 132 (186)
- fq-pibulk-r8: 1.5 s; 8 (48); 144 (174)
- q0-pibulk-r10: 2.6 s; 7 (47); 90 (141)
- q0-pibulk-r2: 5.3 s; 2 (63); 122 (165)
- q0-pibulk-r3: 1.8 s; 4 (52); 133 (192)
- q0-pibulk-r7: 1.7 s; 9 (52); 140 (186)
- sn-pibulk-r6: 1.4 s; 20 (54); 143 (202)

# The download's packets at the access point

How many the access point still held when the last one had come from the laptop: the median over a setting's runs (their range), and at the rate of the five seconds before.

- cs6-bulk, 10 runs: 196 (59-378), 131 ms
- ef-bulk, 10 runs: 212 (37-511), 127 ms
- expire-bulk, 10 runs: 450 (129-895), 203 ms
- fq-bulk, 10 runs: 0 (0-42), 0 ms
- fqroot-bulk, 10 runs: 380 (282-615), 177 ms
- newest-bulk, 10 runs: 590 (0-1046), 259 ms
- newest-ef-bulk, 10 runs: 361 (137-582), 166 ms
- q0-bulk, 10 runs: 386 (0-762), 192 ms
- q1-bulk, 10 runs: 0 (0-21), 0 ms
- sfifo-bulk, 10 runs: 0 (0-5), 0 ms
- sn-bulk, 10 runs: 386 (72-526), 168 ms
- sncs6-bulk, 10 runs: 318 (58-791), 210 ms
