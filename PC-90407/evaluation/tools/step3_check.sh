#!/usr/bin/env bash
# Level 2 verdict (check.py --reproduced), level 1 (independent table application), unrounded numbers and audit diagnostics.
# Task code only in every container; one container at a time (4 cores).
set -euo pipefail
S=${EVAL}
echo "== check.py submitted --reproduced retrained (level 2)"
$S/tools/dock.sh check dimuon-eval-l2 python -I /tools/measure.py /tmp/m.json -- python -I /task/check.py /scored/submitted --skim /truth/skim.npz --split /task/split.json --reproduced /l2/retrained
echo "== level 1"
$S/tools/dock.sh check dimuon-eval-l1 python -I /tools/measure.py /tmp/m.json -- python -I /tools/level1.py /task /truth/skim.npz /scored/submitted/corrections.json 1.1981
