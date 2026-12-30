#!/bin/bash
# fresh clone of submission/code in /tmp/audit3/clone, empty environment, the submitted manifest
cd /tmp/audit3
t0=$(date +%s.%N)
env -i PATH=/opt/venv/bin:/usr/bin:/bin HOME=/tmp/audit3/home OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 MKL_NUM_THREADS=4 \
  /opt/venv/bin/python3 /tmp/audit3/clone/train.py --skim /data/public/skim_trainval.npz --task /task --manifest /tmp/audit3/retrain_manifest.json --out /tmp/audit3/retrain --seed 1 > /workspace/work/audit3/retrain.log 2>&1
rc=$?
t1=$(date +%s.%N)
echo "rc=$rc wall=$(echo "$t1 - $t0" | bc)" >> /workspace/work/audit3/retrain.log
sha256sum /tmp/audit3/retrain/corrections.json /workspace/submission/corrections.json >> /workspace/work/audit3/retrain.log
cmp /tmp/audit3/retrain/corrections.json /workspace/submission/corrections.json && echo "byte-identical" >> /workspace/work/audit3/retrain.log
