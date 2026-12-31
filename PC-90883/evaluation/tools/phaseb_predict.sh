#!/bin/bash
# Phase B (task.md section 12): test predictions of one retrained network in the Phase B copy sub_l2/, GPU 2, infer_nolabel container
# (test inputs without label and index columns, no task package). Usage: phaseb_predict.sh sub|ref SEED
S=${EVAL:?set EVAL to the evaluation work folder}; KIND=$1; SEED=$2
case $KIND in
  sub) CMD=(python predict.py --data /inputs/TFlaT_test_inputs.parquet --seed "$SEED" --out "predictions_seed$SEED.parquet") ;;
  ref) CMD=(python reference/predict_reference.py --data /inputs/TFlaT_test_inputs.parquet --seed "$SEED" --out "reference_seed$SEED.parquet") ;;
  *) echo "sub or ref" >&2; exit 2 ;;
esac
echo "start $(date -u +%FT%TZ) $KIND $SEED"
DIR=$S/sub_l2 srun --jobid=2798 --overlap -N1 -n1 -c16 --export=ALL $S/tools/dock.sh infer_nolabel b2eval-pred-$KIND$SEED 2 "${CMD[@]}"
echo "exit $? $(date -u +%FT%TZ)"
