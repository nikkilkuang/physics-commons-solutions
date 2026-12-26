"""Mass formula on a manifold with a handle (Remark at the end of Section 9.2), tested on Misner's wormhole data: one asymptotically flat end,
M = R^3 # (S^1 x S^2), R=0, K=0, axisymmetric.  Coordinates: mu mod 2 mu0, 0<=eta<=pi, phi; infinity = the point (mu,eta)=(0,0).
  g = Psi^4 (dmu^2+deta^2+sin^2(eta) dphi^2),  Psi = sum_k d_k^(-1/2),  d_k = cosh(mu+2k mu0)-cos(eta);   m = 4 sum_{k>=1} 1/sinh(k mu0).
  rhobar = sum_k sin(eta)/d_k   is harmonic, vanishes on both components of the axis, and rhobar - rho -> 0 at infinity.
Claim:  16 pi m = 2 int |grad U|^2 dx + 8 pi^2 sum_i k_i rhobar(x_i),   U=log(rhobar/b), b=Psi^2 sin(eta),  x_i = zeros of d rhobar (order k_i).
Here there is one zero, on mu=mu0, of order 1.  The integral is cut off at distance 1e-6 from the point 'infinity' (relative error about 1e-6)."""
import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(v,'1')
import numpy as np
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss
def run(mu0,n):
    K=int(np.ceil(40/mu0))+2; ks=np.arange(-K,K+1)*2*mu0; x,w=leggauss(n); W=np.outer(w,w)
    def fields(mu,eta):
        mu,eta=np.asarray(mu,float)[...,None],np.asarray(eta,float)[...,None]
        d=2*(np.sinh((mu+ks)/2)**2+np.sin(eta/2)**2); sh=np.sinh(mu+ks); ce,se=np.cos(eta),np.sin(eta)
        return (se/d).sum(-1),(-se*sh/d**2).sum(-1),(ce/d-se**2/d**2).sum(-1),(d**-.5).sum(-1),(-.5*sh*d**-1.5).sum(-1),(-.5*se*d**-1.5).sum(-1)
    def box(m0,m1,e0,e1):                                        # int rhobar |grad U|^2 dmu deta over a rectangle
        MM,EE=np.meshgrid(m0+(m1-m0)*(x+1)/2,e0+(e1-e0)*(x+1)/2,indexing='ij'); rb,rm,re,Ps,Pm,Pe=fields(MM,EE)
        return (W*rb*((rm/rb-2*Pm/Ps)**2+(re/rb-2*Pe/Ps-np.cos(EE)/np.sin(EE))**2)).sum()*(m1-m0)*(e1-e0)/4
    s=min(mu0,1.); tot=box(0,s,s,np.pi)+(box(s,mu0,0,s)+box(s,mu0,s,np.pi) if mu0>s else 0)
    while s>1e-6: tot+=box(s/2,s,0,s/2)+box(s/2,s,s/2,s)+box(0,s/2,s/2,s); s/=2
    E=2*2*np.pi*tot                                              # dx = 2 pi rhobar dmu deta (conformal invariance), and the symmetry mu -> -mu
    f=lambda e: float(fields(mu0,e)[2]); es=np.linspace(1e-3,np.pi-1e-3,400); v=[f(e) for e in es]
    ro=[brentq(f,es[i],es[i+1]) for i in range(399) if v[i]*v[i+1]<0]; h=[float(fields(mu0,e)[0]) for e in ro]
    return 4*sum(1/np.sinh(k*mu0) for k in range(1,K+1)),E,h
ok=True
for mu0 in (1.,1.5,2.,3.):
    m,E,h=run(mu0,80); E2=run(mu0,60)[1]; lhs=16*np.pi*m; t=8*np.pi**2*sum(h); err=(2*E+t)/lhs-1; ok&=abs(err)<3e-6 and len(h)==1 and abs(E-E2)<1e-9*E
    print(f'mu0={mu0}: m={m:.7f} 16 pi m={lhs:.6f} | 2 int|grad U|^2={2*E:.6f}  8 pi^2 rhobar(x)={t:.6f}  sum={2*E+t:.6f}  rel.err={err:.1e} (quadrature change {abs(E/E2-1):.0e})')
print('ALL PASSED' if ok else 'FAILED')
