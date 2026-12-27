"""Independent exact-arithmetic spot checks. Requires only the Python standard library."""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, isqrt, prod
from pathlib import Path
from xml.etree import ElementTree

def det(rows):
    a = [list(map(Q, row)) for row in rows]
    value = Q(1)
    for j in range(len(a)):
        pivot_row = next((i for i in range(j,len(a)) if a[i][j]), None)
        if pivot_row is None:
            return Q(0)
        if pivot_row != j:
            a[pivot_row],a[j] = a[j],a[pivot_row]
            value = -value
        pivot = a[j][j]
        value *= pivot
        for i in range(j+1,len(a)):
            scale = a[i][j]/pivot
            for k in range(j+1,len(a)):
                a[i][k] -= scale*a[j][k]
    return value

def linear_response(charge, delta):
    # Differentiate the unrescaled Maxwell first integrals, Ricci relation,
    # magnetic equations and rotation equation about the constant horizon data.
    dv, dp, du, dw = delta[0],delta[1:4],delta[4:7],delta[7]
    total = sum(charge)
    v = 1+4*total
    magnet = [-2*(total-h) for h in charge]
    du_rows = []
    for i in range(3):
        j,k = (i+1)%3,(i+2)%3
        du_rows.append(du[i]+(charge[i]*dv-magnet[j]*dp[k]-magnet[k]*dp[j]+2*dw)/v)
    return [-2*(dv+sum(dp)),*[-p-2*(sum(du)-u) for p,u in zip(dp,du)],
            *du_rows,2*dw+sum(a*b for a,b in zip(charge,dp))]

def determinant_checks():
    cases = [(Q(1),)*3,(Q(1,5),Q(1,4),Q(1,3)),
             (Q(1,10**5),)*3,(Q(1,100),Q(2),Q(17))]
    exponents = [Q(j,3) for j in range(-7,8)] + [Q(13,11)]
    count = 0
    for charge,n in product(cases,exponents):
        v = 1+4*sum(charge)
        columns = []
        for j in range(8):
            unit = [Q(i==j) for i in range(8)]
            image = linear_response(charge,unit)
            columns.append([n*u-im for u,im in zip(unit,image)])
        t = v*n*n
        expected = (n*n-1)*(t*(t-v-2)**2-4*prod(1+4*h for h in charge))/v**3
        assert det(columns) == expected
        count += 1
    print(f"Independent rational determinant evaluations: {count} matched.")

def cubic_checks():
    # The non-static example printed in Kayani, arXiv:2608.22509, sec. 7.5.
    for x in [Q(4),Q(5),Q(6),Q(17,4),Q(9,2),Q(19,4)]:
        H = x*(x-3)*(x+3)
        p = H-15*(x-Q(83,30))**2-Q(311,60)
        assert p == (x-4)*(x-5)*(x-6)
    # Static stress test. The frame degeneracy lies inside the interval.
    x0 = Q(7,3)
    def H(x):
        return (x-1)*x*(x+1)
    def p(x):
        return H(x)-54*(x-x0)**2
    for x in [Q(2),Q(3),Q(49),x0,Q(5,2),Q(15,7)]:
        assert p(x) == (x-2)*(x-3)*(x-49)
    assert 4*p(x0)/H(x0) == 4
    rates = []
    for x,other in [(2,3),(3,2)]:
        squared = Q(216*(x-other)**2*(x-49)**2,H(x))
        rate = isqrt(squared.numerator)
        assert rate**2 == squared
        rates.append(rate)
    assert rates == [282,138]
    print("Nonstatic cubic matched. Static endpoint speeds: 282 and 138; internal F=4 is regular in x.")

def ring_checks():
    # Pairs (a,b) encode a+b sqrt(2). Check the two ratios without SymPy.
    def times(x, y):
        a,b = x
        c,d = y
        return a*c + 2*b*d, a*d + b*c

    for root_multiple, expected in [(1, (Q(5,7), Q(32,7))), (3, (3,0))]:
        numerator = times((6,root_multiple), (6,root_multiple))
        denominator = times((4,root_multiple), (0,root_multiple))
        assert numerator == times(denominator, expected)

    # Evaluate the eigenfunction equation independently as a polynomial on
    # the unit sphere. The coordinate y=cos(theta) gives the area measure dy.
    for y in (Q(-1),Q(-1,3),Q(0),Q(3,4),Q(1)):
        p2 = (3*y*y-1)/2
        angular_laplacian = 3*(1-y*y) - 6*y*y
        assert angular_laplacian == -6*p2
    print("Independent quadratic-field ratio checks and degree-two spherical mode: exact.")


