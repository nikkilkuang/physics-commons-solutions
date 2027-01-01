#!/bin/bash
cd reviews/review5b_scripts
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 JAX_CACHE=reviews/review5b_scripts/work/jaxcache XLA_FLAGS="--xla_cpu_multi_thread_eigen=false intra_op_parallelism_threads=1"
taskset -c 3 timeout 900 python3 sat_theirs.py TK112b_k0.8248_1.1200_1.000.npz QS112b_k0.8248_1.1200_1.000.npz QS105_k1.4414_1.0550_0.000.npz > out_sattheirs.txt 2> err_sattheirs.txt
taskset -c 3 timeout 900 python3 axes_own.py > out_axes.txt 2> err_axes.txt
