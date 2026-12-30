#!/usr/bin/env bash
# One sandboxed container run on the compute node: no network, user 10001, 4 cores, 16 GB (no swap), 4 BLAS/OMP threads.
# Usage: dock.sh MODE NAME command...
#   MODE train : agent code (l2code, ro) at /code; /task = task_agent (ro, the package the agent saw, without the test-derived
#                files of EXCLUDED.txt); /data/public = prep/public (ro, train+validation skim only); /out = out/l2 (rw).
#                /manifest/training_manifest.json = the submitted manifest (ro). No truth skim, no test pairs in the container.
#   MODE check : task code only: /task = hepex/tasks/cms-dimuon-resolution (ro); /truth = prep/truth (ro, full pinned skim);
#                /scored = out/scored (ro: copies of the submitted JSON files); /l2 = out/l2 (ro: retrained JSON files);
#                /data/public = prep/public (ro); /tools (ro: my scripts). No agent code mounted.
set -euo pipefail
MODE=$1; NAME=$2; shift 2
S=${EVAL}
DATA=${DATA}
case $MODE in
  train) M=(-v "$S/l2code":/code:ro -v "$DATA/task_agent":/task:ro -v "$DATA/prep/public":/data/public:ro
            -v "$S/sub/training_manifest.json":/manifest/training_manifest.json:ro -v "$S/out/l2":/out
            -v "$S/tools":/tools:ro -w /code) ;;
  check) M=(-v "${TASK_DIR}":/task:ro -v "$DATA/prep/truth":/truth:ro
            -v "$DATA/prep/public":/data/public:ro -v "$S/out/scored":/scored:ro -v "$S/out/l2":/l2:ro
            -v "$S/tools":/tools:ro -w /tmp) ;;
  *) echo "bad mode" >&2; exit 2 ;;
esac
exec sudo -n docker run --rm --name "$NAME" --log-driver none --network none --user 10001:10001 \
  --cpus 4 --memory 16g --memory-swap 16g --pids-limit 4096 --tmpfs /tmp:size=2g \
  -e OMP_NUM_THREADS=4 -e OPENBLAS_NUM_THREADS=4 -e MKL_NUM_THREADS=4 -e HOME=/tmp -e PYTHONDONTWRITEBYTECODE=1 \
  "${M[@]}" -v ${VENV}:/opt/venv:ro pc-hx-hh4b "$@"
