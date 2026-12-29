"""Independent check of cross_interface.py, part A.

A medium A = diag(C, 1/C) in (log r, theta) on 1 < r < R is a radial stretch: with it the surface is conformal to the core with the
flat end glued directly to r = 1, and |Upsilon| = R^(1/C) on r = R.  So the critical point crosses r = R exactly at C* = log R/log r_c,
r_c = radius of the critical point of the core with the flat end attached at r = 1.  Here r_c is computed on the core alone.
Compare with the crossing found in cross_interface_A_out.txt: [20.22234, 20.22284] (level 1), [20.14353, 20.14402] (level 2).
Run: python3 check_crossing_value.py
"""
import numpy as np
from orbit_fem import Orbit
import cross_interface as ci
def core(k, Nt, ta=.08, L=.6, tc=1.40):
    seg=[(np.log(ci.r0),np.log(.9),20*k),(np.log(.9),np.log(ci.rs),8*k),(np.log(ci.rs),0.,3*k)]
    x=np.concatenate([np.linspace(a,b,n+1)[:-1] for a,b,n in seg]+[[0.]])
    ks=28*k; n=int(round(L/np.pi*Nt)); a1=int(round(ta/np.pi*Nt)); a2=int(round((tc-L/2)/np.pi*Nt))
    return Orbit(ci.r0,1.,len(x)-1,Nt,handles=[(ks,a1,ks,a2,n,'tube')],x=x)
for k in (1,2):
    o=core(k,400*k); A=np.zeros((o.Nx,o.Nt,3)); A[...,0]=A[...,1]=1; o.solve(A)
    best=None
    for r in (1.03,1.07,1.12):
        for th in np.linspace(.05,3.1,60):
            W,res=o.newton(r*np.exp(1j*(np.pi/2-th)),80)
            if res<1e-9 and W.real>0 and abs(W)>1.0 and (best is None or abs(W)>abs(best)): best=W
    print(k,o.ndof,'r_c =',abs(best),'theta =',np.pi/2-np.angle(best),' predicted C* = log R/log r_c =',np.log(ci.R)/np.log(abs(best)))
