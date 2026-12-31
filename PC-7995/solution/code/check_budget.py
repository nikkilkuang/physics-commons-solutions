"""Energy budget (solution.md Sec. 3.4): explicit data with the same black hole mass, ADM mass, particle number, L-distribution and values of all Casimirs
as the shell f^delta, but with ALL matter in 2M<r<5M/2.  At fixed L the map (r,q) -> (R(r), q/R'(r)+tau), R+2M ln(R/2M-1) = a r + b, is smooth and
preserves dr dq (so number and Casimirs agree exactly); tau is chosen such that the matter energy is M^delta.  The self-gravity of the new state is included:
dm/dr = 4 pi^2 int int f^delta(r,q,L) e(R(r), q/R'+tau, L; m) dq dL.   Independent check: number and int f^2 by direct quadrature in the new variables."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import lambertw
from grs_shell import Shell
from check_constants import averages
xl,wl=leggauss(24); xq,wq=leggauss(48); xr,wr=leggauss(300)
def run(delta,a,Rtop=2.49):
    S=Shell(delta); M=S.M; tort=lambda R:R+2*M*np.log(R/(2*M)-1); b=tort(Rtop)-a*S.Rmax
    R=lambda r:2*M*(1+lambertw(np.exp((a*r+b)/(2*M)-1)).real); Rp=lambda r:a*(1-2*M/R(r))
    def slice_(r):                                        # nodes (q,L), weights and values of f^delta at radius r
        y=float(S.y(np.array([r]))[0]); m=float(S.m0(np.array([r]))[0]); x=1-2*m/r; Lm=r*r*(np.exp(2*y)-1)
        if Lm<=S.L0: return None
        L=S.L0+.5*(Lm-S.L0)*(1+xl); qm=np.sqrt(np.clip(np.exp(2*y)-1-L/r**2,0,None)/x); q=qm[:,None]*xq; W=.5*(Lm-S.L0)*wl[:,None]*qm[:,None]*wq*4*np.pi**2
        return q,L[:,None],W,S.delta*np.clip(1-np.exp(-y)*np.sqrt(1+x*q*q+L[:,None]/r**2),0,None)**S.k*(L[:,None]-S.L0)**S.l
    def energy(tau,full=False):
        def rhs(r,m):
            s=slice_(r)
            if s is None: return [0.]
            q,L,W,f=s; X=1-2*m[0]/R(r); Q=q/Rp(r)+tau; return [np.sum(W*f*np.sqrt(X*(1+L/R(r)**2+X*Q*Q)))]
        s=solve_ivp(rhs,(S.Rmin,S.Rmax),[M],method='DOP853',rtol=1e-9,atol=1e-14,dense_output=full); return s if full else s.y[0,-1]-M
    e0=energy(0.); hi=1.
    while energy(hi)<S.Mshell: hi*=2
    tau=brentq(lambda t:energy(t)-S.Mshell,0,hi,xtol=1e-9); s=energy(tau,True); rr=np.linspace(S.Rmin,S.Rmax,4001); xmin=np.min(1-2*s.sol(rr)[0]/R(rr))
    # direct quadrature over (R,q',L): f_1(R,q',L)=f^delta(r(R),(q'-tau)R'(r),L)
    Ra,Rb=R(S.Rmin),R(S.Rmax); Rn=.5*(Ra+Rb)+.5*(Rb-Ra)*xr; N=C=0.
    for Ri,wi in zip(Rn,wr*.5*(Rb-Ra)):
        r=(tort(Ri)-b)/a; s_=slice_(r)
        if s_ is None: continue
        q,L,W,f=s_; J=1/(a*(1-2*M/Ri)); N+=wi*np.sum(W*f)*J; C+=wi*np.sum(W*f*f)*J      # dq' = J dq
    N0,_,_=averages(S); C0=0.
    for ri,wi in zip(.5*(S.Rmax+S.Rmin)+.5*(S.Rmax-S.Rmin)*xr,wr*.5*(S.Rmax-S.Rmin)):
        s_=slice_(ri); C0+=0 if s_ is None else wi*np.sum(s_[2]*s_[3]**2)
    print(f"delta={delta:.0e} a={a}: energy at tau=0: {e0/S.Mshell:.3f} M^delta; tau={tau:.4f} gives energy/M^delta-1={(s.y[0,-1]-M)/S.Mshell-1:+.1e}; all matter in {Ra:.6f}<r<{Rb:.4f}; min(1-2m/r)={xmin:.2e}>0; number, int f^2 dz (direct quadrature) relative to the shell: {N/N0-1:+.1e}, {C/C0-1:+.1e}",flush=True)
if __name__=='__main__':
    for d,a in ((1e-4,.15),(1e-5,.2),(1e-6,.3)): run(d,a)
