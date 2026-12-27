"""An isolated two-dimensional species/metric kernel with three distinct horizon scalars."""

from fractions import Fraction
from math import comb, isqrt

import mpmath as mp
import sympy as sp
from sympy.polys.agca.extensions import MonogenicFiniteExtension

from stu_quadratic_exact import full_rows
from check_hopf_stu import gravitational_quartic
from check_nonlinear_stu_seed import nonlinear_equations, physical_rows


def algebraic_certificates():
    a, z = sp.symbols("a z")
    d = ((1+2*a)/3-z)/4
    r, hmax = 6*d*d, 6*d**3
    kappa_max = (1-a)**3*(1+3*a)/3+96*hmax-12*r*(1-a*a)-36*r*r
    assert sp.expand(48*kappa_max-(4*a-3*z-1)**2*(16*a-27*z*z+6*z+5)) == 0
    n, j = 2, 8
    spin = (4+2*sp.sqrt(13))/216
    S, N = 1+2*spin, n*n
    L = spin*j*(j+1)
    w = L-N
    d = sp.simplify((S/3-w*w/N)/4)
    r = 6*d*d
    h = 6*d**3*(1-sp.sqrt(2)/100)
    B = w*w+(1-4*L)*w-L
    M = w*w-S*N/3
    Q = gravitational_quartic(w, L, 0, S)
    assert all(sp.simplify(v) == 0 for v in (B, M+4*N*d, Q-24*r*L*L))
    kappa = sp.expand((1-spin)**3*(1+3*spin)/3+96*h-12*r*(1-spin**2)-36*r**2)
    # Isolate the discriminant and charge positivity by rational interval
    # arithmetic in 1, sqrt(2), sqrt(13) and sqrt(26).
    def bound(expr):
        result = [sp.Rational(0), sp.Rational(0)]
        for term in sp.expand(expr).as_ordered_terms():
            factor, radical = term.as_coeff_Mul()
            radicand = radical**2
            assert factor.is_Rational and radicand.is_Integer and radicand >= 1
            radix = 10**12
            floor, exact = sp.integer_nthroot(int(radicand)*radix**2, 2)
            endpoints = [factor*sp.Rational(t, radix) for t in (floor, floor+int(not exact))]
            result[0] += min(endpoints)
            result[1] += max(endpoints)
        return result
    kel, keh = bound(kappa)
    assert sp.Rational(8251, 100000) < kel <= keh < sp.Rational(8252, 100000)
    assert bound(1-spin-9*d)[0] > sp.Rational(3, 20)
    assert sp.simplify(w+n/(2*n+sp.sqrt(4*n*n-3))) == 0
    assert 4*j+3 == 35
    # Excluding any further positive-degree mixed-zero mode by the ratio of
    # the two embeddings, independently of the size of the putative indices.
    conjugate = spin.xreplace({sp.sqrt(13):-sp.sqrt(13)})
    assert sp.simplify(((spin-conjugate)/(spin+conjugate))**2-(4-sp.Rational(3, n*n))) == 0
    bpoly=sp.Poly(sp.minimal_polynomial(h, sp.Symbol("h")), sp.Symbol("h"))
    assert bpoly.degree()==4  # h is outside the quadratic coefficient field.
    print("The joint seed has two independent columns in the transverse kernel, dimension 35 with all harmonics and the radial slope.")
    print("Exact root isolation yields 0.08251 < kappa^2 < 0.08252 and 1-a-9d > 3/20. The cubic invariant has degree four.")


