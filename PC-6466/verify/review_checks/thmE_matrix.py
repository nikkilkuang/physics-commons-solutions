# Independent check: minimum over V of M(n,n) (null_shells.md line 111) equals M(z,p)/(2(1+p)^3) of the text,
# and the 4x4 Gram matrix is positive definite on 0<=p<=1 (exact, sympy).
import sympy as sp
z, p, n1, n2 = sp.symbols('z p n1 n2', real=True)
a, b = sp.Rational(5, 7), sp.Rational(8, 15)
Pz = sp.Symbol('Pz', positive=True)
f1 = (sp.Rational(4, 3) + b*Pz)/(1+Pz); f2 = Pz*(b*Pz*z - a)/(1+Pz)**2; ps = -b*Pz*Pz/(1+Pz)
d = lambda f: sp.diff(f, Pz).subs(Pz, p)
f1p, f2p, psp = d(f1), d(f2), d(ps)
f1, f2 = f1.subs(Pz, p), f2.subs(Pz, p)
g2 = 1 - p**2                       # |c|^2
wn = (-z*n1 + n2)                   # (w.n)/|c|
L = (f1*n2 - f2*n1 + psp*wn)        # L/|c|
Q = (sp.Rational(1, 2)*(1+z**2) - p*(z*f1 - f2))*(n1**2+n2**2) - sp.Rational(1, 2)*g2*L**2 - g2*wn*(f1p*n1 + f2p*n2)
Qm = sp.Matrix([[sp.diff(Q, n1, 2)/2, sp.diff(Q, n1, n2)/2], [sp.diff(Q, n1, n2)/2, sp.diff(Q, n2, 2)/2]])
k = sp.Rational(4, 3) - b
B = (1+z**2)*(1+p)**3 - sp.Rational(8, 3)*p*z*(1+p)**2 - 2*p**2*(1+p)*(a+b*z)
M11 = B - 2*k*(1-p)*(1+p)**2*z - (1-p)*p**2*(a+2*b*z)**2
M22 = B + 2*(1-p**2)*(a*(1-p) - 2*b*p*z) - (1-p)*(sp.Rational(4, 3)+k*p)**2
M12 = k*(1-p)*(1+p)**2 - (1-p**2)*z*(a*(1-p) - 2*b*p*z) - (1-p)*p*(sp.Rational(4, 3)+k*p)*(a+2*b*z)
Mt = sp.Matrix([[M11, M12], [M12, M22]])
diff = sp.simplify(2*(1+p)**3*Qm - Mt)
print('2(1+p)^3 min_V M(n,n) - M_text =', diff.applyfunc(sp.factor))
# Gram matrix: M = M0 + M1 z + M2 z^2
M0 = Mt.applyfunc(lambda e: sp.expand(e).coeff(z, 0)); M1 = Mt.applyfunc(lambda e: sp.expand(e).coeff(z, 1)); M2 = Mt.applyfunc(lambda e: sp.expand(e).coeff(z, 2))
assert sp.simplify(M0 + M1*z + M2*z**2 - Mt) == sp.zeros(2)
S = sp.Rational(3, 10)*sp.Matrix([[0, 1], [-1, 0]])
G = sp.BlockMatrix([[M0, M1/2 + S], [M1/2 - S, M2]]).as_explicit()
v = sp.Matrix([1, 0, z, 0]); w = sp.Matrix([0, 1, 0, z])
U = sp.Matrix.hstack(sp.Matrix([1, 0, z, 0]), sp.Matrix([0, 1, 0, z]))
print('U^T G U - M =', sp.simplify(U.T*G*U - Mt))
for kk in range(1, 5):
    m = sp.factor(G[:kk, :kk].det())
    poly = sp.Poly(sp.numer(sp.together(m)), p)
    den = sp.denom(sp.together(m))
    nroots = poly.count_roots(0, 1)
    vals = [m.subs(p, sp.Rational(i, 20)) for i in range(21)]
    print('minor', kk, 'degree', poly.degree(), 'value at 0:', m.subs(p, 0), 'roots in [0,1]:', nroots, 'denominator', den, 'min on grid', float(min(vals)))
