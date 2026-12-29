#!/usr/bin/env bash
# Level 0/1-style inference with the submitted weights (seeds 1, 2, 3) on the full test + test_aux file, and a 10 % subset run.
set -euo pipefail
S=${EVAL}
D=$S/tools/dock.sh
for k in 1 2 3; do
  $D predict xe-eval-pred$k $S/sub /opt/venv/bin/python -I /tools/measure.py /out/predict_seed$k.measure.json -- \
     /opt/venv/bin/python predict.py --data /data/predict/test_inputs.npz --model /sub/model/seed_$k --out /out/pred_submitted_seed$k.opaque.csv
done
$D predict xe-eval-subset $S/sub /opt/venv/bin/python -I /tools/subset.py /data/predict/test_inputs.npz d55b8349c1d4a2939936e9042452a1cd3a29d780 /out/subset10.npz /out/subset10_map.csv
$D predict xe-eval-predsub $S/sub /opt/venv/bin/python -I /tools/measure.py /out/predict_subset_seed1.measure.json -- \
   /opt/venv/bin/python predict.py --data /out/subset10.npz --model /sub/model/seed_1 --out /out/pred_submitted_seed1.subset10.csv --threads 1
