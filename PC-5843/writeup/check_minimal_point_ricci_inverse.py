"""One-event inversion of the Ricci tensor on compact supersymmetric minimal cuts."""

from itertools import product

import mpmath as mp
import sympy as sp

from check_first_ricci_jet import published_metric, tensor_probe

Q = sp.Rational


def field_invariants(roots, event):
    first, second, third = roots
    s1 = first + second + third
    s2 = first * second + first * third + second * third
    s3 = first * second * third
    U = s1 / event
    V = s2 / event**2
    W = s3 / event**3
    D = U * W - V**2 / 4
    P = 1 - U + V - W
    return U, V, W, D, P


def dimensionless_measurements(roots, event):
    U, V, W, D, P = field_invariants(roots, event)
    A = V + D
    B = P * D
    scalar = 2 * (-A + 6 * W - 3)
    twice_sectional = 8 * (W - 1) - scalar
    radial = (scalar - twice_sectional) / 2
    orbit_sum = scalar - radial
    orbit_gap = sp.sqrt((orbit_sum - 2 * twice_sectional)**2 + 64 * B)
    spectrum = [(orbit_sum - orbit_gap) / 2, radial, (orbit_sum + orbit_gap) / 2]
    first = 2 * V - 18 * W + 4 * D
    second = -6 * V + 72 * W - 20 * D
    lap = 8 * ((2 - U + W) * first + P * second)
    grad = 16 * P * first**2
    return spectrum, lap, grad


def inverse_identities():
    W, A, B, d, t = sp.symbols('W A B d t', nonzero=True)
    U = (d + (A - d)**2 / 4) / W
    P = 1 - U + A - d - W
    C = A - 2 * W
    cubic = t**3 + (4 - 2*C)*t**2 + (C**2 - 4*W)*t + 4*W*B
    assert sp.factor(cubic.subs(t, d) + 4*W*(d*P - B)) == 0
    K = 9*W - A
    V = A - d
    original_lap = (2-U+W)*(2*V-18*W+4*d) + P*(-6*V+72*W-20*d)
    reduced_lap = 2*(d-K)*(1-A+d+2*W) + B*(54*W-4*A)/d - 12*B
    assert sp.factor(original_lap - reduced_lap.subs(B, d*P)) == 0
    d1, d2, d3 = sp.symbols('d1 d2 d3', nonzero=True)
    diff = sp.cancel((reduced_lap.subs(d, d1) - reduced_lap.subs(d, d2)) / (d1-d2))
    vieta = 2*(d1+d2+1-7*W) - B*(54*W-4*A)/(d1*d2)
    assert sp.factor(diff - vieta) == 0
    diff = vieta.subs(B, -d1*d2*d3/(4*W)).subs(d2, 2*C-4-d1-d3)
    assert sp.factor(diff - (4*A-22*W-6+d3*(Q(23,2)-A/W))) == 0

    p, v, q = sp.symbols('p v q')
    T = (2*v-3-2*p+p**2)/4
    lap = 8*p*(-12-14*T-16*p+2*v+4*p)
    assert sp.factor(lap + 4*p*(7*p**2+10*p+10*v+3)) == 0
    assert sp.factor(lap.subs(p,-1+q)-lap.subs(p,-1-q)+8*q*(7*q**2+10*v+4)) == 0

    ell, a, gap = sp.symbols('ell a gap')
    event = 1 + ell*a
    U, V, W0, D, _ = field_invariants((1, 1+ell, 1+ell+gap), event)
    expression = sp.cancel((22*W0 + 6 - 4*(V+D)) * event**4)
    quadratic, linear, constant = sp.Poly(expression, gap).all_coeffs()
    assert quadratic == ell**2
    assert sp.expand(linear.diff(a,2) + 8*ell**3+16*ell**2) == 0
    assert sp.factor(linear.subs(a,0) - (2*ell**3+12*ell+10)) == 0
    assert sp.factor(linear.subs(a,1) - 2*(5-ell)*(1+ell)**2) == 0
    expected = [6*(a*a-Q(1,3))**2+Q(1,3), a*(24*(a-Q(1,3))**2+Q(34,3)),
                24*a*a+12*a+12, 22*a+20, 13]
    assert all(sp.expand(original-target)==0 for original,target in
               zip(sp.Poly(constant,ell).all_coeffs(),expected,strict=True))
    print('The full inverse cubic, both divided differences and every coefficient of the global strict-sign certificate agree exactly.')


