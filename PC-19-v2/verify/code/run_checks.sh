#!/bin/bash
# Exact (computer algebra) checks behind the proofs in solution.md.  Every script exits with 1 if a residual is not 0; the whole run exits with 1 if a script fails.  About 1 minute with 4 processes.
cd "$(dirname "$0")"; mkdir -p ../data/logs; export OMP_NUM_THREADS=1
one(){ s=$(date +%s); if python3 $1.py > ../data/logs/$1.txt 2>&1; then r="ok"; else r="FAILED"; fi; echo "$1: $r ($(( $(date +%s)-s )) s)  $(tail -n 1 ../data/logs/$1.txt | cut -c1-120)"; }
export -f one
printf '%s\n' check_R1 check_static check_cluster check_orbit check_bounds check_uniform check_cone check_ring check_family check_torus check_piece check_minprinciple check_link | xargs -P 4 -I{} bash -c 'one {}' | tee ../data/logs/run_checks.txt
if grep -q "NONZERO" ../data/logs/check_*.txt || grep -q "FAILED" ../data/logs/run_checks.txt; then echo "SOME CHECK FAILED"; exit 1; fi
echo "ALL CHECKS OK"
