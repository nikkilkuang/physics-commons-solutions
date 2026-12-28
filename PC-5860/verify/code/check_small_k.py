"""(H1),(H2) for small k directly from the spectrum of H_z (Galerkin in Jacobi polynomials, double precision), and comparison with
gamma_l+1/2 = alpha (l+1/2) + (Rbar/(2 alpha))/(l+1/2) + O(l^-3), Rbar in closed form (solution.md, (7.1), (7.2)).
step=n0 by default, step=1 for Theorem A, part 3 (k=n0 excluded in (H1)).   usage: check_small_k.py z n0 kmax [step]"""
import sys, numpy as np
from scipy.special import ellipk, ellipe
from check_matching import gammas, setup
z,n0,kmax=float(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); lam,q,E,_,al=setup(z); st=int(sys.argv[4]) if len(sys.argv)>4 else n0
L=int(kmax*st/al)+6; G=gammas(z,L+40)[:L-1]; l=np.arange(2,L+1); R=(4-4*q-3*lam-E/4+3.75*(1+q-2*ellipe(-q)/ellipk(-q)))/E
asy=al*(l+.5)+R/(2*al*(l+.5))-.5; e=(G-asy)*(l+.5)**3
print('z=%.10f alpha=%.10f; (gamma_l-asymptotic)*(l+1/2)^3 for l=5,20,60,%d: '%(z,al,L),['%.4f'%e[i-2] for i in (5,20,60,L)])
k=np.array([q for q in range(2,kmax+1) if q*st!=n0]); d1=np.array([np.min(np.abs(q*st-G)) for q in k]); i=np.argmin(k*d1)
print('(H1) min_{2<=k<=%d} k dist(k*%d,{gamma_l}) = %.5f at k=%d'%(kmax,st,(k*d1)[i],k[i]))
k=np.arange(1,kmax+1); m=np.round(k*st/al); d2=np.abs(k*st-al*m); i=np.argmin(k*d2); print('(H2) min_{1<=k<=%d} k |k*%d-alpha m|      = %.5f at k=%d'%(kmax,st,(k*d2)[i],k[i]))
