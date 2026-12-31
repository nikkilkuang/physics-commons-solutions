"""Static Guenther-Rein-Straub shell (arXiv:2204.10620, Sec. 2.2) for Phi(a)=a_+^k and phi=delta*Phi(1-E/E^delta)(L-L0)_+^l.
Solves GRS (2.11)-(2.13) for y^delta = ln E^delta - mu^delta, y(4M)=ln(sqrt2 E^0), with G,H from GRS (2.3),(2.4)."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import beta, roots_jacobi

def Psi0(r,L,M=1.0): return np.sqrt(1-2*M/r)*np.sqrt(1+L/r**2)
def sL(L,M=1.0): return (L-np.sqrt(L*L-12*M*M*L))/(2*M)     # maximum (barrier top)
def rL(L,M=1.0): return (L+np.sqrt(L*L-12*M*M*L))/(2*M)     # minimum (bottom of the well)

class Shell:
    def __init__(s,delta,M=1.0,L0=15.0,E0=0.98,k=1.0,l=1.0,nq=48,rtol=1e-12):
        s.delta,s.M,s.L0,s.E0,s.k,s.l=delta,M,L0,E0,k,l
        assert Psi0(rL(L0,M),L0,M)<E0<min(1.0,Psi0(sL(L0,M),L0,M))
        s.gap=min(1.0,Psi0(sL(L0,M),L0,M))-E0
        s.Rmin=brentq(lambda r:Psi0(r,L0,M)-E0,sL(L0,M),rL(L0,M),xtol=1e-14)
        s.Rmax=brentq(lambda r:Psi0(r,L0,M)-E0,rL(L0,M),1e6,xtol=1e-12)
        # largest L with a nonempty well below E^0 (delta=0)
        s.L1=brentq(lambda L:Psi0(rL(L,M),L,M)-E0,L0,1e6,xtol=1e-12)
        s.cl,s.dl=beta(l+1,0.5),beta(l+1,1.5)
        s.xG,s.wG=roots_jacobi(nq,l+0.5,k); s.xH,s.wH=roots_jacobi(nq,l+1.5,k)
        s._solve(rtol)
    def GH(s,r,y):
        N0=np.sqrt(1+s.L0/r**2); am=1-np.exp(-y)*N0
        if am<=0: return 0.0,0.0
        l,k=s.l,s.k
        t=0.5*(1+s.xG); a=am*t; v=np.exp(y)*(1-a)
        # B=(v-N0)(v+N0), v-N0=e^y am (1-t); weight (1-x)^{l+1/2}(1+x)^k, x=2t-1
        g=v**2*(np.exp(y)*am*(v+N0))**(l+0.5)*am**k*am*np.exp(y)
        G=2*np.pi*s.cl*r**(2*l)*np.sum(s.wG*g)*0.5**(l+0.5+k+1)
        t=0.5*(1+s.xH); a=am*t; v=np.exp(y)*(1-a)
        h=(np.exp(y)*am*(v+N0))**(l+1.5)*am**k*am*np.exp(y)
        H=2*np.pi*s.dl*r**(2*l)*np.sum(s.wH*h)*0.5**(l+1.5+k+1)
        return G,H
    def _solve(s,rtol):
        M=s.M
        y0=np.log(s.E0)-0.5*np.log(1-2*M/s.Rmin)
        def rhs(r,Y):
            m,y=Y; G,H=s.GH(r,y); rho,p=s.delta*G,s.delta*H
            return [4*np.pi*r*r*rho,-(m/r**2+4*np.pi*r*p)/(1-2*m/r)]
        sol=solve_ivp(rhs,(s.Rmin,s.Rmax),[M,y0],method='DOP853',rtol=rtol,atol=1e-14,dense_output=True)
        s.sol=sol; mt,yt=sol.y[:,-1]; s.mt=mt; s.Mshell=mt-M
        yinf=yt+0.5*np.log(1-2*mt/s.Rmax); s.Ed=np.exp(yinf)
    def m0(s,r):
        r=np.asarray(r,float); o=np.where(r<=s.Rmin,s.M,s.mt); i=(r>s.Rmin)&(r<s.Rmax)
        if np.any(i): o=o.copy(); o[i]=s.sol.sol(r[i])[0]
        return o
    def y(s,r):
        r=np.asarray(r,float); o=np.empty_like(r)
        a=r<=s.Rmin; b=r>=s.Rmax; i=~(a|b)
        o[a]=np.log(s.E0)-0.5*np.log(1-2*s.M/r[a]); o[b]=np.log(s.Ed)-0.5*np.log(1-2*s.mt/r[b])
        if np.any(i): o[i]=s.sol.sol(r[i])[1]
        return o
    def kappa(s,r):            # e^{mu0+lambda0}
        return s.Ed*np.exp(-s.y(r))/np.sqrt(1-2*s.m0(r)/np.asarray(r,float))
    def Efun(s,r,q,L):         # E_0(z), canonical momentum q
        r=np.asarray(r,float); x=1-2*s.m0(r)/r
        return s.Ed*np.exp(-s.y(r))*np.sqrt(1+x*q*q+L/r**2)
    def f0(s,r,q,L):
        E=s.Efun(r,q,L); a=1-E/s.Ed
        out=(r>sL(s.L0,s.M))
        return np.where(out,s.delta*np.clip(a,0,None)**s.k*np.clip(L-s.L0,0,None)**s.l,0.0)
    def dphi(s,E,L):           # |phi'| = |d phi/dE|
        a=np.clip(1-E/s.Ed,0,None)
        return s.delta/s.Ed*s.k*np.where(a>0,a,1.0)**(s.k-1)*(a>0)*np.clip(L-s.L0,0,None)**s.l
if __name__=='__main__':
    for d in (1e-6,1e-5,1e-4,1e-3):
        S=Shell(d)
        print(f"delta={d:8.1e} Rmin={S.Rmin:.6f} Rmax={S.Rmax:.6f} L1={S.L1:.6f} gap={S.gap:.6f} M_shell={S.Mshell:.6e} M_shell/delta={S.Mshell/d:.5f} E^d={S.Ed:.9f} kappa_b-E^d/E^0={float(S.kappa(np.array([2.5]))[0])-S.Ed/S.E0:.1e}")
