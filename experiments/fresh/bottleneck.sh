#!/usr/bin/env bash
# The robots' access link for the paper-2 experiments (experiments/fresh/README.md).
#
# Broker -> robots: on the broker container's eth0, the robots' traffic (source ports in
# ROBOT_PORTS: the MQTT listeners 1884-1887 over TCP, the MQTT-SN gateway 1888 over UDP) and the
# bulk transfer's (destination port 5201, started by runner.mjs) share one bottleneck. An HTB
# class sets the link rate; under it, netem adds the propagation delay and the loss, and then
# comes the queue under test:
#   fifo     tail-drop FIFO of `limit` packets (default 1000, Linux's default txqueuelen and the
#            depth of the AoI paper's netem link)
#   fqcodel  fq_codel with the same limit; target and interval scaled to the rate as OpenWrt's
#            SQM does (target at least 1.5 MTU times, interval 100 ms plus the excess)
#   prio     strict priority: DSCP EF first, everything else after, each a FIFO of `limit`
# mark=ef also marks the robot listeners' packets with DSCP EF (iptables, broker side).
#
# Robots -> broker: on the receiving container's eth0, netem with the same delay, loss and rate,
# as in the AoI paper's link (it carries acknowledgements, so it does not congest).
# Everything else (the back end's own connection to port 1883, the EMQX API) is not impaired.
#
#   bottleneck.sh set   <broker> <receiver|-> "rate=1mbit delay=5ms loss=0% queue=fifo [limit=1000] [mark=ef]"
#   bottleneck.sh clear <broker> <receiver|->
#   bottleneck.sh stats <broker> <receiver|->      qdisc statistics, JSON
#
# receiver "-": the receivers run on the host (probe.py), so the reverse direction is left alone.
# Needs root (nsenter into the containers' network namespaces).
set -euo pipefail

ROBOT_PORTS=${ROBOT_PORTS:-1884 1885 1886 1887 1888}
BULK_PORT=5201
action=${1:?usage}
mq=${2:?broker container}
rx=${3:?receiver container or -}
spec=${4:-}

nsx() {
  local c=$1
  shift
  nsenter -t "$(docker inspect -f '{{.State.Pid}}' "$c")" -n "$@"
}

rate='' delay=0ms loss=0% queue=fifo limit=1000 mark=''
for kv in $spec; do
  case ${kv%%=*} in
    rate | delay | loss | queue | limit | mark) printf -v "${kv%%=*}" '%s' "${kv#*=}" ;;
    *) echo "unknown setting: $kv" >&2 && exit 2 ;;
  esac
done

bps() {
  local v=${1,,}
  case $v in
    *mbit) echo $((${v%mbit} * 1000000)) ;;
    *kbit) echo $((${v%kbit} * 1000)) ;;
    *bit) echo "${v%bit}" ;;
    *) echo "rate must be in bit, kbit or mbit: $1" >&2 && exit 2 ;;
  esac
}

