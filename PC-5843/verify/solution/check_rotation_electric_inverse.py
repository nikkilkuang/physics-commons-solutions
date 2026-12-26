"""Root-count proof and independent published-metric tests of the rotation/electric inverse."""

import mpmath as mp
import sympy as sp


def polynomial_identities():
    h, u, L, S, R, t, p = sp.symbols("h u L S R t p")
    w, c = sp.symbols("w c")
    J = S+L
    slope = S*(h+2*u*L+2*L**2+L*S)/((S-L)*(h-L*S))
    assert sp.cancel((2*slope-1)*(h-L*S)*(S-L)-(h+3*L*S)*J-4*u*L*S) == 0
    pair_equation = ((R+1)*L*S**2
                     - ((R-1)*h-2*u*L+(R-2)*L**2)*S + R*h*L)
    assert sp.factor(pair_equation.subs(R, slope)) == 0
    assert sp.factor(pair_equation.subs(S, L)-L*(h+2*u*L+3*L**2)) == 0
    slope_equation = R*(1-t)*(h-p)-(h+2*u*sp.sqrt(p*t)+(1+2*t)*p)
    assert sp.factor(slope_equation.xreplace({sp.sqrt(p*t): L}).subs({p: L*S, t: L/S})
                     + pair_equation/S) == 0
    total = sp.Symbol("total", positive=True)
    speed = ((h+3*p)*total+4*u*p)/sp.sqrt(total**2-4*p)
    assert sp.factor(speed.diff(total)*(total**2-4*p)**sp.Rational(3,2)
                     +4*p*(h+3*p+u*total)) == 0
    s, g, d = sp.symbols("s g d", positive=True)
    H = 1+h*s+u*s**2+s**3
    radial_inverse = 4*g**2*s*(s-L)*(s-S)/H**sp.Rational(1,3)
    polar_laplacian = sp.diff(radial_inverse*sp.diff(sp.log(d/H**sp.Rational(2,3)),s),s)
    assert sp.factor(polar_laplacian.subs(s,0) + 8*g**2*h*L*S/3) == 0

    J = c+w**2/4
    D = J**2-4*(h+w)
    N = (3*w+4*h)*J+4*u*(h+w)
    critical = sp.Poly(2*D*(w*N.diff(w)-N)-w*N*D.diff(w), w)
    coefficients = [
        -h/8, -u, -3*(h*(c+u)+6)/2, -4*(c*u+4*h),
        -2*(3*c**2*h+4*c*h*u-6*c+4*h**2-8*u),
        48*h*(c+u), -8*h*(c+u)*(c**2-4*h)
    ]
    assert all(sp.expand(actual-expected) == 0
               for actual, expected in zip(critical.all_coeffs(), coefficients, strict=True))
    assert sp.factor(sp.diff((h+w)/J**2, w)*J**3 - (c-h*w-3*w**2/4)) == 0
    assert sp.factor(sp.diff(J-2*sp.sqrt(h+w),w,2)-sp.Rational(1,2)
                     -1/(2*(h+w)**sp.Rational(3,2))) == 0

    base = {h: 3, u: 3, c: sp.Rational(15,4)}
    assert sp.factor(16*D.subs(base)-(w-1)**2*(w*w+2*w+33)) == 0
    assert sp.factor(4*N.subs(base)-3*(w**3+4*w*w+31*w+108)) == 0
    control = (N**2/(w*w*D)).subs(base).subs(w, sp.Rational(1,2))
    assert control == sp.Rational(2991**2,137) < 257**2
    print("Primitive rotation and shape equations, all seven derivative coefficients, "
          "convexity, and the signed three-branch certificate are exact.")
    return slope


def exact_positive_pair(slope):
    terms = {s.name: s for s in slope.free_symbols}
    L = sp.Rational(1,4)
    expected = sp.Rational(82,35)
    powers = []
    for S in (sp.Integer(2), sp.Rational(41,39)):
        values = dict(h=3, u=3, L=L, S=S)
        assert slope.subs({terms[name]: value for name, value in values.items()}) == expected
        e = 4*(3+L+S)-(3-L*S)**2
        assert 0 < L < S and L*S < 3 and e > 0
        powers.append(e)
    assert powers[0] == sp.Rational(59,4) > powers[1]
    assert (1+L)**2 == sp.Rational(25,16)
    print("Positive-slope pair has R =",expected,"and electric contrast 25/16. Its electric squares are",
          powers[0],"and",powers[1])


