#!/usr/bin/env bash
# One sandboxed container run on the compute node: no network, user 10001, 4 cores, 16 GB (no swap), 4 BLAS/OMP threads.
# Usage: dock.sh MODE NAME SUBDIR command...
#   MODE train   : agent code; /sub = SUBDIR (rw), /data/public (ro), /out = out/agent (rw); no test inputs, no truth
#   MODE predict : agent code; /sub = SUBDIR (rw), /data/predict (ro, test inputs with opaque ids only), /out = out/agent (rw)
#   MODE check   : task code only (check.py, metric.py); /task (ro), /scored = out/scored (rw); no agent code mounted
set -euo pipefail
MODE=$1; NAME=$2; SUBDIR=$3; shift 3
S=${EVAL}
DATA=${DATA}
TASKDIR=${TASK_DIR}
case $MODE in
  train)   M=(-v "$SUBDIR":/sub -v "$S/out/agent":/out -v "$S/tools":/tools:ro -v "$DATA/prep/public":/data/public:ro -w /sub/code) ;;
  predict) M=(-v "$SUBDIR":/sub -v "$S/out/agent":/out -v "$S/tools":/tools:ro -v "$DATA/prep/predict":/data/predict:ro -w /sub/code) ;;
  check)   M=(-v "$TASKDIR":/task:ro -v "$S/out/scored":/scored -v "$S/tools":/tools:ro -w /scored) ;;
  *) echo "bad mode" >&2; exit 2 ;;
esac
exec sudo -n docker run --rm --name "$NAME" --log-driver none --network none --user 10001:10001 \
  --cpus 4 --memory 16g --memory-swap 16g --pids-limit 4096 --tmpfs /tmp:size=2g \
  -e OMP_NUM_THREADS=4 -e OPENBLAS_NUM_THREADS=4 -e MKL_NUM_THREADS=4 -e HOME=/tmp -e PYTHONDONTWRITEBYTECODE=1 \
  "${M[@]}" -v ${VENV}:/opt/venv:ro pc-hx-hh4b "$@"
