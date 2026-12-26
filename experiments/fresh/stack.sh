#!/usr/bin/env bash
# Isolated PeraSwarm stacks for the paper-2 experiments (experiments/fresh/README.md). They are
# separate from the AoI paper's stacks (experiments/aoi/stack.sh: px*), which stay untouched.
#
# Stack k = its own EMQX broker (pf<k>-mq) and back end (pf<k>-api) on fixed CPUs, plus one
# shared PostgreSQL (pf-db, a database per stack; it is only used between runs).
#
# The broker's listeners (bottleneck.sh emulates the robots' link on all robot ports):
#   1883  the back end's own connection (not emulated)
#   1884  robots, EMQX's default session settings (as in the AoI paper)
#   1885  robots, newest command only: one QoS 1 message in flight and a queue of one, so a
#         queued command is replaced by the next (EMQX drops the oldest message of a full queue)
#   1886  robots, as 1884 but messages expire after EXPIRY (default 100ms) in the session
#   1888  robots, MQTT-SN over UDP: EMQX's MQTT-SN gateway, without a mountpoint, so its
#         clients see the same topics as MQTT clients (channel.robotProtocol mqttsn)
# A run picks its robots' port with the back end's channel.robotPort option.
#
# The EMQX API uses a random key made at start-up, kept in $PXFRESH/stack<k>/emqx-api (not in
# the repository); the runner reads it from there.
#
#   stack.sh up <K>     start (or restart) stacks 1..K
#   stack.sh down <K>   remove stacks 1..K and the database
#   stack.sh status
set -euo pipefail

NET=pxnet
API_IMAGE=${API_IMAGE:-peraswarm/backend:fresh}
MQ_IMAGE=${MQ_IMAGE:-emqx:5.8.8}
DATA=${PXFRESH:-$HOME/pxfresh}
EXPIRY=${EXPIRY:-100ms}
cmd=${1:-status}
K=${2:-1}

# CPU 0: database, runner and the rest of the system; then three CPUs per stack
cpus_api() { echo "$((3 * $1 - 2)),$((3 * $1 - 1))"; }
cpu_mq() { echo "$((3 * $1))"; }

broker() { # k
  local k=$1 dir="$DATA/stack$1"
  mkdir -p "$dir"
  printf 'runner:%s:administrator\n' "$(head -c 24 /dev/urandom | base64 | tr -d '/+=')" > "$dir/emqx-api"
  chmod 644 "$dir/emqx-api"
  docker run -d --name "pf$k-mq" --network $NET --cpuset-cpus "$(cpu_mq "$k")" \
    -v "$dir/emqx-api:/opt/emqx/etc/api-bootstrap:ro" \
    -e EMQX_API_KEY__BOOTSTRAP_FILE=/opt/emqx/etc/api-bootstrap \
    -e EMQX_LISTENERS__TCP__ROBOTS__BIND=0.0.0.0:1884 \
    -e EMQX_LISTENERS__TCP__NEWEST__BIND=0.0.0.0:1885 \
    -e EMQX_LISTENERS__TCP__NEWEST__ZONE=newest \
    -e EMQX_ZONES__NEWEST__MQTT__MAX_INFLIGHT=1 \
    -e EMQX_ZONES__NEWEST__MQTT__MAX_MQUEUE_LEN=1 \
    -e EMQX_ZONES__NEWEST__MQTT__RETRY_INTERVAL=1s \
    -e EMQX_LISTENERS__TCP__EXPIRE__BIND=0.0.0.0:1886 \
    -e EMQX_LISTENERS__TCP__EXPIRE__ZONE=expire \
    -e EMQX_ZONES__EXPIRE__MQTT__MESSAGE_EXPIRY_INTERVAL="$EXPIRY" \
    -e EMQX_GATEWAY__MQTTSN__GATEWAY_ID=1 \
    -e EMQX_GATEWAY__MQTTSN__MOUNTPOINT= \
    -e EMQX_GATEWAY__MQTTSN__LISTENERS__UDP__DEFAULT__BIND=0.0.0.0:1888 \
    "$MQ_IMAGE" >/dev/null
}

up() {
  mkdir -p "$DATA"
  docker network inspect $NET >/dev/null 2>&1 || docker network create $NET >/dev/null
  if ! docker container inspect pf-db >/dev/null 2>&1; then
    docker run -d --name pf-db --network $NET --cpuset-cpus 0 \
      -e POSTGRES_USER=pf -e POSTGRES_PASSWORD=pf -e POSTGRES_DB=pf postgres:16-alpine >/dev/null
  fi
  docker start pf-db >/dev/null
  until docker exec pf-db pg_isready -U pf >/dev/null 2>&1; do sleep 1; done
  sleep 2
  for k in $(seq 1 "$K"); do
    docker exec pf-db psql -U pf -tAc "SELECT 1 FROM pg_database WHERE datname='pf$k'" | grep -q 1 \
      || docker exec pf-db psql -U pf -qc "CREATE DATABASE pf$k"
    docker rm -f "pf$k-mq" "pf$k-api" >/dev/null 2>&1 || true
    broker "$k"
    mkdir -p "$DATA/stack$k/uploads/traces"
    chmod 777 "$DATA/stack$k/uploads" "$DATA/stack$k/uploads/traces"
    docker run -d --init --name "pf$k-api" --network $NET --cpuset-cpus "$(cpus_api "$k")" \
      -p "127.0.0.1:$((3200 + k)):3000" \
      -v "$DATA/stack$k/uploads:/app/uploads" \
      -e DATABASE_URL="postgresql://pf:pf@pf-db:5432/pf$k" \
      -e MQTT_BROKER_URL="mqtt://pf$k-mq:1883" \
      -e VIRTUAL_ROBOT_MQTT_URL="mqtt://pf$k-mq:1884" \
      -e JWT_SECRET="$(head -c 24 /dev/urandom | base64)" \
      -e FRONTEND_URL=http://localhost -e PORT=3000 \
      "$API_IMAGE" >/dev/null
  done
  for k in $(seq 1 "$K"); do
    printf 'stack %s: ' "$k"
    for _ in $(seq 1 120); do
      if curl -fsS "http://127.0.0.1:$((3200 + k))/health" >/dev/null 2>&1; then break; fi
      sleep 1
    done
    for _ in $(seq 1 60); do
      docker exec "pf$k-mq" emqx ctl status 2>/dev/null | grep -q 'is started' && break
      sleep 1
    done
    curl -fsS "http://127.0.0.1:$((3200 + k))/api/health/services" 2>/dev/null || curl -fsS "http://127.0.0.1:$((3200 + k))/health"
    echo
  done
}

down() {
  for k in $(seq 1 "$K"); do docker rm -f "pf$k-mq" "pf$k-api" >/dev/null 2>&1 || true; done
  docker rm -f pf-db >/dev/null 2>&1 || true
}

status() {
  docker ps --filter name=pf --format '{{.Names}}\t{{.Status}}\t{{.Ports}}'
  docker stats --no-stream --format '{{.Name}}\t{{.CPUPerc}}\t{{.MemUsage}}' $(docker ps -q --filter name=pf) 2>/dev/null || true
}

case $cmd in
  up) up ;;
  down) down ;;
  status) status ;;
  *) echo "usage: $0 up|down|status [K]" >&2 && exit 2 ;;
esac
