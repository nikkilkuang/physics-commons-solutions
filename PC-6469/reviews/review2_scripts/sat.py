"""Thin ring (Schwarzschild/Kerr string) on the orbit r^2=x, theta=pi/2 of Kerr-AdS5, own derivation from the Kerr-Schild form
 g = g_AdS + lam k k,  k=(1,-a) on (t,phi),  g_AdS = diag(-(1+Y),Y), Y=(x+a^2)/(1-a^2), lam=2m/((x+b^2)(1-a^2)^2)."""
import numpy as np
from mykerr import *
def geom(rp,a,b,x,ea=None):
    ea=1-np.abs(a) if ea is None else ea; X=ea*(1+np.abs(a)); y0=rp*rp; m=(y0+a*a)*(y0+b*b)*(1+y0)/(2*y0); Y=(x+a*a)/X; Yx=1/X; lam=2*m/((x+b*b)*X*X); lx=-lam/(x+b*b)
    return dict(X=X,m=m,Y=Y,Yx=Yx,lam=lam,lx=lx)
def D2(g,x,a,rp,b):                          # = (1+Y)Y - lam*x, written without cancellation near the horizon
    y0=rp*rp; q=x+1+a*a+y0-b*b*(y0+a*a)*(1+y0)/(y0*(x+b*b)); qx=1+b*b*(y0+a*a)*(1+y0)/(y0*(x+b*b)**2)
    return (x-y0)*q/g['X']**2,(q+(x-y0)*qx)/g['X']**2
def K2(g,a,O): return 1+(1-O*O)*g['Y']-g['lam']*(1-a*O)**2, (1-O*O)*g['Yx']-g['lx']*(1-a*O)**2
def omegas(rp,a,b,x,ea=None):
    """both roots Omega of d(D^2|K|^2)/dx=0:  D2x*K2 + D2*K2x = 0, quadratic in w=O-1"""
    g=geom(rp,a,b,x,ea); d,dx=D2(g,x,a,rp,b); Y,Yx,l,lx=g['Y'],g['Yx'],g['lam'],g['lx']; c=np.where(a>0,(1-np.abs(a)) if ea is None else ea,1+np.abs(a))
    # K2 = 1-(2w+w^2)Y - l (c-a w)^2 ;  coefficients in w
    q0=dx*(1-l*c*c)+d*(-lx*c*c); q1=dx*(-2*Y+2*l*a*c)+d*(-2*Yx+2*lx*a*c); q2=dx*(-Y-l*a*a)+d*(-Yx-lx*a*a)
    disc=q1*q1-4*q0*q2; s=np.sqrt(np.where(disc>0,disc,np.nan)); w1=np.where(q1<0,(-q1+s)/(2*q2),2*q0/(-q1-s)); w2=np.where(q1<0,2*q0/(-q1+s),(-q1-s)/(2*q2))
    return g,d,w1,w2
def ringq(g,d,a,w,r0,chi=0.):
    """T,F,Sr,Jr,Mr,J2r for Omega=1+w"""
    O=1+w; k2=1-w*(2+w)*g['Y']-g['lam']*(1-a*O)**2; k=np.sqrt(np.where(k2>0,k2,np.nan)); D=np.sqrt(d); mu=r0/2; q=np.sqrt(1-chi*chi)
    Kphi=O*g['Y']-g['lam']*a*(1-a*O)          # K.phi = g_tphi + O g_phiphi, g_tphi=-lam a, g_phiphi=Y+lam a^2
    ut=1/k; S=2*pi*D*ut*2*pi*mu*mu*(1+q); T=k*q/(4*pi*mu*(1+q)); J2=2*pi*D*ut*mu*mu*chi
    F=2*pi*D*mu/2                               # -int sqrt(-h) P with P=-mu/2 ; equals D|K|/(8T) at chi=0
    J=2*pi*D*mu/2*Kphi/k2; ex=2*F                # J=-dF/dO at fixed T,chi ; M = 2F+O J   (E-O J - O2 J2 - TS = F with TS+O2J2=F)
    return dict(k2=k2,T=T,F=F,S=S,J=J,MmJ=ex+w*J,M=ex+O*J,J2=J2,Kphi=Kphi,O=O)
