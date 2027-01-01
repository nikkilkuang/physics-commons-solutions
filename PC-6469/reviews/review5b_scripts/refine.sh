#!/bin/bash
# re-solve stored rings on other grids, in my copy of the folder; one core
cd reviews/review5b_scripts/work/solution/code
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 JAX_CACHE=reviews/review5b_scripts/work/jaxcache XLA_FLAGS="--xla_cpu_multi_thread_eigen=false intra_op_parallelism_threads=1"
K=scratch/keep
LOGV=1 MX=3 MXO=3 MPF=14 N=18,22,46 MODE=car KEEP=1 taskset -c 4 python3 ringpath.py $K/X12s_k0.2040_1.0192_1.200.npz RFa 1 0.20400441999095134,1.01921938301177,1.2
LOGV=1 MX=3 MXO=3 MPF=14 N=22,26,58 MODE=car KEEP=1 taskset -c 4 python3 ringpath.py $K/X12s_k0.2040_1.0192_1.200.npz RFb 1 0.20400441999095134,1.01921938301177,1.2
