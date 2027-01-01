# T_-(s) of Lemma 3(iii) by my own contour quadrature (double precision, vectorised in s)
# returns that(s) = T_-(s)/( sqrt(pi e) s e^{2 i sqrt s} )
import numpy as np
_x,_w = np.polynomial.legendre.leggauss(24)
def _g0(u):
    u=np.asarray(u,dtype=complex)
    small=np.abs(u)<0.3
    out=np.empty_like(u)
    us=u[small]
    ser=us/12-us**3/720+us**5/30240-us**7/1209600+us**9/47900160
    # (u/(1-e^-u))^{7/2}
    out[small]=(us/(-np.expm1(-us)))**3.5*np.exp(-ser-us)
    ub=u[~small]
    out[~small]=(ub/(-np.expm1(-ub)))**3.5*np.exp(-(1/np.expm1(ub)-1/ub+0.5)-ub)
    return out
def that_minus(s):
    """s: 1d complex array, Re s>=0, |s| large (>~60)"""
    s=np.atleast_1d(np.asarray(s,dtype=complex))
    rs=np.sqrt(s); rho=np.abs(rs)
    # lambda range: piecewise panels; path theta(lam)=clip(lam,-pi/2,pi/2)
    res=np.zeros_like(s)
    lmaxs=np.log(rho)                 # |u|=1
    # width of the peak ~ rho^{-1/2}
    for j,(rt,rh,lm) in enumerate(zip(rs,rho,lmaxs)):
        d=1/np.sqrt(rh)
        inner=np.arange(-12,12.01,0.5)*d
        br=np.concatenate(([-np.log(60.)-2],[-np.pi/2],inner[(inner>-np.pi/2)&(inner<np.pi/2)],[np.pi/2],np.linspace(np.pi/2,max(lm,np.pi/2+1e-9),6)[1:]))
        br=np.unique(br[br<=max(lm,np.pi/2)])
        a=br[:-1];b=br[1:]
        lam=(0.5*(b-a)[:,None]*_x+0.5*(a+b)[:,None]).ravel()
        w=(0.5*(b-a)[:,None]*_w).ravel()
        th=np.clip(lam,-np.pi/2,np.pi/2); dth=((lam>-np.pi/2)&(lam<np.pi/2)).astype(float)
        p=np.exp(lam+1j*th); dp=p*(1+1j*dth)
        u=1j*p/rt
        ex=1j*rt*(p+1/p-2)
        integrand=np.exp(-3.5*(lam+1j*th)+ex)*_g0(u)*dp
        res[j]=np.sum(integrand*w)
    pref=-((1j/rs)**(-2.5))/(np.sqrt(np.pi)*s)
    return pref*res
def that_plus(s):
    return np.conj(that_minus(np.conj(np.atleast_1d(np.asarray(s,dtype=complex)))))
def sinf(s):
    """sin(pi s) f(s), Re s>=0 large"""
    s=np.atleast_1d(np.asarray(s,dtype=complex)); rs=np.sqrt(s)
    return np.sqrt(np.pi*np.e)*s/(2j)*(np.exp(-1j*np.pi*s+2j*rs)*that_minus(s)-np.exp(1j*np.pi*s-2j*rs)*that_plus(s))
