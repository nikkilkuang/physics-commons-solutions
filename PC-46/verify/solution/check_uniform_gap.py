"""A rational interval certificate for a uniform rigid-star quadrupole gap."""

from functools import lru_cache
from fractions import Fraction

import mpmath as mp
import sympy as sp


from rational_interval import Interval, UNIT


@lru_cache(None)
def vacuum_integrals(c_lo, c_hi):
    # I and U are the beta(3,3) averages of (1-2cx)^-1 and (1-2cx)^-2.
    # mu_n = E[x^n]. Both mu_n and (n+1)*mu_n decrease for n>=1.
    c = Interval(c_lo, c_hi)
    z = 2*c
    nlast = 60
    moment = lambda n: Interval.rational(60, (n+3)*(n+4)*(n+5))
    # Geometric upper bounds on the two tails, before Horner recursion.
    tail = moment(nlast+1)/(1-z)
    I = Interval(0, tail.hi)
    U = Interval(0, (tail*(nlast+2)).hi)
    for n in range(nlast, -1, -1):
        I = moment(n) + z*I
        U = (n+1)*moment(n) + z*U
    return I, U


def forces(c, v, w, q, A, T, xi):
    """Return c times the cooperative source G/S2 and minus F_v/S2."""
    b = 1-2*c
    E = q*v/b                      # e/c
    E2 = E*E
    g = b*c*E2*(c+1+v+(1+2*c)*(2-v)*w)/(24*v)
    g = g-c*E*(c+1-b/(2*v))/3+c*c*v/b+(1+b)/(2*v)+c/2
    minus_v = 1+c*v/b+c*E/3-b*c*E2*w/12
    c_Tp = -4*T-2*A/b
    c_Ap = (-1+2*c/b)*A-2*T
    dg = b*E2*((((1+w)/v-2*w*c/b)*A-2*w*T/v)
               -(1-w)*(c_Ap-A-b*c_Tp/(2*v)))/24-E*(A-b*T/(2*v))/3
    dv_over_c = b*E2*(2*w*A/b-(1-w)*c_Tp)/24-E*T/3
    return g+xi*dg, minus_v-xi*dv_over_c


def quadratic_coefficients(c, v, w, I, U, alpha):
    """Coefficients in q, in descending order, after clearing positive factors."""
    b = 1-2*c
    v2 = v*v
    g2 = v2*(c*(c+1+v+(1+2*c)*(2-v)*w)
             +alpha*((2*b*w+2*b*v*(1-w)-2*c*v)*I
                     +(b*(b+2*c*w)-b*v*(1-w))*U))
    g1 = -8*c*v2*(c+1)+4*c*b*v-alpha*(8*b*v2*I+2*b*b*v*U)
    g0 = 24*c*c*v2+12*b*(1+b)+12*c*b*v
    d2 = -v2*(c*w+alpha*(I-b*(1-w)*U))
    d1 = 4*c*v-2*alpha*b*v*U
    d0 = 12*b+12*c*v
    return (g2,g1,g0),(d2,d1,d0)