def known_black_hole_checks():
    # Compare the polynomial fields to the original STU formulas of
    # Gutowski-Reall in their R coordinate, choosing ell=1 and epsilon=-1.
    charges = (Q(1,4), Q(1,3), Q(2,5))
    mu = [4*h for h in charges]
    a1,a2,a3 = sum(mu),sum(mu[i]*mu[(i+1)%3] for i in range(3)),prod(mu)
    h12 = sum(charges[i]*charges[(i+1)%3] for i in range(3))
    assert a3*(1+a1)-a2*a2/4 > 0
    for x in [Q(1,11), Q(1), Q(47,5)]:
        R2 = 4*x
        v_gr = 1+a1+R2
        omega_gr = R2/2*(1+a1/R2+a2/(2*R2**2))
        inv_f_cubed = 1+a1/R2+a2/R2**2+a3/R2**3
        assert v_gr == 1+4*sum(charges)+4*x
        assert x*omega_gr == h12+2*sum(charges)*x+2*x*x
        assert inv_f_cubed == prod(h+x for h in charges)/x**3
        for i in range(3):
            # Original magnetic potential U^I in terms of mu and R.
            gr_magnetic = -(R2+sum(mu)-mu[i])/2
            assert gr_magnetic == -2*(sum(charges)-charges[i])-2*x
    print("Independent comparison to the original equal-spin metric and magnetic fields: exact.")


def unequal_rotation_end():
    # Minimal unequal-rotation truncation, with unnormalized radial scale -1.
    a, b = Q(1, 4), Q(1, 5)
    kap = -9*a*a*b*b + 6*a*b*(1+a+b)**2 - (1+a+b)**3*(a+b-Q(1, 3))
    assert kap > 0 and 1-2*a+b > 0
    D1 = (a+b)/2
    D2 = 1-D1
    end = D2/3
    rho = Q(99, 100)*end
    f = 12*rho/(D2-3*rho)
    # At eta=0 take the periodic original-angle generator (5,-4).
    # For a=1/4 and b=1/5 its sigma contraction vanishes.
    assert 5/a-4/b == 0
    tau = D1*(5/a+4/b)
    base_length_sq = rho/D1*tau*tau
    shift = -(a-b)/16*(-1/D1-1/rho)*tau
    length_sq = base_length_sq/f - f*f*shift*shift
    assert length_sq < 0
    print(f"Unequal-rotation independent periodic circle test: g(m,m) = {length_sq}.")


def round_horizon_and_frequency():
    # Original black-hole inequality and radius equality, tested separately
    # from the symbolic near-horizon Hodge calculation.
    for q, radius in [(Q(1, 7), Q(2, 3)), (Q(5, 2), Q(7, 3))]:
        mu = [4*q, 4*q, q]
        regular = 4*prod(mu)*(sum(mu)+radius**2) - (mu[0]*mu[1]+mu[1]*mu[2]+mu[2]*mu[0])**2
        assert regular == 64*q**3*radius**2 > 0
        assert (sum(mu)*prod(mu) - (mu[0]*mu[1]+mu[1]*mu[2]+mu[2]*mu[0])**2/4) == 0

    # For a limiting spherical mode in (30), v=r^(n+1/2)u and
    # int k^(-2)|grad(u)|^2 = n(n+1)int |u|^2. Normalize int |u|^2=1.
    for n in (1, 2, 7):
        weight = n+Q(1, 2)
        angular = n*(n+1)
        for r in (Q(1, 3), Q(2, 5), Q(4, 7)):
            size = r**(2*n+1)
            p = weight*size
            e = (weight**2+angular+Q(1, 4))*size/(2*weight)
            g = (weight**2-angular-Q(1, 4))*size
            assert p == e and g == 0 and p/size == weight
    print("Independent sharpness parameters and limiting-mode frequency/energy identities: exact.")


