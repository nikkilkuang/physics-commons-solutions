#!/usr/bin/env python3
"""job lines for additional growth models (m=2, 3 and update probabilities p=1/4 (p1), 3/4 (p3), 7/8 (p7)) at d=4 or d=6, for the model comparison multi.py / hier.py. usage: q_multi.py D ; seeds spaced by 4099"""
import sys
D=int(sys.argv[1]); sd=[1005000000+D*10000000]; M=['2','3','0p3','1p1','1p3','1p7','2p3','2p7']
S={4:{24:('2,2,2,2 -T 1 -M 24 -K 4 -n2 18',1,240,.75),32:('4,4,2,2 -T 1 -M 32 -K 5 -n2 25',2,240,.75),48:('4,4,4,2 -T 1 -M 48 -K 7 -n2 52',4,600,.7)},
   6:{12:('2,2,2,2,2,2 -T 1 -M 12 -K 2 -n2 8',1,240,.75),16:('2,4,4,4,4,1 -T 1 -M 16 -K 3 -n2 16',2,480,.75),24:('2,4,4,4,4,1 -T 1 -M 12 -K 2 -n2 24',4,1080,.6)}}[D]
for L,(o,n,t,ev) in S.items():
    for m in M:
        for b in range(n): Lz=L**(2-1/D); sd[0]+=4099; print(f'1 | d{D}m{m}_L{L}_b{b} | bin3/rsos_d{D}m{m} -L {L} -s {o} -burn {int(5*Lz)} -n 100000000 -every {max(1,int(ev*Lz))} -seed {sd[0]} -tmax {t} -o data/d{D}/d{D}m{m}_L{L}_b{b}.bin')
