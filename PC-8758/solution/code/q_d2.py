#!/usr/bin/env python3
"""job lines: d=2 validation with the independent simulator (vecsim), and longer d=5 L=12,16 cross-checks of the bit-sliced code"""
sd=500
for m in (1,0):
    for L,K,n2,n,sec in ((16,3,9,1,120),(24,4,16,1,120),(32,5,25,1,120),(48,8,64,1,120),(64,10,100,1,120),(96,10,100,1,600),(128,10,100,1,600),(192,10,100,2,600),(256,10,100,3,600)):
        for i in range(n):
            sd+=1; Lz=L**1.61; print(f'1 | d2m{m}_L{L}_b{i} | bin4/vecsim_d2 -m {m} -L {L} -K {K} -n2 {n2} -burn {int(5*Lz)} -every {max(1,int(.75*Lz))} -n 100000000 -seed {sd} -tmax {sec} -o data/d2/d2m{m}_L{L}_b{i}.bin')
for m in (1,0):
    for L in (12,16): sd+=1; print(f'1 | x5m{m}_L{L} | bin4/vecsim_d5 -m {m} -L {L} -K 3 -n2 12 -burn {int(5*L**1.8)} -every {int(L**1.8)} -n 1000000 -seed {sd} -tmax 900 -o data/check/vec/x5m{m}_L{L}.bin')
