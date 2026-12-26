# Independent algebra checks for (F4) and (G2) (reviewer scratch).
import sympy as sp
z = sp.symbols('z')
kap = sp.symbols('kappa', nonzero=True)
C, pi, al, bb = [sp.Function(n)(z) for n in ('C', 'pi', 'alpha', 'betabar')]
D = lambda F: sp.diff(F, z)   # derivation standing in for deltabar
Psi3 = (D(C) + 3*pi*C)/kap                                  # DLP (70)
lamNP = (D(pi) + pi*(pi + al - bb))/kap                     # DLP (67)
Psi4 = (D(Psi3) + (4*pi + 2*al)*Psi3 - 3*lamNP*C)/(2*kap)   # DLP (71) with 2(2pi+alpha)
lhs = 2*kap**2*(3*C*Psi4 - 2*Psi3**2)
rhs = 3*C*(D(D(C)) + (al - bb)*D(C)) - 4*D(C)**2
print('F4 identity residual (with pi = alpha+betabar):', sp.simplify((lhs - rhs).subs(pi, al + bb).doit()))
# null-rotation invariance of 3 C Psi4 - 2 Psi3^2 when Psi0=Psi1=0
a, P3, P4, P2 = sp.symbols('a P3 P4 P2')
P3n = P3 + 3*a*P2; P4n = P4 + 4*a*P3 + 6*a**2*P2
print('null rotation invariance:', sp.expand(3*P2*P4n - 2*P3n**2 - (3*P2*P4 - 2*P3**2)))
# surface Hessian in area latitude: metric dz^2/X + X dphi^2
X = sp.Function('X')(z); Cz = sp.Function('Cz')(z)
Gzz = -sp.diff(X, z)/(2*X); Gzpp = -X*sp.diff(X, z)/2
hess = (X/2)*(sp.diff(Cz, z, 2) - Gzz*sp.diff(Cz, z)) - (1/(2*X))*(-Gzpp*sp.diff(Cz, z))
print('mbar mbar Hess C - X C\'\'/2 =', sp.simplify(hess - X*sp.diff(Cz, z, 2)/2))
# (G2) moments and Jacobian
p, k, q = sp.symbols('p k q')
Zf = k*(1 + q*p)**-3
m0 = sp.simplify(sp.integrate(Zf, (p, -1, 1), conds='none'))
m1 = sp.simplify(sp.integrate(p*Zf, (p, -1, 1), conds='none'))
print('m0 - 2k/(1-q^2)^2 =', sp.simplify(m0 - 2*k/(1 - q**2)**2))
print('m1 + 2kq/(1-q^2)^2 =', sp.simplify(m1 + 2*k*q/(1 - q**2)**2))
J = sp.Matrix([[sp.diff(m0, k), sp.diff(m0, q)], [sp.diff(m1, k), sp.diff(m1, q)]]).det()
print('Jacobian + 4k/(1-q^2)^4 =', sp.simplify(J + 4*k/(1 - q**2)**4))
