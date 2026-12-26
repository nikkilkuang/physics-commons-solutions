"""Exact checks for the AdS static Weyl maximum principle in Section 20."""

from itertools import combinations

import sympy as s


def zero(expr):
    assert s.factor(s.cancel(expr)) == 0, expr


def check_meridional_identities():
    # Contract the static Hessian equations in a free orthonormal two-frame.
    p, q = (s.Matrix(s.symbols(k + "1:3")) for k in ("p", "q"))
    lam, b1, b2 = s.symbols("Lambda b1 b2")
    b_sq = b1**2 + b2**2
    B = s.Matrix([[b1, b2], [b2, -b1]])
    K = -p.dot(q)
    e = lam / 3 - K
    L, S = p + q, q - p
    MatA = (K-lam)*s.eye(2)/2 + B
    MatC = (K-lam)*s.eye(2)/2 - B
    dp, dq = MatA-p*p.T, MatC-q*q.T
    de = dp*q + dq*p
    divL = s.trace(dp + dq)
    divB = (-MatA*p + MatC*q + (2*K-lam)*(p-q))/2
    lap_e = divB.dot(S) + s.trace(B*(dq-dp)) - 3*(de.dot(L)+e*divL)/2
    zero(lap_e+3*de.dot(L)-4*lam*e+3*e**2+4*b_sq)
    # Laplacian of W^(3/2) e, then divide by W^(3/2).
    div_weight = 3*divL/2 + 9*L.dot(L)/4
    zero(lap_e+3*de.dot(L)+e*div_weight-3*e*S.dot(S)/4+4*b_sq)
    # Curvature density of e^(2/3) h. Clear denominators before expansion.
    zero(3*e**2*K - e*lap_e + de.dot(de)
         - (4*b_sq/3-3*e**2)*(lam + 3*L.dot(L)/4))
    zero(lam+3*L.dot(L)/4-3*e-3*S.dot(S)/4)
    x, sn = s.symbols("x Ssq", nonzero=True)
    lapF = (s.Rational(3,4)-x**2)*sn-4*e*x**2
    curvature = (4*x**2/9-1)*(3*e+3*sn/4)
    zero(2*curvature+(3/(4*x**2)-s.Rational(1,3))*lapF
         -(s.Rational(9,4)-x**2)*((1/(4*x**2)-1)*sn-4*e))
    print("PASS two-dimensional ratio equation from the Codazzi and Gauss equations")
    print("PASS weighted minimum equation and signed conformal curvature from free static two-frame jets")


def check_anisotropic_einstein_metric():
    # A genuine simple-spectrum test of (78a) in its supercritical region.
    # In proper distance l, the three scale factors are r F^(p_i/2),
    # F=1+r^(-3). Write u=sqrt(F) to keep all log derivatives rational.
    u = s.symbols("u", positive=True)

    def proper_derivative(value):
        return s.factor(3*(1-u*u)*value.diff(u)/2)

    def radial_section(value):
        return proper_derivative(value) + value**2

    exponents = [s.Rational(i, 7) for i in (-2, 3, 6)]
    logs = [u + 3*p*(1-u*u)/(2*u) for p in exponents]
    n, m, p = logs
    zero(sum(radial_section(w) for w in logs)-3)
    for w in logs:
        zero(proper_derivative(w) + w*sum(logs)-3)
    e = s.factor(radial_section(m)-1)
    b = s.factor((radial_section(n)-radial_section(p))/2)
    ratio = s.factor(b/e)
    dlog = s.factor(proper_derivative(ratio)/ratio)
    weighted = 3*(p+n)/2 + proper_derivative(e)/e
    lhs = proper_derivative(dlog) + m*dlog + 3*weighted*dlog/(2*ratio**2)
    rhs = (s.Rational(9, 4)-ratio**2)*((1/(4*ratio**2)-1)*(p-n)**2-4*e)
    zero(lhs-rhs)
    point = s.Rational(11, 10)
    sample = (e.subs(u, point), abs(ratio.subs(u, point)), rhs.subs(u, point))
    assert sample == (s.Rational(6, 605), s.Rational(129, 8), s.Rational(5592483, 147920))
    print("Exact supercritical static Einstein metric, e, ratio and elliptic source:", *sample)


