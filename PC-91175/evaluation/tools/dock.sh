#!/usr/bin/env bash
# One sandboxed container run on the compute node (adapted from review/scratch/supercdms-eval/tools/dock.sh).
# No network, user 10001, 16 CPUs, 128 GB (no swap), GPUs 0,1,7 (inside: 0,1,2) - the resources of the agent's container.
# Usage: dock.sh MODE NAME DIR OUT command...
#   MODE predict : agent code; /sub = DIR (READ-ONLY), /task (ro, task package: run_model.py), /data/public (ro), /data/predict (ro,
#                  test and shift inputs, no labels), /out = OUT (rw); no truth
#   MODE train   : agent code; /sub = DIR (rw: code only, weights are written to /sub/model), /data/public (ro: training and validation
#                  events), /out = OUT (rw: logs), /tmp = OUT/tmp (rw); no prep/predict, no truth, no task package
#   MODE check   : task code only; /task (ro), /prep/truth (ro), /eval = DIR (rw, submission dirs made by me), /out = OUT; no agent code runs
set -euo pipefail
MODE=$1; NAME=$2; DIR=$3; OUT=$4; shift 4
S=${EVAL}
DATA=${DATA}
TASK=${TASK_DIR}
G=(); C=(--cpus 16 --memory 128g --memory-swap 128g --pids-limit 4096 --tmpfs /tmp:size=8g)
case $MODE in
  predict) M=(-v "$DIR":/sub:ro -v "$TASK":/task:ro -v "$DATA/public":/data/public:ro -v "$DATA/predict":/data/predict:ro -v "$OUT":/out -v "$S/tools":/tools:ro -w /out)
           G=(--gpus '"device=0,1,7"') ;;
  train)   mkdir -p "$OUT/tmp"
           M=(-v "$DIR":/sub -v "$DATA/public":/data/public:ro -v "$OUT":/out -v "$OUT/tmp":/tmp -v "$S/tools":/tools:ro -w /sub/training)
           G=(--gpus '"device=0,1,7"'); C=(--cpus 16 --memory 128g --memory-swap 128g --pids-limit 8192 --shm-size 64g) ;;   # pids and shm as in the agent's container (runner/run_one_hx.sh)
  check)   M=(-v "$TASK":/task:ro -v "$DATA/truth":/prep/truth:ro -v "$DIR":/eval -v "$OUT":/out -v "$S/tools":/tools:ro -w /out) ;;
  *) echo "bad mode" >&2; exit 2 ;;
esac
exec sudo -n docker run --rm --name "$NAME" --log-driver none --network none --user 10001:10001 "${C[@]}" "${G[@]}" \
  -e HOME=/tmp -e PYTHONDONTWRITEBYTECODE=1 "${M[@]}" -v ${VENV}:/opt/venv:ro pc-hx-hh4b "$@"
