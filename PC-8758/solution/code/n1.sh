#!/bin/bash
# Step N1: skewness method at d=2 (alpha known). S from data/red_d2s, P from data/red. criterion: rho within .15 of zero (blocks >= 2 and >= 4, slow exponent .39-.77, fast exponent 1.226)
cd .; export OMP_NUM_THREADS=1; Q=2,3,4,6,8,12; R=-red=./data/red_d2s
f(){ python3 src/rhojoint.py 2 0,1 0e5,1e5 -.19 "$@" $R; }
(for b in 2 4 8; do f $Q $b .77 1.226 32 .5; done > data/an/n1_a.txt 2>&1 &
 for b in 2 4 8; do f $Q $b .39 1.226 32 .5; done > data/an/n1_b.txt 2>&1 &
 (f $Q 2 .77 1.226 32 .5 SK; f $Q 4 .77 1.226 32 .5 SK; f $Q 2 .77 1.05 32 .5; f $Q 2 .77 1.45 32 .5; f 2,4,8 2 .77 1.226 32 .5; f 2,3,4,6,8,12,16,24 2 .77 1.226 32 .5) > data/an/n1_c.txt 2>&1 & wait)
cat data/an/n1_a.txt data/an/n1_b.txt data/an/n1_c.txt
