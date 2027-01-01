#!/usr/bin/env python3
"""forecast for the growth regime at d=3: w2(t) = A t^(2b)(1 + sum c_j t^-e_j) + C, v(t) = v0 + a t^(-2(1-al)/z)(1 + sum c'_j t^-e_j), b = al/(2-al), z = 2-al.
 errors: relative error of w2 (and of v - v0) = e0 (t/t0)^(d/2z) for the whole programme of runs. S1: al=.3135 + slow term; S2: al=.305 without. usage: fc_growth.py [e0 at t0=5000] [tmin] [tmax]"""
import sys,numpy as np
e0=float(sys.argv[1]) if len(sys.argv)>1 else 1e-3; tm=float(sys.argv[2]) if len(sys.argv)>2 else 32; tM=float(sys.argv[3]) if len(sys.argv)>3 else 5000; d=3; sl=.61/(2-.305)
t=np.exp(np.arange(np.log(tm),np.log(tM)+.01,.25)); al=.305; z=2-al; b=al/z; g=2*(1-al)/z; err=np.maximum(e0*(t/5000)**(d/2/z),5e-5)
# neighbouring times are correlated only weakly for w2 (memory over a factor of about 2 in t): enlarge errors by sqrt(2)
err=err*np.sqrt(2); db=2/(2-al)**2; dg=-2/z+2*(1-al)/z**2 # d g/d al
def blocks(terms_w,terms_v,pr):
    lt=np.log(t); W=[2*db*lt,np.ones_like(t),t**(-2*b)]+[t**-e for e in terms_w]; V=[-dg*lt,np.ones_like(t),t**g]+[t**-e for e in terms_v]; return W,V
def alerr(terms,use,pr=None):
    W,V=blocks([e for e in terms if abs(e-sl)>1e-9],terms,pr); n=len(t); cols=[]; P=[]
    if 'w' in use: cols+= [np.concatenate([c,0*t]) for c in W[1:]]; P+=[0,0]+[pr or 0 for e in terms if abs(e-sl)>1e-9]
    if 'v' in use: cols+= [np.concatenate([0*t,c]) for c in V[1:]]; P+=[0,0]+[pr or 0 for _ in terms]
    a=np.concatenate([W[0] if 'w' in use else 0*t,V[0] if 'v' in use else 0*t]); Q=np.array([a]+cols).T; w=np.concatenate([1/err,1/err]); Q=Q*w[:,None]; F=Q.T@Q+np.diag([0]+[1/p**2 if p else 0 for p in P]); sc=np.sqrt(np.diag(F)); return (np.linalg.inv(F/np.outer(sc,sc))/np.outer(sc,sc))[0,0]**.5
print(f'{len(t)} times {t[0]:.0f}-{t[-1]:.0f}, relative error {err[0]:.1e} to {err[-1]:.1e}')
tl=2*(1-al)/z; tk=2/z; t4=4/z
for nm,T in (('k^(2-2al), k^2',[tl,tk]),('+ slow k^.61',[sl,tl,tk]),('+ slow k^.61, k^2.8',[sl,tl,tk,2*tl]),('+ slow, k^2.8, k^4',[sl,tl,tk,2*tl,t4])):
    print(f"  terms {nm:28s} error of alpha: w2 {alerr(T,'w'):.4f}, v {alerr(T,'v'):.4f}, both {alerr(T,'wv'):.4f};  amplitudes with prior 1: w2 {alerr(T,'w',1.):.4f}, v {alerr(T,'v',1.):.4f}, both {alerr(T,'wv',1.):.4f}")