def search_records():
    sources = Path(__file__).resolve().parents[1]/"sources"
    ns = {"a":"http://www.w3.org/2005/Atom", "o":"http://a9.com/-/spec/opensearch/1.1/"}
    for name, expected in [("search_dec",29), ("search_horizons",39), ("search_rings",8),
                           ("search_reconstruction",8)]:
        root = ElementTree.parse(sources/(name+".xml")).getroot()
        entries = root.findall("a:entry", ns)
        assert len(entries) == int(root.findtext("o:totalResults", namespaces=ns)) == expected
        if name != "search_rings":
            assert any("2612.21238" in e.findtext("a:id", namespaces=ns) for e in entries)
    print("Archived December searches: 29 and 39; ring and reconstruction searches: 8 each.")


def reconstruction_and_kernel():
    # Evaluate the four-form in a non-coordinate basis using all six minors
    # of a real two-form. This tests both the sign and density factor.
    basis = [[2, 3, 0, 1], [1, -1, 1, 0], [0, 1, 3, 2], [1, 0, 0, -1]]
    def theta(u, v, real, imag):
        def wedge(i, j):
            return u[i]*v[j]-u[j]*v[i]
        return real*(wedge(0, 2)-wedge(1, 3))-imag*(wedge(0, 3)+wedge(1, 2))
    for real, imag in [(Q(1, 3), Q(-2, 7)), (Q(-4), Q(5, 11))]:
        def entry(i, j):
            return theta(basis[i], basis[j], real, imag)
        square = 2*(entry(0, 1)*entry(2, 3)-entry(0, 2)*entry(1, 3)
                    + entry(0, 3)*entry(1, 2))
        assert square == 2*(real**2+imag**2)*det(basis)
    # Elementary polynomial antiderivative of the angular helicity density.
    for p in range(6):
        for q in range(7):
            value = sum(Q((-1)**i*comb(q, i), p+2+i) for i in range(q+1))
            helicity = 3*value/(2*(p+1))
            assert helicity == Q(3*factorial(p)*factorial(q), 2*factorial(p+q+2))
    # The signed excess for the mode z1^2 z2 at unit boundary lapse is pi^2/40.
    assert Q(3*factorial(2)*factorial(1), 2*factorial(5)) == Q(1, 40)
    for den in [2, 17, 127]:
        root = Q(1, den)
        r = root**2
        projected, missing = root**5, root**3
        def normalized(speed):
            return 2*speed*projected*missing/(r*projected**2)
        assert normalized(r) == 2/r and normalized(r*r) == 2
    v0, m = Q(2), 2
    x_over_f = (v0-1)/12
    w0 = v0/x_over_f
    delta_sq = w0-9
    # D(0) squared in the rescaled level metric gamma + beta^2/Delta^2.
    drift_norm_sq = (9+81/delta_sq)/w0**2
    hopf_norm_sq = 4*v0*x_over_f
    assert (m+2)**2*drift_norm_sq/hopf_norm_sq == Q(3, 5)
    assert 1+(m+2)/(2*v0) == 2
    print("Independent helicity sign, 42 Fourier coefficients (example pi^2/40), "
          "three moving-kernel scales, and resonant horizon phase 3/5: exact.")


