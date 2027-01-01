"""Candidate M_III = P(s,t) V(s,t) - q0 [ s^2 V(s/2,t) + t^2 V(s,t/2) ],  V(s,t)=Gamma(1-s)Gamma(1-t)/Gamma(1-s-t), q0=sqrt2.
P = c s^2t^2 + c1 (s^2 t+s t^2) + c0 (s^2+t^2) + e1 s t + e2 (s+t) + e3, leading coefficient in s: p(t)=1-ln2 (t-3/2)+c (t-3/2)^2.
Residue at s=n: R_n(t)=V_n(t)*rho_n(t); V_n=(t)_n/(n-1)!; positivity <=> rho_n>0 for t>=1/2."""
import numpy as np
from scipy.special import gammaln
L=np.log(2); c=0.5; c1=-L-3*c; c0=1+1.5*L+9*c/4; q0=np.sqrt(2)
def P(s,t,e): e1,e2,e3=e; return c*s*s*t*t+c1*(s*s*t+s*t*t)+c0*(s*s+t*t)+e1*s*t+e2*(s+t)+e3
def rho(n,t,e):
    lam=np.exp(gammaln(t/2+n)-gammaln(t/2)-gammaln(t+n)+gammaln(t))
    r=P(n,t,e)-q0*t*t*lam
    if n%2==0:
        k=n//2; r=r-2*q0*n*n*np.exp(gammaln(t+k)-gammaln(k)-gammaln(t+n)+gammaln(n))
    return r
if __name__=="__main__":
    t=np.concatenate([np.linspace(0.5,6,5501),np.geomspace(6,1e6,20000)])
    for e in ((2,1,1),(3,1,1),(4,1,0),(4,2,0),(5,1,0),(5,2,2)):
        m=[(rho(n,t,e).min(),t[rho(n,t,e).argmin()],n) for n in range(1,2001)]
        w=min(m); print(e,"min over n<=2000, t>=1/2 of rho_n = %.4f at t=%.3f, n=%d"%w,"; rho_n(3/2)/n for n=100,1000:",[round(float(rho(n,1.5,e)/n),4) for n in (100,1000,2000)])
