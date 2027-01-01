#!/usr/bin/env python3
"""job lines for the time-correlation runs (rsos_dyn.c). usage: q_dyn.py D m L:nproc:seconds,...   sampling step 0.047 L^z sweeps (z=2-1/D), blocks of 200 steps, seeds spaced by 4099"""
import sys
D,m=int(sys.argv[1]),int(sys.argv[2]); z=2-1/D; base={4:1310000000,5:1210000000,6:1410000000,2:1510000000,3:1610000000}[D]+m*30000000
S={2:{8:'1,1 -M 8',12:'1,1 -M 12',16:'1,1 -M 16',24:'1,1 -M 24',32:'1,1 -M 16',48:'1,1 -M 24',64:'1,1 -M 16',96:'1,1 -M 24',128:'1,1 -M 16',192:'2,2 -M 24'},
   3:{8:'1,1,1 -M 8',12:'1,1,1 -M 12',16:'2,2,2 -M 16',24:'2,2,2 -M 12',32:'2,2,2 -M 16',48:'2,2,4 -M 16',64:'4,4,4 -M 16'},
   4:{8:'1,1,2,2 -M 8',12:'2,2,2,2 -M 12',16:'2,2,2,2 -M 16',24:'2,2,2,2 -M 12',32:'4,4,2,2 -M 16',48:'4,4,4,2 -M 16',64:'8,16,4,1 -M 16'},
   6:{8:'1,1,2,2,2,2 -M 8',12:'2,2,2,2,2,2 -M 12',16:'2,4,4,4,4,1 -M 16',24:'2,4,4,4,4,1 -M 12'},
   5:{8:'1,1,2,2,2 -M 8',12:'1,2,2,2,2 -M 12',16:'1,4,4,2,2 -M 8',24:'2,4,4,4,4 -M 12',32:'4,8,8,2,1 -M 16',48:'8,8,8,1,1 -M 16'}}
T={2:{},3:{},4:{64:' -tb 8 -tw 16'},6:{},5:{32:' -tb 4 -tw 8',48:' -tb 4 -tw 8'}}
for a in sys.argv[3].split(','):
    L,n,sec=map(int,a.split(':')); u=L**z; ev=max(1,round(.047*u)); tag='c' if len(sys.argv)<5 else sys.argv[4]
    for i in range(n): sd=base+4099*(L*200+i+(0 if tag=='c' else 100)); print(f'1 | y{D}m{m}_L{L}_{tag}{i} | bin3/dyn_d{D}m{m} -L {L} -s {S[D][L]} -T 1 -K 3 -n2 9 -na 9 -burn {int(5*u)} -n 100000000 -every {ev} -nav 20 -nblk 200 -seed {sd} -tmax {sec}{T[D].get(L,"")} -o data/dyn/y{D}m{m}_L{L}_{tag}{i}.bin -dyn data/dyn/y{D}m{m}_L{L}_{tag}{i}.dyn')