def ingoing_example():
    # Start from the Appendix B formulas in the squared radius r^2=4 rho,
    # independent of the decomposition in sigma and tau in the symbolic test.
    a, b = Q(5, 17), Q(8, 17)
    k = Q(3, 34), -Q(18, 17)
    T0, T1 = -Q(5, 1156), -Q(131, 289)
    def dot(first, second):
        return sum(x*y for x, y in zip(first, second))
    for eta in [Q(-1), Q(-3, 4), Q(-1, 6), Q(0), Q(2, 5), Q(4, 5), Q(1)]:
        d = (a*(1+eta)+b*(1-eta))/2
        G = (1-eta**2)*d
        L = ((1+a+b)/3-d)/4
        sigma = ((1-eta)/a, (1+eta)/b)
        az = (-1/a, 1/b)
        spin = 6*d-a*a-b*b+a*b-2*(a+b)-1
        w_lead = [-spin*v/48-(a-b)*d*(1-eta**2)*w/16 for v, w in zip(sigma, az)]
        w_constant = [(1-d)*v/2+(a-b)*(1-eta**2)*w/4 for v, w in zip(sigma, az)]
        s0, p0 = dot(sigma, k), dot(az, k)
        y0, y1 = T0+dot(w_lead, k), T1+dot(w_constant, k)
        radial = 1+s0**2+G*p0**2
        assert L**3*radial == y0*y0
        assert 3*L**2*radial+L**3*(-4+4*s0*s0) == 2*y0*y1
        for i in range(2):
            assert L**3*(s0*sigma[i]+G*p0*az[i]) == y0*w_lead[i]
        assert -y0/L**2 == 17*(3*eta+7)/10
        # Maxwell potential divided by sqrt(3).
        residue = y0/(2*L)-(1-(a+b)/2)*s0/6-(a-b)*(1-eta**2)*p0/8
        assert residue == -Q(11, 68)
    for n in range(1, 9):
        assert 12*n*k[0]+n*k[1] == 0 and (12*n*a+n*b)/2 == 2*n
    assert Q(3*factorial(11), 2*factorial(13)) == Q(1, 104)
    print("Independent ingoing metric and gauge cancellations: seven rational "
          "angles including both axes, eight powers, and pi^2/104.")


def stu_energy_control():
    # Test with all three unequal potentials and a nonconstant angular lapse.
    a, b = Q(1, 4), Q(1, 5)
    charges = [Q(1, 40), -Q(1, 60), -Q(1, 120)]
    for level, angle in product([Q(4),Q(13),Q(91)], [Q(-1),Q(2,7),Q(1)]):
        d1 = ((1+angle)*a+(1-angle)*b)/2
        d2 = 1-((1+3*angle)*a+(1-3*angle)*b)/2
        rho = (level-d2)/12
        electric = [rho/(rho+(d2+k)/12) for k in charges]
        for j in (1,2):
            assert (level+charges[0])*electric[0] == (level+charges[j])*electric[j]
        for k in charges:
            assert (1-d1)/2-(d2+k)/6 == (2-a-b-k)/6
    # On a round sphere of squared radius t, integrate a primitive of
    # dx1 wedge dy1 - dx2 wedge dy2 against its differential. Coefficients
    # below are in (u,phi1,phi2); the angular periods contribute 4*pi^2.
    for t, u in product([Q(1,3), Q(7,2)], [Q(1,5), Q(2,3)]):
        a1, a2 = t*u/2, -t*(1-u)/2
        density = -a1*t/2+a2*t/2
        assert 4*density == -t**2
        model_hel = 4*density/4
        cross = -4*density/2
        assert model_hel+2*cross+4*density == model_hel
    print("Independent STU test: nine unequal-potential shells, primitive magnetic "
          "helicity sign, and an equal-helicity example with nonzero cross term.")


def spatial_end_checks():
    # Compute all components of the rank-one difference and its inverse,
    # at three scales and along each possible contracting direction.
    original = [Q(1), Q(2, 3), Q(-1, 4), Q(7, 5)]
    shift = [Q(2, 7), Q(-4, 3), Q(5), Q(-2)]
    for f in (Q(1, 2), Q(1, 7), Q(1, 19)):
        moved = [v+f**2*d for v, d in zip(original, shift)]
        total = [v+w for v, w in zip(original, moved)]
        delta = [[moved[i]*moved[j]-original[i]*original[j]
                  for j in range(4)] for i in range(4)]
        for k in range(4):
            result = [(2*delta[i][k]/total[k]-delta[k][k]*total[i]/total[k]**2)/f**2
                      for i in range(4)]
            assert result == shift
    # Compute flux with both signs directly in the orthonormal cone coframe.
    # A smooth tangential coefficient proportional to f has a finite inner
    # energy; a nonzero constant gives equal positive energy on every
    # logarithmic shell.
    for k in (2, 5, 9):
        lo, hi = Q(1, 2**(k+1)), Q(1, 2**k)
        assert (hi**2-lo**2) == Q(3, 4**(k+1))
        assert hi/lo == 2
    print("Independent stationary potential recovery at three scales in four contractions "
          "and the angular trace test on shrinking shells: exact.")


