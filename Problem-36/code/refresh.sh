#!/bin/bash
# all checks and report files for the current submission (one after the other, cores 20-31, GPU parts through MPS on GPU 1); log: logs/refresh.log      usage: refresh.sh [quick]
# quick: only the tables and texts (no new checks)
cd /workspace; export OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 MKL_NUM_THREADS=2; PY=/opt/venv/bin/python3; G="env CUDA_VISIBLE_DEVICES=0 CUDA_MPS_PIPE_DIRECTORY=/workspace/mps/pipe1 taskset -c 24-27 $PY"; C="taskset -c 28-31 $PY"; say() { echo "$(date -u +%FT%TZ) $*"; }
S=$(sha256sum submission/coils.json | cut -c1-8); say "submission $S"
if [ "$1" != quick ]; then
  taskset -c 20-23 $PY code/robust.py submission analysis/robust_$S.json & R=$!
  say "field lines"; $C code/fieldlines.py submission/coils.json docs/fig/poincare 4 | tail -n 3; $C code/draw.py docs/fig/coils.png submission/coils.json | tail -n 1
  F=$($PY -c "import json; L=[json.loads(l) for l in open('candidates.jsonl')]; L=sorted({c['file']:c for c in L if c['valid'] and c['Q']<1.5e-10}.values(), key=lambda c:c['Q']); print(' '.join(c['file'] for c in L))")
  say "validate_direct (all engines against check.py)"; $G code/validate_direct.py 24 analysis/validation_direct.json 4 | tail -n 46
  say "validate_all"; $G code/validate_all.py 24 analysis/validation_v2_v3.json $F | tail -n 4
  say "validate_polish3 (polish7)"; POL=polish7 $G code/validate_polish3.py $(echo $F | cut -d' ' -f1-3) | tail -n 30
  say "validate_deep"; $G code/validate_deep.py 24 analysis/validation_deep.json runs/deep_b/pool.npz | tail -n 12
  wait $R; say "robust done"
fi
say "tables"; $C code/arrangement_table.py > /dev/null; $C code/novelty_text.py runs/stage_r:runs/gr_r runs/stage_s:runs/gr_s > /dev/null; $C code/recapture.py > /dev/null; $C code/recapture2.py > /dev/null; $C code/semi_table.py > /dev/null; $C code/coverage_table.py > /dev/null; $C code/compute.py | tail -n 2
say "ancestry"; $C code/make_repro7.py | tail -n 1; $C code/chain.py build; $C code/chain.py starts | tail -n 1; $C code/tree.py build | head -n 1; $C code/tree.py starts | tail -n 1
say "reports"; $C code/deliver.py; say "end"
