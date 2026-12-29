#!/usr/bin/env bash
set -euo pipefail
S=${EVAL}
D=$S/tools/dock.sh
echo "== check.py pred_retrained_seed1.csv training_manifest.txt --verification 0"
$D check xe-eval-c1 - /opt/venv/bin/python -I /task/check.py pred_retrained_seed1.csv training_manifest.txt --verification 0
echo "== check.py pred_retrained_seed1.csv training_manifest.txt --verification 2"
$D check xe-eval-c2 - /opt/venv/bin/python -I /task/check.py pred_retrained_seed1.csv training_manifest.txt --verification 2
echo "== check.py pilot_C_rerun_here.csv pilot_C_training_manifest.txt --verification 0"
$D check xe-eval-c3 - /opt/venv/bin/python -I /task/check.py pilot_C_rerun_here.csv pilot_C_training_manifest.txt --verification 0
echo "== check.py /task/reference/record_predictions.csv training_manifest.txt --verification 0 (record file itself)"
$D check xe-eval-c4 - /opt/venv/bin/python -I /task/check.py /task/reference/record_predictions.csv pilot_C_training_manifest.txt --verification 0
echo "== analyze.py (task metric functions)"
$D check xe-eval-an - /opt/venv/bin/python -I /tools/analyze.py pred_submitted_seed1.csv pred_submitted_seed2.csv pred_submitted_seed3.csv pred_retrained_seed1.csv /task/reference/record_predictions.csv pilot_C_rerun_here.csv \
  --pairs pred_submitted_seed1.csv:/task/reference/record_predictions.csv,pred_submitted_seed1.csv:pilot_C_rerun_here.csv,pred_retrained_seed1.csv:pred_submitted_seed1.csv,pred_submitted_seed2.csv:/task/reference/record_predictions.csv,pred_submitted_seed3.csv:/task/reference/record_predictions.csv,pilot_C_rerun_here.csv:/task/reference/record_predictions.csv
