#!/usr/bin/env python3
"""stationarity in time: the stationary part of every production run of one set is cut into nt equal parts; mean over the runs of each part relative to the overall mean, error from the scatter between the runs.
 usage: lastblock.py D m L nt [pattern]"""
import sys,glob,numpy as np
sys.path.insert(0,'./src'); from rd import read
D=int(sys.argv[1]); m=sys.argv[2]; L=int(sys.argv[3]); nt=int(sys.argv[4]); pat=sys.argv[5] if len(sys.argv)>5 else 'b'
F=sorted(glob.glob(f'./data/d{D}/d{D}m{m}_L{L}_{pat}[0-9]*.bin')); T=[]; ev=None
for f in F:
    d,c,a=read(f); ev=int(d['every']); n=len(a)//nt*nt; T.append((n,a[len(a)-n:])) # runs contain only the stationary part (burn-in is not written)
nmin=min(n for n,_ in T); names=['w2']+[x for x in c if x[0]=='P' and sum(int(v)**2 for v in x[1:].split('.')) in (1,2,3,4,5,6,8)]; ix=[c.index(x) for x in names]; Lz=L**(2-1/D)
A=np.array([[a.mean(1)[i*(len(a)//nt):(i+1)*(len(a)//nt)][:,ix].mean(0) for i in range(nt)] for _,a in T]) # run, part, quantity
mu=A.mean((0,1)); R=A/mu; m_=R.mean(0); e=R.std(0,ddof=1)/np.sqrt(len(R)); print(f'd={D} m={m} L={L}: {len(F)} runs, {nt} parts of about {np.mean([len(a)//nt for _,a in T])*ev/Lz:.1f} L^z each')
for j,x in enumerate(names):
    z=(m_[:,j]-1)/e[:,j]; print(f'{x:12s}'+' '.join(f'{100*(v-1):+6.2f}({100*s:.2f})' for v,s in zip(m_[:,j],e[:,j]))+f'   chi2 {(z**2).sum()*(nt-1)/nt:.1f}/{nt-1}')
s=m_[:,1:]-1; w=1/e[:,1:]**2; print('all modes   '+' '.join(f'{100*(s[i]*w[i]).sum()/w[i].sum():+6.2f}' for i in range(nt)))