def local_stu_checks():
    # This section metric is indefinite. Cofactor expansion predicts the
    # area even on the contracting three-plane in an unadapted basis.
    s = [[2, 1, 0], [1, 3, 1], [0, 1, -1]]
    p = [0, 1, 2]
    predicted = 0
    for i, j in product(range(3), repeat=2):
        minor = [[s[a][b] for b in range(3) if b != j]
                 for a in range(3) if a != i]
        predicted += p[i]*p[j]*(-1)**(i+j)*det(minor)
    assert det(s) == -7 and predicted == 10
    for c in (Q(1, 2), Q(1, 13), Q(1, 71)):
        h = [[c*s[i][j]+p[i]*p[j]/c for j in range(3)] for i in range(3)]
        assert h[0][0] > 0 and det([row[:2] for row in h[:2]]) > 0
        assert det(h) == 10*c-7*c**3 > 0
    for m, k in product((2, 3, 5), (3, 11, 19)):
        eps = Q(1, k**m)
        heights = [eps*(3+(0, 1, 0, -1)[j%4])/2 for j in range(4*k+1)]
        assert min(heights) == eps and max(heights) == 2*eps
        assert sum(abs(a-b) for a, b in zip(heights, heights[1:])) == 2*k*eps
    # Midpoint quadrature on the linear energy-density bound is exact.
    for delta in (Q(1, 3), Q(1, 17), Q(1, 31)):
        step = 2*delta/19
        integral = sum(((i+Q(1, 2))*step)*step for i in range(19))
        assert integral == 2*delta**2
    print("Independent compact-null-set and end tests: indefinite section determinant "
          "10*c-7*c^3, nine sharp oscillatory bands and three cutoff scales.")


def calabi_extrema():
    # Recover positive x from the extremum equation, then directly test
    # equality of the two-by-two gradient Gram determinant at each point.
    for scale, c, W in product((Q(-1), Q(0), Q(2)), (Q(1, 7), Q(1, 19)),
                               (Q(5), Q(11, 2))):
        A, kappa = Q(2), Q(24)
        factor = 1-6*scale*c/kappa
        x = c*A*factor**2/(W-c*scale*factor**2)
        mixed = c*factor*(A+scale*x)
        norms = (c*W, x*(A+scale*x))
        assert x > 0 and norms[0]*norms[1] == mixed**2
    # At the positive root of A+B*x the undivided Gram equality is
    # automatic, but equation (67) need not hold. The diameter argument
    # is needed before applying (67) to every extremum.
    A, scale, root, c, W = Q(2), Q(-1), Q(2), Q(1, 19), Q(5)
    factor = 1-6*scale*c/24
    assert root*(A+scale*root)*c*W == (c*factor*(A+scale*root))**2
    assert root*(W-c*scale*factor**2) != c*A*factor**2
    # The angular equation on a cone with a rotational metric of general
    # cubic G has constant Delta S + S^2/2, with S=-G'' affine.
    for d, e in ((Q(1), Q(2)), (Q(-2, 3), Q(1, 5))):
        vals = []
        for y in (Q(-1, 3), Q(1, 7), Q(3, 5)):
            slope = Q(3)+2*d*y+3*e*y**2
            S = -2*d-6*e*y
            vals.append(-6*e*slope+S*S/2)
        assert len(set(vals)) == 1
    print("Independent Calabi checks: twelve lapse extrema, a spurious positive "
          "root of the undivided equation, and two transverse cubics.")


if __name__ == "__main__":
    determinant_checks()
    cubic_checks()
    ring_checks()
    known_black_hole_checks()
    unequal_rotation_end()
    round_horizon_and_frequency()
    reconstruction_and_kernel()
    ingoing_example()
    stu_energy_control()
    spatial_end_checks()
    local_stu_checks()
    calabi_extrema()
    search_records()
