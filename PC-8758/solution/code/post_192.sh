#!/bin/bash
# everything that has to be recomputed when the runs d = 4, L = 192 (m = 0) are complete (at most four processes). usage: post_192.sh
# order: fits and tables (after_d4.sh), forecast tests and tables of the slow term, independent program of Referee A, synthetic data for the final design
cd .; export OMP_NUM_THREADS=1; A=data/an/p192; date -u
bash src/after_d4.sh 0:192 > ${A}_after.txt 2>&1; tail -30 ${A}_after.txt | cut -c1-260; echo "-- fits done"; date -u
(python3 src/tables.py '^(d4_(pred96_192|test192|test192b|win|tfix)|modesel2?|tallmodes|slowshare|powprof)$' > ${A}_tables.txt 2>&1) & (python3 src/iwcentre.py 4 24 .8 > ${A}_iw.txt 2>&1; python3 data/an/refA_128.py > ${A}_refA.txt 2>&1) & wait
cat ${A}_tables.txt; cat solution/tables/d4_test192.txt solution/tables/d4_test192b.txt solution/tables/d4_pred96_192.txt | cut -c1-230; cat ${A}_refA.txt | cut -c1-300; python3 src/derived.py > /dev/null; echo "-- tests done"; date -u
(python3 src/synth3.py 4 1,0 24,32,48,64,96,128,192 24 .8 150 2 > ${A}_synth3.txt 2> ${A}_synth3.err; date -u >> ${A}_synth3.err) & (python3 src/slowcal.py 4 1,0 24,32,48,64,96,128,192 24 .8 150 2 0,0.1 > ${A}_slowcal.txt 2> ${A}_slowcal.err; date -u >> ${A}_slowcal.err) & wait
cat ${A}_synth3.txt ${A}_slowcal.txt ${A}_*.err; date -u
DIFF=1 python3 src/covtest.py 4 1,0 24,32,48,64,96,128,192 24 .8 160 4 est 66:150 1000:1000 > ${A}_covtest.txt 2> ${A}_covtest.err; cat ${A}_covtest.txt ${A}_covtest.err; date -u
