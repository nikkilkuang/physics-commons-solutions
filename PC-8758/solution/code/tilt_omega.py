#!/usr/bin/env python3
"""independent information on the correction exponent from the tilt velocity v(u) (full covariance, tiltdata.py).
 (1) free power: v/v0 = 1 - a u^2 - [b + c K(u)] |u|^p + higher analytic invariants (Gaussian priors); omega = (p-2)(1-alpha)
 (2) slow term next to the analytic series: a u^2 [1 + s |u|^(om/(1-alpha)) + t K(u) |u|^(om/(1-alpha))].
 usage: tilt_omega.py D m tags L [alpha]"""
import sys,numpy as np
sys.path.insert(0,'./src'); from tiltdata import load
D=int(sys.argv[1]); m=sys.argv[2]; tags=sys.argv[3]; L=int(sys.argv[4]); al=float(sys.argv[5]) if len(sys.argv)>5 else 1/D
U,v,C=load(D,m,tags,L); U=np.array(U); s0=v[np.argmin((U**2).sum(1))]; y=v/s0; Q=np.linalg.inv(np.linalg.cholesky(C/s0**2)); u2=(U**2).sum(1); K=np.where(u2>0,(U**4).sum(1)/np.maximum(u2,1e-30)**2-3/(D+2),0.0)
def parts(n,mx=None):
    if n==0: yield (); return
    for k in range(min(n,mx or n),0,-1):
        for r in parts(n-k,k): yield (k,)+r
inv=lambda n:[np.array([np.prod([(q**(2*k)).sum() for k in p]) for q in U]) for p in parts(n)]
def fit(cols,pr):
    X=Q@np.array(cols).T; g=np.array([1/q**2 if q>0 else 0.0 for q in pr]); F=X.T@X+np.diag(g); Ci=np.linalg.pinv(F); p=Ci@(X.T@(Q@y)); r=Q@y-X@p; return (r@r)+(p*p*g).sum(),r@r,p,np.sqrt(np.diag(Ci)),np.linalg.slogdet(F)[1]
print(f'd={D} m={m} L={L}: {len(v)} tilt vectors, |u|max={np.sqrt(u2.max()):.2f}, relative errors {np.sqrt(np.diag(C)).min()/s0:.1e}..{np.sqrt(np.diag(C)).max()/s0:.1e}')
P=np.arange(2.4,6.5,.05)
for N,sig in ((3,.5),(4,.5),(5,.5),(5,1.0)):
    hi=[c for n in range(3,N+1) for c in inv(n)]; R=[fit([np.ones_like(u2),u2,u2**(p/2),K*u2**(p/2)]+hi,[0,0,0,0]+[sig]*len(hi)) for p in P]; c=np.array([r[0]+0*r[4] for r in R]); w=np.exp(-(c-c.min())/2); w/=w.sum(); mean=(w*P).sum(); sd=np.sqrt((w*(P-mean)**2).sum()); f4=fit([np.ones_like(u2),u2,u2**2,K*u2**2]+hi,[0,0,0,0]+[sig]*len(hi)); ch=lambda p:fit([np.ones_like(u2),u2,u2**(p/2),K*u2**(p/2)]+hi,[0,0,0,0]+[sig]*len(hi))[0]
    print(f'  free power, analytic terms to order {2*N} (prior {sig}): p={mean:.2f}({sd:.2f}) -> omega={(mean-2)*(1-al):.2f}({sd*(1-al):.2f}); chi2+prior at best {c.min():.1f}, at p=4 {f4[0]:.1f}, at p corresponding to omega=1.0/0.5: {ch(2+1/(1-al)):.1f}/{ch(2+.5/(1-al)):.1f}; a={-f4[2][1]:.4f}({f4[3][1]:.4f}) iso={-f4[2][2]:.4f}({f4[3][2]:.4f}) cubic={-f4[2][3]:.4f}({f4[3][3]:.4f})')
for N,sig in ((4,.5),(5,.5)):
    an=[c for n in range(1,N+1) for c in inv(n)]; pa=[sig if sum(p)>=3 else 0 for n in range(1,N+1) for p in parts(n)]
    for om in (.5,1.0):
        q=2+om/(1-al); r=fit([np.ones_like(u2)]+an+[u2**(q/2),K*u2**(q/2)],[0]+pa+[0,0]); r1=fit([np.ones_like(u2)]+an+[u2**(q/2)],[0]+pa+[0]); a=-r[2][1]; print(f'  slow term omega={om}, analytic order {2*N}: s={-r[2][-2]/a:+.2f}({r[3][-2]/a:.2f}) t={-r[2][-1]/a:+.2f}({r[3][-1]/a:.2f}); isotropic only s={-r1[2][-1]/-r1[2][1]:+.2f}({r1[3][-1]/abs(r1[2][1]):.2f})')
