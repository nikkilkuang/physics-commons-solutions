"""Resultant of the cofactors of e1,e2 after removing the common factor C=m^2(m-1)^2(k-1)."""
import sys; sys.path.insert(0, '.')
from sympy import Poly, cancel, factor_list, resultant, symbols, expand, real_roots, gcd, Integer
from s3_degree_certificate import e12_symbolic, m, k
e1, e2 = e12_symbolic()
C = m**2 * (m - 1)**2 * (k - 1)
f1 = expand(cancel(6 * e1 / C)); f2 = expand(cancel(3 * e2 / (2 * C)))
print("deg_k f1, f2:", Poly(f1, k).degree(), Poly(f2, k).degree())
Res = resultant(f1, f2, k)
cst, fl = factor_list(expand(Res), m)
print("constant:", cst)
for f, mult in fl:
    pf = Poly(f, m)
    print("factor degree", pf.degree(), "mult", mult, ":", f if pf.degree() <= 2 else "(irreducible over Q, degree %d)" % pf.degree())
    if pf.degree() > 2:
        rr = [x for x in real_roots(pf)]
        print("   real roots (floats):", [float(x) for x in rr])
# cross-check the run's mod-7 statement on the degree-20 primitive part
big = [f for f, mult in fl if Poly(f, m).degree() == 20]
if big:
    P = Poly(big[0], m)
    if P.LC() < 0: P = -P
    print("P(0..6) mod 7:", [int(P.eval(i)) % 7 for i in range(7)])