def exact_nonlinear_response():
    """Use a quotient over Q(sqrt(13)) valid at all ordered angular roots."""
    variable = sp.Symbol("t")
    base = sp.QQ.algebraic_field(sp.sqrt(13))
    cosine = (1-3*variable**2)/(1+3*variable**2)
    twist = sp.cancel(100*(4*cosine**3-3*cosine-1))
    top, bottom = sp.fraction(twist)
    modulus = sp.Poly(top**2-2*bottom**2, variable, domain=base).monic()
    domain = MonogenicFiniteExtension(modulus)
    t = domain.generator
    a = domain.convert((2+sp.sqrt(13))/108)
    S = 1+2*a
    n, j = 2, 8
    L = a*j*(j+1)
    d = (S/3-(L-4)**2/4)/4
    denominator = 1+3*t*t
    centered = [2*d*(1-3*t*t)/denominator,
                d*(-1+3*t*t-6*t)/denominator,
                d*(-1+3*t*t+6*t)/denominator]
    r, h = sum(c*c for c in centered), sum(c**3 for c in centered)
    assert r == 6*d*d and (100*(h/(6*d**3)-1))**2 == domain.convert(2)
    magnetic = [c+(c*c-r/3)/d for c in centered]
    assert sum(magnetic) == domain.zero and any(magnetic)
    zero = [domain.zero]*3
    basis = [[domain.one if i == k else domain.zero for i in range(3)] for k in range(3)]

    def rows(order, degree, first, second):
        return full_rows(order, degree, first, second, domain=domain, spin=a, centered=centered)

    def determinant(columns):
        u, v, w = columns
        return (u[0]*(v[1]*w[2]-v[2]*w[1])+u[1]*(v[2]*w[0]-v[0]*w[2])
                +u[2]*(v[0]*w[1]-v[1]*w[0]))

    columns = [rows(2*n, 2*j, b, zero)[1] for b in basis]
    divisor = determinant(columns)
    inverse = domain.one/divisor
    assert inverse*divisor == domain.one
    responses = []
    for metric in (domain.zero, domain.one):
        seed = [metric, *magnetic[:2]]
        background, linear, source = rows(n, j, seed, zero)
        assert background == linear == zero and source != zero
        target = [-value for value in source]
        correction = [determinant(columns[:i]+[target]+columns[i+1:])*inverse for i in range(3)]
        assert rows(n, j, seed, correction) == [zero, zero, zero]
        responses.append(correction+[-correction[1]-correction[2]])
    print("Exact polar coordinates: background and all three order-two and corrected order-four rows vanish for both seeds.")

    # 100(1-cos(3 theta)) grows from 0 through sqrt(2) on this bracket
    # with tan(theta/2)=sqrt(3)*t. Its square determines the selected root.
    def charge_equation(x):
        cosine = (1-3*x*x)/(1+3*x*x)
        return 10000*(1-4*cosine**3+3*cosine)**2-2
    lo, hi = Fraction(0), Fraction(1, 20)
    assert charge_equation(lo) < 0 < charge_equation(hi)
    for _ in range(320):
        mid = (lo+hi)/2
        if charge_equation(mid) < 0:
            lo = mid
        else:
            hi = mid
    den = 10**105
    rad = isqrt(13*den**2)
    root13 = (Fraction(rad, den), Fraction(rad+1, den))

    def horner(coefficients, interval):
        low = high = Fraction(0)
        for left, right in coefficients:
            products = [low*interval[0], low*interval[1], high*interval[0], high*interval[1]]
            low, high = min(products)+left, max(products)+right
        return low, high

    def enclose(value):
        coefficients = []
        for coefficient in value.rep.to_list():
            rationals = [Fraction(int(c.numerator), int(c.denominator)) for c in coefficient.to_list()]
            coefficients.append(horner([(r, r) for r in rationals], root13))
        return horner(coefficients, (lo, hi))

    # Sphere mean per unit mean square of the scalar input. The physical
    # rows here are in the metric, p_1, p_2 coordinates of full_rows().
    order = 2*n
    N = order**2
    m = 1-order
    det_mean = n*n*(n-2*L)
    difference = (n**4-(n-L)**2)/4
    tv, th = difference-det_mean/6, -difference-det_mean/6
    norm = sum(p*p for p in magnetic)
    source = [48*norm*(m*m*tv+m*th),
              4*det_mean*(magnetic[0]**2-norm/3),
              4*det_mean*(magnetic[1]**2-norm/3)]
    # The monopole spin representation has L'=0.
    q0 = gravitational_quartic(-N, domain.zero, domain.zero, S)
    b0, m0 = N*(N-1), N*N-S*N/3
    def average_column(vector):
        metric, p1, p2 = vector
        p = [p1, p2, -p1-p2]
        pairing = sum(ci*pi for ci, pi in zip(centered, p))
        return [q0*metric-8*b0*pairing,
                *[m0*p[i]+4*N*(centered[i]*p[i]-pairing/3)+centered[i]*b0*metric/3
                  for i in range(2)]]
    average = [average_column(b) for b in basis]
    target = [-value for value in source]
    mean_potential = determinant([target, *average[1:]])/determinant(average)
    curvature_mean = -N*(order+1)*(order+2)*mean_potential/2
    curvature_high = -N*((order+1)*(order+2)-a*2*j*(2*j+1))*responses[0][0]/2
    mlo, mhi = enclose(curvature_mean)
    clo, chi = enclose(curvature_high)
    assert Fraction(12,5) < mlo <= mhi < Fraction(241,100)
    assert Fraction(317,10) < clo <= chi < Fraction(159,5)
    # Square the two sides of the necessary one-sign inequality.
    assert (Fraction(317,10)**2*comb(2*j,j)**2 >
            Fraction(36,25)*(4*j+1)*Fraction(241,100)**2*comb(4*j,2*j))
    print("Rigorous order-four Ricci enclosures: 2.4 < mean coefficient < 2.41 and 31.7 < top product coefficient < 31.8.")
    print("The highest harmonic exceeds the exact one-sign bound for every real degree-eight seed.")
    intervals = [[enclose(value) for value in row] for row in responses]
    assert all(high-low < Fraction(1, 10**70) for row in intervals for low, high in row)
    return intervals


