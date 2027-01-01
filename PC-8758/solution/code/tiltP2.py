#!/usr/bin/env python3
"""response of the mode powers to a mean slope at d=2 (runs of q_tiltP2.py) and flatness of k^2 P(k) at d=1. usage: tiltP2.py L"""
import sys,glob,re,numpy as np
def rd(f): l=open(f).read().split('\n'); M=[tuple(int(v) for v in x.split('.')) for x in l[0].split(' modes ')[1].split()]; x=np.array([[float(v) for v in q.split()] for q in l[1:] if q]); return M,x[:,1:]
L=int(sys.argv[1])
for m in ('1','0'):
    R={}
    for f in glob.glob(f'./data/tilt/P2_d2m{m}_L{L}_*.txt'): U=tuple(int(x) for x in re.search(rf'_L{L}_([\d_]+)\.txt',f).group(1).split('_')); R[U]=rd(f)
    M=R[(0,0)][0]; orb={}
    for i,n in enumerate(M): orb.setdefault(tuple(sorted((abs(v) for v in n),reverse=True)),[]).append(i)
    O=sorted(orb,key=lambda o:sum(v*v for v in o)); av=lambda P: np.array([P[:,orb[o]].mean(1) for o in O]).T; A0=av(R[(0,0)][1]); m0=A0.mean(0); e0=A0.std(0,ddof=1)/np.sqrt(len(A0))/m0
    print(f'd=2 m={m} L={L} k: '+' '.join(f'{".".join(map(str,o))}:{2*np.pi*np.sqrt(sum(v*v for v in o))/L:.2f}' for o in O))
    for U in sorted(R,key=lambda u:sum(v*v for v in u)):
        if sum(U)==0: continue
        A=av(R[U][1]); mu=A.mean(0); e=A.std(0,ddof=1)/np.sqrt(len(A))/mu; u2=sum((v/L)**2 for v in U); r=np.log(mu/m0)/u2; s=np.hypot(e,e0)/u2; w=1/s[:4]**2; print(f'  u={tuple(v/L for v in U)} u^2={u2:.4f}: '+' '.join(f'{a:+.2f}({b:.2f})' for a,b in zip(r,s))+f'   mean of the first four {(r[:4]*w).sum()/w.sum():+.2f}({w.sum()**-.5:.2f})')
for m in ('0','1'):
    F=glob.glob(f'./data/tilt/P1_d1m{m}_L256_0_r*.txt')
    if not F: continue
    X=[rd(f) for f in F]; P=np.vstack([x[1] for x in X]); n=np.array([a[0] for a in X[0][0]]); k=2*np.pi*n/256; y=P*256*k**2; mu=y.mean(0); e=y.std(0,ddof=1)/np.sqrt(len(y))/mu; g=[(1,4),(5,8),(9,14),(15,20),(21,30),(31,40)]; print(f'd=1 m={m}: ln(k^2 P L) - ln at the first group, k = '+' '.join(f'{k[a-1:b].mean():.2f}: {np.log(mu[a-1:b]).mean()-np.log(mu[0:4]).mean():+.4f}({np.sqrt((e[a-1:b]**2).sum())/(b-a+1):.4f})' for a,b in g)); G=np.array([np.ones_like(k),k,k*k,k**4]).T/e[:,None]; C=np.linalg.inv(G.T@G); p=C@(G.T@(np.log(mu)/e)); print(f'     fit ln = c + a k + b k^2 + c k^4: a = {p[1]:+.4f}({C[1,1]**.5:.4f}), b = {p[2]:+.4f}({C[2,2]**.5:.4f}), c {p[3]:+.3f}, chi2 {(((np.log(mu)-np.array([np.ones_like(k),k,k*k,k**4]).T@p)/e)**2).sum():.0f}/{len(k)-4}')
