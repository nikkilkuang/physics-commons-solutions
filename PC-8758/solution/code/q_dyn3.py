#!/usr/bin/env python3
"""job lines for the relaxation-time runs at d=3 (Step K5). usage: q_dyn3.py model L:nproc:seconds,... [first run number]    model = m0, m1 (pure, rsos_dyn.c) or m0e5, m1e5, m0e4 ... (evaporation, rsos_evdyn.c)
 sampling step 0.047 L^z sweeps (z=5/3), blocks of 200 steps, burn-in 5 L^z, seeds spaced by 4099"""
import sys
mod=sys.argv[1]; D=3; z=2-1/D; base={'m0':1610000000,'m1':1640000000,'m0e5':1670000000,'m1e5':1700000000,'m0e4':1730000000,'m1e4':1760000000}[mod]; b0=int(sys.argv[3]) if len(sys.argv)>3 else 0
S={16:'2,2,2 -M 16',24:'2,2,2 -M 24',32:'2,2,2 -M 16',48:'2,2,4 -M 24',64:'4,4,4 -M 32',96:'4,4,4 -M 24',128:'4,8,8 -M 32',192:'8,8,8 -M 48'}
exe='bin3/dyn_d3'+mod if 'e' not in mod else 'bin3/evdyn_d3'+mod
for a in sys.argv[2].split(','):
    L,n,sec=map(int,a.split(':')); u=L**z; ev=max(1,round(.047*u))
    for i in range(b0,b0+n): print(f'1 | y3{mod}_L{L}_c{i} | {exe} -L {L} -s {S[L]} -T 1 -K 3 -n2 9 -na 9 -burn {int(5*u)} -n 100000000 -every {ev} -nav 20 -nblk 200 -seed {base+4099*(L*200+i)} -tmax {sec} -o data/dyn/y3{mod}_L{L}_c{i}.bin -dyn data/dyn/y3{mod}_L{L}_c{i}.dyn')
