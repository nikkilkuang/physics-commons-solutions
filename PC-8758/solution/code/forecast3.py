#!/usr/bin/env python3
"""Fisher forecast with corrections that are functions of k only: ln P = 2a lnL + A_m + s_n + (iso terms: k^wt, k^2, k^4) + K4*(k^wt, k^2, k^4) + K4^2 k^(2wt) + K6 k^4, coefficients per model.
usage: forecast3.py D kmax 'm:L:hours,...' ; s per unit and burn-in from the table below; error model relerr = 2.5/sqrt(N*mult/2*|n|^z) (floor 2e-4)"""
import sys,itertools,numpy as np
Z={4:1.747,5:1.785,6:1.82}; AL={4:.25,5:.2,6:1/6}
U={(4,0):{16:4e-4,24:1.6e-3,32:4e-3,48:.015,64:.046,96:.41,128:2.14,192:27.,256:195},(4,1):{16:8e-4,24:3e-3,32:7e-3,48:.02,64:.064,96:.74,128:3.94,192:48,256:327},
   (5,0):{12:4e-4,16:2.2e-3,24:.014,32:.039,48:.756,64:5.63,96:131,128:900},(5,1):{12:6e-4,16:3e-3,24:.02,32:.058,48:1.6,64:15.9,96:339,128:2500},
   (6,0):{8:1e-4,12:2e-3,16:.013,24:.228,32:2.12,48:75.5,64:900},(6,1):{8:2e-4,12:3e-3,16:.02,24:.59,32:5.73,48:215,64:3000}}
def orbits(D,K,n2max):
    out={}
    def rec(j,last,rem,cur):
        if j==D:
            if any(cur): 
                o=tuple(cur); from_=1; import math
                c=math.factorial(D)
                for v in set(o): c//=math.factorial(o.count(v))
                out[o]=c*2**sum(1 for v in o if v)
            return
        for v in range(min(last,int(rem**.5)),-1,-1): rec(j+1,v,rem-v*v,cur+[v])
    rec(0,K,n2max,[]); return out
def forecast(D,kmax,runs,terms,share=True,floor=2e-4,prior=None):
    z=Z[D]; Lmax=max(L for _,L,_ in runs); K=int(kmax*Lmax/(2*np.pi)); orb=orbits(D,K,int((kmax*Lmax/(2*np.pi))**2)); rows=[]
    for m,L,h in runs:
        u=U[(D,m)][L]; nrep=max(1,min(16,int(3600*h/u/10))); N=max(0.0,3600*h/u-5*nrep); 
        if N<=0: N=0.3*3600*h/u
        for o,c in orb.items():
            nn=np.sqrt(sum(v*v for v in o)); k=2*np.pi*nn/L
            if k<=kmax: rows.append((m,L,o,k,np.hypot(2.5/np.sqrt(N*c/2*nn**z),floor)))
    cnt={}
    for r in rows: cnt.setdefault(r[2],set()).add(r[1])
    rows=[r for r in rows if len(cnt[r[2]])>1]; ob=sorted({r[2] for r in rows}); oi={o:i for i,o in enumerate(ob)}; ms=sorted({r[0] for r in rows}); w=2-2*AL[D]
    # eliminate s_n analytically: within each orbit subtract the weighted mean
    X=[];W=[];G=[]
    for m,L,o,k,e in rows:
        n2=sum(v*v for v in o); K4=sum(v**4 for v in o)/n2**2-3/(D+2); K6=sum(v**6 for v in o)/n2**3-15/((D+2)*(D+4))
        b={'iw':k**w,'i2':k*k,'i4':k**4,'cw':K4*k**w,'c2':K4*k*k,'c4':K4*k**4,'q':K4*K4*k**(2*w),'h':K6*k**4}
        X.append([2*np.log(L)]+[float(m==q) for q in ms[1:]]+[b[t]*(m==q) for t in terms for q in ms]); W.append(1/e**2); G.append(oi[o])
    X=np.array(X);W=np.array(W);G=np.array(G); sw=np.bincount(G,W); 
    for c in range(X.shape[1]): X[:,c]-=(np.bincount(G,W*X[:,c])/sw)[G]
    F=(X*W[:,None]).T@X; 
    if prior is not None:
        for q,t in enumerate(terms):
            if t in prior:
                for a in range(len(ms)): i=len(ms)+q*len(ms)+a; F[i,i]+=1/prior[t]**2
    return np.sqrt(np.linalg.pinv(F,rcond=1e-14)[0,0]),len(rows)
if __name__=='__main__':
    D=int(sys.argv[1]); kmax=float(sys.argv[2]); runs=[(int(a),int(b),float(c)) for a,b,c in (x.split(':') for x in sys.argv[3].split(','))]
    for T in ('i2,cw','i2,i4,cw,c4','iw,i2,i4,cw,c4','iw,i2,i4,cw,c2,c4,q','iw,i2,i4,cw,c2,c4,q,h'):
        s,n=forecast(D,kmax,runs,T.split(',')); s2,_=forecast(D,kmax,runs,T.split(','),prior={'iw':.05,'i2':.2,'i4':.05,'cw':.8,'c2':.3,'c4':.3,'q':.3,'h':.5}); print(f'  d={D} k<={kmax} [{T}] sigma(alpha)={s:.5f}  with weak priors {s2:.5f}  rows {n}')
