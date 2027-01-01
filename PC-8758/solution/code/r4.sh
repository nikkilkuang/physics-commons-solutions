#!/bin/bash
# Step R at d = 4 with evaporation 1/32 (and 1/64): amplitudes in ln P, equal response of the models, slow amplitude of the models without evaporation. usage: r4.sh stage (1: amplitudes, 2: joint fits; arguments of 2: Delta f0,f1)
cd .; export OMP_NUM_THREADS=1; Q=2,3,4,6,8,12
if [ "$1" = 1 ]; then
 python3 src/reduce.py 4 0e5,1e5 | cut -c1-120
 (python3 src/resp3.py 4 .5 .8 16 0e5:0 1e5:1 0e6:0 1e6:1 > data/an/r4_resp_k8.txt) & (python3 src/resp3.py 4 .5 .6 16 0e5:0 1e5:1 0e6:0 1e6:1 > data/an/r4_resp_k6.txt) & (python3 src/slowq.py 4 .8 16 0,.1 0e5:0 1e5:1 > data/an/r4_slowq.txt) & (python3 src/headline_ev.py 4 0e5,1e5 16 .8 > data/an/r4_headline.txt 2>&1) & wait
 cut -c1-330 data/an/r4_resp_k8.txt data/an/r4_resp_k6.txt; cut -c1-200 data/an/r4_slowq.txt; grep "^protocol \|^k05_03 \|^k1_03 " data/an/r4_headline.txt | cut -c1-120
else
 D=$2; F=$3; A="4 0,1 0e5,1e5 $D $Q"
 (python3 src/rhojoint.py $A 2 .5 1.51 24 .8 > data/an/r4_2_fixed.txt; python3 src/rhojoint.py $A 2 .5 1.51 24 .8 -f=$F -wavg=1.51,.15 > data/an/r4_2w.txt) &
 (python3 src/rhojoint.py $A 4 .5 1.51 24 .8 > data/an/r4_4_fixed.txt; python3 src/rhojoint.py $A 4 .5 1.51 24 .8 -f=$F -wavg=1.51,.15 > data/an/r4_4w.txt) &
 (python3 src/rhojoint.py $A 2 .5 1.51 24 .6 -f=$F -wavg=1.51,.15 > data/an/r4_2w_k6.txt; python3 src/rhoscan.py 4 0,1 0e5,1e5 $Q 2 .5 1.1,1.2,1.3,1.4,1.51,1.6,1.7,1.8,1.9 -f=$F > data/an/r4_scan2.txt) &
 (python3 src/n2ratio.py 4 0,1 0e5,1e5 $Q 2 .5 1.51 ${4:-1.2} ${5:-.2} > data/an/r4_ratio.txt; python3 src/rhoscan.py 4 0,1 0e5,1e5 $Q 4 .5 1.1,1.2,1.3,1.4,1.51,1.6,1.7,1.8,1.9 -f=$F > data/an/r4_scan4.txt) & wait
 for f in r4_2_fixed r4_2w r4_4_fixed r4_4w r4_2w_k6; do echo "== $f"; tail -4 data/an/$f.txt | cut -c1-260; done; cat data/an/r4_ratio.txt data/an/r4_scan2.txt data/an/r4_scan4.txt
fi
