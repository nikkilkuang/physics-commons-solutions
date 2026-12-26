"""Reviewer script: independent check of the nonlinear angular-degree condition (7)-(8).
At equal parameters k, suppose c_m w^m is the first top-degree (w^m) Taylor term of the remainder.
Necessary: e1(m,k)=0 (z^m coefficient at grade m-1) and e2(m,k)=0 (z^{2m} coefficient at grade 2m-2).
We compute e1, e2 with symbolic m by keeping only top w-degree parts (exact by degree filtration),
cross-check against the untruncated operator for small m, and certify no common root k in (0,1)."""
import sys
from sympy import (symbols, Matrix, expand, diff, Rational, factor, factor_list, resultant, Poly,
                   powsimp, cancel, together, simplify, gcd, sqf_part, real_roots, S, legendre, Integer, nsimplify)
sys.path.insert(0, '.')
from s2_corner_operator import E_series, series_U, U0_matrix

r, w, z, k = symbols('r w z k', positive=True)
m = symbols('m', positive=True)

def e12_symbolic():
    U0 = Matrix([[r, w], [w, (1 - k) * w**2 / r]])
    H1 = Matrix([[0, 0], [0, m * (m - 1) * w**(m - 2)]])
    U = series_U(U0, H1, 2)
    E = E_series_sym(U)
    e1 = cancel(powsimp(expand(E[1] * r**4 / w**m), force=True))
    e2 = cancel(powsimp(expand(E[2] * r**5 / w**(2 * m)), force=True))
    return expand(e1), expand(e2)

def E_series_sym(U):
    # same algorithm as s2.E_series but with symbols r,w declared positive here
    from s2_corner_operator import E_series as Es
    import s2_corner_operator as M
    M.r, M.w = r, w
    return Es(U, 2)

def e_full(mv):
    """untruncated operator at integer m: z^m coefficient of eps term, z^{2m} coefficient of eps^2 term"""
    import s2_corner_operator as M
    rr, ww, zz = M.r, M.w, M.z
    U0 = M.U0_matrix(k * (1 - zz**2))
    phi = ww**mv
    H1 = Matrix([[diff(phi, rr, 2), diff(phi, rr, ww)], [diff(phi, rr, ww), diff(phi, ww, 2)]])
    U = M.series_U(U0, H1, 2)
    E = M.E_series(U, 2)
    P1 = Poly(expand(cancel(together(E[1].subs(ww, zz * rr) / rr**(mv - 4)))), zz)
    P2 = Poly(expand(cancel(together(E[2].subs(ww, zz * rr) / rr**(2 * mv - 5)))), zz)
    return P1.degree(), P1.coeff_monomial(zz**mv), P2.degree(), P2.coeff_monomial(zz**(2 * mv))

if __name__ == '__main__':
    e1, e2 = e12_symbolic()
    print("e1 free symbols:", e1.free_symbols, " e2 free symbols:", e2.free_symbols)
    n = m - 1; lam = m * (m + 1); X = n**2 - k * lam; V = 1 + 2 * k
    Emm = (3 * X**4 + 12 * k * X**3 + (12 * k**2 - 10 * V * n**2) * X**2 + 4 * V * (2 - 3 * k) * n**2 * X + V * n**2 * (3 * V * n**2 - 4)) / 6
    print("e1 == E_{m,m}(k) from (6):", expand(e1 - Emm) == 0)
    print("e1 factored:", factor(e1))
    print("e2 factored:", factor(e2))
    # cross-check with untruncated operator
    import s2_corner_operator as M
    for mv in (2, 3, 4, 5):
        d1, c1, d2, c2 = e_full(mv)
        print(f"m={mv}: full eps-term deg {d1}, z^m coeff matches e1: {expand(c1 - e1.subs(m, mv)) == 0}; "
              f"full eps^2-term deg {d2} (<=2m={2*mv}), z^2m coeff matches e2: {expand(c2 - e2.subs(m, mv)) == 0}", flush=True)
    # resultant in k with m symbolic
    Pk1 = Poly(expand(e1), k); Pk2 = Poly(expand(e2), k)
    print("deg_k e1 =", Pk1.degree(), " deg_k e2 =", Pk2.degree())
    Res = factor(resultant(Pk1.as_expr(), Pk2.as_expr(), k))
    print("Res_k(e1,e2) factor list:")
    cst, fl = factor_list(Res, m)
    print("  constant", cst)
    for f, mult in fl:
        pf = Poly(f, m)
        print(f"  degree {pf.degree()} mult {mult}: ", (f if pf.degree() <= 2 else f"(degree {pf.degree()} irreducible over Q)"))
    # integer roots m>=2 of the resultant: only possible from linear factors
    ints = []
    for f, mult in fl:
        pf = Poly(f, m)
        if pf.degree() == 1:
            root = -pf.all_coeffs()[1] / pf.all_coeffs()[0]
            ints.append(root)
    print("rational roots in m of the resultant:", ints)
    # for those (and any m where leading coefficients in k vanish), check directly
    lc1 = factor(Pk1.LC()); lc2 = factor(Pk2.LC())
    print("leading coeffs in k:", lc1, "|", lc2)
    # direct check: for m = 2..60 no common real root k in (0,1)
    bad = []
    for mv in range(2, 61):
        g = gcd(Poly(e1.subs(m, mv), k), Poly(e2.subs(m, mv), k))
        if g.degree() > 0:
            rts = [x for x in real_roots(g) if 0 < x < 1]
            if rts: bad.append((mv, rts))
    print("integers m in [2,60] with a common root k in (0,1):", bad)
