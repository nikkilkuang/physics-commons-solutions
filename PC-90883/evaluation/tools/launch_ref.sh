#!/bin/bash
# Level-2 retraining of the drawn matched-reference seed (task.md section 12), GPU 4: public TFlaT at e11fa07 with the task's runner as the
# agent ran it (submission/reference/code/run_tflat.py: training identical to /task/reference/run_tflat.py, no test file, code from
# /opt/tflat_src), --budget 636579840 as in README section 2 (section 9 rule for longer training). /task holds only check.py.
S=${EVAL:?set EVAL to the evaluation work folder}; SEED=$1
mkdir -p $S/l2/out_ref/work $S/l2/out_ref/pred
echo "start $(date -u +%FT%TZ) seed $SEED"
CODE=$S/l2/ref_code OUT=$S/l2/out_ref TASKDIR=$S/l2/ref_task srun --jobid=2798 --overlap -N1 -n1 -c16 --export=ALL $S/tools/dock.sh train b2eval-ref$SEED 4 \
  python /code/run_tflat.py --data /data --work /out/work --out /out/pred --prefix reference --seeds $SEED --budget 636579840
echo "exit $? $(date -u +%FT%TZ)"
