#!/usr/bin/env bash
# Plans and runs a batch of the emulation's experiments on the stacks, resumably, detached from the
# terminal (so it keeps going when the shell that started it ends; WSL itself must be kept
# running, e.g. by a `wsl.exe ... sleep infinity` on the Windows side).
#   run-batch.sh <batch name> <stacks> <experiment>...
# Writes ~/pxfresh/<batch>/plan.jsonl and results, and logs to ~/pxfresh/<batch>/runner.log.
# Stop after the running jobs: touch ~/pxfresh/<batch>/STOP
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
name=$1
stacks=$2
shift 2
data=${PXFRESH:-$HOME/pxfresh}/$name
mkdir -p "$data"
node "$here/plan.mjs" "$@" > "$data/plan.jsonl"
echo "$(date -u +%T) batch $name: $(wc -l < "$data/plan.jsonl") jobs ($*)" >> "$data/runner.log"
setsid nohup taskset -c 0 node "$here/runner.mjs" --plan "$data/plan.jsonl" --stacks "$stacks" --data "$data" \
  >> "$data/runner.log" 2>&1 < /dev/null &
echo "runner started (pid $!), log $data/runner.log"
