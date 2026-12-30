#!/usr/bin/env bash
# Level 0: the task's check.py on the submitted table against the full pinned skim (task code only in the container)
set -euo pipefail
S=${EVAL}
echo "== check.py submitted (level 0)"
$S/tools/dock.sh check dimuon-eval-l0 python -I /tools/measure.py /tmp/m.json -- python -I /task/check.py /scored/submitted --skim /truth/skim.npz --split /task/split.json
