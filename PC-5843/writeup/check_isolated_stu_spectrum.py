"""An all-orders integer test for the complete kernel on the simple STU resonance loci."""

import mpmath as mp
import sympy as sp

from check_charged_modes import cone_polynomial
from check_hopf_stu import gravitational_quartic


a, N, L, u, v, e = sp.symbols("a N L u v e")
S = 1+2*a
gap = L-N
M = gap**2-S*N/3
B = gap**2+(1-4*L)*gap-L
Q = gravitational_quartic(gap, L, 0, S)
A0 = Q*M**2
A1 = -8*Q*N**2/3-24*L**2*M**2+sp.Rational(8, 3)*B**2*M
A2 = 64*L**2*N**2
A3 = -sp.Rational(32, 3)*B**2*N
rule1, rule2 = A0-u*A2, A1-v*A2


def universally_present_factors():
    for i, expression in enumerate([rule1, rule2]):
        P = sp.Poly(expression, N, L)
        assert P.degree(L) == [8, 5][i]
        assert min(2*d+h for (d, h), coeff in P.terms()) == 6
        at_zero = [L**6*(L-2*a)**2, 0][i]
        assert sp.expand(expression.subs(N, 0)-at_zero) == 0
        translated = sp.Poly(P.as_expr().subs(N, N+1), N, L)
        assert min(sum(monomial) for monomial, coeff in translated.terms()) == 2
        if i == 0:
            expected = -16*(-3*a**4+2*a**3+3*a**2+108*u-2)/27
            assert sp.expand(translated.coeff_monomial(L**2)-expected) == 0
    print("Generic resultant: weighted orders at (0,0) and ordinary orders at (1,0) certify the universal factors N^20 (N-1)^4.")


def field_residue(x, prime):
    numerator, denominator = map(int, sp.fraction(sp.cancel(x)))
    return numerator*pow(denominator, -1, prime) % prime


def modular_screen():
    spin = sp.Rational(1, 5)
    data = {a: spin, N: 33**2, L: spin*71*72}
    U, V = [sp.cancel(x.subs(data)/A2.subs(data)) for x in (A0, A1)]
    assert [field_residue(x, 43) for x in (spin, U, V)] == [26, 24, 28]
    quadratics = [sp.Poly(z.subs({a: spin, u: U, v: V}), L, N)
                  .clear_denoms(convert=True)[1].primitive()[1] for z in (rule1, rule2)]
    # Compute in Q first, then perform the calculation again in F_43.
    rational = sp.Poly(sp.resultant(*(q.as_expr() for q in quadratics), L), N)
    multiplier = sp.Poly(N**20*(N-1)**4*(N-33**2), N)
    rational_residual = rational.exquo(multiplier).primitive()[1]
    assert rational.degree() == 32 and rational_residual.degree() == 7
    finite = [sp.Poly(q.as_expr(), L, N, modulus=43) for q in quadratics]
    result = finite[0].resultant(finite[1])
    residual = result.exquo(sp.Poly(multiplier.as_expr(), N, modulus=43)).monic()
    assert residual == sp.Poly(rational_residual.as_expr(), N, modulus=43).monic()
    expected = [1, 7, 25, 38, 1, 35, 42, 18]
    assert [int(co) % 43 for co in residual.all_coeffs()] == expected
    assert residual.gcd(sp.Poly(N**43-N, N, modulus=43)).is_one
    for value, expected_l in [(1, L*L), (33**2, L+1)]:
        reduced = [sp.Poly(q.as_expr().subs(N, value), L, modulus=43) for q in quadratics]
        assert [poly.degree() for poly in reduced] == [8, 5]
        assert reduced[0].gcd(reduced[1]) == sp.Poly(expected_l, L, modulus=43)
    assert sp.Poly(rational_residual, N).ground_roots() == {}
    assert rational.ground_roots() == {1089: 1, 1: 4, 0: 20}
    for value, factor in [(1, L*L), (1089, L-sp.Rational(5112, 5))]:
        eqs = [sp.Poly(q.as_expr().subs(N, value), L, domain=sp.QQ) for q in quadratics]
        assert eqs[0].gcd(eqs[1]) == sp.Poly(factor, L, domain=sp.QQ)
    print("The degree-32 rational resultant has rational N roots 0, 1, 1089, with multiplicities 20, 4, 1.")
    print("The residual polynomial mod 43 has no root; the angular gcds at 1 and 1089 are L^2 and 5L-5112 up to scalars.")

    test = sp.Poly(e**4-2*e**2-6, e, modulus=13)
    assert test.is_irreducible and sp.Poly(e**169-e, e, modulus=13) % test == sp.Poly(-2*e, e, modulus=13)
    direct = sp.Poly(691924509375*e**4+64294134784825*e**2-5159326816432, e, modulus=13)
    assert direct.monic() == test
    print("In F_13 the quartic has remainder -2e for e^169-e and hence is irreducible.")


