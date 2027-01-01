#!/usr/bin/env python3
"""tilt velocity: v(u) table and quartic fit. usage: tilt_an.py D m tag L[,L2..] [umax] [order]"""
import sys,glob,re,numpy as np
D=int(sys.argv[1]); m=sys.argv[2]; tag=sys.argv[3]; Ls=[int(x) for x in sys.argv[4].split(',')]; umax=float(sys.argv[5]) if len(sys.argv)>5 else 9; order=int(sys.argv[6]) if len(sys.argv)>6 else 4
def vel(fn,g=4):
    x=np.loadtxt(fn); t=x[:,0]; h=x[:,1:]; n=(len(t)-1)//g*g; idx=np.arange(0,n+1,g); dh=np.diff(h[idx],axis=0)/np.diff(t[idx])[:,None]
    v=((h[idx[-1]]-h[0])/(t[idx[-1]]-t[0])).mean(); return v,dh.std(ddof=1)/np.sqrt(dh.size),t[-1]
rows=[]
for L in Ls:
    G={}
    for tg in tag.split('+'):
        for f in sorted(glob.glob(f'./data/tilt/{tg}_d{D}m{m}_L{L}_*.txt')):
            U=tuple(int(x) for x in re.search(r'_L\d+_([\d_]+)(\.\d+)?\.txt',f).group(1).split('_'))
            try: G.setdefault(U,[]).append(vel(f))
            except Exception as ex: print('skip',f,ex)
    for U,V in G.items():
        u=np.array(U)/L; w=np.array([1/v[1]**2 for v in V]); rows.append((L,U,(u**2).sum(),(u**4).sum(),(u**6).sum(),(w*np.array([v[0] for v in V])).sum()/w.sum(),1/np.sqrt(w.sum()),0))
for L in Ls:
    R=[r for r in rows if r[0]==L]; r0=[r for r in R if r[2]==0]
    if not r0: continue
    v0=r0[0][5]; e0=r0[0][6]
    print(f'D={D} m={m} L={L} v0={v0:.6f}({e0:.6f})')
    for r in sorted(R,key=lambda r:(r[2],r[3])):
        if r[2]>0: q=(1-r[5]/v0)/r[2]; print(f'   U={r[1]} u2={r[2]:.4f} u4/u2^2={r[3]/r[2]**2:.3f} v={r[5]:.6f}({r[6]:.6f}) (1-v/v0)/u2={q:.5f}({np.hypot(r[6],e0)/v0/r[2]:.5f})')
    S=[r for r in R if r[2]<=umax]; X=[[1,r[2],r[2]**2,r[3]] for r in S]
    if order>=6: X=[x+[r[2]**3,r[2]*r[3]]+([r[4]] if order>=7 else []) for x,r in zip(X,S)]
    X=np.array(X); y=np.array([r[5] for r in S]); w=1/np.array([r[6] for r in S]); A=X*w[:,None]; C=np.linalg.pinv(A.T@A); p=C@(A.T@(y*w)); chi=((y-X@p)*w)**2; e=np.sqrt(np.diag(C))
    a,b,c=p[1]/p[0],p[2]/p[0],p[3]/p[0]; iso=b+3/(D+2)*c
    print(f'   fit (|u|^2<={umax}, order {order}): v0={p[0]:.6f} a={a:.4f}({e[1]/p[0]:.4f}) b[u2^2]={b:.4f}({e[2]/p[0]:.4f}) c[u4]={c:.4f}({e[3]/p[0]:.4f}) chi2/ndf={chi.sum():.1f}/{len(S)-X.shape[1]}  -> iso b+3c/(d+2)={iso:.4f}, iso/a={iso/a:.4f}, cubic c/a={c/a:.4f}')
