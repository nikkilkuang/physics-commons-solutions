"""Pointwise bulk inequality (Prop. 'bulk').  Frame e1=grad f/|grad f|, e2, e3=eta/|eta|; tau=S/C, C^2=1+S^2, k=c/(c+S^2), 1<=c<2.
A=h-K (tr K=0), sigma=A22+A33, gauge k A11+sigma=E (E=kappa f).  All terms divided by e^phi V:
 T1=|A|^2-(tr A)^2 ; T2=-2P(xi,dphi)/V=2 tau(-sigma phi1+A12 phi2)
 T3=-2e^{-phi}div(e^phi E xi)/V = 2E trA + 2E tau phi1 + (positive term 2 kappa S^2/V, dropped)
 T4=2 y^2/C^2 from dA (y=|eta|F/2), with A13=-K13, A23=tau*y-K23 ;  EM: 2(|E|^2+|B|^2)+4tau(E2B3-E3B2)
 Claim: T1+T2+T3+T4 >= -2r(phi1^2/C^2+phi2^2)+2K13^2+2K23^2/C^2,  r=max(c S^2/(4S^2+8c/3), S^2/(4C^2)) <= min(c/4,3S^2/8);
        EM >= 2(E1^2+B1^2)+2(E2^2+B2^2)/C^2."""
import numpy as np, sympy as sp
# symbolic: minimum over (d,E) of the (A11,sigma,phi1,E) part
c,x,d,E,p1,dl=sp.symbols('c x d E p1 dl',real=True)   # x=S^2, dl=A22-A33
tau=sp.sqrt(x/(1+x)); k=c/(c+x); sig=d+E; A11=-d/k
A22=(sig+dl)/2; A33=(sig-dl)/2
part=A11**2+A22**2+A33**2-(A11+sig)**2-2*tau*sig*p1+2*E*(A11+sig)+2*E*tau*p1
part=sp.expand(sp.simplify(part-dl**2/2))
sol=sp.solve([sp.diff(part,d),sp.diff(part,E)],[d,E],dict=True)[0]
mn=sp.simplify(part.subs(sol)); H=sp.hessian(part,(d,E))
print('min over (d,E) / (2 p1^2/C^2) =',sp.factor(sp.simplify(mn/(2*p1**2/(1+x)))),'  expected -c x/(4x+8c/3):',sp.simplify(mn/(2*p1**2/(1+x))+c*x/(4*x+sp.Rational(8,3)*c))==0)
print('Hessian(d,E) det =',sp.factor(sp.simplify(H.det())),' H11 =',sp.factor(sp.simplify(H[0,0])))
# random sampling of everything
rng=np.random.default_rng(1); n=2_000_000
c=rng.uniform(1,2,n); S=10**rng.uniform(-3,3,n); C2=1+S**2; tau=S/np.sqrt(C2); k=c/(c+S**2)
g=lambda: rng.normal(size=n)*10**rng.uniform(-2,2,n)
A22,A33,A12,K13,K23,y,f1,f2,E=[g() for _ in range(9)]
sig=A22+A33; A11=(E-sig)/k; A13=-K13; A23=tau*y-K23
A2=A11**2+A22**2+A33**2+2*(A12**2+A13**2+A23**2); tr=A11+sig
L=A2-tr**2+2*tau*(-sig*f1+A12*f2)+2*E*tr+2*E*tau*f1+2*y**2/C2
r=np.maximum(c*S**2/(4*S**2+8*c/3),S**2/(4*C2))
Rr=-2*r*(f1**2/C2+f2**2)+2*K13**2+2*K23**2/C2
sc=A2+tr**2+f1**2+f2**2+E**2+y**2+K13**2+K23**2
print('min of (L-R)/scale over samples:',((L-Rr)/sc).min(),'  max r-min(c/4,3S^2/8):',(r-np.minimum(c/4,3*S**2/8)).max())
E1,E2,E3,B1,B2,B3=[g() for _ in range(6)]
em=2*(E1**2+E2**2+E3**2+B1**2+B2**2+B3**2)+4*tau*(E2*B3-E3*B2)-2*(E1**2+B1**2)-2*(E2**2+B2**2)/C2
print('EM: min =',(em/(E1**2+E2**2+E3**2+B1**2+B2**2+B3**2)).min())
