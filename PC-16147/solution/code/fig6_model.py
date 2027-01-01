"""Why the exponents published in Figs. 6 to 8 of the posing paper (fits of a k^alpha to N(k) on 0 < k < Kfit) differ so much from 1 + d_H (at d/R = 6 and Kfit = 2000 they lie far below), and why A2 lies above A1.
The same fit is applied to (a) the lists, (b) the smooth model of section 6.1 with s = d_H fixed (amplitude and three harmonics fitted to the lists for K > 300, continued to k = 0),
(c) the model without the sector constant, (d) the model without the modulation.    usage: fig6_model.py [Kfit] [d]   (2000 and 6)"""
import sys, numpy as np
from scipy.optimize import least_squares
from analyze import DH, G0, DATA
from fit_all import gather, CHI
from repro_fig6 import fit
from fit_harm import design
d=int(sys.argv[2]) if len(sys.argv)>2 else 6; KF=float(sys.argv[1]) if len(sys.argv)>1 else 2000.; P=np.log(3)/DH[d]; b0=(d-2)/(4*np.pi); k=np.linspace(1,KF,4000)
def alpha(N): return least_squares(lambda p:np.exp(p[0]+p[1]*np.log(k/KF))-N,[np.log(N[-1]),1.3],x_scale=[1,.1]).x[1]
if __name__=='__main__':
    print(f"exponent of a k^alpha fitted to N(k), k <= {KF:g}, d/R = {d}\n| C~ | sector | lists | model | without the constant | without the modulation |\n|---|---|---|---|---|---|")
    for ct in (1.2,1.4):
        for irr in ('A1','A2','E','T1','T2'):
            C=ct*G0[d]/2; b=CHI[irr]*b0; x,r,_=gather(d,irr,C,300,1.2e6); y=np.log(r); H=design(np.log(x),3,P)
            p=least_squares(lambda q:np.log(np.maximum(np.exp(q[0])*x**DH[d]*(1+H@q[1:])+b,1e-9))-y,np.r_[np.mean(y-DH[d]*np.log(x)),np.zeros(6)]).x
            g=np.linspace(1e-3,KF,40001); M=1+design(np.log(g),3,P)@p[1:]; I=lambda q:np.interp(k,g,np.r_[0,np.cumsum((q[1:]+q[:-1])/2*np.diff(g))]); f0=np.exp(p[0])*g**DH[d]
            z=np.load(DATA+f'd{d}_{irr}_full_1e4.npz')['z']; print(f"| {ct:g} | {irr} | {fit(z,C,KF):.3f} | {alpha(I(f0*M+b)):.3f} | {alpha(I(f0*M)):.3f} | {alpha(I(f0+b)):.3f} |",flush=True)
