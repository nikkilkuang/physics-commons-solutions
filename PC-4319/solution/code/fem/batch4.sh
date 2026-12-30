#!/bin/bash
# square with elements of order 4 for the remaining values of s; two jobs at a time with 6 threads each
cd "$(dirname "$0")"; mkdir -p out
for m in 1e-3 1e-4 1e-5; do for s in 0.7 0.85 1.2 1.5; do echo "$m $s"; done; done | xargs -P 2 -L 1 bash -c 'NT=6 timeout 2400 venv/run.sh lambda_test.py square $0 $1 4 1.0 0.5 0.7 > out/square_m$0_s$1_p4_h1.0.txt 2>&1'
echo BATCH4 DONE
