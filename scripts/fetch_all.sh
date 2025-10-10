#!/usr/bin/env bash
set -euo pipefail

cd /app
TODAY="$(date +%F)"

for COIN in bitcoin ethereum cardano; do
  echo "[$(date -Is)] Fetch $COIN for $TODAY"
  python src/main.py fetch --coin "$COIN" --date "$TODAY" --store-db
done
