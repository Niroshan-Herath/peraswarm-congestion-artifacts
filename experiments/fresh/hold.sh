#!/usr/bin/env bash
# Keeps WSL, and with it the stacks, running while a batch's runner is alive. WSL stops once no
# wsl.exe session is attached, so a long batch needs this started from the Windows side:
#   wsl.exe -d Ubuntu-24.04 -u root -- bash <repo>/experiments/fresh/hold.sh <batch name>
# It returns once the runner has exited (batch done, or stopped with STOP), so WSL can stop again.
set -euo pipefail
data=${PXFRESH:-$HOME/pxfresh}/$1
running() { pgrep -f -- "runner.mjs --plan $data/plan.jsonl" >/dev/null; }
for _ in $(seq 1 60); do running && break; sleep 1; done
echo "$(date -u +%T) hold: keeping WSL up while the runner runs" >> "$data/runner.log"
while running; do sleep 60; done
echo "$(date -u +%T) hold: the runner has exited" >> "$data/runner.log"