def check_collar_equations():
    r, y = s.symbols("rho theta", positive=True)
    A, F, f = [s.Function(name)(r, y) for name in ("A", "F", "f")]
    k = s.diag(1, A**2)
    def gradprod(u, v):
        return s.diff(u, r)*s.diff(v, r) + s.diff(u, y)*s.diff(v, y)/k[1, 1]
    def lap(u):
        return (s.diff(A*s.diff(u, r), r) + s.diff(s.diff(u, y)/A, y))/A
    e, W = r**3*f, F/r**2
    physical = r**2*(lap(e) + 3*gradprod(s.log(W), e)) + 12*e
    compact = lap(f)+3*gradprod(s.log(F), f) + (3*s.diff(A,r)/A+9*s.diff(F,r)/F)*f/r
    zero(physical-r**5*compact)
    # At order four, compare the tensor gamma to hyperbolic space using
    # (64). Normal and tangential radial indicial coefficients are independent.
    c1, c2, c3 = s.symbols("c1 c2 c3")
    trace = c1+c2+c3
    normal = 4*(4-2)*trace
    tang = [4*(4-3)*c-4*trace for c in (c1,c2,c3)]
    assert s.solve([normal]+tang, (c1,c2,c3)) == {c1:0, c2:0, c3:0}
    # Differentiate the three-dimensional spatial metric via its connections.
    from check_static_curvature import connection, ricci
    phi = s.symbols("phi", real=True)
    C = s.Function("C")(r,y)
    n = s.Function("n")(r,y)
    coords = (r,y,phi)
    spatial = s.diag(1,A**2,C**2*s.sin(y)**2)/r**2
    ch = connection(coords, spatial)
    N = n/r
    def einf(i, j):
        hess = s.diff(N, coords[i], coords[j])-sum(ch[t][i][j]*s.diff(N, coords[t]) for t in range(3))
        return hess/N-spatial[i,j]
    E00 = r**2*einf(0,0)
    E01 = r**2*einf(0,1)/A
    op = lambda v: (r**2*s.diff(v,r,2)-r*s.diff(v,r))/v
    zero(E00-op(n))
    zero(E01-r**2*(s.diff(n,r,y)-s.diff(A,r)*s.diff(n,y)/A)/(A*n))
    h = spatial[:2,:2]
    kh = s.trace(h.inv()*ricci(coords[:2], connection(coords[:2], h)))/2
    zero(-1-kh-op(A))
    n3, a3, n5, a5 = [s.Function(key)(y) for key in ("n3","a3","n5","a5")]
    ns = 1+r**2/4+n3*r**3+n5*r**5
    As = 1-r**2/4+a3*r**3+a5*r**5
    for V, q in ((ns,n3),(As,a3)):
        assert s.series(op(V),r,0,5).removeO().expand() == 3*q*r**3
    cross = E01.subs({n:ns, A:As}).doit()
    assert s.simplify(s.series(cross,r,0,5).removeO()-3*s.diff(n3,y)*r**4) == 0
    # First correction in either simple meridional eigenvalue is zero
    # even when the O(rho) off-diagonal entry of E/rho^3 is present.
    u, v, z, b = s.symbols("u v z b")
    M = s.Matrix([[u, r*b], [r*b, v]])
    zero(s.diff((M-z*s.eye(2)).det(),r).subs(r,0))
    print("PASS compact pole-lift equation, geodesic order four and nonzero mixed electric term at order four")


def check_distorted_equator():
    # Direct order-five Einstein recursion for the nonround stress in Sec. 19.
    # At the symmetry equator all first latitude derivatives vanish.
    r = s.symbols("rho")
    n5, a5, c5 = s.symbols("n5 a5 c5")
    n = 1+r**2/4-5*r**3/4+n5*r**5
    A = 1-r**2/4+7*r**3/16+a5*r**5
    C = 1-r**2/4+13*r**3/16+c5*r**5
    n_yy = 3*r**3/2
    P_yy = -C-9*r**3/8  # P here is C sin(theta).
    metric = [n**2, A**2, C**2]
    trace = s.series(sum(z.diff(r)/z for z in metric),r,0,5).removeO()
    ricci = [-n*n_yy/A**2, -n_yy/n-P_yy/C, -C*P_yy/A**2]
    equations = []
    for z, Ric in zip(metric,ricci):
        eq = z.diff(r,2)-2*z.diff(r)/r-trace*z/r-2*Ric+trace*z.diff(r)/2-z.diff(r)**2/z
        equations.append(s.series(eq,r,0,4).removeO())
    coeffs = s.solve(equations,(n5,a5,c5))
    assert coeffs == {n5:-s.Rational(2,5),a5:s.Rational(13,160),c5:s.Rational(31,160)}
    def D(v):
        return (r**2*v.diff(r,2)-r*v.diff(r))/v
    ratio = (-1-D(n)/D(A)).subs(coeffs)
    rr = 2*s.series(ratio,r,0,3).removeO().expand().coeff(r,2)
    x = s.symbols("cos_theta")
    # At the equator d^2/dtheta^2 equals d^2/dx^2 on a function of x.
    yy = ((13-9*x**2)/(7-3*x**2)).diff(x,2).subs(x,0)
    zero(rr-s.Rational(48,49))
    zero(rr+yy)
    print("PASS independent order-five distorted collar: Weyl ratio 13/7 has inward second derivative 48/49")


