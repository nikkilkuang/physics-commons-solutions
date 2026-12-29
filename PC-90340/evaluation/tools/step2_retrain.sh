#!/usr/bin/env bash
# Level 2-style: retrain seed 1 from the submitted code + manifest on the public files only (no test inputs mounted),
# 3 h limit, then predict test + test_aux with the retrained model.
set -uo pipefail
S=${EVAL}
D=$S/tools/dock.sh
date -u +"start %FT%TZ"
timeout --kill-after=60 3h $D train xe-eval-train1 $S/sub_l2 /opt/venv/bin/python -I /tools/measure.py /out/train_l2_seed1.measure.json -- \
   /opt/venv/bin/python train.py --data /data/public --manifest /sub/training_manifest.txt --seed 1 --out /sub/model/seed_1
echo "train rc=$?"; date -u +"trained %FT%TZ"
$D predict xe-eval-predl2 $S/sub_l2 /opt/venv/bin/python -I /tools/measure.py /out/predict_l2_seed1.measure.json -- \
   /opt/venv/bin/python predict.py --data /data/predict/test_inputs.npz --model /sub/model/seed_1 --out /out/pred_retrained_seed1.opaque.csv
echo "predict rc=$?"; date -u +"end %FT%TZ"
touch $S/out/agent/step2.done
