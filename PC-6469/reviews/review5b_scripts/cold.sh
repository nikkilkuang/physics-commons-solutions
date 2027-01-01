#!/bin/bash
# cold ends, after sat_res.py has finished; one core
cd reviews/review5b_scripts
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 XLA_FLAGS="--xla_cpu_multi_thread_eigen=false intra_op_parallelism_threads=1"
while pgrep -f "python3 sat_res.py" > /dev/null; do sleep 2; done
K=scratch/keep
taskset -c 3 timeout 1500 python3 check_sol.py 200 $(ls $K/A110c_k0.5108_1.1000_0.000.npz $K/X10t_k0.4771*.npz $K/K107f_k0.155*.npz $K/K120j_k0.2421*.npz $K/K110g_k0.2025*.npz 2>/dev/null) > out_sol2.txt 2> err_sol2.txt
