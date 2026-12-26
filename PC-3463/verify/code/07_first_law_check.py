"""First law at O(alpha^2) from the second-order solution (general lambda): M(x_+,q,alpha), S_H, T, Omega_H, J.
   Units: M ~ coefficient m2 in F = 1 - 2m/x ..., first law  dM = T dS + Omega dJ + Phi dQ at fixed Q.
   Normalisation: vacuum/static identities fix relative factors: M=(3pi/8G)(2m), S=(2 pi^2)(4A sqrt(4B)/... )/4G ; checked at order alpha^0 as well."""
import sympy as sp, pickle
from cas import *
d=pickle.load(open('pert.pkl','rb')); h2,F2,P2=d['h2'],d['F2'],d['P2']
G=sp.Integer(1)
ls=lambda N: -sum(xm**k/(k*x**k) for k in range(1,N))
# asymptotics: F = f(1+al^2 F2) -> 1-(s+al^2 mu)/x ; mu=-lim x F2
F2s=sum(c*ls(8)**k for k,c in enumerate(F2)); mu=sp.simplify(-sp.limit(sp.together(x*F2s),x,sp.oo))
print('mu (shift of 2m at fixed x_+,Q) =',sp.factor(mu))
# area of horizon: S^3 with A(s1^2+s2^2)+B s3^2, volume 16 pi^2 A sqrt(B); entropy = V/4
at=lambda L: sum(sp.cancel(c).subs(x,xp)*lp**k for k,c in enumerate(L))
hp=sp.simplify(at(h2)); print('h2(x_+) =',sp.factor(hp))
S0=16*sp.pi**2*(xp/4)*sp.sqrt(xp/4)/4; S2=S0*hp/2
M0=3*sp.pi/8*s; M2=3*sp.pi/8*mu                                   # M = 3 pi (2m)/8 for F=1-2m/x
# temperature: F' /(4pi) sqrt(1/(FG)) with G = A^2 F B/P^2 -> sqrt(F'^2/(F G))= F' P/(F A sqrt(B)) at horizon ; static: 
f=De/x**2; T0=sp.simplify(sp.diff(f,x).subs(x,xp)*(sp.cancel(De/4/f)/(x/4)/sp.sqrt(x/4)).subs(x,xp)/(4*sp.pi))
print('T0 =',sp.simplify(T0),' ; dM0/dx+ - T0 dS0/dx+ (fixed q):')
X,q_=sp.symbols('X q_',positive=True)                               # x_+ = X, x_-=q^2/X
sub={u:sp.sqrt(X),v:q_/sp.sqrt(X)}
M0s,S0s,T0s=[sp.simplify(e.subs(sub)) for e in (M0,S0,T0)]
print('   ',sp.simplify(sp.diff(M0s,X)-T0s*sp.diff(S0s,X)))
# Omega_H at first order: w1' = (16/x^3)(s-lam q+(3/2) q b1), w(inf)=0 -> Omega = w1(x_+) ; Killing vector d_t + w d_psi, J_psi normalisation from first law
w1p=(16/x**3)*(J1+R_(3,2)*q*b1); w1=sp.integrate(sp.expand(w1p),x); Om=sp.simplify(w1.subs(x,xp)); print('Omega_1 =',sp.factor(Om))
# O(alpha^2) at fixed (q): M2 - T0 S2 = (1/2) Omega_1 * Jphys_1, Jphys = c_J * alpha (s-lam q)   (since M(S,J,Q)=M0(S,Q)+ Omega J/2)
lhs=sp.simplify((M2-T0*S2)); ratio=sp.simplify(lhs/(sp.Rational(1,2)*Om*J1)); print('(M2 - T0 S2)/(Omega_1 J_1/2) =',ratio,'  (must be a pure number: normalisation of J)')
