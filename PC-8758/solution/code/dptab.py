#!/usr/bin/env python3
"""table of the widths of the zero-temperature polymers (data/red/d<D>m<model>_L*.npz). usage: dptab.py D:model [...]"""
import sys,os,numpy as np
NM={'dp0':('uniform on 0 to 15',21.25),'dp3':('sum of two, each uniform on 0 to 15',42.5)}
print('| d | site energies | variance of one site energy | w^2, L = 8 | L = 12 | L = 16 | L = 24 | L = 32 | growth from L = 8 to the largest size |\n|---|---|---|---|---|---|---|---|---|')
for a in sys.argv[1:]:
    D,mod=a.split(':'); r=[]; M=[]
    for L in (8,12,16,24,32):
        p=f'./data/red/d{D}m{mod}_L{L}.npz'
        if not os.path.exists(p): r.append('-'); continue
        z=np.load(p); c=[str(x) for x in z['cols']]; B=z['B'][:,c.index('w2')]; W=z['W']; mu=(B*W).sum()/W.sum(); n=len(W); e=np.sqrt(((W*(B-mu))**2).sum()*n/(n-1))/W.sum(); M.append((mu,e)); k=3 if e>=.0015 else 4; r.append(f'{mu:.{k}f}({e*10**k:.0f})')
    g=M[-1][0]-M[0][0]; eg=np.hypot(M[-1][1],M[0][1]); k=2 if eg>=.015 else 3
    print(f'| {D} | {NM[mod][0]} | {NM[mod][1]} | '+' | '.join(r)+f' | {g:.{k}f}({eg*10**k:.0f}) |')
