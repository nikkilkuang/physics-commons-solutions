#!/usr/bin/env python3
"""old (aliascorr_v1) and new aliasing correction for all sets with block averages, and a direct estimate that takes S(k) of the mode itself from the measured full-spectrum data at L=16 (scaled with the bulk power law)"""
import sys,numpy as np
sys.path.insert(0,'./src'); import aliascorr as N, aliascorr_v1 as O
from rd import read
def pr(D,m,L,M,orbs): print(f'd={D} m={m} L={L} M={M}: '+'  '.join(f"{''.join(map(str,o))}: old {100*O.eps(D,m,L,M,o):.4f} new {100*N.eps(D,m,L,M,o):.4f} %" for o in orbs))
z=lambda D,*v:tuple(v)+(0,)*(D-len(v))
for D,S in ((5,((48,24),(64,32),(96,32))),(6,((32,16),(48,16))),(4,((96,48),(128,64),(192,64)))):
    for m in '01':
        for L,M in S: pr(D,m,L,M,[z(D,1),z(D,1,1),z(D,2),z(D,2,1,1),z(D,3),z(D,4),z(D,2,2,2,2) if D>3 else z(D,2,2)])
print('ln S at small k: measured (L=16, one site per block) - continuation')
for D in (4,5,6):
    for m in '01':
        d,c,a=read(f'./data/alias/full_d{D}m{m}.bin'); L=int(d['L']); q=[]
        for i,x in enumerate(c):
            if x[0]!='P': continue
            n=np.array([int(v) for v in x[1:].split('.')]); k=2*np.pi*n/L
            if 0<(k**2).sum()<0.8: q.append((''.join(map(str,n)),float(np.log(a[:,:,i].mean()*L**D)-N.lnS(D,m,k)),float(np.log(a[:,:,i].mean()*L**D)-O.lnS(D,m,k))))
        print(f'  d={D} m={m}: '+'  '.join(f'{n} {u:+.2f} (old {v:+.2f})' for n,u,v in q[:6]))
