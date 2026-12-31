"""Barrier constants of solution.md Secs. 1.3, 4, 5 for the example of GRS Fig. 1 (M=1, L0=15, E^0=0.98), and the shell averages used in Sec. 5.
Every inequality that the text derives from compactness is evaluated on a fine grid over K=[L0,L1]."""
import numpy as np
from grs_shell import Shell, Psi0, sL, rL
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq
M,L0,E0=1.0,15.0,0.98
# shell averages by direct quadrature of f_0 (independent of G,H): number, energy, eps<=E^0
def averages(S,nr=400,nq=80,nl=80):
    xr,wr=leggauss(nr); r=0.5*(S.Rmax+S.Rmin)+0.5*(S.Rmax-S.Rmin)*xr; wr=wr*0.5*(S.Rmax-S.Rmin)
    xq,wq=leggauss(nq); xl,wl=leggauss(nl); N=E=0; emax=0
    for ri,wi in zip(r,wr):
        y=float(S.y(np.array([ri]))[0]); m=float(S.m0(np.array([ri]))[0]); x=1-2*m/ri
        Lm=ri**2*(np.exp(2*y)-1)
        if Lm<=S.L0: continue
        L=S.L0+0.5*(Lm-S.L0)*(1+xl); wL=wl*0.5*(Lm-S.L0)
        qm=np.sqrt(np.clip(np.exp(2*y)-1-L/ri**2,0,None)/x)
        q=qm[:,None]*xq[None,:]; w2=wL[:,None]*qm[:,None]*wq[None,:]
        v=np.sqrt(1+x*q*q+L[:,None]/ri**2)
        f=S.delta*np.clip(1-np.exp(-y)*v,0,None)**S.k*(L[:,None]-S.L0)**S.l
        eps=np.sqrt(x)*v; emax=max(emax,eps[f>0].max())
        N+=wi*4*np.pi**2*np.sum(w2*f); E+=wi*4*np.pi**2*np.sum(w2*f*eps)
    return N,E,emax
def main():
    S=Shell(1e-4,M,L0,E0)
    g=S.gap; emin=Psi0(rL(L0),L0); K=np.linspace(L0,S.L1,4001)
    print(f"s_L0={sL(L0):.6f} Psi(s)={Psi0(sL(L0),L0):.6f} r_L0={rL(L0):.6f} e_min={emin:.6f} g={g:.6f} L1={S.L1:.6f}")
    # largest c1<=1/4 with Psi_L(s_L-c1)>=E0+3g/4 on K
    lo,hi=0.0,0.25
    f=lambda c:np.min(Psi0(sL(K)-c,K))-(E0+0.75*g)
    if f(hi)>=0: c1=hi
    else:
        for _ in range(60):
            mid=0.5*(lo+hi); lo,hi=(mid,hi) if f(mid)>=0 else (lo,mid)
        c1=lo
    aL=sL(K)-c1
    print(f"c1={c1:.6f}  a_L in [{aL.min():.5f},{aL.max():.5f}]  (11/4=2.75, r_b=2.5)  min Psi_L(a_L)-E0-3g/4={f(c1):.2e}")
    # bracket of (4.2) in the background: M/(r(r-2M))-L/(r(r^2+L)) on r_b<=r<=a_L
    t=np.linspace(0,1,2001)[:,None]; r=2.5+t*(aL-2.5)
    B=1/(r*(r-2))-K/(r*(r*r+K)); bs=B.min(); print(f"b_* = min of (ln Psi_L)' on K x [r_b,a_L] = {bs:.6f}")
    eta0=min(.01,bs/8,g/56); Rs=max(6,2.02/(1-(E0+g/2)**2)); th=g/(4*(E0-emin)+3*g)
    print(f"Theorem A: eta_0 = min(1/100, b_*/8={bs/8:.3e}, g/56={g/56:.3e}) = {eta0:.4e},  R_* = {Rs:.3f},  zeta_0 = {th:.5f}")
    dA=brentq(lambda d:Shell(d,M,L0,E0).Mshell-eta0/2,1e-8,1e-4,rtol=1e-6); print(f"Corollary 1.2 covers this family for M^delta <= eta_0/2 = {eta0/2:.3e}, i.e. delta <= {dA:.3e}")
    dA2=brentq(lambda d:Shell(d,M,L0,E0,k=2.0).Mshell-eta0/2,1e-8,1e-2,rtol=1e-6); print(f"the same constants for Phi=a_+^2 (in C^1(R), as GRS Theorem 7.1 assumes): delta <= {dA2:.3e}")
    print(f"(1.9): |M'-M| <= eta_0/4 = {eta0/4:.2e};  energy of the perturbation <= g/16 = {g/16:.2e} of M^delta")
    print("min over r>=a_L of Psi_L - e_min on K:",min(np.min(Psi0(np.linspace(a,400,20001),L))-emin for a,L in zip(aL[::200],K[::200])))
    for d in (1e-5,1e-4,1e-3):
        S=Shell(d,M,L0,E0); N,E,em=averages(S)
        print(f"Phi=a_+, delta={d:.0e}: N={N:.8e} energy by quadrature={E:.8e} vs m(oo)-M={S.Mshell:.8e} (rel.diff {E/S.Mshell-1:+.1e}); <eps>=M/N={E/N:.6f}<=E^0={E0}; max eps={em:.6f}; guaranteed fraction (5.2) for eta+|M'-M| -> 0: {((E0+g/2)-E/N)/(E0+g/2-emin):.4f}")
    S=Shell(dA2,M,L0,E0,k=2.0); N,E,em=averages(S)
    print(f"Phi=a_+^2, delta={dA2:.3e}: energy by quadrature={E:.8e} vs m(oo)-M={S.Mshell:.8e} (rel.diff {E/S.Mshell-1:+.1e}); <eps>=M/N={E/N:.6f}; max eps={em:.6f}")
if __name__=='__main__': main()
