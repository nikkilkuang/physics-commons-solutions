#!/usr/bin/env python3
"""job lines for the strong-disorder models at d=3 (Step K1): rsos.c -DFLG=2 (a quarter of the sites wait, period Q=8) and -DFLG=3 (an eighth, Q=16), zero temperature exactly. burn-in 13 L^z sweeps, one record per 2 L^z (time unit about 2.8 L^z); seeds spaced by 4099"""
z=2-1/3; S={16:('2,2,2',3,12),24:('2,2,2',4,20),32:('4,4,4',5,30),48:('4,4,4',7,64),64:('4,4,4',9,100)}; base=1090000000; j=0
for m,f,Q in ((0,2,8),(1,3,16),(1,2,8),(0,3,16)):
    for L,n,sec in ((64,4,600),(48,2,400),(32,1,240),(24,1,120),(16,1,60)):
        u=L**z; s,K,n2=S[L]
        for i in range(n): j+=1; print(f'1 | d3m{m}f{f}q{Q}_L{L}_b{i} | bin3/fl_d3m{m}f{f} -L {L} -s {s} -T 1 -M {L} -K {K} -n2 {n2} -burn {int(13*u)} -n 100000000 -every {round(2*u)} -Q {Q} -seed {base+4099*j} -tmax {sec} -o data/d3/d3m{m}f{f}q{Q}_L{L}_b{i}.bin')
