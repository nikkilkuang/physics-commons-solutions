# B_1(kappa,Y) for non-axisymmetric harmonics in d=3 (quadrature on S^2) against -(mu_n/s) c G_{+-,n}(s); both families in d=2.
import numpy as np
from scipy.special import lpmv, spherical_jn, jv, factorial
def Ynm(n,m,u):  # real normalized theta-part (times cos m phi), and theta-derivative
    c=np.sqrt((2*n+1)/2*factorial(n-m)/factorial(n+m)); P=lpmv(m,n,u); Pm=lpmv(m,n-1,u) if n-1>=m else 0*u
    dP=(n*u*P-(n+m)*Pm)/np.sqrt(1-u*u)      # d/dtheta P_n^m(cos theta) = (n u P_n^m-(n+m)P_{n-1}^m)/sin
    return c*P,c*dP
u,w=np.polynomial.legendre.leggauss(80); sth=np.sqrt(1-u*u)
def mult(d,n,s,l):
    b=(lambda k:spherical_jn(k,s)) if d==3 else (lambda k:jv(k,s)); p=d-2; eta=l-1
    dn=lambda k:k-s*b(k+1)/b(k); mu=lambda k:k+p+l*dn(k); F=1/mu(0); X=d*s/mu(1); Y0=1-p*F; Y1=d*s-(d-1)*X
    G0=(l*s*s*F-eta*Y0*dn(n))/(s*mu(n)); Gp=(l*s*s*X-eta*(Y1*dn(n)+(n+p)*X))/(s*mu(n)); Gm=(l*s*s*X-eta*(Y1*dn(n)-n*X))/(s*mu(n))
    return dn(n),mu(n),F,X,Y0,Y1,G0,Gp,Gm
worst=0
for l,s in ((0.6,3.3),(2.5,5.1),(1.7,8.3)):
    eta=l-1
    for m in range(0,5):
        for n in range(max(1,m),8):
            dn,mu,F,X,Y0,Y1,G0,Gp,Gm=mult(3,n,s,l); y,dy=Ynm(n,m,u)
            for k in (n-1,n,n+1,n+2):
                if k<m: continue
                kp,_=Ynm(k,m,u)
                # integrate over phi: cos^2(m phi) -> common factor; grad_t E1 . grad_t phi = (1/s^2) dE1/dtheta dphi/dtheta (no phi-derivative of E1)
                B1=np.sum(w*kp*(eta*((Y1*u/s)*(dn/s)*y+(-X*sth)*dy/s**2)-l*X*u*y))
                a=np.sqrt((n*n-m*m)/(4*n*n-1.0)); ap=np.sqrt(((n+1)**2-m*m)/(4*(n+1)**2-1.0))
                y1=(a*Gp if k==n-1 else 0)+(ap*Gm if k==n+1 else 0)
                B0=np.sum(w*kp*(eta*(Y0/s)*(dn/s)*y-l*F*y)); y0=G0*(k==n)
                e=max(abs(B1+mu/s*y1)/(1+abs(mu/s)*abs(Gp)),abs(B0+mu/s*y0)/(1+abs(mu/s*G0))); worst=max(worst,e)
print('d=3 non-axisymmetric multipliers, max error',worst)
th=2*np.pi*np.arange(64)/64; worst=0
for l,s in ((0.6,3.3),(2.5,5.1)):
    eta=l-1
    for n in range(-6,7):
        if n==0: continue
        N=abs(n); dn,mu,F,X,Y0,Y1,G0,Gp,Gm=mult(2,N,s,l)
        for k in range(-8,9):
            kp=np.exp(1j*k*th); y=np.exp(-1j*n*th); dy=-1j*n*y
            B1=np.mean(kp*(eta*((Y1*np.cos(th)/s)*(dn/s)*y+(-X*np.sin(th))*dy/s**2)-l*X*np.cos(th)*y))
            y1=0.5*(Gp if (k==n-1 and n>0) or (k==n+1 and n<0) else 0)+0.5*(Gm if (k==n+1 and n>0) or (k==n-1 and n<0) else 0)
            worst=max(worst,abs(B1+mu/s*y1))
print('d=2 both families, max error',worst)
