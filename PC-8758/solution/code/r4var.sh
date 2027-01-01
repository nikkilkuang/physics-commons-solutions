#!/bin/bash
# variations of Step R at d = 4 (slow exponent 0.35, 0.7, 1.0; calibration with p- = 1/64 alone or both rates), then tables/headline_slow.json. usage: r4var.sh [processes]
cd .; export OMP_NUM_THREADS=1; N=${1:-3}; date -u
cat <<'L' | xargs -P $N -I{} bash -c '{}'
python3 src/rhojoint.py 4 0,1 0e5,1e5 -.55 2,3,4,6,8,12 2 .35 1.51 24 .8 -f=.95,1.05 -wavg=1.51,.15 > data/an/r4_s35.txt
python3 src/rhojoint.py 4 0,1 0e5,1e5 -.487 2,3,4,6,8,12 2 .7 1.51 24 .8 -f=.97,1.03 -wavg=1.51,.15 > data/an/r4_s70.txt
python3 src/rhojoint.py 4 0,1 0e5,1e5 -.487 2,3,4,6,8,12 2 1.0 1.51 24 .8 -f=.97,1.03 -wavg=1.51,.15 > data/an/r4_s100.txt
python3 src/rhojoint.py 4 0,1 0e5,1e5,0e6,1e6 -.49 2,3,4,6,8,12 2 .5 1.51 24 .8 -f=.96,1.04,.40,.52 -wavg=1.51,.15 > data/an/r4_all4.txt
python3 src/rhojoint.py 4 0,1 0e6,1e6 -.227 2,3,4,6,8,12 2 .5 1.51 24 .8 -f=.87,1.13 -wavg=1.51,.15 > data/an/r4_e6.txt
L
python3 src/slowjson.py > /dev/null; tail -n 2 data/an/r4_s35.txt data/an/r4_s70.txt data/an/r4_s100.txt data/an/r4_all4.txt data/an/r4_e6.txt; date -u