def high_mode_example():
    # All three centered charges are nonzero and pairwise different.
    spin, slope = sp.Rational(1, 5), sp.Rational(13, 100)
    n, j = 12959889, 28979190
    assert (n-33) % 559 == (j-71) % 559 == 0
    direction = [1, slope, -1-slope]
    r = sum(t*t for t in direction)/36
    h = sum(t**3 for t in direction)/216
    values = {a: spin, N: n*n, L: spin*j*(j+1)}
    raw = (A0+r*A1*e**2+h*A3*e**3+r*r*A2*e**4).subs(values)
    polynomial = sp.Poly(raw, e).clear_denoms(convert=True)[1].primitive()[1]
    assert sp.Poly(polynomial.as_expr(), e, modulus=13).monic() == sp.Poly(e**4-2*e**2-6, e, modulus=13)
    low, high = sp.Rational(23682250972213560, 10**17), sp.Rational(23682250972213562, 10**17)
    assert polynomial.count_roots(sp.Rational(1, 5), sp.Rational(2, 5)) == 1
    assert polynomial.eval(low) < 0 < polynomial.eval(high)
    limit = sp.Rational(2, 5)
    max_r, min_h = r*limit**2, -abs(h)*limit**3
    kappa2 = (1-spin)**3*(1+3*spin)/3+96*min_h-12*max_r*(1-spin**2)-36*max_r**2
    assert kappa2 == sp.Rational(544324671, 3906250000)
    assert 1-spin-(1+slope)*limit > 0
    assert (1+2*spin-(1+slope)*limit)/3 > sp.Rational(1, 4)
    angular = values[L]
    velocity = angular-n*n
    assert velocity == -26485263 and velocity**2 > 4*angular
    assert velocity**2 > (1+2*spin)*n*n
    assert angular > 31**2 and 2*j+2 == 57958382
    print("At (j,n) =", (j, n), "the all-distinct quartic brackets e between", low, "and", high)
    print("Discriminant lower bound", kappa2, "and marked dimension", 2*j+2)

    # Independent computation: use the original curvature recurrence and solve both
    # physical Maxwell rows in an orthonormal centered basis at high precision.
    mp.mp.dps = 100
    star = mp.mpf(1)/5
    ell = star*j*(j+1)
    w = ell-n*n
    mixed = w*w+(1-4*ell)*w-ell
    gravity = star**4*cone_polynomial(n+1, 1/star, 0, j*(j+1))
    basis = mp.matrix([[1/mp.sqrt(2), 1/mp.sqrt(6)],
                       [-1/mp.sqrt(2), 1/mp.sqrt(6)], [0, -2/mp.sqrt(6)]])
    def row(charge):
        coeffs = mp.matrix([charge/6, charge*13/600, -charge*113/600])
        projected = basis.T*coeffs
        mat = (w*w-(1+2*star)*n*n/3)*mp.eye(2)+4*n*n*basis.T*mp.diag(coeffs)*basis
        matter = mp.lu_solve(mat, -mixed*projected/3)
        return (gravity-24*ell*ell*mp.fdot(coeffs, coeffs)
                -8*mixed*mp.fdot(projected, matter))
    measured = mp.findroot(row, (mp.mpf("0.22"), mp.mpf("0.25")), verify=False)
    assert mp.mpf(int(low.p))/int(low.q) < measured < mp.mpf(int(high.p))/int(high.q)
    print("Original three-row equation gives e =", mp.nstr(measured, 20))


if __name__ == "__main__":
    universally_present_factors()
    modular_screen()
    high_mode_example()
