#!/usr/bin/env bash
set -euo pipefail
S=${EVAL}
for k in 1 2 3; do
  echo "== check.py pred_submitted_seed$k.csv training_manifest.txt --verification 0"
  $S/tools/dock.sh check xe-eval-check$k - /opt/venv/bin/python -I /task/check.py pred_submitted_seed$k.csv training_manifest.txt --verification 0
done