def angular_mean_check():
    # Take two ordinary toric log-coordinate divergences *before* the axis
    # integral. The weak average used above also follows by integration by parts.
    eta, a = sp.symbols("eta a")
    n, j = 2, 8
    L = a*j*(j+1)
    G = a*(1-eta*eta)
    y = sp.legendre(j, eta)
    def vertical(weight, p):
        return weight*p
    def horizontal(weight, p):
        return weight*eta*p+G*p.diff(eta)
    def hessian(weight, p):
        return sp.Matrix([[f(weight,g(weight,p)) for g in (vertical,horizontal)]
                          for f in (vertical,horizontal)])
    base = hessian(1,sp.Integer(1))
    field = (base.inv()*hessian(n,y)).applyfunc(sp.cancel)
    trace = sp.expand(field.trace()/2)
    determinant = sp.factor(field.det())
    stress = (trace*(field-trace*sp.eye(2))-determinant*sp.eye(2)/6)
    density = (base.det()*stress*base.inv()).applyfunc(sp.cancel)
    weight = 2*n-1
    numerator = sum(f(weight,g(weight,density[i,k]))
                    for i,f in enumerate((vertical,horizontal))
                    for k,g in enumerate((vertical,horizontal)))
    divergence = sp.cancel(numerator/base.det())
    def integrate(poly):
        return sum(c/(degree[0]+1) for degree,c in sp.Poly(poly,eta).terms()
                   if degree[0]%2 == 0)
    norm = integrate(y*y)
    det_mean = n*n*(n-2*L)
    diff = (n**4-(n-L)**2)/4
    m = 1-2*n
    assert sp.simplify(integrate(determinant)/norm-det_mean) == 0
    assert sp.simplify(integrate(divergence)/norm-
                       (m*m*(diff-det_mean/6)+m*(-diff-det_mean/6))) == 0
    print("Independent strong toric double divergence and determinant give the same two exact sphere means.")


def independent_nonlinear_test():
    mp.mp.dps = 100
    exact = exact_nonlinear_response()
    n, j = 2, 8
    a = (4+2*mp.sqrt(13))/216
    S = 1+2*a
    w = a*j*(j+1)-n*n
    d = (S/3-w*w/(n*n))/4
    angle = mp.acos(1-mp.sqrt(2)/100)/3
    centered = [2*d*mp.cos(angle+2*mp.pi*i/3) for i in range(3)]
    first, basis = physical_rows(a, centered, n, j)
    vals = mp.eigsy(first[1:, 1:], eigvals_only=True)
    assert abs(vals[1]) < mp.mpf("1e-76") and vals[0] < -1
    r = sum(c*c for c in centered)
    matter = basis.T*mp.matrix([c+(c*c-r/3)/d for c in centered])
    assert mp.norm(first[1:, 1:]*matter) < mp.mpf("1e-85")
    assert abs(mp.fdot(basis*matter, centered)) > mp.mpf("0.001")
    assert max(abs(first[0, i]) for i in range(3)) < mp.mpf("1e-76")
    second, _ = physical_rows(a, centered, 2*n, 2*j)
    assert abs(mp.det(second)) > 1
    empty = [mp.mpf(0)]*4
    errors, differences = [], []
    for gravity_seed, intervals in zip([mp.mpf(0), mp.mpf(1)], exact):
        seed = [gravity_seed, *list(basis*matter)]
        base = nonlinear_equations(a, centered, n, j, seed, empty, 0)
        def measure(correction, t):
            pos = nonlinear_equations(a, centered, n, j, seed, correction, t)
            neg = nonlinear_equations(a, centered, n, j, seed, correction, -t)
            return (pos-neg)/(2*t), (pos+neg-2*base)/(2*t*t)
        first_derivative, source = measure(empty, mp.mpf("1e-25"))
        assert mp.norm(base) < mp.mpf("1e-71")
        assert mp.norm(first_derivative) < mp.mpf("1e-27")
        result = mp.lu_solve(second, -source)
        correction = [result[0], *list(basis*result[1:, :])]
        _, residual = measure(correction, mp.mpf("3e-26"))
        errors.append(mp.norm(residual)/mp.norm(source))
        for value, (low, high) in zip(correction, intervals):
            midpoint = (low+high)/2
            differences.append(abs(value-mp.mpf(midpoint.numerator)/midpoint.denominator))
    assert max(errors) < mp.mpf("1e-38") and max(differences) < mp.mpf("1e-38")
    print("Original physical rows recover the two null directions and the pure magnetic vector has nonzero scalar projection.")
    print("Independent full field equations at order four, highest harmonic: worst relative quadratic residual", mp.nstr(max(errors), 5))
    print("Largest absolute difference from independent exact intervals:", mp.nstr(max(differences), 5))


if __name__ == "__main__":
    algebraic_certificates()
    angular_mean_check()
    independent_nonlinear_test()
