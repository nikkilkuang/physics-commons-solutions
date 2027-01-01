#!/bin/bash
# all analysis steps for d=4 after new runs (at most four processes). usage: after_d4.sh [m:L ...] (new sets, for the start-up check) ; afterwards: src/synth3.py for the final design, typed numbers (data/an/typed_d4.txt), refresh.sh
cd .; export OMP_NUM_THREADS=1; A=data/an/after_d4; date -u
bash src/chain_d.sh 4 1,0 24 > ${A}_chain.txt 2>&1; tail -4 ${A}_chain.txt | cut -c1-200; echo "-- chain done"; date -u
(python3 src/tables.py '^s1s2$' > ${A}_s1s2.log 2>&1) &
(python3 src/wfree.py 4 1,0 24 .8 > ${A}_wfree.txt 2> ${A}_wfree.err && cp ${A}_wfree.txt data/an/wfree_4.txt) &
(python3 src/stepR.py 1 r4 > ${A}_stepR.log 2>&1) &
(python3 src/onepw.py 4 1,0 24 .8,.6,.5 > data/an/onepw_4.txt 2> ${A}_err1.txt; python3 src/tiedw.py 4 1,0 24 .8 > data/an/tiedw_4.txt 2> ${A}_err2.txt; python3 src/n2qh.py > ${A}_n2qh.txt 2>&1; python3 src/tables.py '^d4_(pred96_128|pred96_192)$' > ${A}_pred.log 2>&1; for s in "$@"; do python3 src/burncheck.py 6 12 4:$s; python3 src/lastblock.py 4 ${s%%:*} ${s##*:} 6 | tail -2; done > ${A}_burn.txt 2>&1) & wait; echo "-- stage 2 done"; date -u
python3 src/onepwtab.py > /dev/null; python3 src/wtab.py > /dev/null; python3 src/bslopetab.py > /dev/null; python3 src/rulepower.py | cut -c1-250; python3 src/evtab.py 4 > /dev/null; cat data/an/tiedw_4.txt ${A}_n2qh.txt ${A}_burn.txt | cut -c1-260; cat ${A}_*err*.txt ${A}_wfree.err | tail -5; date -u
