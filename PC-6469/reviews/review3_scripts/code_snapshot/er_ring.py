"""Exact flat black ring of Emparan-Reall (neutral, balanced), used as seed.  Form of the metric: arXiv:hep-th/0608012 (review), Sec. 3;
F(z)=1+lam z, G(z)=(1-z^2)(1+nu z), lam=2nu/(1+nu^2)."""
import numpy as np
def er_functions(x,y,nu,a):
    """lapse^2, P1, omega, A/H-type factor, B, P2 in the normalisation of ringgeom.py with flat radius 2a, plus kappa and Omega"""
    lam=2*nu/(1+nu**2); C=np.sqrt(lam*(lam-nu)*(1+lam)/(1-lam)); R=2*a*np.sqrt((1-nu)/(1-lam)); n=np.sqrt(1-lam)/(1-nu)
    Fx,Fy=1+lam*x,1+lam*y; Gy=(y*y-1)*(1+nu*y)
    gtt=-Fy/Fx; gtp=C*R*(1+y)/Fx*n; gpp=(-C**2*R**2*(1+y)**2/(Fx*Fy)+R**2*Fx*Gy/((x-y)**2*Fy))*n**2
    N2=gtp**2/gpp-gtt; om=-gtp/gpp; P1=gpp*(x-y)**2/(4*a*a*(y*y-1))
    AH=Fx/(1-lam)*(1-nu)/(1+nu*y); B=Fx/(1-lam)*(1-nu)/(1+nu*x); P2=(1+nu*x)/(1-nu)
    Om=np.sqrt((lam-nu)/(lam*(1+lam)))/R/ n**0; T=(1+nu)/(4*np.pi*R)*np.sqrt((1-lam)/(lam*nu*(1+lam)))
    return N2,P1,om,AH,B,P2,2*np.pi*T,Om
