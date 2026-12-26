"""Exact large-frequency tests for the smooth-corner continuation argument."""
import sympy as sp
from indicial import eigenvalue, indicial, z


def equal_cone():
    l,b,s=sp.symbols("l b s", nonzero=True)
    k=s**2
    n=s*(l+sp.Rational(1,2))+b
    p=sp.Poly(6*eigenvalue(n+1,l*(l+1),k),l)
    assert p.degree()==4
    assert sp.factor(p.LC()-k*k*(4*b*b-3*(1+2*k))*(12*b*b-1-2*k))==0
    print("Equal cone: shifted high-angular multiplier has exactly fourth order and the two advertised quadratic factors.")

    # With shift zero, possible real offsets in units of sqrt(k) are
    # +/- sqrt((1+2k)/(12k)) and three times these numbers.
    # Prove a uniform distance from every integer using rational endpoints.
    endpoints = {
        "cubic odd": (287854226376, (67, 68), (202, 203)),
        "dipole": (313068228783, (65, 66), (197, 198)),
        "quadrupole": (143573873253, (86, 87), (259, 260)),
    }
    for name, (lower, small, large) in endpoints.items():
        left, right = sp.Rational(lower, 10**12), sp.Rational(lower+1, 10**12)
        for factor, (a, c) in ((1, small), (9, large)):
            at_left = factor*(1+2*left)/(12*left)
            at_right = factor*(1+2*right)/(12*right)
            assert sp.Rational(a, 100)**2 < at_right < at_left < sp.Rational(c, 100)**2
            assert min(a%100, 100-c%100) >= 2
        print(f"Zero weight shift at {name}: both pairs of limiting real roots stay at least 1/50 of an angular spacing from every integer.")


def bracket_radial_roots():
    """Check all eight roots without taking a real-frequency or spectral truncation."""
    n, j, k = sp.symbols("n j k")
    x = n**2 - k*j*(j+1)
    v = 1+2*k
    square = x*(x+2*k)-v*n**2
    p = 3*square**2-4*v*n**2*(x-1)**2
    assert sp.expand(p-6*eigenvalue(n+1, j*(j+1), k)) == 0
    assert sp.degree(p, n) == 8 and p.subs(n, -n) == p

    # At k=1/4, certify one real positive root in each of four
    # rational brackets, simultaneously at every integer degree j>=4096.
    # Substitution j=4096+y has coefficients all of the sign at infinity.
    y = sp.symbols("y")
    centers = [(sp.Rational(21,20), sp.Rational(27,25)),
               (sp.Rational(7,20), sp.Rational(9,25))]
    offsets = [(-hi,-lo) for lo,hi in centers]+list(reversed(centers))
    signs = []
    for bracket in offsets:
        pair = []
        for offset in bracket:
            val = p.subs({k:sp.Rational(1,4), n:(j+sp.Rational(1,2))/2+offset})
            poly = sp.Poly(val.subs(j, 4096+y), y)
            direction = sp.sign(poly.LC())
            assert poly.degree() == 4
            assert all(sp.sign(a) == direction for a in poly.all_coeffs())
            pair.append(direction)
        assert pair[0] == -pair[1]
        signs.append(tuple(pair))
    print("Eight real frequency roots: four disjoint rational brackets and their negatives at k=1/4 for every j>=4096.",signs)

    # Independently derive both limiting offsets from the two quartics,
    # before multiplying them to make the degree-eight indicial polynomial.
    a, u, b = sp.symbols("a u b", nonzero=True)
    for eps in (-1,1):
        quartic = (square-2*eps*u*n*(x-1)).subs({k:a**2,n:a*(j+sp.Rational(1,2))+b})
        lead = sp.Poly(quartic, j).LC()
        difference = lead-a**2*(2*b+eps*u)*(2*b-3*eps*u)
        assert sp.expand(difference).subs(3*u**2, 1+2*a**2).expand() == 0
    print("Signed quartic factors independently give the four offsets +/-sqrt(V/12) and +/-3sqrt(V/12).")


