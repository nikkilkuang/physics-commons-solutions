#!/usr/bin/env python3
"""widths of zero-temperature polymers (src/dp.c, data/red/d<D>m<model>_L*.npz; model dp0: site energies uniform on 0..15, dp3: sum of two such energies): which alpha do simple forms of w2(L) allow? chi^2 is minimised over the amplitudes (linear) for every
 fixed alpha between 0.002 and 0.62 in steps of 0.00002 (a first version with steps of 0.001 missed narrow minima; found by the check reviews/review_delta3.md).
 forms: constant: C + A L^(2 alpha);  correction factor: A L^(2 alpha) (1 + B L^-(2 - 2 alpha));  both. usage: dpprof.py D:model:Lmin,Lmin [...]"""
import sys,os,numpy as np
G=np.arange(.002,.62001,2e-5); NM={'dp0':'uniform, 16 levels','dp3':'sum of two'}
print('| d | site energies | sizes | form of w^2(L) | alpha at the minima of chi^2 (chi^2) | degrees of freedom | alpha with chi^2 within 1 of the lowest value | within 4 |\n|---|---|---|---|---|---|---|---|')
def seg(ok):
    i=np.flatnonzero(ok); o=[]
    for s in np.split(i,np.flatnonzero(np.diff(i)>12)+1): # a gap of up to 12 steps (0.00024) is not shown: for 'both' two terms coincide at alpha = 1/2
        a,b=G[s[0]],G[s[-1]]; lo='below 0.01' if s[0]==0 else None; k=3 if b-a<.02 and not lo else 2; o.append(f'{(a+b)/2:.3f}' if b-a<.004 and not lo else lo if lo and b<.01 else (lo or f'{a:.{k}f}')+' to '+(f'{b:.{k}f}' if b<.6199 else 'above 0.62'))
    return ', '.join(o)
for a in sys.argv[1:]:
    D,mod,Lm=a.split(':'); T=[]
    for L in (8,12,16,24,32):
        p=f'./data/red/d{D}m{mod}_L{L}.npz'
        if not os.path.exists(p): continue
        z=np.load(p); c=[str(x) for x in z['cols']]; B=z['B'][:,c.index('w2')]; W=z['W']; mu=(B*W).sum()/W.sum(); n=len(W); T.append((L,mu,np.sqrt(((W*(B-mu))**2).sum()*n/(n-1))/W.sum()))
    T=np.array(T)
    for lo in [int(x) for x in Lm.split(',')]:
        L,y,e=T[T[:,0]>=lo].T; x=G[:,None]; one=np.ones((len(G),len(L)))
        for name,F in (('constant',[one,L**(2*x)]),('correction factor',[L**(2*x),L**(4*x-2)]),('constant and correction factor',[one,L**(2*x),L**(4*x-2)])):
            k=len(F); nd=len(L)-k-1
            if nd<1: continue
            A=np.stack(F,-1)/e[:,None]; A/=np.sqrt((A**2).sum(1,keepdims=True)); Q,_=np.linalg.qr(A); r=y/e; c2=(r**2).sum()-((Q.transpose(0,2,1)@r)**2).sum(1)
            if k==3: c2[abs(G-.5)<1e-4]=np.inf
            m=c2.min(); f=np.where(np.isfinite(c2),c2,1e9); mi=[i for i in range(len(G)) if f[i]<=m+4 and f[i]<=f[max(0,i-60):i+61].min()]; q=[]
            for i in mi:
                if not q or G[i]-G[q[-1]]>.004: q.append(i)
            s=', '.join(('below 0.01' if i==0 else f'{G[i]:.3f}')+f' ({f[i]:.1f})' for i in q); print(f'| {D} | {NM[mod]} | {lo}-{int(L[-1])} | {name} | {s} | {nd} | {seg(c2<=m+1)} | {seg(c2<=m+4)} |')
