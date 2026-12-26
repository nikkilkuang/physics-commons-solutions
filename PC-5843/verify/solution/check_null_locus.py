"""Checks for the three-dimensional equations through a null orbit and AdS focusing."""

from itertools import combinations

import numpy as np
import sympy as sp


def hodge_five():
    # Direct contraction against the volume tensor in the null coframe.
    f = sp.symbols("f", real=True)
    g = sp.diag(sp.Matrix([[-f**2, 1], [1, 0]]), sp.eye(3))
    for a in range(3):
        form = sp.zeros(5)
        form[1, a+2] = 1
        form[a+2, 1] = -1
        for i, j in combinations(range(3), 2):
            form[i+2, j+2] = -f*sp.LeviCivita(a, i, j)
            form[j+2, i+2] = -form[i+2, j+2]
        raised = g.inv()*form*g.inv()
        for i, j, k in combinations(range(5), 3):
            actual = sum(raised[b,c]*sp.LeviCivita(b,c,i,j,k)
                         for b,c in combinations(range(5), 2))
            if i == 0 and j == 1:
                expected = -f*int(k == a+2)
            elif i == 0:
                expected = f**2*sp.LeviCivita(a,j-2,k-2)
            elif i == 1:
                expected = -sp.LeviCivita(a,j-2,k-2)
            else:
                expected = 0
            assert sp.expand(actual-expected) == 0
    print("All 30 components of the three five-dimensional dual spinor "
          "forms agree, including at f=0.")


