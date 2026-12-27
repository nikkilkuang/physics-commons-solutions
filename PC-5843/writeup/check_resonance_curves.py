"""Exact curve-coefficient identities and a direct test of the signed-order separation."""

import mpmath as mp
import sympy as sp

from check_charged_modes import cone_polynomial
from check_hopf_stu import gravitational_quartic
from check_homogeneous_certificates import neutral_coefficients
from check_dense_stu_collars import symmetric_matrix


def exact_identities():
    x, t, S, D = sp.symbols('x t S D')
    N = 1/t**2
    L = N+x/t
    w = L-N
    M = w*w-S*N/3
    B = w*w+(1-4*L)*w-L
    Q = gravitational_quartic(w, L, 0, S)
    V = (-8*Q*N**2/3-24*L**2*M*M+sp.Rational(8,3)*B**2*M)/(64*L**2*N**2)
    assert sp.cancel(-t*B/L-4*x-(1-x*x)*t/(1+x*t)) == 0
    substitution = (4*x-D)/(D*x-3*x*x-1)
    expected = -(2*S**2-12*S*x*x+6*S*x*D-S*D**2+18*x**4-6*x**3*D)/24
    assert sp.cancel(V.subs(t, substitution)-expected) == 0
    assert sp.expand(expected.diff(x)+(3*x*x-S)*(4*x-D)/4) == 0
    d = sp.symbols("d")
    u = (d*d-1)/4
    v = -d*u/2
    approx = d+u*t+v*t*t
    fixed = ((4*x+(3*x*x+1)*t)-4*d*(1+x*t)).subs(x, approx)
    assert sp.Poly(fixed, t).nth(0) == sp.Poly(fixed, t).nth(1) == sp.Poly(fixed, t).nth(2) == 0
    series = sp.Poly(expected.subs({x:approx,D:4*d}).expand(), t)
    A, B3 = series.nth(2), series.nth(3)
    assert sp.expand(A+(3*d*d-S)*u*u/2) == 0
    shift = d*(2*d*d-S+1)/(3*d*d-S)
    assert sp.factor(B3+A*shift) == 0
    # Endpoint inequalities for 1 < -shift < 2 at the extreme negative root.
    s, y = sp.symbols('s y')
    a = s*s
    mag = 2*y*(y*y-a)/(3*y*y-1-2*a)
    assert sp.factor((2*y*(y*y-a)-(3*y*y-1-2*a)).subs(y,1+2*s)) == 12*s*s*(s+1)
    assert sp.simplify(mag.diff(y)*(3*y*y-1-2*a)**2/2-
                       (3*y*y*(y*y-1-a)+a*(1+2*a))) == 0
    # Distinct coefficient parabolas at fixed spin of field degree above two.
    n, J = sp.symbols('n J')
    L = s*J
    b = n**4-n*n+2*n*n*L-3*L*L
    assert sp.expand(b/(n*J)-n*(n*n-1)/J-2*n*s+3*J*s*s/n) == 0
    print("The exact mixed coefficient, fixed-D quartic, quadratic turning coefficient and signed order shift all agree.")


def test_continuous_partner(a, centered, n):
    S = 1+2*a
    half = -sum(mp.sqrt((S+6*c)/3) for c in centered)
    D = 4*half
    def coefficient(order):
        # Solve the physical mixed equation first, then evaluate the direct
        # metric/Maxwell determinant with the independent curvature recurrence.
        x = mp.findroot(lambda gap: (4*gap+(3*gap**2+1)/order)/(1+gap/order)-D, half)
        N = order**2
        L = N+order*x
        w = L-N
        M = w*w-S*N/3
        B = w*w+(1-4*L)*w-L
        Q = a**4*cone_polynomial(1+order,1/a,0,L/a)
        return (-8*Q*N*N/3-24*L*L*M*M+8*B*B*M/3)/(64*L*L*N*N)
    value = coefficient(n)
    partner = mp.findroot(lambda order: coefficient(order)-value, (-n, -n+3))
    predicted = half*(2*half*half-S+1)/(3*half*half-S)
    assert -2 < predicted < -1 and partner < 0
    return predicted, abs(-partner-n-predicted)


def independent_roots():
    mp.mp.dps = 85
    for a in [mp.mpf(1)/5, mp.mpf(1)/4, mp.mpf(2)/3]:
        c = [(1-a)/30, -(1-a)/50, -(1-a)/75]
        assert abs(sum(c)) < mp.mpf("1e-78")
        pred, err = test_continuous_partner(a, c, mp.mpf(2000))
        _, err2 = test_continuous_partner(a, c, mp.mpf(20000))
        assert err2 < err/9 and err2 < mp.mpf("0.0002")
        print("Direct negative-order branch: a =", mp.nstr(a, 8), "limiting positive-order difference",
              mp.nstr(pred, 14), "error at n=20000", mp.nstr(err2, 4))


def critical_equal_charge():
    a = sp.Rational(1, 25)
    target = sp.Rational(324, 3125)
    S = 1+2*a
    assert sp.simplify(target-(1-a)*(S/3)**sp.Rational(3, 2)/2) == 0
    mp.mp.dps = 70
    for j in (500, 5000, 50000):
        U, n = sp.Rational(2*j+1, 10), j//5+1
        A0, A1, A2, _ = neutral_coefficients(a, n, j)
        assert A0 < 0 < A1 and A2 > 0 and U+sp.sqrt(3*S)/2 == n
        r = -2*A0/(A1+sp.sqrt(A1*A1-4*A2*A0))
        # Rational bounds for the larger of the two limiting signed branches.
        assert sp.simplify(target-U*r) > 0 and sp.simplify(1+ j*(U*r-target)) > 0
        e = mp.mpf(str(sp.N(sp.sqrt(18*r), 72)))
        eig = mp.eigsy(symmetric_matrix(mp.mpf(1)/25, e, j), eigvals_only=True)
        L = mp.mpf(j*(j+1))/25
        assert abs(eig[0]-(L-n*n)) < mp.mpf("1e-59") and eig[1]-eig[0] > 1
        print("Critical equal-charge accumulation: j =", j, "U*r =", str(sp.N(U*r, 15)), "against 324/3125.")


if __name__ == "__main__":
    exact_identities()
    independent_roots()
    critical_equal_charge()
