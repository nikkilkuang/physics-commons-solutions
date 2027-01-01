#!/usr/bin/env python3
"""static runs with weak evaporation at d=3 (p-=1/32, m=0; Step K5): many modes and block cumulants, same splits as the pure runs. seeds spaced by 4099"""
z=2-1/3; S={16:('2,2,2',3,12),24:('2,2,2',4,20),32:('4,4,4',5,30),48:('4,4,4',7,64),64:('4,4,4',9,100),96:('8,8,4',12,200)}; base=1120000000; j=0
for L,n,sec in ((96,2,720),(64,4,600),(48,2,400),(32,2,200),(24,1,150),(16,1,100)):
    u=L**z; s,K,n2=S[L]
    for i in range(n): j+=1; print(f'1 | d3m0e5_L{L}_b{i} | bin3/ev_d3m0e5 -L {L} -s {s} -T 1 -M {L} -K {K} -n2 {n2} -burn {int(5.5*u)} -n 100000000 -every {round(.76*u)} -seed {base+4099*j} -tmax {sec} -o data/d3/d3m0e5_L{L}_b{i}.bin')
