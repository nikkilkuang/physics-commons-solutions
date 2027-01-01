"""Large-T reduced function for bounded s (my own expansion):  F = N/( -X_2 (s+1/2)(t+1/2) or -X_2 )
 F_I = (1-q) - (3/eps) G (1+eps rho),   F_II=(s+1/2)*[(1-q-p) - (3/eps)G(1+eps rho)],  q=0, rho=1/(2t)+O(t^-2)
 t=k0+x (k0 even integer) ; everything vectorised complex128, sin(pi w) evaluated with the reduced variable x+s"""
import numpy as np
from scipy.special import loggamma
from numpy.polynomial.legendre import leggauss
eps=0.25; dl=0.01; pie=np.sqrt(np.pi*np.e)
_x,_w=leggauss(80)
def f_small(s):
    """f(s) for Re s<=0.7 by quadrature of the defining integral with z=y^4 (vectorised)"""
    s=np.asarray(s,complex); ed=[0,0.3,0.6,0.8,0.9,0.95,1.0]; tot=np.zeros(s.shape,complex)
    for a,b in zip(ed[:-1],ed[1:]):
        y=(b-a)/2*_x+(a+b)/2; w=(b-a)/2*_w; z=y**4
        h=np.exp(-3.5*np.log1p(-z)-z/(1-z))*4*y**3*w
        tot=tot+(np.exp(-s[...,None]*np.log(z))*h).sum(-1)
    return tot
fmh=float(f_small(np.array(-0.5+0j)).real)
def sinft(k0,x):
    """sin(pi t) f(t) leading asymptotics with first correction  T_-+ = sqrt(pi e) s e^{+-2i sqrt s}(1 + a/( +-i sqrt s)...) ; a fitted below"""
    t=k0+x; r=np.sqrt(t)
    A=np.exp(-1j*np.pi*x+2j*r); B=np.exp(1j*np.pi*x-2j*r)
    c=c1
    return pie*t*(A*(1+c/r)-B*(1+np.conj(c)/r))/(2j)
c1=0j
def Gfac(s,k0,x):
    t=k0+x
    return np.exp(s*np.log(2*t)+loggamma(1-s)+np.log1p(s*(s-1)/(2*t)))*np.sin(np.pi*(x+s))/np.pi
def Fval(which,s,k0,x):
    t=k0+x; g=(3/eps)*Gfac(s,k0,x)*(1+eps/(2*t))
    if which=='I': return 1-g
    p=3*dl/(np.pi*eps)*np.exp(s*np.log(2))*(sinft(k0,x)+np.sin(np.pi*x)*(f_small(s)-fmh))/((t+0.5))
    return (s+0.5)*(1-g)-p
def newton_s(which,s,k0,x,it=40):
    h=1e-6
    for _ in range(it):
        F=Fval(which,s,k0,x); Fs=(Fval(which,s+h,k0,x)-Fval(which,s-h,k0,x))/(2*h); d=F/Fs
        a=np.abs(d); d=np.where(a>0.15,d*0.15/np.maximum(a,1e-300),d); s=s-d
    F=Fval(which,s,k0,x); Fs=(Fval(which,s+h,k0,x)-Fval(which,s-h,k0,x))/(2*h); Ft=(Fval(which,s,k0,x+h)-Fval(which,s,k0,x-h))/(2*h)
    return s,-Ft/Fs,np.abs(F/Fs)
