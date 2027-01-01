#!/usr/bin/env python3
"""paired response of ln P_n and ln|S_q|, ln K_q to temperature (common random numbers): d ln X = ln X(T)/X(0) with paired jackknife over blocks (replica x time block).
 usage: tpratio.py D L-list tag[,tag] [dir] [skip]"""
import sys,glob,numpy as np; sys.path.insert(0,'./src'); from ana import read
def paired(D,L,tags,ref='t00',dr='./data/tp',skip=0.,nb=16):
    """returns names, dict tag -> (value, error, jackknife matrix)"""
    X={t:[] for t in [ref]+tags}; c0=None
    for f in sorted(glob.glob(f'{dr}/d{D}m{ref}_L{L}_b*.bin')):
        for t in X:
            d,c,a=read(f.replace(f'm{ref}_',f'm{t}_')); a=a[int(skip*a.shape[0]):]; n=a.shape[0]//nb*nb; X[t].append(a[:n].reshape(nb,n//nb,a.shape[1],-1).mean(1).reshape(-1,a.shape[2])*1.0); c0=c
    X={t:np.concatenate(v) for t,v in X.items()}; Pn=[c for c in c0 if c[0]=='P']; q=[int(c[1:-2]) for c in c0 if c[0]=='b' and c.endswith('_2')]; ix={c:i for i,c in enumerate(c0)}
    def f(m): return np.concatenate([np.log(m[...,[ix[c] for c in Pn]]),np.log(np.abs(m[...,[ix[f'b{k}_3'] for k in q]]))-1.5*np.log(m[...,[ix[f'b{k}_2'] for k in q]])],-1)
    out={}
    for t in tags:
        A,B=X[t],X[ref]; n=len(A); v=f(A.mean(0))-f(B.mean(0)); J=f((A.sum(0)-A)/(n-1))-f((B.sum(0)-B)/(n-1)); Z=(J-J.mean(0))*((n-1)/n)**.5; out[t]=(v,(Z**2).sum(0)**.5,Z)
    return Pn+[f'S{k}' for k in q],out
if __name__=='__main__':
    D=int(sys.argv[1]); tags=sys.argv[3].split(','); dr=sys.argv[4] if len(sys.argv)>4 else './data/tp'; sk=float(sys.argv[5]) if len(sys.argv)>5 else 0.
    for L in [int(x) for x in sys.argv[2].split(',')]:
        nm,o=paired(D,L,tags,dr=dr,skip=sk)
        for t in tags:
            v,e,_=o[t]; k2={n:sum(int(x)**2 for x in n[1:].split('.')) if n[0]=='P' else 0 for n in nm}; print(f'L={L} {t}: '+' '.join(f'{n} {v[i]:+.4f}({e[i]:.4f})' for i,n in enumerate(nm) if n[0]=='S' or (k2[n]<=4)))
