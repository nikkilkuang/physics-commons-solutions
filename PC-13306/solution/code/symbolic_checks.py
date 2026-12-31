"""Computer-algebra checks of the algebra used in solution.md, Section 3."""
import sympy as sp
# (A) product identity behind (3.6): d/dx [K(x-x',d)(fk'(x')-fi'(x))] + d/dx'[same] = K (fk''(x')-fi''(x)) - K_Y (fk'(x')-fi'(x))^2
x,xp,al,k0=sp.symbols("x xp alpha kappa0",positive=True); fi=sp.Function('fi'); fk=sp.Function('fk')
X,Y=sp.symbols('X Y',real=True); K=k0*(X**2+Y**2)**(-al)
d=fi(x)-fk(xp); sub=lambda e:e.subs({X:x-xp,Y:d},simultaneous=True)
P=sub(K)*(fk(xp).diff(xp)-fi(x).diff(x))
lhs=P.diff(x)+P.diff(xp)
rhs=sub(K)*(fk(xp).diff(xp,2)-fi(x).diff(x,2))-sub(K.diff(Y))*(fk(xp).diff(xp)-fi(x).diff(x))**2
print("(A) identity (3.6) integrand:", sp.simplify(lhs-rhs)==0)
# (B) derivative of external part: explicit generic polynomials (abstract functions leave unevaluated Subs objects in sympy)
import itertools
y=sp.symbols('y'); c=sp.symbols('c0:40')
mon=[x**i*y**j for i,j in itertools.product(range(3),range(3))]
U1=sum(c[n]*m for n,m in enumerate(mon)); U2=sum(c[n+9]*m for n,m in enumerate(mon)); f=sum(c[n+20]*x**n for n in range(5))
v=(U2-f.diff(x)*U1).subs(y,f)
S=(U2.diff(x)+f.diff(x)*(U2.diff(y)-U1.diff(x))-f.diff(x)**2*U1.diff(y)).subs(y,f)
print("(B) S_i formula (generic polynomials, 23 free coefficients):", sp.expand(v.diff(x)+f.diff(x,2)*U1.subs(y,f)-S)==0)
# (C) matrix exponential on the band, 2nd component of exp(-i xi A tau) e2, and N^2=-s^2
t1,t2,p,q,a,xi,tau,s=sp.symbols('theta1 theta2 p q a xi tau s',positive=True)
A=sp.Matrix([[t1*p,-t2*q],[t1*q,-t2*p+(t1+t2)*a]]); m0=A.trace()/2; N=A-m0*sp.eye(2); s2=t1*t2*q**2-sp.Rational(1,4)*(t1+t2)**2*(p-a)**2
print("(C) N^2 = -s^2 Id:", sp.simplify(N*N+s2*sp.eye(2))==sp.zeros(2)); n0=sp.simplify(N[0,0]); print("    n0 - (th1+th2)(p-a)/2 =", sp.simplify(n0-(t1+t2)*(p-a)/2))
E=sp.cosh(xi*s*tau)*sp.eye(2)-sp.I*sp.sinh(xi*s*tau)/s*N
res=(E.diff(tau)+sp.I*xi*N*E).applyfunc(sp.expand)   # should vanish modulo N^2=-s^2: replace
res=(E.diff(tau)-(-sp.I*xi*N)*(sp.cosh(xi*s*tau)*sp.eye(2))-(-sp.I*xi)*(-sp.I*sp.sinh(xi*s*tau)/s)*(-s**2)*sp.eye(2)).applyfunc(sp.simplify)
print("    d/dtau exp formula consistent:", res==sp.zeros(2))
# (D) ratio q/p = 2^(1-nu)/Gamma(nu) s^nu K_nu(s), numerically
import mpmath as mp
for al0 in (mp.mpf('0.03'),mp.mpf(1)/10,mp.mpf(1)/6):
    nu=mp.mpf(1)/2-al0
    for S0 in (0.3,1.7):
        p0=2*mp.gamma(1-2*al0)*mp.sin(mp.pi*al0)*S0**(2*al0-1); q0=2*mp.sqrt(mp.pi)/mp.gamma(al0)*(mp.mpf(S0)/2)**(al0-0.5)*mp.besselk(nu,S0)
        G=2**(1-nu)/mp.gamma(nu)*mp.mpf(S0)**nu*mp.besselk(nu,S0); assert abs(q0/p0-G)<1e-12, (q0/p0,G)
print("(D) q/p = G formula: True")
