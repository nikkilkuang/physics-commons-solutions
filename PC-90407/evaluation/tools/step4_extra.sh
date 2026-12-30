#!/usr/bin/env bash
# Evaluator diagnostics on the test runs (task code only): placebo inputs, and unrounded S / paired differences with 100 and 1000 resamples
set -euo pipefail
S=${EVAL}
echo "== placebo_test"
$S/tools/dock.sh check dimuon-eval-plc python -I /tools/placebo_test.py /task /truth/skim.npz /scored/submitted/corrections.json
echo "== analyze (1000 resamples)"
$S/tools/dock.sh check dimuon-eval-ana python -I /tools/measure.py /tmp/m.json -- python -I /tools/analyze.py /task /truth/skim.npz 1000 submitted=/scored/submitted/corrections.json
