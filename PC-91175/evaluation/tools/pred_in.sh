#!/bin/bash
# Inside a predict container: pred_in.sh MODELDIR OUTDIR "seed:gpu seed:gpu ..." [extra run_model.py args]
# For every seed (in parallel, one GPU each): val, test and shift in three separate processes of the task's run_model.py, --device cuda.
set -u
MODEL=$1; OUT=$2; PAIRS=$3; shift 3
mkdir -p "$OUT"
for p in $PAIRS; do k=${p%%:*}; g=${p##*:}
  ( for q in val test shift; do t0=$(date +%s)
      CUDA_VISIBLE_DEVICES=$g python -I /task/run_model.py --model "$MODEL" --seed $k --prep /data --out "$OUT/seed_$k" --sets $q --device cuda "$@" > "$OUT/seed_$k.$q.log" 2>&1
      echo "seed $k $q rc=$? $(( $(date +%s) - t0 )) s gpu $g args $*" >> "$OUT/times.txt"
    done ) &
done
wait
nvidia-smi --query-gpu=index,memory.used --format=csv >> "$OUT/times.txt" 2>&1 || true
