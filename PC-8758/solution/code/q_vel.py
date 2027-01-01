#!/usr/bin/env python3
"""job lines for velocity-shift runs (mean height only, bin4/vel_d*m*). usage: q_vel.py D seconds [models] [seed]"""
import sys
D=int(sys.argv[1]); sec=float(sys.argv[2]); ms=(sys.argv[3] if len(sys.argv)>3 else '0,1').split(','); sd=int(sys.argv[4]) if len(sys.argv)>4 else 700000+1000*D
one=','.join(['1']*D); two=lambda k:','.join(['2']*k+['1']*(D-k))
plan={5:[(6,one,1,.2),(8,two(5),1,.8),(10,one,1,1),(12,two(5),2,1),(16,two(5),2,1),(20,two(5),2,1)],
      4:[(6,one,1,.1),(8,two(4),1,.4),(10,one,1,.5),(12,two(4),2,1),(16,two(4),2,1),(20,two(4),2,1),(24,two(4),1,1)],
      6:[(6,one,1,.3),(8,two(6),1,1.),(10,one,2,1),(12,two(6),3,1),(16,two(6),2,1)]}[D]
for m in ms:
    for L,s,n,f in plan:
        for i in range(n):
            sd+=4099; Lz=L**(2-1/D); print(f'1 | v{D}m{m}_L{L}_{i} | bin4/vel_d{D}m{m} -L {L} -s {s} -T 1 -M 2 -burn {int(10*Lz)} -every {int(16*Lz)} -n 100000000 -seed {sd} -tmax {sec*f:.0f} -vel -o data/vel/d{D}m{m}_L{L}_v{i}.txt')
