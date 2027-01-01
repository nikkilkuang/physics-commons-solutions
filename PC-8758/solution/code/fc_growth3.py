#!/usr/bin/env python3
"""forecast for growth-regime runs in d dimensions from the measured noise per run.
 w2(t) = A t^(2b)(1 + sum c_j t^-e_j) + C ; third cumulant k3(t) = B t^(3b)(1 + sum d_j t^-e_j) + C3 ; b = al/(2-al), z = 2-al.
 usage: fc_growth2.py d alpha noise(t0) t0 cost_ns budget_core_h tmin tmax [prior width of c_j]
 The budget is shared between times so that every time gets volume V(t) ~ t^-g (long runs measure all earlier times too)."""
import sys,numpy as np
d=int(sys.argv[1]); al=float(sys.argv[2]); s0=float(sys.argv[3]); t0=float(sys.argv[4]); ns=float(sys.argv[5]); B=float(sys.argv[6])*3600; tm=float(sys.argv[7]); tM=float(sys.argv[8]); pr=float(sys.argv[9]) if len(sys.argv)>9 else 1.
z=2-al; b=al/z; t=np.exp(np.arange(np.log(tm),np.log(tM)+.01,np.log(tM/tm)/round(np.log(tM/tm)/.25)))
def V_for(tl): return B/(len(tl))/(np.array(tl)*ns*1e-9) # equal budget to each run length
lens=[tM] if tM/tm<8 else [tM,tM/3] ; Vl=V_for(lens); V=sum(np.where(t<=T*1.001,v,0) for T,v in zip(lens,Vl))
e2=np.maximum(s0*(t/t0)**(d/2/z)/np.sqrt(V),2e-5)*np.sqrt(2); e3=e2*3.7 # sqrt2: correlation between neighbouring times; k3: measured ratio
db=2/(2-al)**2; tl=2*(1-al)/z; tk=2/z
print(f"d={d} alpha={al} b={b:.4f}; {len(t)} times {tm:.0f}-{tM:.0f}; volume at tmax {Vl[0]:.2e} sites; rel. error w2: {e2[0]/2**.5:.1e} .. {e2[-1]/2**.5:.1e}")
def err(use,terms,fr,ex=()):
    lt=np.log(t); n=len(t); cols=[]; P=[]; a=[]
    y=[]; 
    if 'w' in use: y.append(2*db*lt/e2)
    if 'k' in use: y.append(3*db*lt/e3)
    m=len(y); a=np.concatenate(y); Z=np.zeros(n)
    def put(i,c,p): v=[Z]*m; v[i]=c; cols.append(np.concatenate(v)); P.append(p)
    i=0
    if 'w' in use:
        put(i,1/e2,0); put(i,t**(-2*b)/e2,0)
        for e in list(terms)+list(ex): put(i,(t/31)**-e/e2,0 if fr else 1/pr**2)
        i+=1
    if 'k' in use:
        put(i,1/e3,0); put(i,t**(-3*b)/e3,0)
        for e in list(terms)+list(ex): put(i,(t/31)**-e/e3,0 if fr else 1/pr**2)
    Q=np.array([a]+cols).T; F=Q.T@Q+np.diag([0]+P); sc=np.sqrt(np.diag(F)); return (np.linalg.inv(F/np.outer(sc,sc))/np.outer(sc,sc))[0,0]**.5
for nm,T in (('t^-tl',[tl]),('t^-tl, t^-1',[tl,1.]),('t^-tl, t^-1, t^-2/z',[tl,1.,tk]),('t^-tl,t^-1,t^-2/z,t^-2tl',[tl,1.,tk,2*tl]),('+ slow t^-.35 (k^.6)',[tl,1.,.6/z])):
    print(f"   {nm:26s}: free: w2 {err('w',T,1):.4f}, w2+k3 {err('wk',T,1):.4f};  prior {pr}: w2 {err('w',T,0):.4f}, k3 {err('k',T,0):.4f}, w2+k3 {err('wk',T,0):.4f}")