def check_ratio_and_conformal_connection():
    t, e, lam = s.symbols("t e Lambda")
    eig = [-t*e, -e, (t+1)*e]
    gaps = [eig[1]-eig[0], eig[2]-eig[0], eig[2]-eig[1]]
    A, B, C = t**2-1, 2*t+1, t*(t+2)
    zero(A+B-C)
    X, Z, dt = s.symbols("X Z grad_t")
    Y = (A*X+B*Z+dt)/C
    g12,g13,g23=gaps
    zero((g12*X+g13*Z)-t*(-g12*X+g23*Y)+e*dt)
    def algebra(k):
        return 2*lam*eig[k]-6*eig[k]**2+2*sum(v**2 for v in eig)
    dl1 = algebra(0)-2*g12*X**2-2*g13*Z**2
    dl2 = algebra(1)+2*g12*X**2-2*g23*Y**2
    rhs = 2*e*(t-1)*(t+2)*B+2*A*B*(X-Z)**2/C
    zero(-(dl1-t*dl2)/e+(4*(A*X+B*Z)+2*dt)*dt/C-rhs)
    # Direct calculation with orthogonal complex structures, no Weyl PDE.
    basis = list(s.eye(4).columnspace())
    def quat(k, i, j):
        J = s.zeros(4)
        for col, vec in [(0,basis[k]),(k,-basis[0]),(i,basis[j]),(j,-basis[i])]:
            J[:, col] = vec
        return J
    Js=[quat(1,2,3),quat(2,3,1),quat(3,1,2)]
    u = s.Matrix(s.symbols("f0:4"))
    for Ji,Jj in combinations(Js,2):
        a = []
        for v in basis:
            D = v*u.T-u*v.T
            a.append(s.trace(Jj.T*(D*Ji-Ji*D))/4)
        assert -Ji*Jj*s.Matrix(a) == u
    # The first-order drift in compact coordinates has an exact zero pole.
    zero(-2+2*3-4*(A+B)/C)
    print("PASS three eigenvalue equations, quaternion connection transformation for all pairs and exact drift cancellation")


def check_rotating_sign():
    r,c,a,m,lam=s.symbols("r c a mass lambda")
    sigma=r**2+a**2*c**2
    radial=(r**2+a**2)*(1-lam*r**2)-2*m*r
    polar=(1-c**2)*(1+lam*a**2*c**2)
    Kh=-sum(Q*s.diff(s.log(sigma),v,2)+s.diff(Q,v)*s.diff(s.log(sigma),v)/2
            for Q,v in ((radial,r),(polar,c)))/(2*sigma)
    zero(lam-Kh-m*r*(r**2-3*a**2*c**2)/sigma**3)
    vals={r:1, a:s.Rational(3,4), m:s.Rational(25,16), lam:-1}
    zero(radial.subs(vals))
    zero(s.diff(radial,r).subs(vals)-4)
    zero((lam-Kh).subs(vals).subs(c,0)-s.Rational(25,16))
    zero((lam-Kh).subs(vals).subs(c,1)+s.Rational(176,625))
    print("PASS regular Kerr-AdS obstruction: e at the horizon pole is -176/625 and e at the equator is 25/16")


def check_schwarzschild_and_nonround_data():
    R, M, r, theta = s.symbols("R M rho theta", positive=True)
    F = 1+R**2-2*M/R
    from check_static_curvature import connection, ricci
    h = s.diag(1/F,R**2)
    Kh = s.trace(h.inv()*ricci((R,theta),connection((R,theta),h)))/2
    zero(-1-Kh-M/R**3)
    # Conformal curvature of e^(2/3) h vanishes at every radius.
    flat = M**s.Rational(2,3)*h/R**2
    assert ricci((R,theta),connection((R,theta),flat)) == s.zeros(2)
    # Locally admissible, regular-at-both-poles anisotropic data from Sec. 19.
    x, eps, m = s.symbols("x epsilon mass")
    energy = 4*m/3+eps*(3*x**2-1)/2
    meridian = 2*m/3+eps*(1+3*x**2)/8
    azimuth = energy-meridian
    zero(-(1-x**2)*s.diff(meridian,x)+x*(meridian-azimuth))
    assert s.factor(meridian-azimuth) == -3*eps*(x-1)*(x+1)/4
    print("PASS exact Kottler compactification and Ward constraints with freely varying boundary anisotropy")


if __name__ == "__main__":
    check_meridional_identities()
    check_anisotropic_einstein_metric()
    check_collar_equations()
    check_distorted_equator()
    check_ratio_and_conformal_connection()
    check_rotating_sign()
    check_schwarzschild_and_nonround_data()
