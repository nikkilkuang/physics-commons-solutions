"""The 18 fits of the rule without the predicted period of the modulation.
 density rho(K;C) = c K^s [1 + sum_{j<=J} A_j cos(2 pi j ln K/P) + B_j sin(...)] + b.
 default: P = ln 3/s, the period is tied to the fitted exponent (the value of s is then set mainly by the period, see --tilt);     --free: P is a parameter of its own, nothing ties it to s.
b fixed: b = chi(sigma_d)(d-2)/(4 pi), b free: a fit parameter. With --free and b free no predicted number enters the fits.
Starts: tied s = 0.30, 0.35, ..., 0.60; free P = 1.6, 1.8, ..., 3.6 (period factors 5 to 37) and the slope of a pure power law; the best result is kept. Errors as in the rule: median bootstrap error
(blocks of half a fitted period) and standard deviation of the 18 values.     --tilt t: the densities (without the predicted constant) are multiplied by K^t, to see how much of a wrong growth the fit notices.
With --free the period gives a second value of the dimension, 1 + ln 3/P, with its own total error (same definition), and the correlation of the bootstrap errors of s and ln 3/P is printed.
usage: tied_period.py [--free] [--tilt t] [--np n] [--nb samples]"""
import argparse, numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares
from analyze import DH
import fit_all
from fit_all import gather, CHI
from final_exponents import RULE
L3=np.log(3)
def solve(x,y,J,b,freeb,freeP,starts):
    """parameters: ln c, s, A_1, B_1, .., [b], [P]"""
    n=2+2*J; x0=x.mean(); H=lambda P:np.stack([f(2*np.pi*j*(x-x0)/P) for j in range(1,J+1) for f in (np.cos,np.sin)],1); per=lambda p:p[-1] if freeP else L3/p[1]
    f=lambda p:np.log(np.maximum(np.exp(p[0]+p[1]*(x-x0))*(1+H(per(p))@p[2:n])+(p[n] if freeb else b),1e-6))-y; sc=np.concatenate([[1,.1],np.full(2*J,.1),np.full(int(freeb),.3),np.full(int(freeP),.3)]); best=None
    for p0 in starts:
        if np.isscalar(p0):        # first the linear problem at this exponent and period, without the constant
            s,P=(np.polyfit(x,y,1)[0],p0) if freeP else (p0,L3/p0); A=np.column_stack([np.ones(len(x)),H(P)]); c=np.linalg.lstsq(A,np.maximum(np.exp(y)-b,1e-6)*np.exp(-s*(x-x0)),rcond=None)[0]; p0=np.concatenate([[np.log(max(c[0],1e-6)),s],c[1:]/max(c[0],1e-6),[b]*freeb,[P]*freeP])
        r=least_squares(f,p0,x_scale=sc)
        if (not freeP or 1.3<r.x[-1]<4.2) and (best is None or r.cost<best.cost): best=r
    return best.x,-best.fun,per(best.x)
def case(a):
    d,irr,freeb,freeP,nb,tilt=a; fit_all.EXT=True; b=CHI[irr]*(d-2)/(4*np.pi); out=[]; rng=np.random.default_rng(0); start=list(np.arange(1.6,3.61,0.2)) if freeP else list(np.arange(0.30,0.601,0.05))
    for C in RULE[d]:
        for km in (300,1000,3000):
            k,r,_=gather(d,irr,C,km,1e12); x=np.log(k); y=np.log((r-b)*k**tilt+b) if tilt else np.log(r); n=len(k)
            for J in (2,3):
                p,res,P=solve(x,y,J,b,freeb,freeP,start); bl=max(int(round(0.5*P/np.median(np.diff(x)))),1); dof=max(n-len(p),1); o=[]
                for _ in range(nb):
                    st=rng.integers(0,n,size=int(np.ceil(n/bl))); i=((st[:,None]+np.arange(bl)[None])%n).ravel()[:n]
                    try: r=solve(x,y-res+res[i]*np.sqrt(n/dof),J,b,freeb,freeP,[p]); o.append((r[0][1],L3/r[2]))
                    except AttributeError: pass          # the period left the allowed range
                o=np.array(o); out.append((p[1],*((np.std(o[:,0]),P,np.std(o[:,1]),np.corrcoef(o.T)[0,1] if freeP else 1.) if nb else (0.,P,0.,np.nan))))
    return np.array(out)
if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('--np',type=int,default=1); ap.add_argument('--nb',type=int,default=200); ap.add_argument('--free',action='store_true'); ap.add_argument('--tilt',type=float,default=0.); a=ap.parse_args(); S=('A2','E','T1','T2'); job=[(d,i,f,a.free,a.nb,a.tilt) for d in (6,8,10) for i in S for f in (False,True)]
    with Pool(a.np) as p: R=dict(zip(job,p.map(case,job,chunksize=1)))
    print(("period free" if a.free else "period tied to the exponent, P = ln 3/s")+(f"; densities multiplied by K^{a.tilt:g}" if a.tilt else '')+"\n| d/R | sector | constant fixed: 1+s, total error, range of the 18 fits | constant free: 1+s, total error, range of the 18 fits | period e^P, constant fixed: median (range) | period e^P, constant free: median (range) | 3^(1/d_H) | 1+d_H |"+(" 1 + ln 3/P, constant free: median, total error | correlation of the errors of s and ln 3/P |" if a.free and a.nb else '')+"\n"+"|---"*(10 if a.free and a.nb else 8)+"|"); dev=[]
    for d in (6,8,10):
        for i in S:
            c=[]; q=[]
            for f in (False,True): v,e,P,eP,cc=R[d,i,f,a.free,a.nb,a.tilt].T; m=np.median(v); dev.append(m-DH[d]); c.append(f"{1+m:.4f} +- {np.hypot(np.median(e),v.std()):.4f}, {1+v.min():.4f}-{1+v.max():.4f}"); q.append(f"{np.median(np.exp(P)):.2f} ({np.exp(P.min()):.2f}-{np.exp(P.max()):.2f})")
            print(f"| {d} | {i} | {c[0]} | {c[1]} | {q[0]} | {q[1]} | {np.exp(L3/DH[d]):.2f} | {1+DH[d]:.4f} |"+(f" {1+np.median(L3/P):.4f} +- {np.hypot(np.median(eP),(L3/P).std()):.4f} | {np.median(cc):+.2f} |" if a.free and a.nb else ''))          # P: of the fits with a free constant
    dev=np.array(dev); print(f"distance of the {len(dev)} medians from 1+d_H: largest {abs(dev).max():.4f}, lowest {dev.min():+.4f}, highest {dev.max():+.4f}; {(dev<0).sum()} of them below 1+d_H")
