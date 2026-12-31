"""Pointwise test of (6.1), (6.6a) and the integrand bound (6.7) of solution.md at random points of phase space.
Phi = alpha_+^k (k>=1), weight (L-L0)_+^l with l>-1/2.  z=(r,q,L) random with L in K, r>a_L; f^g random over 11 orders of magnitude.  Also: C is 1-Lipschitz in f and h_0>=1/2."""
import sys, numpy as np
from grs_shell import Shell, Psi0, sL
def run(delta,L0,E0,k,l,n=400000,seed=1):
    S=Shell(delta,L0=L0,E0=E0,k=k,l=l); rng=np.random.default_rng(seed); Ed=S.Ed
    LL=np.linspace(L0,S.L1,2001)[1:]; c1=.25                          # largest admissible c1 <= 1/4 in (1.6)
    while np.min(Psi0(sL(LL)-c1,LL))<E0+.75*S.gap: c1*=.95
    emin=Psi0((L0+np.sqrt(L0*L0-12*L0))/2,L0); K2=2/E0*k*max(1-emin/E0,0)**(k-1)     # Lip(Phi) on [0,alpha_*]
    rg=np.concatenate([np.linspace(sL(S.L1),S.Rmax,6001),np.geomspace(S.Rmax,1e4,400)[1:]]); emu=S.Efun(rg,0*rg,0*rg)     # e^{mu_0}
    Em=lambda L: np.minimum(Ed,np.array([np.min(np.where(rg>=sL(x),emu*np.sqrt(1+x/rg**2),9.)) for x in L]))
    Lt=np.linspace(L0,S.L1,1201); Emt=Em(Lt)-2e-6                     # table; lowered slightly so that interpolation never exceeds E_m
    L=L0+(S.L1-L0)*rng.random(n)**rng.choice([1,4],n); L=np.maximum(L,L0+1e-7)
    a=sL(L)-c1; r=np.where(rng.random(n)<.4,a+(sL(L0)+1-a)*rng.random(n),a+100*rng.random(n)**2); q=rng.normal(size=n)*10.**rng.uniform(-3,.5,n)
    W=delta*(L-L0)**l; h=S.Efun(r,q,L); f0=S.f0(r,q,L); E_m=np.interp(L,Lt,Emt); fm=W*np.clip(1-E_m/Ed,0,None)**k
    A=delta*K2*np.maximum(1,(L-L0)**l)
    def C(f):
        low=np.minimum(f,fm); c=-Ed*low+Ed*low**(1+1/k)/((1+1/k)*W**(1/k)); d=np.clip(f-fm,0,None)
        return c-E_m*d+np.where(d<=A,d*d/(2*A),d-A/2)               # slope -E_m+min{(f-fmax)/A,1}: linear growth
    f=np.maximum(fm,W*1e-3)*10.**rng.uniform(-6,5,n); u=rng.random(n); f=np.where(u<.1,0,np.where(u<.3,f0*(1+.01*rng.normal(size=n)),f))
    scale=np.abs(C(f))+np.abs(C(f0))+h*np.abs(f-f0)+1e-30
    gain=np.minimum((f-f0)**2/A,np.abs(f-f0))/2; s7=(C(f)-C(f0)+h*(f-f0)-gain-np.clip(h-Ed,0,None)*f)/scale; lip=np.max(np.abs(C(f)-C(f0))/np.maximum(np.abs(f-f0),1e-300)*(np.abs(f-f0)>1e-9*(f+f0)))
    s6=(C(f)+Ed*f)/scale; s1=np.min(np.where(f0==0,h-Ed,9.))
    print(f"delta={delta:.0e} L0={L0} E0={E0} k={k} l={l:+.2f} c1={c1:.3f}: (6.1) min(h0-E^d | f0=0)={s1:+.1e}; (6.6a) min={s6.min():+.1e}; (6.7) min(lhs-rhs)/scale={s7.min():+.1e}; Lipschitz constant of C {lip:.4f}; h0>={h.min():.3f}; f0>0 at {np.mean(f0>0):.0%}, f>fmax at {np.mean(f>fm):.0%}, f>fmax+A at {np.mean(f>fm+A):.0%} of {n} points",flush=True)
    return s1>=-1e-12 and s6.min()>=-1e-12 and s7.min()>=-1e-12 and lip<=1+1e-6 and h.min()>=.5
if __name__=='__main__':
    ok=[run(1e-3,15.,.98,1.,1.),run(1e-4,15.,.98,2.,0.),run(1e-3,15.,.98,1.,-.4),run(1e-5,30.,.985,1.5,2.),run(1e-3,12.5,.9478,1.,.5)]
    print("all bounds hold" if all(ok) else "VIOLATION")
