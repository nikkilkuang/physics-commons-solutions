"""Sector exponents with J log-periodic harmonics and block-bootstrap errors.
 density rho_a(K;C) = c K^s [1 + sum_{j<=J} A_j cos(2 pi j ln K/P) + B_j sin(...)] + b_a ,  P = ln3/D_H,  b_a = chi_a(sigma_d) l0/(4 pi) (fixed).
 Unweighted least squares of ln rho, every sector separately. Error: (a) from the residuals, (b) circular block bootstrap of the residuals
 (blocks of about half a period), which allows for correlated residuals.
usage: fit_harm.py d C1,C2 Kmin1,Kmin2 J1,J2 [Kmax] [--irr A2,E] [--freeP]"""
import sys, numpy as np, argparse
from scipy.optimize import least_squares
from analyze import *
from fit_all import gather, CHI
def design(x,J,P): return np.stack([f(2*np.pi*j*x/P) for j in range(1,J+1) for f in (np.cos,np.sin)],1) if J else np.zeros((len(x),0))
def solve(k,y,J,P,b,p0=None,freeb=False):
    """parameters: ln c, s, harmonics; with freeb the additive constant is the last parameter (start value b)"""
    x=np.log(k); x0=x.mean(); H=design(x,J,P); n=2+2*J
    f=lambda p:np.log(np.maximum(np.exp(p[0]+p[1]*(x-x0))*(1+H@p[2:n])+(p[n] if freeb else b),1e-6))-y
    if p0 is None:
        p0=np.concatenate([[y.mean(),0.45],np.zeros(2*J)])
        if freeb: p0=np.concatenate([solve(k,y,J,P,b)[0],[b]])
    s=least_squares(f,p0,x_scale=np.concatenate([[1,.1],np.full(2*J,.1),np.full(int(freeb),.3)])); return s.x,-s.fun,s.jac
def fit_harm(k,r,J,d,irr,nb=200,seed=0,P=None,freeb=False):
    P=np.log(3)/DH[d] if P is None else P; b=CHI[irr]*(d-2)/(4*np.pi); y=np.log(r); p,res,Jc=solve(k,y,J,P,b,freeb=freeb); n=len(k); dof=max(n-len(p),1)
    se=np.sqrt(np.linalg.inv(Jc.T@Jc)[1,1]*(res@res)/dof); fitted=y-res; rng=np.random.default_rng(seed)
    step=np.median(np.diff(np.log(k))); bl=max(int(round(0.5*P/step)),1); out=[]
    for _ in range(nb):
        st=rng.integers(0,n,size=int(np.ceil(n/bl))); idx=((st[:,None]+np.arange(bl)[None])%n).ravel()[:n]; e=res[idx]*np.sqrt(n/dof); out.append(solve(k,fitted+e,J,P,b,p,freeb)[0][1])
    r1=np.corrcoef(res[1:],res[:-1])[0,1]
    return dict(s=p[1],se=se,sb=np.std(out),rms=np.sqrt(res@res/n),r1=r1,amp=[np.hypot(p[2+2*j],p[3+2*j]) for j in range(J)],p=p,res=res,n=n,b=float(p[-1]) if freeb else b)
if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('d',type=int); ap.add_argument('C'); ap.add_argument('Kmin'); ap.add_argument('J'); ap.add_argument('Kmax',type=float,nargs='?',default=1e12); ap.add_argument('--irr',default='A1,A2,E,T1,T2'); ap.add_argument('--nb',type=int,default=200)
    a=ap.parse_args(); d=a.d; fl=lambda s:[float(x) for x in s.split(',')]
    print(f"d/R={d}: 1+D_H={1+DH[d]:.4f}; exponent of N = 1+s (residual error)[block-bootstrap error]")
    for C in fl(a.C):
        for km in fl(a.Kmin):
            for irr in a.irr.split(','):
                k,r,n=gather(d,irr,C,km,a.Kmax)
                if len(k)<14: continue
                o=[fit_harm(k,r,int(J),d,irr,a.nb) for J in fl(a.J)]
                print(f" C={C:.3f} K={k[0]:.3g}..{k[-1]:.3g} {irr:2s} {len(k):3d} pts {n.sum():7d} zeros: "+' | '.join(f"J={int(J)} {1+x['s']:.4f}({x['se']*1e4:.0f})[{x['sb']*1e4:.0f}] rms {100*x['rms']:.1f}% r1 {x['r1']:+.2f}" for J,x in zip(fl(a.J),o))+"  amp "+' '.join(f"{v:.3f}" for v in o[-1]['amp']),flush=True)