def harmonic_graph():
    coords = x,y,z = sp.symbols("x y z", real=True)
    q = sum(t*t for t in coords)
    rng = np.random.default_rng(5843)
    harmonics = [x, x*x+y*y-2*z*z, z*(2*z*z-3*x*x-3*y*y)]
    harmonics += [sp.re((x+sp.I*y)**d).expand() for d in (4,5)]
    for scalar in harmonics+[q]:
        degree = sp.Poly(scalar,*coords).total_degree()
        grad = sp.Matrix([sp.diff(scalar,t) for t in coords])
        curvature = sp.Matrix(3,3,lambda i,j: sum(
            sp.LeviCivita(i,j,k)*grad[k] for k in range(3)))
        oneform = curvature.T*sp.Matrix(coords)/(degree+1)
        derivative = sp.Matrix(3,3,lambda i,j:
                               sp.diff(oneform[j],coords[i])-sp.diff(oneform[i],coords[j]))
        assert sp.expand(oneform.dot(sp.Matrix(coords))) == 0
        residual = (derivative-curvature).applyfunc(sp.expand)
        if scalar == q:
            assert residual != sp.zeros(3)
            continue
        assert residual == sp.zeros(3)
        # Exact spherical averages of even monomials use the Dirichlet
        # moments of the squared Cartesian coordinates on the unit sphere.
        mean = 0
        for powers, coef in sp.Poly(scalar,*coords).terms():
            if all(n%2==0 for n in powers):
                moment = sp.prod(sp.rf(sp.Rational(1,2),n//2) for n in powers)
                mean += coef*moment/sp.rf(sp.Rational(3,2),sum(powers)//2)
        assert mean == 0
        points = rng.normal(size=(80,3))
        points /= np.linalg.norm(points,axis=1)[:,None]
        values = sp.lambdify(coords,scalar,"numpy")(*points.T)
        assert min(values)<0<max(values)
    print("Five homogeneous harmonic modes reconstruct their radial-gauge "
          "one-form and have exactly zero mean. The squared radius fails "
          "the same curl equation.")


def cylinder():
    # Derive the scalar row directly from the Cartesian Laplacian for a
    # nonconstant conformal metric, with no cylinder Laplacian helper.
    x,y,z = coord = sp.symbols("x y z", real=True)
    h,d = sp.symbols("h d", real=True)
    radius = sp.sqrt(x*x+y*y+z*z)
    harmonic = x*y/radius**2
    u = radius**h*harmonic
    phi = d*z
    w = u/sp.sqrt(radius)
    # e^(2 phi) Delta_{exp(2 phi) delta} w in three dimensions.
    eucl = sum(sp.diff(w,t,2) for t in coord)+d*sp.diff(w,z)
    actual = radius**sp.Rational(5,2)*eucl
    drift = d*radius**2*sp.diff(u,z) - d*z*u/2
    predicted = (h*h-6-sp.Rational(1,4))*u+drift
    for site in ((2,3,6),(1,-2,2)):
        assert sp.simplify((actual-predicted).subs(dict(zip(coord,site)))) == 0
    t = sp.symbols("t", real=True)
    varphi = -t+sp.exp(t/2)
    assert sp.simplify(varphi.diff(t,2)-sp.exp(t/2)/4)==0
    assert sp.simplify(varphi.diff(t,4)/varphi.diff(t,2))==sp.Rational(1,4)
    print("The Euclidean indicial shift and variable-metric drift in (135) "
          "agree with the Cartesian Laplacian at two sites for symbolic "
          "radial degree. Both convexification derivatives agree.")


def conformal_expansion():
    # Test (138) on a bent cut in the flat representative of Poincaré AdS,
    # using physical Christoffels and the second fundamental form.
    z = sp.symbols("z", positive=True)
    bx,by = sp.Rational(1,3),sp.Rational(-1,4)
    T = sp.Matrix([1,0,bx,by,0])/sp.sqrt(1-bx*bx-by*by)
    frame = sp.Matrix([[bx,by,0],[0,0,0],[1,0,0],[0,1,0],[0,0,1]])
    hess = sp.Matrix([[2,1,2],[1,-1,0],[2,0,3]])
    eta = sp.diag(-1,1,1,1,1)
    g = eta/z**2
    induced = frame.T*g*frame
    for direction in (-1,1):
        k = T+direction*sp.eye(5).col(1)
        assert (k.T*g*k)[0]==0 and (frame.T*g*k).is_zero_matrix
        # x^i labels the graph tau=h(x). Only the time embedding has
        # nonzero second derivatives. g=e^(2 omega) eta, omega=-log z.
        second = sp.zeros(3)
        for a in range(3):
            for b in range(3):
                acc = sp.eye(5).col(0)*hess[a,b]
                acc += sp.eye(5).col(1)*(frame.col(a).T*eta*frame.col(b))[0]/z
                second[a,b] = -(k.T*g*acc)[0]
        actual = sp.trace(induced.inv()*second)
        flat = sp.trace((frame.T*eta*frame).inv()*T[0]*hess)
        assert sp.simplify(actual-flat+3*direction/z)==0
        assert sp.sign(actual.subs(z,sp.Rational(1,100)))==-direction
    print("The null expansions on a bent spacelike tube cut, computed from "
          "the full physical second fundamental form, have the two strict "
          "signs and the conformal correction -3 k(z)/z.")


def electric_ring_row():
    # Linearize the full five-dimensional Hodge operator before contracting
    # Maxwell. k=g*sum(x_i)=1 and the sphere curvature is 1/3 (n=1,j=2).
    r, y, x, mass = sp.symbols("r y x mass", real=True)
    f0 = sp.zeros(5)
    f0[3,4], f0[4,3] = 3*mass, -3*mass
    scalar = (3*y*y-1)/2
    connection = -(1-y*y)*scalar.diff(y)
    background = sp.diag(sp.zeros(2),1,3/(1-y*y),3*(1-y*y))
    background[0,1] = background[1,0] = 1
    background[0,2] = background[2,0] = -r
    perturbation = sp.zeros(5)
    perturbation[0,4] = perturbation[4,0] = r*r*connection
    inv = background.inv()
    delta_inv = -inv*perturbation*inv
    assert sp.factor(background.det()) == -9 and sp.trace(inv*perturbation)==0
    delta_f = sp.zeros(5)
    delta_f[0,1] = -2*r*x*scalar
    delta_f[0,3] = -r*r*x*scalar.diff(y)
    delta_f -= delta_f.T
    raised = inv*delta_f*inv + delta_inv*f0*inv + inv*f0*delta_inv

    def delta_dual(i,j,k):
        return 3*sum(raised[a,b]*sp.LeviCivita(a,b,i,j,k)
                     for a,b in combinations(range(5),2))

    def maxwell_derivative(indices):
        result = 0
        for offset, coordinate in enumerate(indices):
            if coordinate not in (1,3):
                continue
            remaining = indices[:offset]+indices[offset+1:]
            result += (-1)**offset*delta_dual(*remaining).diff(r if coordinate==1 else y)
        return result

    # Evaluate d star F on (V, partial_line+r partial_r, partial_y, partial_phi).
    projected = maxwell_derivative((0,2,3,4))+r*maxwell_derivative((0,1,3,4))
    # The contraction i_V of the four-form has the opposite overall sign
    # to the three-form equation used in the text.
    common = 6*r*r*scalar
    assert sp.factor(projected/common-(x-mass)) == 0
    x1,x2 = sp.symbols("x1 x2", positive=True)
    scalars = (x1,x2,1/(x1*x2))
    total = sum(scalars)
    masses = tuple(t*(1-2*t/total) for t in scalars)
    for i in range(3):
        j,k = (i+1)%3, (i+2)%3
        # Direct wedge of the two other species at this order.
        kinetic = (scalars[i]-masses[i])/(2*scalars[i]**2)
        cs = -(scalars[j]*masses[k]+scalars[k]*masses[j])/2
        assert sp.factor(kinetic+cs) == 0
        assert sp.factor(kinetic-cs) != 0
    # Realize the round curvature used in this test with all charges distinct.
    p = (9-sp.sqrt(39))/42
    fractions = [p,2*p,1-3*p]
    assert all(0<i<1 for i in fractions)
    assert sp.simplify(1-4*sum(fractions[i]*fractions[j]
                               for i,j in combinations(range(3),2))) == sp.Rational(1,3)
    print("The spacetime Maxwell variation gives the cancellation (141) "
          "for each species, and the opposite Chern–Simons sign fails. "
          "The ring test admits three distinct positive horizon scalars.")


def characteristic_point():
    # Test the horizontal identity at a characteristic point of the reduced
    # equations, with f=r. The chosen one-form is a Beltrami field.
    x,y,z,t = sp.symbols("x y z t", real=True)
    coord = (x,y,z)
    beta = sp.Matrix([sp.sin(z), sp.cos(x)-sp.cos(z), sp.sin(x)])
    curl = sp.Matrix([beta[2].diff(y)-beta[1].diff(z),
                      beta[0].diff(z)-beta[2].diff(x),
                      beta[1].diff(x)-beta[0].diff(y)])
    assert (curl+beta).is_zero_matrix
    assert sp.trigsimp(beta.dot(curl)+beta.dot(beta))==0
    origin = dict.fromkeys(coord,0)
    assert beta.subs(origin).is_zero_matrix
    first = beta.jacobian(coord).subs(origin)
    assert first.rank()==2 and first==first.T
    ray = sp.Matrix(coord)
    leading = -sp.integrate(ray.dot(t*first*ray),(t,0,1))
    assert sp.expand(leading+x*z)==0
    assert sum(leading.diff(var,2) for var in coord)==0
    # Independent integration of the radial lift along one shrinking ray.
    import mpmath as mp
    with mp.workdps(50):
        for scale in (mp.mpf("0.001"),mp.mpf("0.00001")):
            x0,y0,z0 = scale,2*scale,3*scale
            w = -mp.quad(lambda v: x0*mp.sin(v*z0)
                         + y0*(mp.cos(v*x0)-mp.cos(v*z0))
                         + z0*mp.sin(v*x0), [0,1])
            assert abs(w/scale**2+3) < 4*scale
    print("The reduced Beltrami example has contact density -|B|^2 "
          "and horizontal Hessian of rank two at its characteristic point. "
          "Independent ray integrals recover the harmonic term -xz.")


def resonance_arithmetic():
    from fractions import Fraction
    from math import isqrt
    for a,b,unit,coeff in [(3,1,2,1),(3,2,5,2),(5,2,19,6)]:
        assert unit*unit-a*b*coeff*coeff==1
        U,W = 2*unit*unit-1, 2*unit*coeff
        jodd = nodd = 1
        for _ in range(5):
            jodd,nodd = U*jodd+a*W*nodd,b*W*jodd+U*nodd
            j,n = (jodd-1)//2,(nodd-1)//2
            assert 1<=n<j and Fraction(j*(j+1),n*(n+1))==Fraction(a,b)
    # The square-ratio finite test is checked against a direct triangular
    # number search up to a bound following from h+k <= 1+(a^2-b^2).
    from math import gcd
    tested = 0
    prime_powers = 0
    for a in range(2,101):
        for b in range(1,a):
            if gcd(a,b)!=1:
                continue
            tested += 1
            diff = a*a-b*b
            via_pairs = set()
            for h in range(1,isqrt(diff)+1):
                k, rem = divmod(diff,h)
                if rem:
                    continue
                nodd, nx = divmod(h+k,2*a)
                jodd, jx = divmod(k-h,2*b)
                if nx==jx==0 and nodd%2 and jodd%2 and jodd>nodd>=3:
                    via_pairs.add(((nodd-1)//2,(jodd-1)//2))
            direct = set()
            for n in range(1,(1+diff)//(2*a)+1):
                m, rem = divmod(a*a*n*(n+1),b*b)
                odd = isqrt(4*m+1)
                if not rem and odd*odd==4*m+1:
                    direct.add((n,(odd-1)//2))
            assert direct == via_pairs
            if len(sp.factorint(a)) == 1:
                prime_powers += 1
                assert not direct
            if (a,b)==(2,1):
                assert not direct
            if (a,b)==(6,1):
                assert (1,8) in direct
    s = (10+4*sp.sqrt(7))/3
    assert sp.simplify((s+2)**2/(s*(s-4)))==4
    print("Five exact unit iterates at three nonsquare ratios and the finite "
          f"square-ratio criterion for {tested} reduced pairs 1<=b<a<=100 "
          f"agree with direct triangular-number tests. All {prime_powers} "
          "pairs with prime-power numerator of the square root fail; "
          "36 has the resonance (n,j)=(1,8).")

    # The common scale in the five-dimensional attractor cancels in T^2/L.
    p1,p2 = sp.symbols("p1 p2", real=True)
    p3 = -1-p1-p2
    flux = (p1,p2,p3)
    scalars = tuple(p*(1+2*p) for p in flux)
    total = sum(scalars)
    discriminant = total**2-4*sum(x*y for x,y in combinations(scalars,2))
    theta = sum(p*p for p in flux)-2*sum(p*q for p,q in combinations(flux,2))
    pi = sp.prod(-1-2*p for p in flux)
    assert sp.expand(total-theta)==0 and sp.expand(discriminant-pi)==0
    assert sp.factor((total**2/discriminant).subs({p1:2,p2:2}))==sp.Rational(169,9)
    # Compute independently using integer attractor ratios without the flux polynomials.
    normalized = (Fraction(2,1),Fraction(2,1),Fraction(9,1))
    numerator = sum(normalized)**2
    denominator = numerator-4*sum(x*y for x,y in combinations(normalized,2))
    assert numerator/denominator==Fraction(13**2,3**2)
    print("In the rotating-string flux convention T^2/L=Theta^2/Pi. "
          "At p=(2,2,-5) the independent scalar ratio 2:2:9 gives 169/9.")


def gauged_soliton():
    # Compute the induced V-flat and its contact volume from the published
    # spacetime time potential before imposing y=x. P>0 in this chart.
    x,y,g = sp.symbols("x y g",positive=True)
    a0,a1,a2 = sp.symbols("a0 a1 a2",positive=True)
    P = y**3+a2*y**2+a1*y+a0
    f = (y-x)/P**sp.Rational(1,3)
    time_phi = 2*(a0*(1-x*x+x*y)+a1*y+y*y*(y+a2))/(g*(y-x)**2)
    time_psi = 2*y*(a0+a1*x+a2*x*y+x*y*y)/(g*(y-x)**2)
    coeff = [sp.factor(-f*f*v).subs(y,x) for v in (time_phi,time_psi)]
    assert sp.simplify(coeff[1]-x*coeff[0])==0
    volume = coeff[0]*coeff[1].diff(x)-coeff[1]*coeff[0].diff(x)
    assert sp.simplify(volume-4*P.subs(y,x)**sp.Rational(2,3)/g**2)==0
    assert sp.simplify((f.diff(y)*P**sp.Rational(1,3)).subs(y,x))==1
    print("The gauged soliton gives a simple zero and contact density "
          "4 P(x)^(2/3)/g^2 directly from its time potential.")


if __name__ == "__main__":
    hodge_five()
    harmonic_graph()
    cylinder()
    conformal_expansion()
    electric_ring_row()
    characteristic_point()
    resonance_arithmetic()
    gauged_soliton()
