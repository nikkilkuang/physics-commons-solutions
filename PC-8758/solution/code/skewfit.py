#!/usr/bin/env python3
"""alpha-free test for slow corrections inside single models: skewness S_q (or kurtosis K_q) of block-averaged heights at fixed number q of blocks per side,
 S_q(m,L) = S*_q + sum_p a_{q,m,p} (q/L)^p ; S*_q common to all models (universal), amplitudes free per q and model.
 usage: skewfit.py D models q-list minblock [K] ; prints (i) one free power common to all, (ii) expected powers 2-2alpha and 2 with an additional slow term"""
import sys,numpy as np
sys.path.insert(0,'./src'); from skewq import skq
from scipy.optimize import minimize_scalar
D=int(sys.argv[1]); ms=sys.argv[2].split(','); qs=[int(x) for x in sys.argv[3].split(',')]; lb=float(sys.argv[4]); kur=len(sys.argv)>5 and sys.argv[5]=='K'; w=2-2/D
pts=[]
for q in qs:
    for m in ms:
        for L in (8,12,16,24,32,48,64,96,128,192):
            if L/q<lb or L%q: continue
            r=skq(D,m,L,q)
            if r: pts.append((q,m,L,r[2] if kur else r[0],r[3] if kur else r[1]))
cnt={}
for p in pts: cnt[p[:2]]=cnt.get(p[:2],0)+1
pts=[p for p in pts if cnt[p[:2]]>=2]; y=np.array([p[3] for p in pts]); e=np.array([p[4] for p in pts]); keys=sorted({p[:2] for p in pts})
def fit(powers,priors=None):
    cols=[]; names=[]; pr=[]
    for q in qs:
        if any(p[0]==q for p in pts): cols.append([float(p[0]==q) for p in pts]); names.append(f'S*{q}'); pr.append(0)
    for i,pw in enumerate(powers):
        for k in keys: cols.append([float(p[:2]==k)*(p[0]/p[2])**pw for p in pts]); names.append((k,pw)); pr.append(1/priors[i]**2 if priors and priors[i] else 0)
    A=np.array(cols).T; N=(A.T/e**2)@A+np.diag(pr); C=np.linalg.pinv(N,rcond=1e-14); b=C@(A.T@(y/e**2)); r=y-A@b; c2=(r**2/e**2).sum()+(np.array(pr)*b**2).sum(); nf=len(y)-sum(1 for x in pr if x==0); return b,np.sqrt(np.diag(C)),c2,nf,names,C
print(f'd={D} {"kurtosis" if kur else "skewness"}; models {ms}, q={qs}, block size >= {lb:g}; {len(pts)} points; expected powers {w:.2f} and 2')
g=lambda p: fit([p])[2]
P=np.arange(.2,3.01,.05); v=np.array([g(p) for p in P]); i=v.argmin(); o=minimize_scalar(g,bounds=(max(.1,P[i]-.1),P[i]+.1),method='bounded'); p0=o.x; c0=o.fun
def edge(s):
    x=p0
    while 0.05<x<5 and g(x)-c0<1: x+=s*.01
    return x-p0
b,s,c2,nf,nm,_=fit([p0]); print(f' one free power: p = {p0:.2f} ({edge(1):+.2f}/{edge(-1):+.2f}), chi2 {c2:.1f}/{nf-1};  '+'  '.join(f'{n} {x:+.4f}({z*1e4:.0f})' for n,x,z in zip(nm,b,s) if isinstance(n,str)))
for pw,prr in (([w],None),([2.],None),([1.07],None),([.4],None),([w,4.],[None,20.]),([w,2.],None),([w,2.,4.],[None,None,20.])):
    try: b,s,c2,nf,nm,_=fit(pw,prr)
    except Exception as ex: print(pw,ex); continue
    if nf<0: continue
    print(f' powers {[round(x,2) for x in pw]}: chi2 {c2:.1f}/{nf};  '+'  '.join(f'{n} {x:+.4f}({z*1e4:.0f})' for n,x,z in zip(nm,b,s) if isinstance(n,str)))
for ps in (1.07,.4):
    for base,pb in (([w],[None]),([w,4.],[None,20.]),([w,2.],[None,1.])):
        b,s,c2,nf,nm,C=fit(base+[ps],pb+[None]) ; b0,s0,c0_,nf0,_,_=fit(base,pb)
        ii=[j for j,n in enumerate(nm) if not isinstance(n,str) and n[1]==ps]; W=np.linalg.pinv(C[np.ix_(ii,ii)]); mv=(W@b[ii]).sum()/W.sum(); 
        print(f' slow term (q/L)^{ps} added to {[round(x,2) for x in base]}: common value {mv:+.3f}({1/np.sqrt(W.sum()):.3f}), single: '+' '.join(f'{nm[j][0]}{b[j]:+.3f}({s[j]:.3f})' for j in ii[:8])+f'; chi2 {c0_:.1f}->{c2:.1f}')
