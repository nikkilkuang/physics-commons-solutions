#!/bin/bash
# after cold.sh; one core
cd reviews/review5b_scripts
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 XLA_FLAGS="--xla_cpu_multi_thread_eigen=false intra_op_parallelism_threads=1"
while pgrep -f "check_sol.py 200" > /dev/null; do sleep 2; done
taskset -c 3 timeout 1500 python3 sat_conv.py > out_satconv.txt 2> err_satconv.txt
