#!/usr/bin/env python3
"""static runs at d=2 with block cumulants (Step N: skewness method where alpha is known): pure m=0,1 and p-=1/32. seeds spaced by 4099"""
z=2-.3869; S={16:('2,2',16,3,9),24:('2,2',24,5,25),32:('4,4',32,5,25),48:('4,4',48,8,64),64:('4,4',64,10,100),96:('4,4',96,12,144),128:('8,8',128,12,144),192:('8,8',96,12,144),256:('8,8',128,12,144)}; T={16:(20,1),24:(20,1),32:(40,1),48:(40,1),64:(100,1),96:(200,1),128:(400,1),192:(500,2),256:(500,3)}; j=0
for L in sorted(S,reverse=True):
    for m in ('0','0e5','1','1e5'):
        s,M,K,n2=S[L]; sec,n=T[L]; u=L**z
        for i in range(n): j+=1; print(f'1 | d2s_m{m}_L{L}_b{i} | bin3/st_d2m{m} -L {L} -s {s} -T 1 -M {M} -K {K} -n2 {n2} -burn {int(6*u)} -n 100000000 -every {round(.76*u)} -seed {1150000000+4099*j} -tmax {sec} -o data/d2s/d2m{m}_L{L}_b{i}.bin')