forward() {
  nsx "$mq" tc qdisc del dev eth0 root 2>/dev/null || true
  nsx "$mq" iptables -t mangle -D POSTROUTING -j PXMARK 2>/dev/null || true
  nsx "$mq" iptables -t mangle -F PXMARK 2>/dev/null || true
  nsx "$mq" iptables -t mangle -X PXMARK 2>/dev/null || true
  # TCP builds packets of up to gso_max_segs segments for the (virtual) interface, and the
  # queues count packets. A real link carries one segment per packet, so on an emulated link
  # TCP builds no larger ones (otherwise a 1000-packet FIFO holds several times 1000 MTUs).
  nsx "$mq" ip link set dev eth0 gso_max_segs 65535
  [ "$action" = clear ] && return 0
  nsx "$mq" ip link set dev eth0 gso_max_segs 1

  # Bands 1-3 carry everything else unimpaired; band 4 (1:4) is the robots' link
  nsx "$mq" tc qdisc add dev eth0 root handle 1: prio bands 4 priomap 1 2 2 2 1 2 0 0 1 1 1 1 1 1 1 1
  local p=1
  for port in $ROBOT_PORTS; do
    nsx "$mq" tc filter add dev eth0 parent 1: protocol ip prio $p u32 match ip sport "$port" 0xffff flowid 1:4
    p=$((p + 1))
  done
  nsx "$mq" tc filter add dev eth0 parent 1: protocol ip prio $p u32 match ip dport $BULK_PORT 0xffff flowid 1:4
  nsx "$mq" tc qdisc add dev eth0 parent 1:4 handle 40: htb default 1
  nsx "$mq" tc class add dev eth0 parent 40: classid 40:1 htb rate "$rate" ceil "$rate" quantum 1514
  nsx "$mq" tc qdisc add dev eth0 parent 40:1 handle 41: netem delay "$delay" loss "$loss" limit 100000
  case $queue in
    fifo) nsx "$mq" tc qdisc add dev eth0 parent 41: handle 42: pfifo limit "$limit" ;;
    fqcodel)
      local b mtu_us target_us interval_us
      b=$(bps "$rate")
      mtu_us=$((1514 * 8 * 1000000 / b))
      target_us=$((mtu_us * 3 / 2))
      [ $target_us -lt 5000 ] && target_us=5000
      interval_us=$((100000 + target_us - 5000))
      nsx "$mq" tc qdisc add dev eth0 parent 41: handle 42: fq_codel limit "$limit" target "${target_us}us" interval "${interval_us}us" noecn
      ;;
    prio)
      nsx "$mq" tc qdisc add dev eth0 parent 41: handle 42: prio bands 2 priomap 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
      nsx "$mq" tc qdisc add dev eth0 parent 42:1 handle 43: pfifo limit "$limit"
      nsx "$mq" tc qdisc add dev eth0 parent 42:2 handle 44: pfifo limit "$limit"
      nsx "$mq" tc filter add dev eth0 parent 42: protocol ip prio 1 u32 match ip tos 0xb8 0xfc flowid 42:1
      ;;
    *) echo "queue must be fifo, fqcodel or prio: $queue" >&2 && exit 2 ;;
  esac

  if [ "$mark" = ef ]; then
    nsx "$mq" iptables -t mangle -N PXMARK
    nsx "$mq" iptables -t mangle -A POSTROUTING -j PXMARK
    for port in $ROBOT_PORTS; do
      nsx "$mq" iptables -t mangle -A PXMARK -p tcp --sport "$port" -j DSCP --set-dscp-class EF
      nsx "$mq" iptables -t mangle -A PXMARK -p udp --sport "$port" -j DSCP --set-dscp-class EF
    done
  elif [ -n "$mark" ]; then
    echo "mark must be ef: $mark" >&2 && exit 2
  fi
}

reverse() {
  [ "$rx" = - ] && return 0
  nsx "$rx" tc qdisc del dev eth0 root 2>/dev/null || true
  [ "$action" = clear ] && return 0
  nsx "$rx" tc qdisc add dev eth0 root handle 1: prio bands 4 priomap 1 2 2 2 1 2 0 0 1 1 1 1 1 1 1 1
  local p=1
  for port in $ROBOT_PORTS; do
    nsx "$rx" tc filter add dev eth0 parent 1: protocol ip prio $p u32 match ip dport "$port" 0xffff flowid 1:4
    p=$((p + 1))
  done
  nsx "$rx" tc filter add dev eth0 parent 1: protocol ip prio $p u32 match ip sport $BULK_PORT 0xffff flowid 1:4
  nsx "$rx" tc qdisc add dev eth0 parent 1:4 handle 40: netem delay "$delay" loss "$loss" rate "$rate"
}

case $action in
  set)
    [ -n "$rate" ] || { echo "rate needed" >&2 && exit 2; }
    forward
    reverse
    ;;
  clear)
    forward
    reverse
    ;;
  stats)
    printf '{"down":{"qdisc":'
    nsx "$mq" tc -j -s qdisc show dev eth0
    printf '}'
    if [ "$rx" != - ]; then
      printf ',"up":{"qdisc":'
      nsx "$rx" tc -j -s qdisc show dev eth0
      printf '}'
    fi
    printf '}\n'
    ;;
  *) echo "usage: $0 set|clear|stats <broker> <receiver|-> [spec]" >&2 && exit 2 ;;
esac
