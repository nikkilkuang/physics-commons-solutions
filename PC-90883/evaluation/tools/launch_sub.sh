#!/bin/bash
# Level-2 training of the submitted method with the drawn new seed (task.md section 12), GPU 3. Code: commit 952ed9c (git archive of
# final_code.bundle, equal to submission/code/), settings code/config.json + train.DEFAULT, command of README section 2.
S=${EVAL:?set EVAL to the evaluation work folder}; SEED=$1
mkdir -p $S/l2/out_sub/networks
echo "start $(date -u +%FT%TZ) seed $SEED"
CODE=$S/l2/sub_code OUT=$S/l2/out_sub srun --jobid=2798 --overlap -N1 -n1 -c16 --export=ALL $S/tools/dock.sh train b2eval-sub$SEED 3 \
  python /code/code/fit_seed.py --train /data/TFlaT_training_samples.parquet --val /data/TFlaT_validation_samples.parquet --seed $SEED --out /out/networks/seed$SEED
echo "exit $? $(date -u +%FT%TZ)"
