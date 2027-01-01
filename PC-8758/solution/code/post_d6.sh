#!/bin/bash
# everything that has to be recomputed when new d = 6 runs are complete (at most four processes, about 4 min). usage: post_d6.sh [L-list for the forecasts of L = 48: yes|no]
# order: fits and tables (after_d6.sh), start-up check, forecasts for L = 48 (only before its data exist), prior centre, free exponent, synthetic data
cd .; export OMP_NUM_THREADS=1; T=$(date -u +%H%M)
bash src/after_d6.sh 2>&1 | cut -c1-900
S="6:0:16 6:0:24 6:0:32 6:1:16 6:1:24 6:1:32"; ls data/d6/d6m0_L48_b0.bin > /dev/null 2>&1 && S="$S 6:0:48"
python3 src/burncheck.py 6 9 $S > data/an/burn_d6_$T.txt 2>&1 &
python3 src/iwcentre.py 6 12 .8 > data/an/iwcentre_d6_$T.txt 2>&1 &
python3 src/wfree.py 6 1,0 12 .8 > data/an/wfree_6.txt 2> data/an/wfree_6.err &
if [ "$1" = yes ]; then python3 src/predsave.py 6 1,0 12 0.8 32 48 3 9 > data/an/pred_d6_32_48_$T.txt 2>&1; python3 src/predsave.py 6 1,0 12 0.8 24 48 3 9 > data/an/pred_d6_24_48_$T.txt 2>&1; cat data/an/pred_d6_32_48_$T.txt; fi
wait; python3 src/wtab.py > /dev/null; cat data/an/burn_d6_$T.txt; tail -4 data/an/iwcentre_d6_$T.txt | cut -c1-300; tail -4 data/an/wfree_6.txt | cut -c1-300; date -u
