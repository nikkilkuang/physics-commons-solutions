#!/bin/bash
# Rebuilds the submitted coil set from its recorded ancestry.
#   ./reproduce.sh            1. check.py on submission/   2. every start design of the ancestry again from its seed and parents (CPU, seconds)
#                             3. exact finishing again from repro/last_stage.json, then check.py (1 GPU, 2 to 5 min)
#   ./reproduce.sh chain      the same, and 4. the whole way from the seed of the first random design to a finished coils.json: every descent is computed again, each from the result of
#                             the one before (1 GPU, about 15 min on a free A100), then check.py
#   ./reproduce.sh search     1-3, and 5. the search part of the method from random starts (staged search, batched descents, ghost and ramp; no basin hopping and no exact finishing;
#                             HOURS=1 for each of its two parts by default). This repeats the method, not the bit pattern: in a search
#                             the children are drawn while the GPU batches run asynchronously.
# No build step: the code is Python with JAX (compiled on first use, cache in jax_cache/). Needs /opt/venv (Python 3.12, JAX 0.12.2 with CUDA, NumPy 2.2.6, numba).   GPU=<n> selects the GPU.
set -e
cd "$(dirname "$0")"; PY=/opt/venv/bin/python3; export CUDA_VISIBLE_DEVICES=${GPU:-0} OPENBLAS_NUM_THREADS=4 OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 XLA_PYTHON_CLIENT_PREALLOCATE=false; OUT=runs/repro_$(date -u +%Y%m%dT%H%M%SZ); mkdir -p $OUT
echo "== 1. official checker on the submission"; $PY -I /task/check.py submission | tee $OUT/check_submission.json | $PY -c "import json,sys; r=json.load(sys.stdin); print('valid', r['valid'], 'Q', r['objective'], r['milestone'])"
echo "== 2. start designs of the ancestry from seeds and parents (code/chain.py)"; $PY code/chain.py starts
echo "== 3. exact finishing (code/finish.py, code/polish7.py) from the recorded start design"; $PY code/replay.py finish $OUT/finish
if [ "$1" = chain ]; then echo "== 4. from the first random design to the end (code/chain.py)"; $PY code/chain.py through $OUT/chain; fi
if [ "$1" = search ]; then
  echo "== 5a. staged search from random starts, seed ${SEED:-9971}"; $PY code/evo9.py ${OUT}_search ${SEED:-9971} ${HOURS:-1} repro/stage_first.json; tail -n 1 ${OUT}_search/log.txt | cut -c1-600
  echo "== 5b. its designs without the coil-coil limit, then the limit closed slowly"; RUNS=${OUT}_search $PY code/gather.py $OUT/pool.npz ghost 0 0.02; $PY code/ghostramp.py $OUT/ramp 0 1 ${HOURS:-1} $OUT/pool.npz; $PY code/grstat.py $OUT/ramp 5
fi
