#!/usr/bin/env python3
"""correlations between the powers of different orbits within the block means: average by |n|^2 classes for each set, and eigenvalue spectrum compared with that of independent data of the same size. usage: corrmat.py D m:L [m:L ..]"""
import sys,numpy as np
sys.path.insert(0,'./src'); from gls import read
D=int(sys.argv[1]); ed=[0,1.5,2.5,4.5,6.5,9.5,16.5,25.5,40]
for a in sys.argv[2:]:
    m,L=a.split(':'); o,B,W=read(D,m,int(L)); n2=np.array([sum(v*v for v in x) for x in o]); mu=(B*W[:,None]).sum(0)/W.sum(); Y=(B/mu-1)*np.sqrt(W)[:,None]; C=np.corrcoef(Y.T); n=len(W); c=np.digitize(n2,ed)-1; q=sorted(set(c)); print(f'd={D} m={m} L={L}: {n} blocks, {len(o)} orbits, noise per entry {1/np.sqrt(n):.3f}')
    print('     |n|^2  '+' '.join(f'{ed[j]+.5:5.0f}-{ed[j+1]-.5:<3.0f}' for j in q))
    for i in q:
        print(f'  {ed[i]+.5:4.0f}-{ed[i+1]-.5:<3.0f}   '+' '.join('%+8.3f '%np.mean([C[x,y] for x in np.where(c==i)[0] for y in np.where(c==j)[0] if x!=y]) if len([1 for x in np.where(c==i)[0] for y in np.where(c==j)[0] if x!=y]) else '     -   ' for j in q))
    ev=np.linalg.eigvalsh(C)[::-1]; rng=np.random.default_rng(1); e0=np.linalg.eigvalsh(np.corrcoef(rng.normal(size=(n,len(o))).T))[::-1]; print('  eigenvalues:',' '.join('%.2f'%v for v in ev[:8]),'| independent data:',' '.join('%.2f'%v for v in e0[:8]))
