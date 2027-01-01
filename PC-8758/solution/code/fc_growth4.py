#!/usr/bin/env python3
"""forecast for growth fits with a slow term k^ws in the spectrum, in the correct form. P(k) ~ k^-(d+2a)(1 + b k^ws + sum c_j k^wj) integrated down to kap(t) = (31/t)^(1/z):
   w2 = A [ kap^-2a + b 2a Lam(kap) + sum_j c_j 2a/(2a-wj) kap^(wj-2a) ] + C ,  Lam = (kap^(ws-2a) - 1)/(2a - ws)  -> ln(1/kap) for ws = 2a.
 prints error of alpha for several priors of b, and the alpha that a fit WITHOUT slow term returns when the truth is b=.18, alpha=a1.
 usage: fc_growth4.py d a1 noise t0 ns budget_core_h tmin tmax prior_c"""
import sys,numpy as np
d=int(sys.argv[1]); a1=float(sys.argv[2]); s0,t0,ns,B,tm,tM,pr=[float(x) for x in sys.argv[3:10]]; B*=3600
z=2-a1; t=np.exp(np.linspace(np.log(tm),np.log(tM),int(np.log(tM/tm)/.23)+1)); V=B/(tM*ns*1e-9)/2+np.where(t<=tM/3,B/(tM/3*ns*1e-9)/2,0); e=np.maximum(s0*(t/t0)**(d/2/z)/np.sqrt(V),2e-5)*2**.5
def parts(al,ws):
    z=2-al; k=(31/t)**(1/z); p=2*al; Lam=np.log(1/k) if abs(ws-p)<1e-6 else (k**(ws-p)-1)/(p-ws); wj=[2-2*al,2-al,2.]; return k**-p,p*Lam,[k**(w-p) for w in wj]
def setup(al,ws,slow,pb):
    L,S,cs=parts(al,ws); cols=[L,np.ones_like(t)]+cs+([S] if slow else []); P=[0,0]+[1/pr**2]*3+([1/pb**2 if pb else 0] if slow else []); return np.array(cols).T,np.array(P)
def chi(y,al,ws,slow,pb):
    X,P=setup(al,ws,slow,pb); W=1/(e*parts(a1,ws)[0])**2; F=(X*W[:,None]).T@X+np.diag(P); sc=np.sqrt(np.diag(F)); c=np.linalg.solve(F/np.outer(sc,sc),X.T@(W*y)/sc)/sc; r=y-X@c; return (r*r*W).sum()+(P*c*c).sum()
def best(y,ws,slow,pb):
    g=np.linspace(a1-.08,a1+.08,161); v=np.array([chi(y,x,ws,slow,pb) for x in g]); i=int(np.argmin(v)); i=min(max(i,1),159); h=g[1]-g[0]; d2=(v[i+1]+v[i-1]-2*v[i])/h**2; return g[i]-(v[i+1]-v[i-1])/2/h/d2,(2/d2)**.5,v[i]
print(f"d={d} t={tm:.0f}-{tM:.0f}, {B/3600:.0f} core-h, rel. error at tmax {e[-1]/2**.5:.1e}, prior of c_j {pr}")
for ws in (.4,2*a1,.8,1.,1.2):
    L,S,cs=parts(a1,ws); y=L+.18*S+1.0; b0=best(y,ws,False,0); print(f"  slow k^{ws:.2f}: truth alpha={a1}, b=.18: fit without slow term {b0[0]:.4f}({b0[1]*1e4:.0f}) chi2 {b0[2]:.1f};",'  error of alpha with slow term, prior of b .1/.3/1/free:',' '.join(f"{best(y,ws,True,p)[1]:.4f}" for p in (.1,.3,1.,0)))
