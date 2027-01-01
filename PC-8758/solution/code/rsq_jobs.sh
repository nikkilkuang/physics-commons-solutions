#!/bin/bash
# runs of the plan steps D2 (random sequential updates, d = 4) and D1 (zero-temperature polymers, d = 5 and 6), 1 January 2027, 05:02 to 05:38 UTC. Record of the commands; running it again overwrites data/rsq and data/dp6.
cd .; python3 -m ziglang cc -O3 -march=cascadelake -DDD=4 -o bin5/rsq4 src/rsq.c -lm
# D m L burn(sweeps) every(sweeps) seconds seed
i=9001; for spec in 8:1:23:3 12:2:45:5 16:4:75:8 24:8:150:15; do IFS=: read L n tau ev <<< "$spec"; for k in $(seq 1 $n); do bin5/rsq4 4 1 $L $((tau*8)) $ev 480 $i > data/rsq/b1_L${L}_$k.txt & i=$((i+1)); done; done; wait
i=9101; for k in $(seq 1 16); do bin5/rsq4 4 1 32 2000 25 780 $i > data/rsq/b2_L32_$k.txt & i=$((i+1)); done; wait   # runs 9 to 16 were stopped after about one minute to free processors, their finished blocks are used
# polymer, d = 6 (program src/dp.c, compiled with -DD=6 as bin2/dp_d6)
r(){ bin2/dp_d6 -L $1 -s 2,2,2,2,2,2 -T 1 -M $2 -K $3 -n2 $4 -burn $5 -n 100000000 -every $6 -noise 0 -seed $7 -tmax $8 -o data/dp6/d6mdp0_L$1_b$9.bin & }
r 16 16 3 16 467 46 250120980 240 0; wait
r 8 8 2 8 133 13 250108683 200 0; r 12 12 2 8 277 27 250112782 400 0; r 16 16 3 16 467 46 250125079 560 1; r 16 16 3 16 467 46 250129178 560 2
j=0; for sd in 250137376 250141475 250145574 250149673 250153772 250157871; do r 24 12 2 24 976 130 $sd 600 $j; j=$((j+1)); done; wait
# polymer with the sum of two energies uniform on 0..15 (-noise 3), d = 5 and 6, started 05:27:53
r5(){ bin2/dp_d5 -L $1 -s $2 -T 1 -M $3 -K $4 -n2 $5 -burn $6 -n 100000000 -every $7 -noise 3 -seed $8 -tmax $9 -o data/dp3/d5mdp3_L$1_b${10}.bin; }
r6(){ bin2/dp_d6 -L $1 -s 2,2,2,2,2,2 -T 1 -M $2 -K $3 -n2 $4 -burn $5 -n 100000000 -every $6 -noise 3 -seed $7 -tmax $8 -o data/dp3/d6mdp3_L$1_b$9.bin; }
(r5 8 2,2,2,2,2 8 2 8 123 12 810008 150 0; r5 12 2,2,2,2,2 12 3 12 254 25 810012 440 0) & r5 16 2,2,2,2,2 16 3 14 424 42 810016 595 0 & r5 24 2,2,2,2,2 24 4 16 873 87 810024 595 0 & for k in 0 1 2 3; do r5 32 4,4,4,1,1 32 4 16 1459 145 $((810032+k)) 595 $k & done
(r6 8 8 2 8 133 13 820008 120 0; r6 12 12 2 8 277 27 820012 470 0) & for k in 0 1; do r6 16 16 3 16 467 46 $((820016+k)) 595 $k & done; for k in 0 1 2 3 4 5; do r6 24 12 2 24 976 130 $((820024+k)) 595 $k & done; wait
# short tests of the other energies (35 s: -noise 4, 5, 6, seeds 770000 + 100 noise + L; 60 s: -noise 1, 2, 3, seeds 780000 + 100 noise + L; d = 6, L = 8, 12, 16; -noise 2 stops with "8-bit range too small"), evaluation: src/dptest.py
# then: python3 src/rsqtab.py raw; python3 src/dpred.py 5:dp3 6:dp0 6:dp3
