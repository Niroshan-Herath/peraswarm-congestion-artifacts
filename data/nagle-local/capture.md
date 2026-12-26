# The sender's segments on the laptop alone (nagle_local.sh's capture, tcpana.py)

## Nagle's algorithm on (cap-q0.txt)

```
publisher port 46109: 751 data segments, 379 segments from the broker (1 with data)
segment payload: median 91 B, max 1448; per second 67
time to the broker's ACK of a data segment (ms): p10 0.14 p50 0.61 p90 33.52 max 42.76
data segments sent within 0.2 ms of a broker ACK: 373 of 751
broker ACKs more than 1 ms after the publisher's last data segment: 1, after 42.76-42.76 ms (median 42.76)
first 40 events after 3 s (ms, dir, len, seq/ack):
   3000.185 mq->pub len    0 ack 98487
   3000.220 pub->mq len   19 seq 98487
   3032.854 pub->mq len 1448 seq 98506
   3033.027 mq->pub len    0 ack 99954
   3033.049 pub->mq len   19 seq 99954
   3049.615 pub->mq len 1448 seq 99973
   3049.770 mq->pub len    0 ack 1421
   3049.790 pub->mq len   21 seq 1421
   3083.409 pub->mq len 1448 seq 1442
   3083.618 mq->pub len    0 ack 2890
   3083.649 pub->mq len   17 seq 2890
   3098.515 pub->mq len 1448 seq 2907
   3098.634 mq->pub len    0 ack 4355
   3098.653 pub->mq len   21 seq 4355
   3133.409 pub->mq len 1448 seq 4376
   3133.637 mq->pub len    0 ack 5824
   3133.733 pub->mq len   19 seq 5824
   3166.789 pub->mq len 1448 seq 5843
   3166.949 mq->pub len    0 ack 7291
   3166.980 pub->mq len   19 seq 7291
   3182.879 pub->mq len 1448 seq 7310
   3183.067 mq->pub len    0 ack 8758
   3183.091 pub->mq len   20 seq 8758
   3216.946 pub->mq len 1448 seq 8778
   3217.523 mq->pub len    0 ack 10226
   3217.633 pub->mq len   17 seq 10226
   3232.942 pub->mq len 1448 seq 10243
   3233.161 mq->pub len    0 ack 11691
   3233.229 pub->mq len   18 seq 11691
   3266.636 pub->mq len 1448 seq 11709
   3266.841 mq->pub len    0 ack 13157
   3266.873 pub->mq len   22 seq 13157
   3299.857 pub->mq len 1448 seq 13179
   3300.025 mq->pub len    0 ack 14627
   3300.054 pub->mq len   19 seq 14627
   3316.838 pub->mq len 1448 seq 14646
   3317.010 mq->pub len    0 ack 16094
   3317.041 pub->mq len   18 seq 16094
   3348.856 pub->mq len 1448 seq 16112
   3349.356 mq->pub len    0 ack 17560
```

## Nagle's algorithm off (cap-q0nd.txt)

```
publisher port 48485: 6001 data segments, 1308 segments from the broker (1 with data)
segment payload: median 91 B, max 92; per second 536
time to the broker's ACK of a data segment (ms): p10 0.04 p50 0.14 p90 1.69 max 18.18
data segments sent within 0.2 ms of a broker ACK: 2330 of 6001
broker ACKs more than 1 ms after the publisher's last data segment: 208, after 1.00-2.80 ms (median 1.69)
first 40 events after 3 s (ms, dir, len, seq/ack):
   3000.597 pub->mq len   92 seq 65449
   3000.823 pub->mq len   92 seq 65541
   3000.870 pub->mq len   91 seq 65633
   3000.898 pub->mq len   92 seq 65724
   3000.922 pub->mq len   92 seq 65816
   3000.945 pub->mq len   92 seq 65908
   3001.017 mq->pub len    0 ack 66000
   3001.055 pub->mq len   90 seq 66000
   3001.075 pub->mq len   92 seq 66090
   3001.096 pub->mq len   92 seq 66182
   3001.111 pub->mq len   90 seq 66274
   3001.218 mq->pub len    0 ack 66364
   3015.796 pub->mq len   92 seq 66364
   3015.954 pub->mq len   92 seq 66456
   3015.978 pub->mq len   92 seq 66548
   3015.996 pub->mq len   92 seq 66640
   3016.013 pub->mq len   92 seq 66732
   3016.033 pub->mq len   92 seq 66824
   3016.053 mq->pub len    0 ack 66916
   3016.080 pub->mq len   92 seq 66916
   3016.110 pub->mq len   92 seq 67008
   3016.126 pub->mq len   92 seq 67100
   3016.141 pub->mq len   91 seq 67192
   3016.583 mq->pub len    0 ack 67283
   3032.615 pub->mq len   92 seq 67283
   3032.899 pub->mq len   91 seq 67375
   3032.935 pub->mq len   92 seq 67466
   3032.961 pub->mq len   92 seq 67558
   3033.001 pub->mq len   91 seq 67650
   3033.027 pub->mq len   92 seq 67741
   3033.055 mq->pub len    0 ack 67833
   3033.091 pub->mq len   92 seq 67833
   3033.125 pub->mq len   91 seq 67925
   3033.149 pub->mq len   92 seq 68016
   3033.172 pub->mq len   92 seq 68108
   3033.250 mq->pub len    0 ack 68108
   3049.889 pub->mq len   92 seq 68200
   3050.143 pub->mq len   92 seq 68292
   3050.185 pub->mq len   92 seq 68384
   3050.208 pub->mq len   92 seq 68476
```
