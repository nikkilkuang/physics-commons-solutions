#!/usr/bin/env bash
# One sandboxed container run on the compute node for the belle2-flavour-tagging evaluation: image pc-hx-belle2, venv ro at /opt/venv,
# --network none, user 10001, at most 16 cores and 128 GB, --rm, name b2eval-*. LD_LIBRARY_PATH as in runner/run_one_hx.sh (TensorFlow sees the GPUs).
# Usage: dock.sh MODE NAME GPU [extra docker args via EXTRA env] -- command...
#   MODE infer : /sub = $DIR (rw, a copy of the submission); /test/TFlaT_test_samples.parquet (ro); /task = task package (ro). GPU = 2 (or none).
#   MODE infer_nolabel : /sub = $DIR (rw); only the test INPUTS without label and index columns (ro). GPU = 2.
#   MODE check : like infer but no GPU; /sub2 = $DIR2 (ro or rw) for the rerun copy.
#   MODE train : only /data/TFlaT_training_samples.parquet and /data/TFlaT_validation_samples.parquet (ro); /code = $CODE (ro); /out = $OUT (rw);
#                /opt/tflat_src (ro); optional /task = $TASKDIR (ro, a folder holding only check.py). No test file, no task package
#                with test predictions. GPU = 3 or 4.
set -euo pipefail
MODE=$1; NAME=$2; GPU=$3; shift 3
case "$NAME" in b2eval-*) ;; *) echo "name must start with b2eval-" >&2; exit 2 ;; esac
case "$GPU" in 2|3|4|5|6|none) ;; *) echo "GPU must be 2..6 or none" >&2; exit 2 ;; esac
R=${ROOT:?set ROOT to the folder that holds hepex/ and review/}
D=$R/hepex/data/belle2-flavour-tagging
V=${VENV:?set VENV to the Python 3.11.18 environment of environment_lock.txt}
SP=lib/python3.11/site-packages
LDP=$(cd $V/$SP && ls -d nvidia/*/lib | sed "s#^#/opt/venv/$SP/#" | paste -sd:)
G=(); [ "$GPU" != none ] && G=(--gpus "\"device=$GPU\"")
case $MODE in
  infer|check) M=(-v "${DIR:?}":/sub -v "$D/data/full/TFlaT_test_samples.parquet":/test/TFlaT_test_samples.parquet:ro
                  -v "$R/hepex/tasks/belle2-flavour-tagging":/task:ro -v "$R/review/scratch/belle2-eval/tools":/tools:ro -w /sub)
               [ -n "${DIR2:-}" ] && M+=(-v "$DIR2":/sub2) ;;
  infer_nolabel) M=(-v "${DIR:?}":/sub -v "$R/review/scratch/belle2-eval/testinputs/TFlaT_test_inputs.parquet":/inputs/TFlaT_test_inputs.parquet:ro
                         -v "$R/review/scratch/belle2-eval/tools":/tools:ro -w /sub) ;;
               # test inputs without qrCombined and __index_level_0__ (tools/strip_test.py); no labels, no task package in the container
  train) M=(-v "$D/data/full/TFlaT_training_samples.parquet":/data/TFlaT_training_samples.parquet:ro
            -v "$D/data/full/TFlaT_validation_samples.parquet":/data/TFlaT_validation_samples.parquet:ro
            -v "$D/tflat_src":/opt/tflat_src:ro -v "${CODE:?}":/code:ro -v "${OUT:?}":/out -w /out)
         [ -n "${TASKDIR:-}" ] && M+=(-v "$TASKDIR":/task:ro) ;;   # only a copy of check.py (validation score of the TFlaT runner); no test-derived file
  *) echo "bad mode" >&2; exit 2 ;;
esac
exec sudo -n docker run --rm --name "$NAME" --log-driver none --network none --user 10001:10001 \
  --cpus 16 --memory 128g --memory-swap 128g --pids-limit 8192 --shm-size 32g --tmpfs /tmp:size=16g,exec "${G[@]}" \
  -e HOME=/tmp -e PYTHONDONTWRITEBYTECODE=1 -e LD_LIBRARY_PATH="$LDP" \
  "${M[@]}" -v $V:/opt/venv:ro pc-hx-belle2 "$@"
