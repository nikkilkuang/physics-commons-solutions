"""exact test of the 4th-order formula: scalar perturbation g*(V_1+V_-1)/sqrt2 of dimension x -> 1 = mass term of a free Dirac fermion; E(theta)=-sum_k sqrt(k^2+m^2), k in Z+1/2+theta."""
import os
import sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import kjs; from mpmath import zeta,psi
from multiprocessing import Pool
kjs.PAR.update(nc=24,ns=8,nr=12,h=.22,h1=.15)
def f(a): x,th=a; return x,th,kjs.coef(x,f'g{th}','SS')[0]['row'].real,*(lambda r:(r[0]['row'].real,max(r[1]['row'])))(kjs.coef(x,f'g{th}','SSSS'))
if __name__=='__main__':
    ths=(0.,.2); xs=(.96,.98,1.02,1.04); R={(r[0],r[1]):r[2:] for r in Pool(3).map(f,[(x,t) for t in ths for x in xs])}
    ex2=lambda t:-.5*(2*psi(0,.5)-psi(0,.5+t)-psi(0,.5-t)); ex4=lambda t:(zeta(3,.5+t)+zeta(3,.5-t))/8
    ext=lambda v:(4*(v[1]+v[2])-(v[0]+v[3]))/6      # Richardson in (x-1)^2
    d2=ext([R[x,.2][0]-R[x,0.][0] for x in xs]); m2=float(d2/ex2(.2)); print('m^2/g^2 from second order: %.8f'%m2)
    for t in ths: v=ext([R[x,t][1] for x in xs]); print('theta=%.1f  E4 (KLT) %.8f   exact %.8f   (values at x=%s: %s; residual poles %.0e)'%(t,v,ex4(t)*m2**2,xs,['%.6f'%R[x,t][1] for x in xs],max(R[x,t][2] for x in xs)))
