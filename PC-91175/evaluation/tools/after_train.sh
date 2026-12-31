#!/bin/bash
# Host: after the three new trainings. 1) predictions of the new runs (default batch) and, at the same time, the batch/row-order variant of the
# submitted runs; 2) the check directories r1 (single repetition), v1b (variant) and v2 (three new runs as seed_1..3).
set -euo pipefail
E=${EVAL}; cd $E
S1=1278475288; S2=398860067; S3=1823693641
chmod -R a-w l2/model l2/training
mkdir -p out/l2pred out/v1b
srun --jobid=2798 --overlap -N1 -n1 -c2 bash tools/dock.sh predict hh4b-eval-pred-new $E/l2 $E/out bash /tools/pred_in.sh /sub/model /out/l2pred "$S1:0 $S2:1 $S3:2" > logs/pred_new.log 2>&1 &
srun --jobid=2798 --overlap -N1 -n1 -c2 bash tools/dock.sh predict hh4b-eval-pred-v1b $E/sub $E/out bash /tools/pred_in.sh /sub/model /out/v1b "1:0 2:1 3:2" --batch 2500 --shuffle 20261230 > logs/pred_v1b.log 2>&1 &
wait
cat out/l2pred/times.txt out/v1b/times.txt
