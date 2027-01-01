#!/bin/bash
# all analysis steps for d=6 after new runs (at most four processes). usage: after_d6.sh ; afterwards: slow ones in the background (wfree.py 6 1,0 12 .8 ; synth3.py), texts, refresh.sh
cd .; export OMP_NUM_THREADS=1; date -u
bash src/chain_d.sh 6 1,0 12 2,3 > data/an/after_d6_chain.txt 2>&1; tail -12 data/an/after_d6_chain.txt | cut -c1-160; echo "-- chain done"; date -u
python3 src/onepw.py 6 1,0 12 1.0,.8,.65 > /dev/null 2> data/an/after_d6_err1.txt & python3 src/tiedw.py 6 1,0 12 .8 > /dev/null 2> data/an/after_d6_err2.txt & python3 src/bslopetab.py > /dev/null 2> data/an/after_d6_err3.txt & python3 src/s1s2.py 6 1,0 12 0.8 0.197 0.008 q=0.5 lo=.066 hi=.026 row=1 > data/an/s1s2_row6.txt 2> data/an/s1s2_row6.err & wait
python3 src/onepwtab.py > /dev/null; python3 src/rulepower.py | grep -i "d=6\|d6\|^6" | cut -c1-300; python3 src/tables.py '^d6_(pred32|pred48|pred32_48)$'; cat data/an/after_d6_err?.txt | tail -5; cat data/an/s1s2_row6.txt; date -u
