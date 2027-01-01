#!/usr/bin/env python3
"""Independent check of chi (deform_typeII.py; run '1 gen' and 'gen gen' first): exponents of the type II horizon at lambda=1/2 from the numerical linearisation of the full 5D equations
(thmF_modes.py) against the real roots n of chi_{n,l}(w;mu).   usage: deform_typeII_check.py PARITY      (+1: even l, -1: odd l)"""
import os
for _k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(_k,'1')      # must be set before numpy is loaded
import sys, pickle, numpy as np, mpmath as mp
par=int(sys.argv[1]); d0=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,d0)
from thmF_modes import NH, pencil, parity_columns, exponents_eig, ODD
lam=0.5; mu=2*lam/np.sqrt(3); B2=0.9; E2=1.5+(1-4*lam**2)*B2; w=E2/B2; N=30; o=np.ones(N); a2=1/((2-8/3*lam**2)*B2); B=np.sqrt(B2); best=None      # |Lambda|=1
for sg in (1,-1):                                                                                # relative sign of B and h (orientation convention of the numerical code)
    c=NH(N,lam,o,{'V':-2*E2*o,'H2':2*mu*B*o,'gxx':a2*o,'g11':a2*o,'g22':o,'av':np.sqrt(E2)*o},p=sg*B*a2); r=c.check()
    if best is None or r<best[0]: best=(r,c,sg)
print('lambda=1/2, w=%.6f: residual of the background %.0e (sign %d)'%(w,best[0],best[2])); num=exponents_eig(pencil(best[1],parity_columns(N,ODD['sq'],par)),0.3,2.6); mp.mp.dps=60; ex=[]
for l in range(1,14):
    if (-1)**l!=par: continue
    chi=pickle.load(open(os.path.join(d0,'chiII_%s_gen.pkl'%('1' if l==1 else 'gen')),'rb')); L=l*(l+1); co={}
    for k,(a,b) in chi.items(): co[k[0]]=co.get(k[0],0)+mp.mpf(a)/b*mp.mpf(L)**k[1]*(mp.mpf(mu**2))**(k[2]//2)*(mp.mpf(mu) if k[2]%2 else 1)*mp.mpf(w)**(k[3]//2)
    ex+=[float(z.real) for z in mp.polyroots([co.get(i,0) for i in range(max(co),-1,-1)],maxsteps=500,extraprec=400) if abs(z.imag)<1e-20 and 0.3<z.real<2.6]
if par==1: ex+=[(-1+np.sqrt(1+4*t/(2*w+4*mu**2)))/2 for t in np.roots([1,-(4*w+4*mu**2+4/3),16/3*(1-mu**2)*w]).real]     # l=0, part E
ex=sorted(z for z in ex if 0.3<z<2.6); print('numerical:',' '.join('%.6f'%z[0] for z in num)); print('roots of chi:',' '.join('%.6f'%z for z in ex))
print('largest distance of a numerical exponent (other than n=1) from the roots: %.1e ; of a root from the numerical exponents: %.1e'%(max(min(abs(z[0]-y) for y in ex) for z in num if abs(z[0]-1)>2e-3),max(min(abs(z[0]-y) for z in num) for y in ex)))
