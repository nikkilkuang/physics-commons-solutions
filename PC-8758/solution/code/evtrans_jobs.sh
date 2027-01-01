#!/bin/bash
# commands of the short runs with larger evaporation rates at d = 4 and d = 3 (src/evtrans.py); programs: src/rsos_ev.c with -DEV=2,3,4 . usage: evtrans_jobs.sh | xargs -P 3 -I{} bash -c "{}"
# short runs at d = 4 with larger evaporation rates; stationary widths and lowest modes
s=881004099
for L in 8 16 24 32; do case $L in 8) a="-s 1,2,2,2 -M 8 -K 3 -n2 8 -burn 400 -every 60 -tmax 20";; 16) a="-s 2,2,2,2 -M 16 -K 3 -n2 12 -burn 1200 -every 253 -tmax 30";; 24) a="-s 2,2,2,2 -M 24 -K 4 -n2 18 -burn 2600 -every 386 -tmax 45";; 32) a="-s 4,4,2,2 -M 32 -K 5 -n2 25 -burn 4600 -every 426 -tmax 70";; esac
for v in m1e2 m1e3 m1e4 m0e3 m0e4; do s=$((s+4099)); echo "nice -n 10 bin3/ev_d4$v -L $L ${a} -T 1 -n 100000000 -seed $s -o data/evtrans/d4${v}_L${L}_b0.bin > data/evtrans/d4${v}_L${L}.log 2>&1"; done; done
# short runs at d = 3 with larger evaporation rates; stationary widths and lowest modes
s=883004099
for L in 16 32 64; do case $L in 16) a="-s 4,4,4 -M 16 -K 3 -n2 12 -burn 2000 -every 250 -tmax 12";; 32) a="-s 4,4,4 -M 32 -K 5 -n2 25 -burn 4000 -every 480 -tmax 25";; 64) a="-s 4,4,4 -M 64 -K 9 -n2 50 -burn 9000 -every 1100 -tmax 80";; esac
for v in m1e2 m1e3 m1e4 m0e3 m0e4; do s=$((s+4099)); echo "nice -n 10 bin3/ev_d3$v -L $L ${a} -T 1 -n 100000000 -seed $s -o data/evtrans/d3${v}_L${L}_b0.bin > data/evtrans/d3${v}_L${L}.log 2>&1"; done; done
