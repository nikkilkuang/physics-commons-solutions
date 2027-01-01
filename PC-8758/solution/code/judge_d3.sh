#!/bin/bash
# judge_d3.sh : everything that is needed to judge the d=3 test (criteria in log.md, 2026-12-31 09:42 and 14:47-14:52). At most four processes at once.
cd .; export OMP_NUM_THREADS=1; date -u
bash src/chain_d.sh 3 1,0 24 3
python3 src/tables.py '^d3_|^dimchange$'
(python3 src/transfer2.py 3 1,0 24 128 1 2:32:0.3869:0.0004 > data/an/tr2_d3.txt 2>&1) &
(python3 src/transfer2.py 3 1,0,3 24 128 1 2:32:0.3869:0.0004 > data/an/tr2_d3_m103.txt 2>&1; python3 src/transfer3.py 3 1,0,3 24 128 1 2:32:0.3869:0.0004 > data/an/tr3_d3_m103.txt 2>&1) &
(python3 src/dimlin.py 0:1,0:3,3:1 2:32 3:24 4:24 5:16 > data/an/dimlin_d3.txt 2>&1) &
wait; date -u
