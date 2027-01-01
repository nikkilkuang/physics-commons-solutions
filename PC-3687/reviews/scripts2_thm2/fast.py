# Vectorised double-precision evaluation of  Phi(s,t) = 4G+1+r  of (3.4), i.e.
#   N_II = (s+1/2)(t+1/2) Gamma(t)/(4 Gamma(1-s)) * Phi(s,t),    Re t>0, Re s<=1/2.
# t = T0 + tp with an even integer T0 (keeps sin(pi t) exact for huge T0).
import sys; sys.path.insert(0,'reviews/scripts2_thm2')
import numpy as np
from scipy.special import loggamma, psi
from tminus import that_minus, that_plus
import lib2
from flint import ctx, acb
ctx.prec=200
FMH=complex(lib2.f(-lib2.HALF)).real
# --- f(s), Re s<=1/2 : f(s)=int_0^infty e^{su} k(u) du, k(u)=e^{-u}(1-e^{-u})^{-7/2}exp(-1/(e^u-1))
_x,_w=np.polynomial.legendre.leggauss(16)
def _panels(br):
    a=br[:-1];b=br[1:]
    return (0.5*(b-a)[:,None]*_x+0.5*(a+b)[:,None]).ravel(), (0.5*(b-a)[:,None]*_w).ravel()
_u,_wu=_panels(np.concatenate((np.geomspace(0.02,2,9),np.linspace(2,74,25)[1:])))
_k=np.exp(-_u)*(-np.expm1(-_u))**(-3.5)*np.exp(-1/np.expm1(_u))
# rotated ray for larger |s|: u=y/zeta
_y,_wy=_panels(np.concatenate((np.geomspace(0.02,1,9),np.geomspace(1,45,15)[1:])))
def _kc(u):
    return np.exp(-u)*(-np.expm1(-u))**(-3.5)*np.exp(-1/np.expm1(u))
def fs(s):
    s=np.asarray(s,dtype=complex); sh=s.shape; s=s.ravel()
    out=np.zeros_like(s)
    z=np.sqrt(-s)
    rot=(z.real>1.0)&(np.abs(z)>2.0)
    idx=np.where(~rot)[0]
    for c in range(0,len(idx),4000):
        ii=idx[c:c+4000]
        out[ii]=np.exp(np.outer(s[ii],_u))@(_k*_wu)
    idx=np.where(rot)[0]
    for c in range(0,len(idx),4000):
        ii=idx[c:c+4000]; zz=z[ii][:,None]
        U=_y[None,:]/zz
        far=U.real>40
        E=-zz*_y[None,:]
        val=np.where(E.real>-60, np.exp(E)*_kc(U),0)
        out[ii]=(val@_wy)/z[ii]
    return out.reshape(sh)
def beta_np(s): return 0.5*(psi(1-s/2)-psi(0.5-s/2))
class Tdata:
    """fixed t = T0+tp"""
    def __init__(self,T0,tp):
        assert T0%2==0
        self.T0=T0; self.tp=complex(tp); self.t=T0+self.tp
        t=self.t
        self.sn=np.sin(np.pi*self.tp)
        self.b1mt=0.5*(psi((1+t)/2)-psi(t/2))      # beta(1-t)
        if abs(t)<90:
            T=lib2.A(t); T=acb(T0)+lib2.A(self.tp)
            self.sf=complex((T*acb.pi()).sin()*lib2.f(T))
        else:
            rs=np.sqrt(t)
            self.sf=(np.sqrt(np.pi*np.e)*t/2j*(np.exp(-1j*np.pi*self.tp+2j*rs)*that_minus(t)-np.exp(1j*np.pi*self.tp-2j*rs)*that_plus(t)))[0]
        self.lt=np.log(t)
        self.lgt=loggamma(t)
    def G(self,s):
        s=np.asarray(s,dtype=complex); t=self.t
        w_=self.tp+s
        # Gamma(t+s)/Gamma(t): two regimes
        rat=np.where(np.abs(s)<0.05*abs(t), (t+s-0.5)*np.log1p(s/t)+s*self.lt-s+(1/12)*(1/(t+s)-1/t)-(1/360)*(1/(t+s)**3-1/t**3)+(1/1260)*(1/(t+s)**5-1/t**5), np.nan)
        if abs(t)<20: rat[...]=np.nan if rat.ndim else np.nan
        bad=np.isnan(rat)
        v=1-s-t
        # form A (Re w>0): Gamma(1-s)Gamma(w)sin(pi w)/(pi Gamma(t));  form B: Gamma(1-s)/(Gamma(t)Gamma(1-w))
        useB=bad&((s+t).real<0.5)
        useA=bad&~useB
        rat=np.where(useA, loggamma(np.where(useA,s+t,1.0))-self.lgt, rat)
        lg1=loggamma(1-s)
        # sin(pi w) * exp(..), guard overflow
        im=np.pi*w_
        e1=np.exp(lg1+np.where(useB,0,rat)+1j*im)/2j; e2=np.exp(lg1+np.where(useB,0,rat)-1j*im)/2j
        A=(e1-e2)/np.pi
        B=np.exp(lg1-self.lgt-loggamma(np.where(useB,v,1.0)))
        return np.where(useB,B,A)
    def r(self,s):
        s=np.asarray(s,dtype=complex)
        r0=self.sn/np.pi*(beta_np(s)-self.b1mt)
        p=(self.sn*(fs(s)-FMH)+self.sf)/(25*np.pi*(s+0.5)*(self.t+0.5))
        return r0+p
    def E(self,s): return 1+self.r(s)
    def Phi(self,s): return 4*self.G(s)+1+self.r(s)
def Phi(s,T0,tp): return Tdata(T0,tp).Phi(np.atleast_1d(np.asarray(s,dtype=complex)))
if __name__=="__main__":
    import random
    random.seed(5); ctx.prec=300
    m=0; mr=0
    for (T0,tp) in [(0,0.6+0.1j),(2,0.3-0.2j),(4,-0.45+0.31j),(10,0.77),(20,1.2-0.3j),(40,-0.25+0.05j),(100,0.3+0.3j),(200,-0.4-0.3j)]:
        S=np.array([complex(random.uniform(-1.4*(T0+2),0.45),random.uniform(-0.8*(T0+2),0.8*(T0+2))) for _ in range(25)])
        val=Tdata(T0,tp).Phi(S)
        for s,v in zip(S,val):
            t=acb(T0)+lib2.A(tp); ss=lib2.A(s)
            ex=lib2.N2(ss,t)*4*(1-ss).gamma()*t.rgamma()/((ss+lib2.HALF)*(t+lib2.HALF))
            ex=complex(ex); e=abs(ex-v)/max(1,abs(ex)); m=max(m,e)
    print("max |Phi_fast-Phi_exact|/max(1,|Phi|) = %.2e"%m)
