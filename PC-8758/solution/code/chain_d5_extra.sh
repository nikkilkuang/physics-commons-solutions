#!/bin/bash
# chain_d5_extra.sh: tables of d = 5 that chain_d.sh does not make (velocity, many models, d-mer estimator, omega scan, joint width fit, forms at d = 2 with d = 5 errors, relaxation times) and the time checks of the L = 64 runs. At most four processes at a time.
cd .; export OMP_NUM_THREADS=1; date -u
(python3 src/vshift.py 5 0 6,8,10,12,16,20,24,32,48,64 > data/an/vshift_d5m0.txt 2>&1; python3 src/tables.py '^d5_velocity$|^d5_permode$') &
(python3 src/vshift.py 5 1 6,8,10,12,16,20,24,32,48,64 > data/an/vshift_d5m1.txt 2>&1; python3 src/tables.py '^d5_dmer$|^d5_pubfit$|^d5_joint$') &
python3 src/tables.py '^d5_many$' & 
(python3 src/tables.py '^d5_omega$'; python3 src/tables.py '^d2_errlike$') & wait; date -u
for m in 0 1; do (python3 src/lastblock.py 5 $m 64 6 > data/an/lastblock_d5m${m}_L64.txt 2>&1; python3 src/blocktest.py 5 $m 64 20,10,5,2.5 > data/an/blocktest_d5m${m}_L64.txt 2>&1) & done; python3 src/tables.py '^dyn_tab$' & wait; date -u
