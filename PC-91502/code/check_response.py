# Checks the derivation of the first-order response (1.3) in Section 1.2 (algebra with sympy; numerical tests with non-axisymmetric displacements: reviews/scratch_final3/t4_static_response.py).
import sympy as sp
s,lam,n,p,F,Y0,X,Y1,dn=sp.symbols('s lambda n p F Y0 X Y1 d_n'); eta=lam-1
mu=n+p+lam*dn
# interface conditions on order n: e-w=-(eta/lam) h dE+, d_rho e - lam d_rho w = -eta div_t(h grad_t E) - lam h E ; d_rho e=-(n+p)e/s, d_rho w=d_n w/s
def resp(dE,divt,E):
    e,w=sp.symbols('e w')
    sol=sp.solve([e-w+(eta/lam)*dE, -(n+p)*e/s-lam*dn*w/s+eta*divt+lam*E],[e,w],dict=True)[0]
    return sp.simplify(sol[e])
G=resp(Y0/s,0,F); assert sp.simplify(G-(lam*s**2*F-eta*Y0*dn)/(s*mu))==0
Km=resp(Y1/s,-(n+p)*X/s**2,X); assert sp.simplify(Km-(lam*s**2*X-eta*(Y1*dn+(n+p)*X))/(s*mu))==0
Kp=resp(Y1/s,n*X/s**2,X); assert sp.simplify(Kp-(lam*s**2*X-eta*(Y1*dn-n*X))/(s*mu))==0
# eigenvalue identity: Pi_n div(h grad cos) = c Pi_n(h cos) with c=1/2[-n(n+p)-(1+p)+m(m+p)]
m=sp.symbols('m'); c=sp.Rational(1,2)*(-n*(n+p)-(1+p)+m*(m+p))
assert sp.simplify(c.subs(m,n-1)+(n+p))==0 and sp.simplify(c.subs(m,n+1)-n)==0
# jump of second derivatives: d_rho^2 E+ = -(d-1)/s dE+ - Lap_t E, d_rho^2 E- = -(d-1)/s dE- - Lap_t E - E, dE+=lam dE-
d,dEm,LE,E,h,gg=sp.symbols('d dEm LE E h gg'); dEp=lam*dEm
lhs=-h*((-(d-1)/s*dEp-LE)-lam*(-(d-1)/s*dEm-LE-E))+(1-lam)*gg
assert sp.simplify(lhs-(-eta*(gg+h*LE)-lam*h*E))==0
print('symbolic checks of (1.3) passed')
