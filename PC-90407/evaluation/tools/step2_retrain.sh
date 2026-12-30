#!/usr/bin/env bash
# Level 2: retrain from the submitted code (git archive of commit 54a9b50, mounted read-only) on the declared runs, in the sandbox
# (no network, 4 cores, 16 GB, 3 h). Only the train+validation skim is in the container (it is byte-identical to the pinned
# skim without the 13 test runs, out/prep_check.txt).
set -euo pipefail
S=${EVAL}
date -u +"start %FT%TZ"
timeout --kill-after=60 3h $S/tools/dock.sh train dimuon-eval-train python -I /tools/measure.py /out/measure_train.json -- \
  python -I train.py --skim /data/public/skim_trainval.npz --task /task --manifest /manifest/training_manifest.json --out /out/retrained --seed 1
date -u +"end %FT%TZ"
