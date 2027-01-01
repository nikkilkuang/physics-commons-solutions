#!/bin/sh
# Reproduces all certified numbers of Section 15 of solution.md. usage: NT=8 sh run_all.sh [outdir]   (outdir: new or empty directory, default out; NT: number of processes/threads; about 30 GB of memory; 1.5 to 2 hours with NT=8)
set -e
cd "$(dirname "$0")"; O=${1:-out}; mkdir -p "$O"; export PYTHONUNBUFFERED=1; unset PYTHONOPTIMIZE
if [ -n "$(ls -A "$O")" ]; then echo "The output directory $O is not empty. Give a new one (files of an older run must not be mixed with those of this run)."; exit 1; fi
md5sum *.py *.npz run_all.sh > "$O/programs.md5"
run() { n=$1; shift; echo "== $n: $(date -u +%H:%M:%S)"; python3 "$@" > "$O/$n.log" 2>&1; tail -n 1 "$O/$n.log" | cut -c1-300; }
run identities      check_identities.py
run fields40        coef_fields.py data.npz "$O/fields40.pkl" 68 40
run fields64        coef_fields.py data.npz "$O/fields64.pkl" 80 64
run bilinear52      bilinear.py "$O/fields64.pkl" "$O/bilinear52.pkl" 52 2.5
run linear_bounds   linear_bounds.py "$O/bilinear52.pkl" 36 34 "$O/linear.json"
run supnorms        supnorms.py "$O/bilinear52.pkl" "$O/fields64.pkl" data.npz "$O/supnorms.json"
run pointwise       pointwise.py "$O/fields40.pkl" verify 16 494 pointwise_par.npz "$O/pointwise.json"
run residual        residual.py data.npz "$O/fields64.pkl" 124 "$O/residual.json"
run final           final.py "$O/linear.json" "$O/supnorms.json" "$O/residual.json" "$O/pointwise.json" 2 "$O/final.json"
run gk_pointwise    gauge_killing.py pointwise "$O/fields40.pkl" 10 4.5 75 28,185 "$O/gk_pointwise.json"
run gauge_killing   gauge_killing.py matrix "$O/fields64.pkl" 52 24 22 "$O/gk_pointwise.json" 20 1e-2 "$O/gauge_killing.json" "$O/gk_fields.pkl"
run closeness       closeness.py "$O/supnorms.json" "$O/final.json" "$O/gauge_killing.json" "$O/closeness.json"
run volume          volume.py data.npz "$O/volume.json"
python3 summary.py "$O" | tee "$O/summary.log"; test "$(tail -n 1 "$O/summary.log")" = "ALL VERIFIED"
