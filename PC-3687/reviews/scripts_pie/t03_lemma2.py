"""Lemma 2: sup over the stated regions of |rho| T^{1/2}, |d rho| T ; decay in (ii). Vectorised Gauss-Legendre, double precision."""
import numpy as np
from numpy.polynomial.legendre import leggauss
xg,wg=leggauss(60)
def panels(edges):
    x=[];w=[]
    for a,b in zip(edges[:-1],edges[1:]):
        x.append((b-a)/2*xg+(a+b)/2); w.append((b-a)/2*wg)
    return np.concatenate(x),np.concatenate(w)
def rho_all(sig,s,t,nder=True):
    """returns rho, ds rho, dt rho ; s array, t scalar complex, T>=1/8"""
    s=np.atleast_1d(np.asarray(s,complex)); T=t.real
    # phi=pi-x^k, k chosen to regularise cos^{T-1}
    k=10
    X=np.pi**(1/k)
    ed=np.concatenate([np.linspace(0,X*0.8,8),X*(1-0.2*np.linspace(1,0,30)[1:]**1.5)])
    x,w=panels(ed)
    ph=np.pi-x**k; c=np.sin(x**k/2); L=np.log(c)+0.5j*sig*ph
    base=(t-1)*L
    Ex=np.exp(base[None,:]+1j*sig*ph[None,:]*s[:,None])*(-0.5j*sig)*(k*x**(k-1)*w)[None,:]
    I1=Ex.sum(1); I1s=(Ex*(1j*sig*ph)).sum(1); I1t=(Ex*L).sum(1)
    # second: v=1-x^k
    ed=np.concatenate([np.linspace(0,0.8,8),1-0.2*np.linspace(1,0,30)[1:]**1.5]); x,w=panels(ed)
    v=1-x**k; L1=k*np.log(x); L2=np.log(1-v/2)
    Ex=np.exp((t-1)*L1[None,:]+(s[:,None]-1)*L2[None,:])*(k*x**(k-1)*w)[None,:]
    I2=Ex.sum(1); I2s=(Ex*L2).sum(1); I2t=(Ex*L1).sum(1)
    return (I1+I2/2)/3,(I1s+I2s/2)/3,(I1t+I2t/2)/3
if __name__=="__main__":
    # check against mpmath version
    import mpmath as mp
    from t02_check import rho as rmp
    for (s,t) in ((-3.2+0.7j,2.3+0.4j),(0.4+5j,0.2-0.8j),(-35+3j,20.1+0.9j)):
        a=rho_all(1,s,t)[0][0]; b=complex(rmp(1,mp.mpc(s),mp.mpc(t))); print("check",s,t,abs(a-b)/abs(b))
    print("(i) sup |rho| sqrt(T), sup(|ds|+|dt|) T over Re s>=-2T+1, |Im t|<=1, sigma Im s>=-1")
    for T in (1,1.5,2,4,8,20,60,200,600,2000):
        m0=m1=0
        for it in (-1,-0.5,0,0.5,1):
            t=complex(T,it)
            for re in np.concatenate([-2*T+1+np.array([0,0.3,1,3,10]),np.linspace(-2*T+1,10,25),[30,100]]):
                im=np.concatenate([np.linspace(-1,3,17),[5,10,30,T/3,T,3*T]])
                for sig in (1,-1):
                    r,rs,rt=rho_all(sig,re+1j*sig*im,t)
                    m0=max(m0,np.abs(r).max()*T**.5); m1=max(m1,(np.abs(rs)+np.abs(rt)).max()*T)
        print(f"T={T:7.1f}  {m0:8.4f} {m1:8.4f}")
    print("(ii) sup |rho| over |s|=R, Re s>=-6, sigma Im s>=-1, T in [1/8,8]")
    for R in (10,30,100,300,1000):
        m=0
        for T in (0.125,0.2,0.375,0.5,1,2,4,8):
            for it in (-1,0,1):
                th=np.linspace(-np.pi/2,np.pi/2+0.7,400); s=R*np.exp(1j*th); s=s[(s.real>=-6)&(s.imag>=-1)]
                # for Re s large the oscillation in phi is resolved only if |Re s| moderate; use enough nodes
                r=rho_all(1,s,complex(T,it))[0]; m=max(m,np.abs(r).max())
        print(f"R={R:6d} sup|rho|={m:.4f}")
