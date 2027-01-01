#!/usr/bin/env python3
"""How much does alpha depend on the treatment of the set with the largest size? The set (D, m, L) is read again from the raw runs with other block lengths, with more of the start left out, with one run alone, or with inflated errors; all other sets stay as in data/red.
 Printed: forms (a) and (b2) for every variant. usage: topcheck.py D m L Lmin [kmax]"""
import sys,glob,os,numpy as np
sys.path.insert(0,'./src'); from gls import Data,Fit,read; from ana import load
D=int(sys.argv[1]); m=sys.argv[2]; L=int(sys.argv[3]); Lm=int(sys.argv[4]); km=float(sys.argv[5]) if len(sys.argv)>5 else .8
PT=['i2','i4~.05','cw','c4~.3','iw~.1']; SD=(.005,.01,.015,.02,.03,.04,.05,.07,.1); S0={(q,l):r for q in ('1','0') for l in (8,12,16,24,32,48,64,96,128,192,256) for r in [read(D,q,l)] if r is not None}
def raw(pat,skip=0.0,blen=3.0):
    l,c,B,W,info=load(pat,skip=skip,blen=blen); c=[str(x) for x in c]; i=[k for k,x in enumerate(c) if x[0]=='P']; return [tuple(int(v) for v in c[k][1:].split('.')) for k in i],B[:,i].astype(float),W
def fit(S):
    X=Data(D,['1','0'],sorted({l for _,l in S}),sets=S); F=Fit(X,X.select(kmax=km,Lmin=Lm)); o=[F.run(PT+t,sds=SD) for t in ([],['i0.5~.3'])]; return o,len(F.y)
P=f'./data/d{D}/d{D}m{m}_L{L}_b'; fs=sorted(glob.glob(P+'*.bin')); A=S0[(m,L)]; V=[('as used (data/red)',A),('without this set',None)]
def length(f,n,skip=0.0): # true length of a time block in L^z: ana.load makes at most 64 blocks per run (files with 8 and more replicas: one block per replica)
    from rd import read as rr; d,c,a=rr(f); R=a.shape[1]; return a.shape[0]*(1-skip)*int(d['every'])/(n/(R if R>=8 else 1))/L**(2-1/D)
same=[]
for bl in (2.0,4.0,5.0):
    r=raw(P+'*.bin',blen=bl)
    if len(r[2])==len(A[2]) and r[1].shape==A[1].shape and np.allclose(r[1],A[1]): same.append(bl); continue
    V.append((f'blocks of {bl} L^z',r))
for sk in (.1,.2): V.append((f'first {int(100*sk)} % of every run left out as well',raw(P+'*.bin',skip=sk)))
if len(fs)<=4:
    for f in fs: r=raw(f,blen=1.5); V.append((os.path.basename(f)[:-4]+f' alone, blocks of {length(f,len(r[2])):.1f} L^z',r))
for g in (1.3,1.6): mu=(A[1]*A[2][:,None]).sum(0)/A[2].sum(); V.append((f'errors of this set times {g}',(A[0],mu+g*(A[1]-mu),A[2])))
print(f'| d = {D}, m = {m}, L = {L}: treatment | blocks | points in the fit | (a) | chi^2/ndf | (b2) | chi^2/ndf |\n|---|---|---|---|---|---|---|')
for n,r in V:
    S=dict(S0)
    if r is None: S.pop((m,L))
    else: S[(m,L)]=r
    (a,b),N=fit(S); print(f"| {n} | {'-' if r is None else len(r[2])} | {N} | {a['alpha']:.4f}({a['err']:.4f}) | {a['c2']:.0f}/{a['nd']} | {b['alpha']:.4f}({b['err']:.4f}) | {b['c2']:.0f}/{b['nd']} |",flush=True)
if same: print(f'\nBlocks of '+', '.join(str(x) for x in same)+' L^z were asked for as well, but give the same blocks as used'+(f': a run is divided into at most 64 blocks, here {length(fs[0],64):.0f} L^z long.' if len(A[2])==64*len(fs) else '.'))
