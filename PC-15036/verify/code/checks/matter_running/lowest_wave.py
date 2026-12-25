"""Running response of the lowest partial wave for massless fields of integer spin on Schwarzschild (solution.md, Sec. 8): exact, a few seconds."""
import sympy as sp
r,M=sp.symbols('r M',positive=True); f=1-2*M/r
def V(s,l): return f*(sp.Integer(l*(l+1))/r**2+(1-s*s)*2*M/r**3)            # Regge-Wheeler potential of a massless field of spin s = 0, 1, 2
for s in (0,1,2):
    psi=r**(s+1); assert sp.simplify(f*sp.diff(f*sp.diff(psi,r),r)-V(s,s)*psi)==0        # exact static solution of the lowest wave l = s, regular at the horizon
    # psi (1 + xi^2 g): (f psi^2 g')' = psi^2/f ; the coefficient of 1/r in psi^2/f is the coefficient of ln r in the flux f psi^2 g'
    u=sp.Symbol('u',positive=True); ser=sp.series(1/(1-2*M*u),u,0,2*s+5).removeO(); c=[sp.expand(ser).coeff(u,n) for n in range(2*s+5)]
    k=2*s+3; print('spin %d: psi_static = r^%d ; flux = xi^2 [ %s + (%s) ln r + ... ]'%(s,s+1,' + '.join('(%s) r^%d'%(sp.expand(c[n]/(k-n)),k-n) for n in range(k)),c[k])); assert c[k]==(2*M)**k
# Zerilli equation (even parity, l = 2): the static regular solution is r^3 up to lower powers and has no r^-2 (response) term with a logarithm
n=sp.Integer(2)                                                             # n = (l-1)(l+2)/2
Vz=f*2*(n**2*(n+1)*r**3+3*n**2*M*r**2+9*n*M**2*r+9*M**3)/(r**3*(n*r+3*M)**2)
a=sp.symbols('a0:6'); num=sum(a[i]*M**i*r**(5-i) for i in range(6)); psi=num/(r*(n*r+3*M))
eq=sp.numer(sp.together(f*sp.diff(f*sp.diff(psi,r),r)-Vz*psi)); sol=sp.solve(sp.Poly(sp.expand(eq),r,M).coeffs(),a[1:],dict=True)
print('Zerilli l=2 static solutions of rational form:',[sp.factor(psi.subs(x).subs(a[0],1)) for x in sol])
