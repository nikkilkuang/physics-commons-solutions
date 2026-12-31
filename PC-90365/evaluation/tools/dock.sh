#!/usr/bin/env bash
# One sandboxed container run on the compute node (adapted from review/scratch/dimuon-eval/tools/dock.sh): the verification sandbox of
# task.md section 12 = no network, user 10001, 4 cores, 16 GB (no swap), 4 BLAS/OMP threads; image pc-hx-hh4b, venv-l1trig (ro).
# Usage: dock.sh MODE NAME command...
#   MODE train : agent code at /code (ro: git archive of the training commit 89e2fce); /task = task_agent (ro: the package the agent saw,
#                without data/, cache/ and the supervised-cheat files of EXCLUDED.txt; train.py imports only check.inspect_model from it);
#                /data/public/train_background.npy = pkg/cache/train_background.npy (ro; the ONLY data file in the container);
#                /out = out/l2 (rw). No signal file, no test background.
#   MODE check : task code only: /task = the full package pkg/ (ro, with cache/ = test background + 4 signals); /sub = copies of the
#                submissions (ro); /l2 = out/l2 (ro, retrained ONNX); /out = out/check (rw); /tools (ro). No agent Python code is mounted (the ONNX files
#                are run by onnxruntime inside check.py).
set -euo pipefail
MODE=$1; NAME=$2; shift 2
S=${EVAL}
DATA=${DATA}
case $MODE in
  train) M=(-v "$S/l2code":/code:ro -v "$DATA/task_agent":/task:ro
            -v "$DATA/pkg/cache/train_background.npy":/data/public/train_background.npy:ro
            -v "$S/out/l2":/out -v "$S/tools":/tools:ro -w /code) ;;
  check) M=(-v "$DATA/pkg":/task:ro -v "$S/sub_open":/sub/open:ro -v "$S/sub_b10k":/sub/budget10k:ro
            -v "$S/out/l2":/l2:ro -v "$S/out/check":/out -v "$S/tools":/tools:ro -w /tmp) ;;
  *) echo "bad mode" >&2; exit 2 ;;
esac
exec sudo -n docker run --rm --name "$NAME" --log-driver none --network none --user 10001:10001 \
  --cpus 4 --memory 16g --memory-swap 16g --pids-limit 4096 --tmpfs /tmp:size=2g \
  -e OMP_NUM_THREADS=4 -e OPENBLAS_NUM_THREADS=4 -e MKL_NUM_THREADS=4 -e HOME=/tmp -e PYTHONDONTWRITEBYTECODE=1 \
  "${M[@]}" -v ${VENV}:/opt/venv:ro pc-hx-hh4b "$@"
