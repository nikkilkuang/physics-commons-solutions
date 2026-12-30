"""phi = R(omega) f in the normal gauge (solution.md, section 5), one angular level, computed from the two regular columns.
f is given on the half-line through g = P f; the end contributions with f(end) != 0 at a sigma = +1 end are conditionally
convergent, so the integral is taken along with the particular solution v = f(end)/Gamma (section 6.3)."""
import numpy as np
from radial import eig,column
def gauge(s,m,w,x):
    """P on the two collars and a smooth interpolation: P = varpi^-1 e^{-i w t + i m p}."""
    h=lambda q:np.where(q<=0,0.0,np.where(q>=1,1.0,1/(1+np.exp(np.minimum(1/np.clip(q,1e-9,1)-1/np.clip(1-q,1e-9,1),700.0)))))
    c=h((x-1.125)/(3-1.125))
    lt=(1-c)*(2*np.log(x)-2/x)+c*(-x-2*np.log(x)); lp=(1-c)*(-1/x); lv=(1-c)*(s-.5)*np.log(x)+c*(s+.5)*np.log(x)
    return np.exp(-lv-1j*w*lt+1j*m*lp)
def R_minus(s,m,k,w,fx,ny=6000,ymax=None):
    """sigma=-1 at both relevant collars not needed: used for compactly supported f. Returns ys, phi."""
    lam=eig(m,s,w,k); ell=max(abs(m),1)+k; N=1+ell+abs(w); T=40*N*N; d=2*w-m
    ys=np.linspace(np.log(abs(d)/T),np.log(T/abs(w)),ny); x=np.exp(ys)
    uL,dL,_=column('H',s,m,w,lam,ys,N); uR,dR,_=column('I',s,m,w,lam,ys,N); W=(uL*dR-dL*uR)[ny//2]
    g=gauge(s,m,w,x)*fx(x); h=ys[1]-ys[0]
    A=np.concatenate([[0],np.cumsum((uL*g)[1:]+(uL*g)[:-1])*h/2]); Bt=np.concatenate([[0],np.cumsum(((uR*g)[::-1])[1:]+((uR*g)[::-1])[:-1])*h/2])[::-1]
    u=(uR*A+uL*Bt)/W
    # value at the horizon itself: u_L = P_H * psi, psi(0)=1 (normalisation of column)
    return ys,u/gauge(s,m,w,x),Bt[0]/W
