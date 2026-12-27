"""Certificates for the extreme neutral STU mode and its nonlinear product range."""

from fractions import Fraction
from itertools import combinations

import mpmath as mp
import sympy as sp

from check_charged_modes import cone_polynomial
from check_homogeneous_certificates import neutral_coefficients


def product_bounds():
    a, j, k = sp.symbols("a j k", positive=True)
    ell2 = a*j*(j+1)
    ell2_product = a*(k*j)*(k*j+1)
    assert sp.expand(k*k*ell2 - ell2_product - a*k*(k-1)*j) == 0
    g = sp.symbols("g0:3", positive=True)
    S = sum(g)
    c = [(gi-S/3)/2 for gi in g]
    # This bounds the largest matter-only value of v^2/n^2 by S.
    assert sp.expand(S*S/6 - sum(ci*ci for ci in c)
                     - sum(x*y/2 for x, y in combinations(g, 2))) == 0
    print("The product-degree identity and the bound on the independent Maxwell block hold identically.")


def exact_example():
    a = sp.Rational(1, 5)
    S = 1+2*a
    j, n = 71, 33
    L = a*j*(j+1)
    v = L-n*n
    z = sp.symbols("z")
    terms = neutral_coefficients(a, n, j)
    raw = terms[0]+terms[1]*z/18+terms[2]*z*z/324
    poly = sp.Poly(raw, z).clear_denoms(convert=True)[1].primitive()[1]
    assert poly.as_expr() == 691924509375*z*z+64294134784825*z-5159326816432
    # The positive root is unique and its square root is the positive charge.
    elow, ehigh = Fraction(28315455803160, 10**14), Fraction(28315455803161, 10**14)
    assert poly.eval(sp.Rational(elow**2)) < 0 < poly.eval(sp.Rational(ehigh**2))
    assert poly.count_roots(0, sp.oo) == 1
    assert sp.Rational(1, 10) < elow < ehigh < sp.Rational(1, 2)
    rmax = sp.Rational(1, 72)  # |e| <= 1/2
    kappa_lower = (1-a)**3*(1+3*a)/3-12*rmax*(1-a*a)-36*rmax*rmax
    assert kappa_lower == sp.Rational(9551, 90000)
    assert 1-a-sp.Rational(1, 2) > 0
    assert 31**2 < L < 32**2 and v == -sp.Rational(333, 5)
    # T < 21/10, 2 min b_i > 1, and the matrix approximation error E_j < 3.
    Tmax = sp.Rational(21, 10)
    assert 3*S < Tmax**2 and (S-sp.Rational(1, 2))/3 > sp.Rational(1, 4)
    assert 2*S+2*a*Tmax/31 < 3
    assert v < (-Tmax+1)*32-3
    assert v*v > S*n*n and v < 0 and a*j*j < n*n
    assert 2*n+1 > 3+2*S and 31+a*j > 2*3+S
    ricci = -n*n*((n+1)*(n+2)-L)/2
    assert ricci == -sp.Rational(456291, 5)
    print("Explicit example a=1/5, j=71, n=33. Primitive polynomial in e^2:", poly.as_expr())
    print("Positive charge in", str(elow), "to", str(ehigh),
          "; discriminant at least", kappa_lower, "; vertical Ricci coefficient", ricci)
    return elow, ehigh


def symmetric_matrix(a, e, j):
    """Act on subsets, indexed by masks, instead of the ordering of (382)."""
    S = 1+2*a
    g = [(S+e)/3, S/3, (S-e)/3]
    b = list(map(mp.sqrt, g))
    L = a*j*(j+1)
    A = mp.matrix(8)
    A[0, 0], A[7, 7] = -1, 2*a
    for i in range(3):
        singleton, complement = 1 << i, 7 ^ (1 << i)
        for h in range(3):
            A[singleton, 1 << h] = -b[i]*b[h]+(2*g[i]-S)*(i == h)
            A[complement, 7 ^ (1 << h)] = -b[i]*b[h]
    for mask in range(7):
        for i in range(3):
            if mask & (1 << i):
                continue
            destination = mask | (1 << i)
            weight = b[i]*mp.sqrt(L-(2*a if destination == 7 else 0))
            A[mask, destination] = A[destination, mask] = weight
    return A


def physical_metric_residual(a, e, j, n):
    """Eliminate the two Maxwell rows and use the original cone curvature recurrence."""
    S = 1+2*a
    L = a*j*(j+1)
    v = L-n*n
    B = v*v+(1-4*L)*v-L
    basis = mp.matrix([[1/mp.sqrt(2), 1/mp.sqrt(6)],
                       [-1/mp.sqrt(2), 1/mp.sqrt(6)], [0, -2/mp.sqrt(6)]])
    c = mp.matrix([e/6, 0, -e/6])
    projected = basis.T*c
    matter = (v*v-S*n*n/3)*mp.eye(2)+4*n*n*basis.T*mp.diag(c)*basis
    relative = mp.lu_solve(matter, -B*projected/3)
    curvature = a**4*cone_polynomial(n+1, 1/a, 0, j*(j+1))
    return curvature-24*mp.fdot(c, c)*L*L-8*B*mp.fdot(projected, relative)


def check_directly(low, high):
    mp.mp.dps = 70
    a = mp.mpf(1)/5
    e = mp.findroot(lambda e: physical_metric_residual(a, e, 71, 33),
                    (mp.mpf("0.2"), mp.mpf("0.4")))
    convert = lambda q: mp.mpf(q.numerator)/q.denominator
    assert convert(low) < e < convert(high)
    errors = []
    for j, n, charge in [(71, 33, e), (194, 88, None), (232, 105, None)]:
        if charge is None:
            charge = mp.findroot(lambda value: physical_metric_residual(a, value, j, n),
                                 (mp.mpf("0.1"), mp.mpf("0.5")))
        vals = mp.eigsy(symmetric_matrix(a, charge, j), eigvals_only=True)
        L = a*j*(j+1)
        error = abs(vals[0]-(L-n*n))
        errors.append(error)
        assert vals[1]-vals[0] > 1 and mp.mpf("0.1") < charge < mp.mpf("0.5")
        print("Independent physical rows and subset matrix at (j,n) =", (j, n),
              "give charge", mp.nstr(charge, 17))
    assert max(errors) < mp.mpf("1e-60")
    print("Largest absolute lowest-eigenvalue discrepancy:", mp.nstr(max(errors), 5))

    # Independently differentiate the complex metric at the north pole.
    # The two inputs of the potential are squared complex radii.
    n, j = 33, 71
    def potential(t, b, amplitude):
        x = (t+b)**5
        return x+amplitude*x**(n+1)*mp.legendre(j, (t-b)/(t+b))

    def entries(t, amplitude):
        fun = lambda u: potential(u, 0, amplitude)
        return (mp.diff(fun, t)+t*mp.diff(fun, t, 2),
                mp.diff(lambda b: potential(t, b, amplitude), 0))

    def ricci(amplitude):
        logvol = lambda t: mp.log(mp.fprod(entries(t, amplitude)))
        numerator = mp.diff(logvol, 1)+mp.diff(logvol, 1, 2)
        return -numerator/(2*entries(1, amplitude)[0])

    error = abs(mp.diff(ricci, 0)+mp.mpf(456291)/5)
    assert error < mp.mpf("1e-55")
    print("Complex-coordinate differentiation verifies the physical curvature harmonic within 1e-55.")


if __name__ == "__main__":
    product_bounds()
    check_directly(*exact_example())