def direct_original_metric(roots, coupling):
    """Compute Ricci from Christoffel symbols of arXiv:1306.0017, Appendix C."""
    x = sp.Symbol('x', positive=True)
    first, second, third = roots
    s1 = sum(roots)
    s2 = first*second + first*third + second*third
    s3 = first*second*third
    csq = 4*coupling**2*s1
    alpha = s2/(2*s1)
    electric = 2*coupling*sp.sqrt(s1*s3-s2*s2/4)
    polynomial = (x-first)*(x-second)*(x-third)
    angular = csq*x - electric**2/x**2
    drift = electric*(alpha-x)/(csq*x**3-electric**2)
    metric = sp.diag(x/(4*coupling**2*polynomial),angular,1)
    metric[1,2] = metric[2,1] = sp.cancel(angular*drift)
    metric[2,2] = sp.factor(angular*drift**2+4*coupling**2*x*polynomial/(csq*x**3-electric**2))
    inv = metric.inv().applyfunc(sp.factor)
    assert sp.factor(metric.det()) == 1
    derivative = metric.diff(x)
    indices = range(3)
    connection = {}
    for k,i,j in product(indices,repeat=3):
        connection[k,i,j] = sp.factor(sum(inv[k,m] * (
                int(i==0)*derivative[m,j] + int(j==0)*derivative[i,m] - int(m==0)*derivative[i,j])
                for m in indices)/2)
    ricci = sp.zeros(3)
    for i,j in product(indices,repeat=2):
        derivative_part = connection[0,i,j].diff(x)
        if j==0:
            derivative_part -= sum(connection[k,i,k] for k in indices).diff(x)
        quadratic = sum(connection[k,k,m]*connection[m,i,j] - connection[k,j,m]*connection[m,i,k]
                        for k,m in product(indices,repeat=2))
        ricci[i,j] = sp.factor(derivative_part+quadratic)
    mixed = (inv*ricci).applyfunc(sp.factor)
    scalar = sp.factor(mixed.trace())
    lap = sp.factor((inv[0,0]*scalar.diff(x)).diff(x))
    grad = sp.factor(inv[0,0]*scalar.diff(x)**2)
    return x, mixed, lap, grad


def christoffel_controls():
    cases = [((sp.Integer(1),sp.Integer(2),sp.Integer(4)),Q(3,2)),
             ((sp.Integer(1),Q(9,8),sp.Integer(45)),Q(2,3))]
    variable = sp.Symbol('lambda')
    for roots,coupling in cases:
        x, mixed, laplacian, gradient = direct_original_metric(roots,coupling)
        for fraction in [Q(0), Q(1,1000), Q(1,2), Q(99,100), Q(1)]:
            event = roots[0] + fraction*(roots[1]-roots[0])
            values,lap,grad = dimensionless_measurements(roots,event)
            predicted = sp.prod(variable-value for value in values)
            raw = (mixed/coupling**2).charpoly(variable).as_expr()
            actual = sp.Poly(raw,variable)
            regular = sum(sp.cancel(v).subs(x,event)*variable**k[0] for k,v in actual.terms())
            assert sp.simplify(sp.expand(predicted-regular))==0
            assert sp.factor(laplacian.subs(x,event)/coupling**4 - lap) == 0
            assert sp.factor(gradient.subs(x,event)/coupling**6 - grad) == 0
            if fraction in (0,1):
                other = list(roots)
                other.remove(event)
                offsets = [(root-event)/event for root in other]
                p = sp.prod(offsets)
                e = 4*field_invariants(roots,event)[3]
                v = e/2-2*p
                polar = (variable-v)*(variable-(e/2-3+p*p))**2
                assert sp.simplify(sp.expand(polar-regular))==0
                assert sp.factor(lap + 4*p*(7*p**2+10*p+10*v+3))==0
        print('Exact original-coordinate Ricci polynomial, scalar gradient and Laplacian at both axes and three principal events:',roots,'g =',coupling)



