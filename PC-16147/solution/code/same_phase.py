"""Is a deviation from the fits new, or was it there at the same phase of the modulation in earlier periods? The fits of the rule (K <= Kfit, exponent 1+d_H, constant at the prediction) are compared with the
densities at the grid points of a list and at the same phase n = 1, 2, 3 periods earlier, K/e^(nP), P = ln 3/d_H. Between grid points ln(observed/fitted) is interpolated linearly in ln K.
Also without a fit: observed density against the one expected from the period before, 3 [rho(K e^-P) - b] + b.
Last line: where these places lie in the modulation: (rho - b)/K^d_H at the grid points against its mean over the last period of the fitted data.
usage: same_phase.py d sector list.npz [--fit 1.2e7] [--from K --to K]     (list: where the densities of the last period come from)"""
import argparse, numpy as np
import fit_all
from analyze import *
from fit_all import CHI, gather
from final_exponents import RULE
from extrapolate import rho, fixed
ap=argparse.ArgumentParser(); ap.add_argument('d',type=int); ap.add_argument('irr'); ap.add_argument('list'); ap.add_argument('--fit',type=float,default=1.2e7); ap.add_argument('--from',dest='lo',type=float,default=0.); ap.add_argument('--to',type=float,default=1e12); q=ap.parse_args()
d=q.d; P=np.log(3)/DH[d]; b=CHI[q.irr]*(d-2)/(4*np.pi); z=np.load(q.list); R=z['runs']; Kn=R.mean(1); use=(Kn>=q.lo)&(Kn<=q.to); fit_all.EXT=q.fit>1.3e6; A=[]; S=[]; Z=[]
print(f"d/R={d} {q.irr}: {use.sum()} points, {Kn[use].min():.3g} <= K <= {Kn[use].max():.3g}; observed/fitted density at the same phase, mean over the points, fits on K <= {q.fit/1.2*1.15:.3g}\n| C | 3 periods earlier | 2 | 1 | now | density now / expected from the period before, no fit |\n|---|---|---|---|---|---|")
for C in RULE[d]:
    n=np.bincount(z['run'][z['z'].imag>-C],minlength=len(R)); r=(n/(R[:,1]-R[:,0]))[use]; K=Kn[use]; k,y,_=gather(d,q.irr,C,300,q.fit); u=np.log(k); w=[]; m=k>k.max()/np.exp(P)*1.02; Z.append(100*((r-b)/K**DH[d]/((y[m]-b)/k[m]**DH[d]).mean()-1))
    for km in (300,1000,3000):
        kf,rf,_=rho(d,q.irr,C,km,q.fit)
        for J in (2,3):
            g=fixed(kf,np.log(rf),J,P,b,DH[d]); e=np.log(y/g(k)); w.append([np.interp(np.log(K)-m*P,u,e).mean() if (np.log(K)-m*P).min()>=u[0] else np.nan for m in (3,2,1)]+[np.log(r/g(K)).mean()])
    w=np.median(w,0); prev=3*(np.exp(np.interp(np.log(K)-P,u,np.log(y)))-b)+b; s=np.log(r/prev).mean(); A.append(w); S.append(s); print(f"| {C:g} | "+' | '.join(f'{np.exp(x):.3f}' for x in w)+f" | {np.exp(s):.3f} |",flush=True)
print("| all | "+' | '.join(f'{np.exp(x):.3f}' for x in np.mean(A,0))+f" | {np.exp(np.mean(S)):.3f} |")
if use.sum()<12: print(f"position in the modulation: (rho - b)/K^d_H at these points is {min(x.min() for x in Z):+.0f} to {max(x.max() for x in Z):+.0f} % from its mean over a period")