def mp_number(rational):
    return mp.mpf(int(rational.p))/int(rational.q)


def polynomial_bounds(expression, variables, intervals):
    """Exact outer bounds on a positive box, term by term over Q."""
    low = high = sp.Integer(0)
    for powers, coefficient in sp.Poly(expression, *variables).terms():
        ends = [coefficient*sp.prod(bound[i]**power
                                    for power, bound in zip(powers, intervals, strict=True))
                for i in (0,1)]
        low += min(ends)
        high += max(ends)
    return low, high


def cusp_certificate():
    h,u,w,c = sp.symbols("h u w c")
    J = c+w**2/4
    D = J*J-4*(h+w)
    N = (3*w+4*h)*J+4*u*(h+w)
    critical = sp.expand(2*D*(w*N.diff(w)-N)-w*N*D.diff(w))
    energy_derivative = -4*(h+w)*(3*w+4*h+u*J)
    assert sp.factor(N.diff(c)*D-N*D.diff(c)/2-energy_derivative) == 0
    coeffs = sp.Poly(critical.diff(c),w).all_coeffs()
    expected = [-3*h/2, -4*u, -12*h*c-8*h*u+12, 48*h, -8*h*(3*c*c+2*c*u-4*h)]
    assert all(sp.expand(x-y) == 0 for x,y in zip(coeffs,expected,strict=True))

    H = critical.subs({h:3,u:3})
    e = sp.Symbol("e")
    certificate = e**7-6*e**6-723*e**5+5076*e**4-30024*e**3+18684*e**2+1296*e+324
    resultant = sp.resultant(H,H.diff(w),w).subs(c,e/4-3)
    assert sp.factor(resultant+sp.Rational(177147,32)*e**5*certificate) == 0
    assert sp.Poly(certificate,e).count_roots(27,sp.oo) == 1
    cbox = tuple(sp.Rational(k,10**14) for k in (379658402718973,379658402718975))
    wbox = tuple(sp.Rational(k,10**10) for k in (7395378256,7395378259))
    ebox = tuple(4*(3+x) for x in cbox)
    assert certificate.subs(e,ebox[0])*certificate.subs(e,ebox[1]) < 0
    assert polynomial_bounds(H.diff(w).subs(w,wbox[0]),[c],[cbox])[0] > 0
    assert polynomial_bounds(H.diff(w).subs(w,wbox[1]),[c],[cbox])[1] < 0
    # Bound squared slopes directly without introducing a floating square root.
    db = D.subs({h:3,u:3})
    nb = N.subs({h:3,u:3})
    assert polynomial_bounds(db,[c,w],[cbox,wbox])[0] > 0
    for magnitude, sign in [(sp.Rational(94669,1000),1),(sp.Rational(94670,1000),-1)]:
        residual = sign*(nb**2-(1+2*magnitude)**2*w*w*db)
        assert polynomial_bounds(residual,[c,w],[cbox,wbox])[0] > 0
    print("Exact resultant, unique energy root above 27, and rational box:",
          "27.186336 < e_cusp < 27.186337 and -94.670 < R_cusp < -94.669.")

    # Independent cusp solve in the published equal-field spin coordinates.
    a,b = sp.symbols("a b")
    P = 1-a-b-a*b+a*a+b*b
    slope = a*(P+3*(a-b))/(b*(P-3*(a-b)))
    k2 = -9*a*a*b*b+6*a*b*(1+a+b)**2-(1+a+b)**3*(a+b-sp.Rational(1,3))
    electric = 9*k2/(1-2*a+b)**4
    ra, rb = slope.diff(a),slope.diff(b)
    jacobian = sp.cancel(ra*electric.diff(b)-rb*electric.diff(a)).as_numer_denom()[0]
    tangent = sp.cancel(ra*jacobian.diff(b)-rb*jacobian.diff(a)).as_numer_denom()[0]
    mp.mp.dps = 65
    equations = sp.lambdify((a,b),(jacobian,tangent),"mpmath")
    ar,br = mp.findroot(equations,(mp.mpf('0.335'),mp.mpf('0.10')))
    assert 0 < br < ar < 1 and 1-2*ar+br > 0
    raw_max,_,_ = published_horizon(ar,br,[mp.mpf(0)]*3,mp.mpf(1))
    _,_,drift = published_horizon(ar,br,[mp.mpf(0)]*3,mp.mpf('-0.147'))
    raw_slope = drift[0]/drift[1]
    assert mp_number(ebox[0]) < raw_max**2 < mp_number(ebox[1])
    assert mp.mpf('-94.670') < raw_slope < mp.mpf('-94.669')
    print("Independent physical cusp solve: squared spin parameters",mp.nstr(ar,14),mp.nstr(br,14),
          "e =",mp.nstr(raw_max**2,17),"R =",mp.nstr(raw_slope,17))