def order_cubic_pencil():
    """Right order (4) as coefficients times (G d_z)^j P^p, j=0,1."""
    n, g, d, h, c = sp.symbols("n g d h c")
    identity = {(0, 0): sp.S.One}

    def combine(*terms):
        entries = {}
        for factor, operator in terms:
            for key, value in operator.items():
                entries[key] = entries.get(key, 0) + factor*value
        expanded = {key: value.expand() for key, value in entries.items()}
        return {key: value for key, value in expanded.items() if value != 0}

    def derivative(operator):
        terms = []
        for (j, p), value in operator.items():
            coeff_deriv = d*value.diff(g) + h*value.diff(d) + c*value.diff(h)
            terms.append((coeff_deriv, {(j, p): sp.S.One}))
            if j:
                terms.extend([(value, {(0, p+1): sp.S.One}),
                              (-n**2*value, {(0, p): sp.S.One})])
            else:
                terms.append((value/g, {(1, p): sp.S.One}))
        return combine(*terms)

    def laplace(grade, operator):
        angular = derivative(combine((g, derivative(operator))))
        return combine((grade*(grade+1), operator), (1, angular))

    m, curvature, curvature_z = n+1, -1-h/2, -c/2
    flux, flux_z = d*curvature_z, h*curvature_z
    radial = combine((m*(m-1), identity))
    mixed = combine(((m-1)*g, derivative(identity)))
    angular = combine((g**2, derivative(derivative(identity))))
    first = combine((m+1, radial), (1, derivative(mixed)))
    second = combine((m+2, mixed), (1, derivative(angular)))
    scalar = combine((m, first), (1, derivative(second)))
    v = combine((curvature, radial), (-curvature_z, mixed))
    w = combine((curvature, mixed), (-curvature_z, angular))
    lam = combine((sp.Rational(1,2), laplace(m-2, scalar)), (m-1,v),
                  (1,derivative(w)), (-sp.Rational(4,3)*curvature*(m-1), first))
    y = combine((2*flux,radial), (-flux_z,mixed), (-curvature*(m-1),first),
                (g*curvature_z,derivative(first)))
    zrow = combine((2*flux,mixed), (-flux_z,angular), (-curvature*(m-1),second),
                   (g*curvature_z,first), (g*curvature_z,derivative(second)),
                   (2*curvature,w), (curvature*g,derivative(scalar)))
    pencil = combine((1,laplace(m-3,lam)), (m-2,y), (1,derivative(zrow)))
    explicit = {
        (0,0): n**4*((h-1)**2/2-c*d)+2*n**2*(h-1-c*d)/3,
        (0,1): n**2*(14*c*d-3*h**2-h+4)/3,
        (0,2): h**2/2-3*c*d+5*n**2*(h-1)/3,
        (0,3): -h, (0,4): sp.Rational(1,2),
        (1,0): -c*n**2/3, (1,1): 10*c*n**2/3, (1,2): -3*c
    }
    assert pencil.keys() == explicit.keys()
    for (j,p), coeff in pencil.items():
        assert (coeff - explicit[j,p]).expand() == 0
        assert coeff.is_polynomial(g,d,h,c,n) and sp.degree(coeff,n)+j+p<=4

    # This second check uses direct angular derivatives of a concrete mode
    # without the operator-ordering recurrence, at complex radial frequency.
    G = (1-z**2)*(sp.Rational(3,7)+z/28)
    freq = sp.Rational(11,5)+sp.I/3
    mode = sp.legendre(5,z)+sp.Rational(2,7)*sp.legendre(2,z)
    powers = [mode]
    for _ in range(4):
        powers.append((freq**2*powers[-1]+(G*powers[-1].diff(z)).diff(z)).expand())
    substitutions = {n:freq,g:G,d:G.diff(z),h:G.diff(z,2),c:G.diff(z,3)}
    assembled = sum(coeff.subs(substitutions)*(G*powers[p].diff(z) if j else powers[p])
                    for (j,p), coeff in pencil.items())
    assert (assembled-indicial(mode,freq+1,G)).expand()==0
    print("Entire unequal-cone pencil: all eight ordered coefficients agree identically for arbitrary cubic G, cost <=4; direct complex-frequency angular check passed.")


def optical_cone_phases():
    """Check the symmetric cube of the phase equation and its exact monodromy."""
    x = sp.symbols("x", real=True)
    qfun = sp.Function("q")(x)
    first,second = sp.symbols("u up")
    # Total derivative on polynomial expressions in a solution and its slope.
    def along(expr):
        return (expr.diff(x)+second*expr.diff(first)-qfun*first*expr.diff(second)).expand()
    cube = [first**3]
    for _ in range(4):
        cube.append(along(cube[-1]))
    assert (cube[4]+10*qfun*cube[2]+10*qfun.diff(x)*cube[1]
            +(9*qfun**2+3*qfun.diff(x,2))*cube[0]).expand()==0

    a,b=sp.symbols("alpha beta", real=True)
    G=(1-z**2)*(a+b+(a-b)*z)/2
    H=G.diff(z,2)
    S=2+H
    V=1-H
    c=G.diff(z,3)
    W2=G*c**2-S*c*G.diff(z)-V*S**2/3
    expected=-(1+a-2*b)*(1-2*a+b)*(1+a+b)*sp.Rational(4,3)
    assert sp.factor(W2-expected)==0
    # z_x^2=G, z_xx=G'/2, and the third derivative of S divided by z_x
    # is c*G''/2. This identity gives the periodic product of the two solutions.
    assert sp.expand(c*H/2+V*c/3+2*(V/12).diff(z)*S)==0
    print("All physical cubic cones: limiting fourth-order equation is the symmetric cube, periodic product 2+G'' and negative Wronskian square verified symbolically.")

    # Independently transport the 2x2 Hill matrix with latitude phi,
    # z=cos(phi), dx/dphi=1/sqrt(a0+d0 cos(phi)). The theoretical phase
    # comes from a separate arbitrary-precision integral over one period.
    import mpmath as mp
    import numpy as np
    from scipy.integrate import solve_ivp
    for av,bv,discriminant in [
        (sp.Rational(3,8),sp.Rational(5,12),sp.Rational(50983,331776)),
        (sp.Rational(2,7),sp.Rational(3,7),sp.Rational(36,343)),
    ]:
        total=av+bv+1
        physical=-9*av**2*bv**2+6*av*bv*total**2-total**3*(av+bv-sp.Rational(1,3))
        assert physical==discriminant and physical>0
        alpha,beta=float(av),float(bv)
        mid,slope=(alpha+beta)/2,(alpha-beta)/2
        def evolve(phi, flat):
            w=np.cos(phi)
            potential=(1+2*mid+6*slope*w)/12
            return (np.array([[0,1],[-potential,0]])@flat.reshape(2,2)).ravel()/np.sqrt(mid+slope*w)
        result=solve_ivp(evolve,(0,2*np.pi),np.eye(2).ravel(),method="DOP853",
                         rtol=2e-13,atol=2e-14)
        assert result.success
        matrix=result.y[:,-1].reshape(2,2)
        with mp.workdps(50):
            aa=mp.mpf(int(av.p))/int(av.q)
            bb=mp.mpf(int(bv.p))/int(bv.q)
            mm,dd=(aa+bb)/2,(aa-bb)/2
            lam=mp.sqrt((1+aa-2*bb)*(1-2*aa+bb)*(1+aa+bb)/3)
            psi=lam*mp.quad(lambda th:1/((2-2*mm-6*dd*mp.cos(th))*mp.sqrt(mm+dd*mp.cos(th))),
                            [0,mp.pi,2*mp.pi])
            trace=float(2*mp.cos(psi))
            assert abs(np.linalg.det(matrix)-1)<2e-11 and abs(matrix.trace()-trace)<2e-11
            print(f"Unequal cone ({av},{bv}), physical discriminant {physical}: phase/(2*pi)={mp.nstr(psi/(2*mp.pi),18)}; independent transported Hill trace agrees within 2e-11.")


