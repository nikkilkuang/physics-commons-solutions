"""R4: two concentric thin rings with COMMON K=d_t+O d_phi, |O|<=1, at fixed T.  F_i ~ R_i sqrt(1+R_i^2)|K_i|, r0_i=|K_i|/(4 pi T); common K -> parallel strings with the same u, so each feels the factor 1-r0_j/d
(static string metric: both -det h and |K|^2 get 1-r0/d); F_tot=F_1+F_2-(1/2)(F_1 r0_2+F_2 r0_1)/d, d=proper distance.  Tests (i) sign of dln(r0/d)/dln(lambda), (ii) dF_tot/dln(lambda)>0 for all d>=3 r0,
(iii) for DIFFERENT Omega: inner ring in equilibrium with |Omega|<=1 (radial force balance), to confirm that (4.1) fails at d ~ sqrt(r0 R)."""
import numpy as np
from scipy.optimize import brentq
rng=np.random.default_rng(5); n=400000
K=lambda R,O: np.sqrt(1+(1-O*O)*R*R); F=lambda R,O: R*np.sqrt(1+R*R)*K(R,O)
R1=10**rng.uniform(-3,3,n); O=rng.uniform(0,1,n); O=np.where(rng.uniform(size=n)<.2,1.,O); rd=10**rng.uniform(-6,np.log10(1/3),n)      # r0_1/d
eps=10**rng.uniform(-6,-.5,n); r0=eps*R1/np.sqrt(1+R1**2); c=r0/K(R1,O); d=r0/rd; ok=(d<3); u=np.arcsinh(R1)+d; R2=np.sinh(u)
def Ft(l):
    a,b=R1*l,R2*l; return F(a,O)+F(b,O)-.5*(F(a,O)*c*K(b,O)+F(b,O)*c*K(a,O))/(np.arcsinh(b)-np.arcsinh(a))
h=1e-5; g=(np.log(Ft(np.exp(h)))-np.log(Ft(np.exp(-h))))/(2*h); q=lambda l:np.log(c*K(R1*l,O)/(np.arcsinh(R2*l)-np.arcsinh(R1*l))); s=(q(np.exp(h))-q(np.exp(-h)))/(2*h)
ok&=np.isfinite(g)&(d>1e-7*np.arcsinh(R1)); print('(i) dln(r0/d)/dln(lambda): %.3f .. %.3f, positive (attraction grows) in %.0f%% of %d cases'%(s[ok].min(),s[ok].max(),100*(s[ok]>0).mean(),ok.sum()))
print('(ii) min dlnF_tot/dln(lambda) = %.4f over all, %.4f for d>=10 r0'%(g[ok].min(),g[ok&(rd<=.1)].min()))
# (iii) DIFFERENT Omega: explicit pair in equilibrium.  Field of a straight string with velocity u_2: dh_ab=(r0/d)u_a u_b, so -det h gets 1-r0/d and |K|^2 gets 1-g2 r0/d, g2=(relative Lorentz factor)^2:
# F_1 -> F_1 (1-c r0_2/d), c=(1+g2)/2 (c=1 for equal velocity).  Both radial balances solved for (Omega_2,d) at given Omega_1, R_1, r0_1=r0_2 (each ring at its own T).
from scipy.optimize import fsolve
def glog(R,O): k=(1-O*O)*R*R; return 1+R*R/(1+R*R)+k/(1+k)                      # dlnF/dlnR of a single ring
def pair(R1,O1,r):
    def eqs(z):
        d,O2=np.exp(z[0]),1+np.exp(z[1]); R2=np.sinh(np.arcsinh(R1)+d); v=lambda R,O:O*R/np.sqrt(1+R*R); a,b=v(R1,O1),v(R2,O2); w=(b-a)/(1-a*b); c=(1+1/(1-w*w))/2
        return [glog(R1,O1)-c*r/d**2*R1/np.sqrt(1+R1*R1),glog(R2,O2)+c*r/d**2*R2/np.sqrt(1+R2*R2)]
    z,i,ok,_=fsolve(eqs,[np.log(2*np.sqrt(r*R1/np.sqrt(1+R1*R1))),np.log(np.sqrt(1+.72/np.sinh(np.arcsinh(R1)+2*np.sqrt(r*R1/np.sqrt(1+R1*R1)))**2)-1)],full_output=True,xtol=1e-13); return np.exp(z[0]),1+np.exp(z[1]),np.abs(eqs(z)).max(),ok
for R1 in (.3,1.,3.):
    for O1 in (0.,.9,1.):
        for r in (1e-3,1e-5):
            d,O2,e,ok=pair(R1,O1,r*min(R1,1.)); q=r*min(R1,1.); print('(iii) R1=%.1f r0=%.0e: inner Omega=%.1f, outer Omega=%.4f, proper distance d=%.3e = %.0f r0, r0/d=%.4f  (residual %.0e, ok=%d)'%(R1,q,O1,O2,d,d/q,q/d,e,ok))
