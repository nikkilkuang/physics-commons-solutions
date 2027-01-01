#!/usr/bin/env python3
"""CAS checks for thin (blackfold) rings in AdS5 with S^2 spin. G=1, unit AdS radius.
Ring: radius R, local Kerr string with mass per length mu and spin parameter mu*chi (0<=chi<1).
"""
import sympy as sp
R,mu,ch=sp.symbols('R mu chi',positive=True); pi=sp.pi
V=1+R**2; ca=sp.sqrt(2+3*R**2); sa=sp.sqrt(1+3*R**2); s=sp.sqrt(1-ch**2)
M=3*pi*mu*R*V**sp.Rational(3,2)
J1=pi*mu*R**2*sa*ca
J2=2*pi*R*mu**2*ch*ca
S=4*pi**2*mu**2*R*ca*(1+s)
T=sp.sqrt(V)/ca*s/(4*pi*mu*(1+s))
O1=sp.sqrt(V)*sa/(R*ca)
O2=sp.sqrt(V)/ca*ch/(2*mu*(1+s))
for x in (R,mu,ch):
    res=sp.simplify(sp.diff(M,x)-T*sp.diff(S,x)-O1*sp.diff(J1,x)-O2*sp.diff(J2,x)); print('first law, d/d',x,':',res); assert res==0
print('M-J1 -> agrees with 0806.1954 for chi=0, mu=r0/2:', sp.simplify(M.subs(mu,sp.Symbol('r0')/2)-sp.Rational(3,2)*pi*sp.Symbol('r0')*R*V**sp.Rational(3,2)))
c=sp.simplify(O1**2-1-(1+2*R**2)/(R**2*(2+3*R**2))); print('Omega1^2-1 = (1+2R^2)/(R^2(2+3R^2)) :',c); assert c==0
Phi=sp.simplify(M-T*S-O1*J1-O2*J2)
print('Phi - (T S + Omega2 J2) =',sp.simplify(Phi-T*S-O2*J2))   # Smarr of the Kerr string: G=m/2 => Phi = T S + O2 J2
# blackfold potential: F(R;T,O1,O2) = (1/2) * 2 pi R sqrt(V) |k| * m(T,O2),  |k|^2 = V-O1^2 R^2
x,W=sp.symbols('x W',positive=True)
F2=x*(1+x)*(1+x-W*x); st=sp.solve(sp.diff(sp.log(F2),x),W); print('stationary Omega1^2 =',[sp.factor(q) for q in st])
assert any(sp.simplify(q-(1+x)*(1+3*x)/(x*(2+3*x)))==0 for q in st)
# scaling argument for arbitrary closed strings in AdS5 with |Omega_i|<=1:
r2,zd2,B,KO,Kg=sp.symbols('r2 zd2 B KO Kg',nonnegative=True)   # r2=|z|^2, zd2=|z'|^2, B=(Re zbar z')^2<=r2 zd2, KO=sum Omega_i^2 r_i^2<=r2, Kg=(K.gamma')^2
lam=sp.symbols('lam',positive=True)
N2=1+lam**2*r2-lam**2*KO; gg=lam**2*zd2-lam**4*B/(1+lam**2*r2)
I2=(N2*gg+lam**4*Kg)*N2      # (integrand)^2 = (-det h)(-K^2)
d=sp.simplify(sp.diff(gg,lam).subs(lam,1)); low=sp.simplify(d.subs(B,r2*zd2)-2*zd2/(1+r2)**2)
print('d/dlam of gamma\'.gamma\' at B=max equals 2|z\'|^2/(1+r^2)^2 :',low); assert low==0
print('d/dlam N^2 =',sp.factor(sp.diff(N2,lam).subs(lam,1)),'>=0 when KO<=r2;  d/dlam (K.g\')^2 = 4 Kg >= 0')
# ring with a strut: conical defect 2 pi exp(-L/2) on the disk inside the ring = brane of tension -(exp(-L/2)-1)/(4G) with free energy tension*pi R^2
rp,a=sp.symbols('r_p a',positive=True); kap=(rp**2-a**2)/(2*rp*(rp**2+a**2)); om=a/(rp**2+a**2); rho=sp.simplify(sp.sqrt(sp.factor(kap**2+om**2))); m1=(rp**2+a**2)/(2*rp)      # Kerr (string) in its rest frame: surface gravity, angular velocity, mass (per length)
q=sp.simplify(m1-1/(2*(kap+rho))); print('Kerr string: mass per length = 1/(2(kappa+sqrt(kappa^2+Omega2^2))) :',q); assert q==0
w,Dl,K2=sp.symbols('w Delta K2',positive=True); O=sp.Symbol('Omega'); k=sp.sqrt(1+(1-O**2)*R**2); F=pi*R*sp.sqrt(V)*k/(2*K2)-Dl/4*pi*R**2      # K2=kappa+rho, Delta=exp(-L/2)-1
rhs=sp.diff(R*sp.sqrt(V)*k,R)/(2*R); q=sp.simplify(sp.solve(sp.diff(F,R),Dl)[0]*K2/2-rhs); print('balance: (kappa+rho)/2 (exp(-L/2)-1) = (1/2R) d/dR[R sqrt(1+R^2)|K|] :',q); assert q==0
q=sp.simplify(rhs.subs(O,1)-(1+2*R**2)/(2*R*sp.sqrt(V))); assert q==0 and sp.expand((1+2*R**2)**2-4*R**2*V)==1; print('Omega1=1: right side = (1+2R^2)/(2R sqrt(1+R^2)) > 1, because (1+2R^2)^2-4R^2(1+R^2)=1; for |Omega1|<1 it is larger (|K|>=1 and |K| grows with R)')
import numpy as np
f=sp.lambdify((R,O),rhs,'numpy'); g=np.exp(np.linspace(np.log(1e-2),np.log(1e3),20001)); print('smallest value over R for Omega1 = 1, .9, .7, .5, 0:',' '.join('%.3f'%f(g,o).min() for o in (1.,.9,.7,.5,0.)))
print('ALL CHECKS PASSED')