def characteristic_test(u,d,point,offset):
    # Evaluate the full indicial equation on an oscillatory longitude phase
    # whose angular derivative is -L/sqrt(G), with radial exponent n=L+b.
    # Only eight angular derivatives are required at the selected point.
    x,L=sp.symbols("x L")
    gg=(1-z*z)*(u+d*z)
    g=sp.expand(gg.subs(z,x+point))
    speed=sp.series(g**(-sp.Rational(1,2)),x,0,8).removeO().as_poly(x)
    phase=[sp.Integer(1)]
    for j in range(8):
        phase.append(sp.expand(-sp.I*L*sum(speed.nth(h)*phase[j-h] for h in range(j+1))/(j+1)))
    amplitude=[1,sp.Rational(2,5),-sp.Rational(9,7)]
    coeff=[sp.expand(sum(a*phase[j-i] for i,a in enumerate(amplitude) if i<=j)) for j in range(9)]
    # Differential-operator row on the Taylor basis. At z=point every
    # derivative >8 vanishes from this evaluation, even at finite L.
    m=sp.symbols("m")
    # Shift G and use z as the increment: the differentiation formula (4)
    # uses only G, its derivatives, m, and derivatives of the input.
    row=[indicial(z**j,m,g.subs(x,z)).subs(z,0) for j in range(9)]
    residual=sum(v*p.subs(m,L+offset+1) for v,p in zip(coeff,row))
    poly=sp.Poly(sp.expand(residual),L)
    assert poly.degree()==4 and poly.LC()!=0
    print(f"Unequal cone u={u}, d={d}, z={point}: the unabridged operator cancels powers L^8 through L^5 for the characteristic phase.")


def band_limit():
    ell=sp.symbols("ell",positive=True)
    shift=sp.symbols("s",nonzero=True)
    # Use ordinary P_l; all fixed-shift ratios of orthonormalization
    # approach 1. Operations are normalized by the original input degree.
    def multiply(entries, derivative):
        result={}
        for j,v in entries.items():
            n=ell+j
            for offset,coef in [(1,(n+1)/(2*n+1)),(-1,n/(2*n+1))]:
                if derivative:
                    coef=-n*(n+1)*offset/((2*n+1)*ell)
                result[j+offset]=result.get(j+offset,0)+v*coef
        return {a:sp.factor(b) for a,b in result.items()}
    entries={0:1}
    for _ in range(3):
        entries=multiply(entries,True)
    once=multiply(entries,False)
    twice=multiply(once,False)
    symbol=sum(sp.limit(entries.get(j,0)+2*once.get(j,0)+twice.get(j,0),ell,sp.oo)*shift**j
               for j in range(-5,6))
    expected=(1+(shift+1/shift)/2)**2*((1/shift-shift)/2)**3
    assert sp.factor(symbol-expected)==0
    print("Angular matrix: all 11 bands have the predicted continuous Fourier multiplier in an exact variable-coefficient third-order test.")


if __name__=="__main__":
    equal_cone()
    bracket_radial_roots()
    order_cubic_pencil()
    optical_cone_phases()
    characteristic_test(sp.Rational(4,9),sp.Rational(1,27),0,sp.Rational(2,5))
    characteristic_test(sp.Rational(83,180),-sp.Rational(1,36),sp.Rational(3,5),sp.Rational(-3,8))
    band_limit()