def quadratic_lower(coeffs):
    # q >= 0, so the lower endpoints give a single lower polynomial.
    # Minimize it exactly at q=0, 12/5, or its interior vertex.
    a,b,c = (x.lo for x in coeffs)
    result = min(c,(144*a+60*b+25*c)//25)
    if a>0 and 0 < -5*b < 24*a:
        result = min(result,(4*a*c-b*b)//(4*a))
    return result


def algebra():
    c, t, z, e, K, S2 = sp.symbols("c t z e K S2", positive=True)
    A, T = sp.symbols("A T")
    b, d, Y = 1-2*c, c+z, t+z
    Ap = ((-1+2*c/b)*A-2*T)/c
    Tp = (-4*T-2*A/b)/c
    gamma = -2*d/b+(Y-2*c)/d
    dK = S2*e/3-4*K
    # Differentiate the two extra trial functions directly in the Hartle system.
    dh = gamma*K*A/c+2*K*T/d-dK*A/c-K*(t-c)*(Ap/c-A/c**2)
    dv = 2*d/b*K*A/c-dK*T-K*Tp*(t-c)
    eta = sp.symbols("eta", positive=True)
    scale = {K:S2*b*e**2/(24*Y)}
    for expr, ref in [
        (dh / S2,
         b*e**2/24*(((-2*z/b+(Y+2*z)/d)*A/c
                      -2*z*T/(d*c)-t*(Ap/c-A/c**2))/Y)-e*A/(3*c)),
        (dv / S2, b*e**2/24*(2*z*A/(b*c)-t*Tp)/Y-e*T/3),
    ]:
        assert sp.factor(expr.subs(K, scale[K])-ref) == 0

    # Symbols v and w here are d/c and z/Y. Check the nonsingular box formulas.
    old_g = (b/(24*c*d)*(c+2+z/c+(1+2*c)*(1-z/c)*z/Y)*e**2
             -(1+1/c-b/(2*d))*e/3+d/b+1/(2*d)+b/(2*d)+sp.Rational(1,2))
    old_v = b*e**2*z/(12*c*Y)-1-d/b-e/3
    first, second = forces(c,d/c,z/Y,e*b/d,A,T,c*eta)
    assert sp.factor(first-c*(old_g+eta*(dh-b*dv/(2*d)).subs(K,scale[K])/S2)) == 0
    assert sp.factor(second+(old_v+eta*dv.subs(K,scale[K])/S2)) == 0

    v,w,q,I,U,alpha = sp.symbols("v w q I U alpha")
    (g2,g1,g0),(d2,d1,d0) = quadratic_coefficients(c,v,w,I,U,alpha)
    gstar,vstar = forces(c,v,w,q,I/b,-U/(2*b),alpha*b*b)
    assert sp.factor(g2*q*q+g1*q+g0-24*b*v*gstar)==0
    assert sp.factor(d2*q*q+d1*q+d0-12*b*vstar)==0

    # The integral solution of the homogeneous vacuum equations.
    I = sp.Function("I")(c)
    A1 = I/b
    T1 = -(I+c*sp.diff(I,c))/(2*b)
    ode = (6*I-(6-10*c)*sp.diff(I,c))/(c*b)
    assert sp.factor(c*A1.diff(c)-((-1+2*c/b)*A1-2*T1)) == 0
    assert sp.factor((c*T1.diff(c)+4*T1+2*A1/b).subs(I.diff(c,2),ode)) == 0
    # Beta(3,3) moments give the Gauss-equation recurrence without special functions.
    n = sp.symbols("n", integer=True, nonnegative=True)
    moment = lambda n: 60/((n+3)*(n+4)*(n+5))
    assert sp.factor((n+6)*moment(n+1)-(n+3)*moment(n)) == 0
    assert sp.factor((n+1)*moment(n)-(n+2)*moment(n+1)) == 120*n/(
        (n+3)*(n+4)*(n+5)*(n+6))
    print("vacuum continuation, Gauss series and both trial residuals verified symbolically")


def certify():
    # Buchdahl gives c*v < b+sqrt(b). Discard only boxes wholly outside.
    zero, half = Interval.rational(0), Interval.rational(1,2)
    alpha = Interval.rational(2,25)
    initial = (Interval(0,Interval.rational(4,9).hi),Interval(UNIT,4*UNIT))
    widths = [x.hi-x.lo for x in initial]
    todo = [(initial,0)]
    certified = discarded = max_depth = 0
    lowest = [10**40,10**40]
    while todo:
        box,depth = todo.pop()
        c,v = box
        b = 1-2*c
        excess = c*v-b
        if excess.lo > 0 and excess.lo**2 > b.hi*UNIT:
            discarded += 1
            continue
        I,U = vacuum_integrals(c.lo,c.hi)
        rows = [quadratic_coefficients(c,v,w,I,U,alpha) for w in (zero,half)]
        margins = [min(quadratic_lower(row[i]) for row in rows) for i in (0,1)]
        if min(margins)>0:
            certified += 1
            lowest = [min(x,y) for x,y in zip(lowest,margins)]
            max_depth = max(max_depth,depth)
            continue
        assert depth<55
        axis = max(range(2),key=lambda i:Fraction(box[i].hi-box[i].lo,widths[i]))
        for part in box[axis].halves():
            todo.append((box[:axis]+(part,)+box[axis+1:],depth+1))
    assert min(lowest)>0
    print(f"alpha=2/25: {certified} positive rational boxes, {discarded} Buchdahl exclusions, "
          f"maximum depth {max_depth}, lower endpoints {lowest} in units of 2^-48")


def independent():
    # Check the integral against the independently normalized decaying Schwarzschild
    # h function of Bradley--Fodor, Eq. (14), and its vacuum companion.
    mp.mp.dps = 60
    for C in (mp.mpf("0.01"),mp.mpf("0.2"),mp.mpf(4)/9):
        m=C
        def h(r):
            return 5/(16*m**5)*(3*r*(2*m-r)*mp.log1p(-2*m/r)
                  +2*m/r*(3*r*r-6*m*r-2*m*m)*(r-m)/(2*m-r))
        vd = m/2*(mp.diff(h,1)+(2*m/(1-2*m)+2)*h(1))
        w = lambda t:30*t**2*(1-t)**2
        A = mp.quad(lambda t:w(t)/(1-2*C*t),[0,1])/(1-2*C)
        T = -mp.quad(lambda t:w(t)/(1-2*C*t)**2,[0,1])/(2*(1-2*C))
        assert abs(A-h(1))<mp.mpf("1e-47")
        assert abs(T-vd/C)<mp.mpf("1e-46")
    print("independent logarithmic Schwarzschild mode agrees at three radii")


def hydrostatic_barriers():
    """Exact symbolic guards for nonincreasing density and p <= rho."""
    c, t, z = sp.symbols("c t z", positive=True)
    b = 1-2*c
    dc = t-c
    dz = 2*z-(t+z)*(c+z)/b
    Z = 3*c-sp.Rational(24, 5)*c**2-sp.Rational(96, 25)*c**3-sp.Rational(128, 25)*c**4
    inward = b*Z.diff(c)+c+Z
    residual = (b*(dz-Z.diff(c)*dc)).subs({t: Z, z: Z})
    assert sp.factor(inward - b*(75-140*c-208*c**2-448*c**3)/25) == 0
    assert (75-140*c-208*c**2-448*c**3).subs(c, sp.Rational(1, 4)) == 20
    assert sp.factor(residual + 2048*c**5*b*(24*c**2+26*c+31)/625) == 0
    K = 3*(c+z)/((3*c+z)*sp.sqrt(b))
    F = 2*z-(c+z)**2/b
    assert sp.factor(K.diff(c)*dc+K.diff(z)*dz - 3*(3*c-t)*F/((3*c+z)**2*sp.sqrt(b))) == 0
    at_cut = K.subs(z, Z).subs(c, sp.Rational(1, 4))
    assert Z.subs(c, sp.Rational(1, 4)) == sp.Rational(37, 100)
    assert sp.simplify(at_cut-93*sp.sqrt(2)/56) == 0
    assert sp.simplify((1-at_cut**(-2))/2) == sp.Rational(7081, 17298)
    d = c+z
    kappa = (b/2+c/5)/d
    gamma = -2*d/b+(t+z-2*c)/d
    L = 2/d+kappa*gamma-2*kappa**2*d/b - kappa.diff(c)*dc-kappa.diff(z)*dz
    P = sp.factor(2*b*d**2*L)
    Pz, Pt = cone_polynomials(c, z)
    assert sp.factor(P-(Pz+(t-z)*Pt)/25) == 0
    # L on 0 < c <= 1/4. Pt is affine in z, and Pz is concave in z.
    for expr, expected in (
        (Pt.subs(z, 0), 5*(24*c**2-33*c+10)),
        (Pt.subs(z, 3*c), 10*(5-12*c)),
        (Pz.subs(z, 0), 12*c**2*(5-12*c)),
        (Pz.subs(z, 3*c), 24*c*(5-6*c)*(5-16*c)),
    ):
        assert sp.expand(expr-expected) == 0
    assert sp.factor(Pz.diff(z, 2)-40*(4*c-3)) == 0
    print("pressure envelope, compactness <= 7081/17298, and widened comparison cone derived symbolically")


def cone_polynomials(c, z):
    # 50 b (c+z)^2 L is Pz+(t-z)Pt.
    Pz = 12*c*c*(5-12*c) + z*(576*c*c-720*c+200) + z*z*(80*c-60)
    Pt = 5*(24*c*c-33*c+10+z*(3-8*c))
    return Pz, Pt


def certify_pressure_gap():
    # Start two rectangles at c=1/4 to enforce the correct pressure comparison.
    quarter, half = Interval.rational(1, 4), Interval.rational(1, 2)
    upper = Interval.rational(7081, 17298)
    boxes = [(Interval(0, quarter.hi), Interval(UNIT, 4*UNIT), False, 0),
             (Interval(quarter.lo, upper.hi), Interval(UNIT, 4*UNIT), True, 0)]
    lowest = [10**40]*4
    accepted = excluded = max_depth = 0
    while boxes:
        c, s, high, depth = boxes.pop()
        b = 1-2*c
        if high and (1568*s*s-961*b*(s+2)*(s+2)).lo > 0:
            excluded += 1
            continue
        if not high and (s-4+(24*c/5)+(96*c*c/25)+(128*c*c*c/25)).lo > 0:
            excluded += 1
            continue
        I1, I2 = vacuum_integrals(c.lo, c.hi)
        alpha = 9*(1+c)/50
        lower_g, lower_v = [], []
        for beta in ((s-1)/(s+2), half):
            g, v = quadratic_coefficients(c, s, beta, I1, I2, alpha)
            g_new = tuple(u+2*c*w/5 for u, w in zip(g, v))
            lower_g.append(quadratic_lower(g_new))
            lower_v.append(quadratic_lower(v))
        margins = [min(lower_g), min(lower_v)]
        if high:
            Pz, Pt = cone_polynomials(c, c*(s-1))
            margins += [Pz.lo, Pt.lo]
        if min(margins) > 0:
            accepted += 1
            for i, m in enumerate(margins):
                lowest[i] = min(lowest[i], m)
            max_depth = max(depth, max_depth)
            continue
        assert depth < 55, (c.lo, c.hi, s.lo, s.hi, margins)
        base_width = upper.hi-quarter.lo if high else quarter.hi
        if (c.hi-c.lo)*3*UNIT >= (s.hi-s.lo)*base_width:
            boxes.extend((part, s, high, depth+1) for part in c.halves())
        else:
            boxes.extend((c, part, high, depth+1) for part in s.halves())
    assert min(lowest) > 0
    print(f"alpha=9(1+c)/50: {accepted} positive rational boxes, {excluded} pressure exclusions, "
          f"maximum depth {max_depth}, lower endpoints {lowest} in units of 2^-48")


if __name__ == "__main__":
    algebra()
    independent()
    certify()
    hydrostatic_barriers()
    certify_pressure_gap()
