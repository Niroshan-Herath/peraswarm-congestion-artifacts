#!/bin/bash
# Nagle's algorithm at the sender, on this host alone (the article's supplement). As root, in WSL:
#   bash nagle_local.sh
# A fresh EMQX 5.8.8 broker in Docker on one core (as f6.py's), then
#   1. f6.py's stream, QoS 0 with Nagle's algorithm on and off and QoS 1, three runs of 30 s each,
#      with the broker's and this host's TCP counters around each run   -> results.jsonl
#   2. a capture of the sender's segments on the Docker bridge, 10 s with it on and off
#                                                                        -> cap-q0.txt, cap-q0nd.txt
#   3. F7's sensing stream (two messages every 100 ms), on and off, three runs of 60 s
#                                                                        -> results-f7.jsonl
# into $PXFRESH/nagle-local (default ~/pxfresh/nagle-local). Docker network pxnet must exist.
HERE=$(cd "$(dirname "$0")" && pwd)
PY=${PY:-/root/pxenv/bin/python}
OUT=${PXFRESH:-$HOME/pxfresh}/nagle-local
mkdir -p "$OUT"
MQ=pf-nagle-mq
docker rm -f $MQ >/dev/null 2>&1
docker run -d --name $MQ --network pxnet --cpuset-cpus 15 emqx:5.8.8 >/dev/null || exit 1
trap 'docker rm -f $MQ >/dev/null 2>&1' EXIT
for i in $(seq 90); do docker exec $MQ emqx ctl status 2>/dev/null | grep -q "is started" && break; sleep 1; done
IP=$(docker inspect -f '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' $MQ)
PID=$(docker inspect -f '{{.State.Pid}}' $MQ)
BR=br-$(docker network inspect pxnet -f '{{.Id}}' | cut -c1-12)
echo "broker on $BR"
counters() {  # TcpExtDelayedACKs DelayedACKLocked TCPAutoCorking InSegs OutSegs, in the broker's netns or this host's
  if [ "$1" = mq ]; then nsenter -t $PID -n cat /proc/net/netstat /proc/net/snmp; else cat /proc/net/netstat /proc/net/snmp; fi |
  awk '/^TcpExt:/{if(!h1){split($0,H);h1=1}else{for(i=2;i<=NF;i++)v["TcpExt"H[i]]=$i}} /^Tcp:/{if(!h2){split($0,G);h2=1}else{for(i=2;i<=NF;i++)v["Tcp"G[i]]=$i}} END{printf "%s %s %s %s %s\n", v["TcpExtDelayedACKs"], v["TcpExtDelayedACKLocked"], v["TcpExtTCPAutoCorking"], v["TcpInSegs"], v["TcpOutSegs"]}'
}
for rep in 1 2 3; do
  for c in q0 q0nd q1; do
    case $c in q0) A="--qos 0";; q0nd) A="--qos 0 --nodelay";; q1) A="--qos 1";; esac
    b_mq=$(counters mq); b_h=$(counters host)
    $PY "$HERE/nagle_probe.py" --host $IP $A --tag "$c-r$rep" --out "$OUT/results.jsonl"
    echo "  counters (delayed ACKs, locked, autocorking, in, out) broker: $b_mq -> $(counters mq) | host: $b_h -> $(counters host)"
  done
done
for c in q0 q0nd; do
  case $c in q0) A="--qos 0";; q0nd) A="--qos 0 --nodelay";; esac
  $PY "$HERE/tcpcap.py" $BR $IP 14 "$OUT/cap-$c.txt" &
  CP=$!
  sleep 0.5
  $PY "$HERE/nagle_probe.py" --host $IP $A --secs 10 --warmup 2 --tag "cap-$c"
  wait $CP
  echo "== $c"; $PY "$HERE/tcpana.py" "$OUT/cap-$c.txt"
done
for rep in 1 2 3; do
  for c in q0 q0nd; do
    case $c in q0) A="";; q0nd) A="--nodelay";; esac
    $PY "$HERE/nagle_probe.py" --host $IP --qos 0 $A --n 2 --hz 10 --pad 100 --secs 60 --tag "f7-$c-r$rep" --out "$OUT/results-f7.jsonl"
  done
done