def published_horizon(a, b, k, eta):
    """Intrinsic fields in primitive angles, from §2.3 of arXiv:2311.06124."""
    d1 = (a+b+(a-b)*eta)/2
    d2 = 1-(a+b+3*(a-b)*eta)/2
    c1 = (k[0]*k[1]+k[1]*k[2]+k[2]*k[0])/3
    c2 = mp.fprod(k)
    d3 = 1-2*d2+a*b-a*a-b*b-c1
    H = mp.fprod(d2+q for q in k)
    root = mp.cbrt(H)
    kap2 = (-9*a*a*b*b+6*a*b*(1+a+b)**2-(1+a+b)**3*(a+b-mp.mpf(1)/3)
            +4*c2/3-2*c1*(a*a+b*b-a*b+c1/2-1))
    assert H > 0 and kap2 > 0 and min(d2+q for q in k) > 0
    d = 3*mp.sqrt(kap2)/root**2
    scalars = [root/(d2+q) for q in k]
    if abs(eta) == 1:
        return d, scalars, None

    G = (1-eta**2)*d1
    sigma = mp.matrix([(1-eta)/a, (1+eta)/b])
    tau = G*mp.matrix([1/a, -1/b])
    orbital = ((d3*d3+kap2)/(16*G)*tau*tau.T+(4*H-3*d3**2)/48*sigma*sigma.T
               +3*d3*(a-b)/16*(sigma*tau.T+tau*sigma.T))/root**2
    h_form = 3*mp.sqrt(kap2)/(4*H)*(d3*sigma-3*(a-b)*tau)
    # The angular part of Gamma h + dGamma is Gamma h_i. Its direction is
    # independent of the common multiplier Gamma, including at infinity slope.
    angular = mp.lu_solve(orbital, h_form)
    return d, scalars, angular