def axial_first_jet_curve():
    q,p,v = sp.symbols('q p v',real=True)
    norm = (2*v+4*p)*(p*p+3)**2
    diff = sp.factor(norm.subs(p,-1+q) - norm.subs(p,-1-q))
    value = (q**4+16*q**2+32)/(2*(q*q+4))
    assert sp.factor(diff - 8*q*(q**4+16*q*q+32-2*v*(q*q+4))) == 0
    for sign in (-1,1):
        pole = -1+sign*q
        electric = 2*value+4*pole
        assert sp.factor(electric - (q*q+sign*2*q+4)**2/(q*q+4))==0
    positive = q-1
    T = (2*value-3-2*positive+positive**2)/4
    x = sp.Symbol('x')
    num_T = sp.Poly(sp.cancel(2*(q*q+4)*T).subs(q,1+x),x)
    assert num_T.all_coeffs()==[1,2,10,10,17]
    disc = sp.cancel(4*(q*q+4)**2*(T*T-4*positive))
    assert sp.Poly(disc.subs(q,1+x),x).all_coeffs()==[1,4,24,44,110,44,120,-60,289]
    assert sp.expand(120*(x-Q(1,4))**2+Q(563,2)) == 120*x*x-60*x+289
    assert value.subs(q,1)==Q(49,10) and value.subs(q,2)==7
    assert norm.subs({v:7,p:1})==norm.subs({v:7,p:-3})==288
    print('Full first-jet ambiguity curve, every regularity inequality, the homogeneous crossing and the isotropic pair are exact.')


def sharp_doublet():
    roots = (sp.Integer(1),sp.Integer(2),sp.Integer(4))
    event = Q(3,2)
    U,V,W,D,P = field_invariants(roots,event)
    A,B = V+D,P*D
    d = sp.Symbol('d')
    expression = d**3+(4-2*(A-2*W))*d**2 + ((A-2*W)**2-4*W)*d + 4*W*B
    other = (14+2*sp.sqrt(2929))/81
    assert D==Q(112,81) and sp.factor(expression.subs(d,other),extension=True)==0
    assert 0<D<other
    new_v = A-other
    new_u = (other+new_v**2/4)/W
    poly = d**3-new_u*d**2+new_v*d-W
    assert all(sp.sign(sp.radsimp(poly.subs(d,a)))==sgn for a,sgn in [(0,-1),(1,1),(2,-1),(3,1)])
    second_lap = 8*((2-new_u+W)*(2*new_v-18*W+4*other)
                    +(B/other)*(-6*new_v+72*W-20*other))
    _,first_lap,_ = dimensionless_measurements(roots,event)
    assert sp.simplify(second_lap-first_lap)<0

    # Reconstruct both full Ricci spectra using the independent primitive angles
    # of arXiv:2311.06124 and ordinary Christoffel symbols and metric derivatives.
    mp.mp.dps = 82
    def high(value):
        return mp.mpf(str(value.evalf(82)))
    second_roots = sorted(mp.polyroots([1,-high(new_u),high(new_v),-high(W)],maxsteps=200))
    pairs = []
    for r,x in [([mp.mpf(i) for i in roots],mp.mpf(3)/2),(second_roots,mp.mpf(1))]:
        length = r[1]-r[0]
        eta = 1-2*(x-r[0])/length
        metric = published_metric(r[0],r[1],r[2],[mp.mpf(0)]*3)
        eigenvalues,_ = tensor_probe(metric,eta)
        pairs.append(eigenvalues)
    err = max(abs(a-b) for a,b in zip(*pairs))
    assert err < mp.mpf('1e-68')
    print('Two regular models at simple Ricci spectra. The second discriminant is',other,
          'and their dimensionless curvature Laplacians are',first_lap,sp.simplify(second_lap))
    print('Direct discrepancy in their three primitive-coordinate eigenvalues:',mp.nstr(err,8))


if __name__ == '__main__':
    inverse_identities()
    axial_first_jet_curve()
    christoffel_controls()
    sharp_doublet()
