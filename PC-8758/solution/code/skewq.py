#!/usr/bin/env python3
"""skewness and kurtosis of block-averaged heights at a fixed number q of blocks per side: S_q = <b3>/<b2>^1.5, K_q = <b4>/<b2>^2 - 3 (ratios of averages over blocks and time). Universal in the limit L -> infinity, free of alpha; their L dependence is a pure correction to scaling.
 usage: skewq.py D models L-list q-list ; errors: jackknife over the time blocks of data/red. Function skq(D,m,L,q) -> (S,eS,K,eK) for import."""
import sys,os,numpy as np
R=os.environ.get('REDDIR','./data/red').rstrip('/')+'/'
def load(D,m,L):
    f=f'{R}d{D}m{m}_L{L}.npz'
    if not os.path.exists(f): return None
    z=np.load(f,allow_pickle=False); return {str(c):i for i,c in enumerate(z['cols'])},z['B'],np.asarray(z['W'],float)
def jk(B,W,fun):
    S=(W[:,None]*B).sum(0); w=W.sum(); f0=fun(S/w); J=np.array([fun((S-W[i]*B[i])/(w-W[i])) for i in range(len(B))]); n=len(B); h=w/W; # delete-one jackknife with unequal weights (Busing et al.)
    ps=h[:,None]*f0-(h[:,None]-1)*J; m=n*f0-((1-W/w)[:,None]*J).sum(0); v=((ps-m)**2/(h[:,None]-1)).sum(0)/n; return f0,np.sqrt(v),J
def skq(D,m,L,q,full=False):
    d=load(D,m,L)
    if d is None: return None
    c,B,W=d
    if f'b{q}_2' not in c: return None
    X=B[:,[c[f'b{q}_2'],c[f'b{q}_3'],c[f'b{q}_4']]]; f,e,J=jk(X,W,lambda a: np.array([a[1]/a[0]**1.5,a[2]/a[0]**2-3])); return (f[0],e[0],f[1],e[1]) if not full else (f,e,J)
if __name__=='__main__':
    D=int(sys.argv[1]); ms=sys.argv[2].split(','); Ls=[int(x) for x in sys.argv[3].split(',')]; qs=[int(x) for x in sys.argv[4].split(',')]
    for q in qs:
        print(f'q={q}   (S_q, K_q)')
        for m in ms:
            o=[]
            for L in Ls:
                r=skq(D,m,L,q)
                if r: o.append(f'L={L}: {r[0]:+.4f}({r[1]*1e4:.0f}) {r[2]:+.4f}({r[3]*1e4:.0f})')
            print(f'  m={m:6s}','  '.join(o))