def isolated_models(reciprocals, electric, R, expected):
    w = sp.Symbol("w")
    h = sum(1/v for v in reciprocals)
    u = sum(reciprocals)
    c = electric/4-u
    J = c+w*w/4
    D = J*J-4*(h+w)
    N = (3*w+4*h)*J+4*u*(h+w)
    polynomial = sp.Poly((1-2*R)**2*w*w*D-N*N,w).clear_denoms()[1].primitive()[1]
    positive = []
    for (left,right), multiplicity in polynomial.intervals(eps=sp.Rational(1,10**78)):
        if right <= 0:
            continue
        assert left > 0 and multiplicity == 1
        # N>0 and J>0 when c>=0. For c<0, explicit interval filtering rejects
        # negative-J solutions of the squared rotation equation.
        if J.subs(w,right) <= 0:
            continue
        assert J.subs(w,left) > 0 and N.subs(w,left) > 0
        positive.append((left,right))
    assert len(positive) == expected
    if expected == 3:
        assert c > 0 and polynomial.count_roots(0,sp.oo) == 3

    mp.mp.dps = 95
    U = [mp_number(v) for v in reciprocals]
    hm, um, em, rm = mp_number(h), mp_number(u), mp_number(electric), mp_number(R)
    electric_minima = []
    discrepancy = mp.mpf(0)
    for left,right in positive:
        x = mp_number((left+right)/2)
        p = hm+x
        total = em/4-um+x*x/4
        S = (total+mp.sqrt(total*total-4*p))/2
        L = p/S
        mass = um+total
        a = S/mass
        b = (S-L)/mass
        charges = [(3*v-um)/mass for v in U]
        assert 0 < L < S and 0 < b < a < 1 and min(1-2*a+b+q for q in charges) > 0
        maximum, scalars, _ = published_horizon(a,b,charges,mp.mpf(1))
        minimum, _, _ = published_horizon(a,b,charges,mp.mpf(-1))
        electric_minima.append(minimum)
        errors = [abs(maximum**2/em-1),abs(maximum/minimum-mp.fprod(L+v for v in U)**(mp.mpf(2)/3))]
        errors.extend(abs(measured*v-1) for measured,v in zip(scalars,U,strict=True))
        lower_factors = [1-2*a+b+v for v in charges]
        inverse_slope = -24*a/mp.cbrt(mp.fprod(lower_factors))
        electric_slope = (a-b)*sum(1/v for v in lower_factors)
        laplacian = inverse_slope*electric_slope
        errors.append(abs(-3*laplacian/(8*hm*p)-1))
        for eta in (mp.mpf('-0.91'), mp.mpf(0), mp.mpf('0.77')):
            _,_,angular = published_horizon(a,b,charges,eta)
            errors.append(abs(angular[0]-rm*angular[1])/mp.norm(angular))
        discrepancy = max(discrepancy,*errors)
        if expected == 3:
            print("  w =",mp.nstr(x,13),"squared spin parameters =",mp.nstr(a,12),mp.nstr(b,12),
                  "electric minimum =",mp.nstr(minimum,12))
    assert discrepancy < mp.mpf('1e-68')
    assert len({mp.nstr(y,18) for y in electric_minima}) == expected
    print("Sturm/isolation and raw horizon controls for R =",R,"e =",electric,
          "gave",len(positive),"physical roots. Maximum scaled field discrepancy",
          mp.nstr(discrepancy,6))


def direct_shape_controls():
    """Sample same-sign and infinite directions directly in the shape variable."""
    mp.mp.dps = 75
    U = [mp.mpf(1)/5, mp.mpf(1)/2, mp.mpf(10)]
    h, u = sum(1/v for v in U), sum(U)
    total = 0
    error = mp.mpf(0)
    for R in (mp.mpf('1.01'),mp.mpf(3),mp.mpf(17),mp.inf):
        end = 1 if mp.isinf(R) else 1-1/R
        previous = mp.inf
        for i in range(1,121):
            t = end*mp.mpf(i)/121
            if mp.isinf(R):
                L = mp.sqrt(h*t)
            else:
                lead = 1+2*t+R*(1-t)
                const = -h*t*(R*(1-t)-1)
                L = -const/(u*t+mp.sqrt((u*t)**2-lead*const))
            S = L/t
            e = 4*(u+S+L)-(h-L*S)**2
            assert e < previous
            previous = e
            if e <= 0:
                continue
            mass = u+S+L
            a,b = S/mass,(S-L)/mass
            k = [(3*v-u)/mass for v in U]
            maximum,_,_ = published_horizon(a,b,k,mp.mpf(1))
            _,_,angular = published_horizon(a,b,k,mp.mpf('0.31'))
            residual = (abs(angular[1]) if mp.isinf(R) else abs(angular[0]-R*angular[1])/(1+R))
            error = max(error,residual/mp.norm(angular),abs(maximum**2/e-1))
            total += 1
    assert error < mp.mpf('1e-60')
    print("Independent fields and positive/infinite-slope monotonicity on",total,
          "regular evaluations; maximum scaled error",mp.nstr(error,6))


def main():
    slope = polynomial_identities()
    exact_positive_pair(slope)
    cusp_certificate()
    unit = [sp.Integer(1)]*3
    distinct = [sp.Rational(1,2),sp.Integer(1),sp.Integer(2)]
    isolated_models(unit,sp.Integer(27),sp.Integer(-128),3)
    isolated_models(distinct,sp.Rational(119,4),sp.Integer(-512),3)
    isolated_models(distinct,sp.Rational(1,4),sp.Rational(-13,2),1)
    direct_shape_controls()


if __name__ == "__main__":
    main()
