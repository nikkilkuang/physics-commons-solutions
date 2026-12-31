#!/usr/bin/env bash
# Level 2: retrain seed 1 (both tracks) from the training commit 89e2fce in the sandbox, only train_background.npy mounted.
set -euo pipefail
S=${EVAL}
date -u +"start %FT%TZ"
srun --jobid=2798 --overlap -N1 -n1 -c4 bash -c "hostname; timeout --kill-after=60 3h $S/tools/dock.sh train l1trig-eval-train \
  python -I /tools/measure.py /out/measure_train.json -- \
  python -I train.py --data /data/public/train_background.npy --task /task --out /out/seed1 --seed 1 --threads 4; echo rc=\$?"
date -u +"end %FT%TZ"
