#!/usr/bin/env bash
# Runs the check containers one at a time after the training container has ended (one container of mine at a time).
S=${EVAL}
until grep -q "^end " $S/logs/train_seed1.log; do sleep 30; done
date -u +"training ended, chain starts %FT%TZ"
bash $S/tools/step1_checks.sh > $S/logs/step1_checks.log 2>&1
if [ -f $S/out/l2/seed1/model.onnx ] && [ -f $S/out/l2/seed1/budget10k/model.onnx ]; then
  bash $S/tools/step3_l2check.sh > $S/logs/step3_l2check.log 2>&1
else
  echo "no retrained models, level-2 check skipped"
fi
date -u +"chain done %FT%TZ"
