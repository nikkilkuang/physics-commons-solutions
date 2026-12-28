"""Numerical test of Theorem 2, part 3 (solution.md 3.5) on the floating-point non-LCF solutions at the physical coupling M = 4 with cone angle 2 pi/K on the dual circle.
Only field values are used; derivatives by 6th-order finite differences.  lambda = mu = 2, g = e^{-4 phi} ghat, u = e^phi, N = length of the rotation field.
States: data/wedge_state_*.pkl (wedge_states.py, one tip per wedge, residual about 1e-5) and the last states of the branches of wedge_table.py (less accurate).
Prints max P with P = |dN|^2 + lam N^2/4 (must be <= 1), min and max of kappa (part 2 and 3 predict kappa >= -1 when the centre O is the only off-axis critical point and a maximum),
kappa near O and the value N^2(mu/u^2 - 3 lam/2) at O (dN = 0 there by symmetry).      usage: check_ring_num.py [npts]"""
import os; os.environ.setdefault('OMP_NUM_THREADS','2')
import sys, glob, pickle, numpy as np
_a=sys.argv; sys.argv=['x']
from verify_full import fields, co, off
from ddwedge import DD
sys.argv=_a; npts=int(sys.argv[1]) if len(sys.argv)>1 else 4000; c2=np.array([1/90,-3/20,3/2,-49/18,3/2,-3/20,1/90]); lam=mu=2.0; bad=0
def scal(D,c,S,C):
    g,ph=fields(D,c,S,C); return np.exp(-4*ph)*g[0],np.exp(-2*ph)*np.sqrt(g[2]),np.exp(ph)              # h = H(dS^2+dC^2), N, u
def d12(f,S,C,h):
    X=[f(S+a*h,C) for a in off]; Y=[f(S,C+a*h) for a in off]; s=lambda w,T: sum(x*t for x,t in zip(w,T)); return s(co,X)/h,s(co,Y)/h,(s(c2,X)+s(c2,Y))/h**2
rng=np.random.default_rng(1); h=2e-3
for f in sorted(glob.glob('../data/wedge_*_lev1.pkl')):
    s=pickle.load(open(f,'rb')); D=DD(**s['spec']); c=s['c']; S=rng.uniform(-5,5,npts); C=rng.uniform(0.02,np.pi/2-0.02,npts); k=np.abs(S+1j*C)>0.05; S,C=S[k],C[k]
    H,N,u=scal(D,c,S,C); nx,ny,_=d12(lambda a,b:scal(D,c,a,b)[1],S,C,h); P=(nx**2+ny**2)/H+lam*N**2/4
    def lw(a,b): H,N,u=scal(D,c,a,b); return np.log(H/N**2)
    kap=-0.5*N**2/H*d12(lw,S,C,h)[2]; e=np.array([0.05]); H0,N0,u0=scal(D,c,e*0+1e-3,e*0+1e-3); ko=N0[0]**2*(mu/u0[0]**2-1.5*lam); i=np.argmin(np.abs(S+1j*C))
    print('%-22s K %.5f tip %.4f  max P-1 = %+.1e  min kappa+1 = %+.1e  max kappa+1 = %.4f  kappa+1 at O from the formula %.4f, at the sample point next to O (|zeta|=%.3f) %.4f'%(os.path.basename(f),s['K'],s['phi'] if np.isscalar(s['phi']) else float(np.ravel(s['phi'])[0]),P.max()-1,kap.min()+1,kap.max()+1,ko+1,abs(S[i]+1j*C[i]),kap[i]+1)); bad+=(P.max()>1+1e-5)
sys.exit(bool(bad))
