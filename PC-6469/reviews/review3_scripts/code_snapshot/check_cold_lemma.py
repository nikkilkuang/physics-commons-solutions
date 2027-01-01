#!/usr/bin/env python3
"""Lemma 5 of solution.md: every Kerr-AdS5 hole with |Omega_1|,|Omega_2|<=1 has kappa*=2 pi T* >= 1, and >= 2 if J2=0 (b=0); consequence: at fixed E,J2 the difference S-S*_K of any
configuration with one temperature T and Omega_1>1 falls with J1 as long as T<=T0 (T0=1/pi for J2=0, 1/2pi in general)."""
import numpy as np, sympy as sp, sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from gg_entropy import kerr, sstar_d
r,a,b=sp.symbols('r a b',positive=True); k=r*(1+r**2)*(1/(r**2+a**2)+1/(r**2+b**2))-1/r
# kappa* falls with a and b; |Omega_i|<=1 <=> a<=r^2 (or a<1 if r>1)
print('d kappa*/da =',sp.factor(sp.diff(k,a)))
print('r<=1: value at a=b=r^2:',sp.simplify(k.subs({a:r**2,b:r**2})),';  at a=r^2,b=0:',sp.simplify(k.subs({a:r**2,b:0})),'>=2')
print('r>=1: value at a=b=1:',sp.simplify(k.subs({a:1,b:1})),'>=1 ;  at a=1,b=0:',sp.simplify(k.subs({a:1,b:0})),'>=2')
rng=np.random.default_rng(0); n=2000000; R=10**rng.uniform(-3,2,n); A=np.minimum(R*R,1-1e-12)*rng.uniform(0,1,n)**.3; B=np.minimum(R*R,1-1e-12)*rng.uniform(0,1,n)**.3*(rng.uniform(size=n)<.7); E,J1,J2,S,T,O1,O2=kerr(R,A,B); assert (O1<=1+1e-9).all() and (O2<=1+1e-9).all()
print('sampled minimum of kappa*: %.4f (b>0), %.4f (b=0)'%(2*np.pi*T[B>0].min(),2*np.pi*T[B==0].min()))
# finite-difference test of the bound dS*/dJ1|_{E,J2} >= -1/T0 on S*_K itself, all phases
m=20000; d=10**rng.uniform(-1.5,2,m); j1=10**rng.uniform(-2,2.5,m); j2=10**rng.uniform(-2,2,m)*(rng.uniform(size=m)<.6); h=1e-4*np.minimum(d,j1)
s0,ph,_=sstar_d(d,j1,j2,True); s1=sstar_d(d-h,j1+h,j2); q=(s1-s0)/h; ok=np.isfinite(q); print('dS*/dJ1 at fixed E,J2: smallest value + 2 pi = %.3f (J2>0), + pi = %.4f (J2=0); phases %s'%((q[ok&(j2>0)]).min()+2*np.pi,q[ok&(j2==0)].min()+np.pi,dict(zip(*np.unique(ph,return_counts=True)))))
assert q[ok&(j2>0)].min()>-2*np.pi*(1+1e-3) and q[ok&(j2==0)].min()>-np.pi*(1+1e-3); print('ALL CHECKS PASSED')
