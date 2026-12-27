"""Exact algebra for the SU(2) exterior and the minimal Calabi corollary."""
import sympy as s

def zero(expr):
    assert s.factor(expr) == 0, expr

def pair(values):
    return sum(values[i] * values[(i + 1) % 3] for i in range(3))

def verify_stu():
    x, b = s.symbols("x b", real=True)
    h = s.symbols("h1:4", positive=True)
    v = s.Symbol("v", positive=True)
    p = s.symbols("p1:4")
    u = s.symbols("u1:4")
    w = s.Symbol("w")
    k = s.symbols("k1:4")
    n = s.Symbol("n")

    state = s.Matrix([v, *p, *u, w])
    rhs = s.Matrix([
        2*(1-v-sum(p)),
        *[-p[i]-2*(sum(u)-u[i]) for i in range(3)],
        *[u[i]+(-p[(i+1)%3]*p[(i+2)%3]+2*w+k[i])/v for i in range(3)],
        2*w+sum(ui*pi for ui, pi in zip(u,p))+2*pair(u)
    ])
    v0 = 1+4*sum(h)
    p0 = [-2*(sum(h)-hi) for hi in h]
    w0 = pair(h)
    k0 = [-v0*h[i]+p0[(i+1)%3]*p0[(i+2)%3]-2*w0 for i in range(3)]
    constants = dict(zip(k,k0))
    equilibrium = {**constants, **dict(zip(state,[v0,*p0,*h,w0]))}
    model = s.Matrix([v0+4*b*x, *[pi-2*b*x for pi in p0],
                      *[hi+b*x for hi in h], w0+2*b*sum(h)*x+2*b**2*x**2])
    known = {**constants, **dict(zip(state,model))}
    for residual in rhs.subs(known)-x*model.diff(x):
        zero(residual)
    jacobian = rhs.jacobian(state).subs(equilibrium).applyfunc(s.factor)
    t = v0*n**2
    product = s.prod(1+4*hi for hi in h)
    cubic = t*(t-v0-2)**2-4*product
    zero(jacobian.charpoly(n).as_expr()-(n**2-1)*cubic/v0**3)
    zero(cubic.subs(n,1)+64*(pair(h)+4*s.prod(h)))
    slope = model.diff(x).subs({x:0,b:1})
    for residual in jacobian*slope-slope:
        zero(residual)
    off = [s.sqrt(1+4*hi) for hi in h]
    asc = s.Matrix([[0,off[2],off[1]], [off[2],0,off[0]], [off[1],off[0],0]])
    y = s.Symbol('y')
    zero(asc.charpoly(y).as_expr()-(y**3-(v0+2)*y-2*s.prod(off)))
    zero((asc**2).charpoly(y).as_expr()-(y*(y-v0-2)**2-4*product))
    # Independent reduction of the Maxwell source from the scalar-Laplacian form.
    pj, pk, dj, dk = s.symbols('pj pk dj dk')
    phij, phik = -(dj+pj/x)/2, -(dk+pk/x)/2
    thetaj, thetak = (dj-pj/x)/2, (dk-pk/x)/2
    zero(2*x*(phij*phik-thetaj*thetak)-(dj*pk+dk*pj))
    # The speed normal to the group orbits is dx/ds=sqrt(x*v).
    # With U_i=p_i, the bracket in GR's integrated Maxwell equation,
    # multiplied by six, is x^2 v H_i' - 2w + p_j p_k.
    ax, prime_h, omega3 = s.symbols("a_prime H_prime omega3")
    a = s.sqrt(x)
    dx_ds = 2*a*ax
    gr_bracket = a**3*ax*dx_ds*prime_h/3 - x*omega3/3 + pj*pk/6
    zero(6*gr_bracket-(x**2*4*ax**2*prime_h-2*x*omega3+pj*pk))
    print("STU radial family, Maxwell signs, Jacobian, eigendirection and spectral factor: exact.")

def verify_kahler():
    # Cross products in an oriented unit Lie-algebra frame. A rotation and
    # rescaling put a complex null z into u=e1, v=e2 at the point checked.
    a1,a2,a3 = s.symbols("a1 a2 a3")
    normal = s.Matrix([a1,a2,a3])
    u, v, axis = s.eye(3).columnspace()
    du, dv = -normal.cross(v), normal.cross(u)
    area_prime = du.cross(v)+u.cross(dv)
    axis_prime = area_prime-axis*axis.dot(area_prime)
    assert axis_prime == normal-normal.dot(axis)*axis
    assert 2*(u.dot(du)+v.dot(dv)) == 4*normal.dot(u.cross(v))
    m, j = s.symbols("m j")
    q = m*normal
    qp = j*axis
    assert qp.cross(axis)+q.cross(axis_prime) == -normal.dot(axis)*q.cross(axis)
    print("Kähler-plane and fixed-axis vector identities: exact.")

def verify_calabi():
    n, u0, b, r, eps = s.symbols('n u0 b r eps', positive=True)
    def D(w):
        return r*w.diff(r)
    def residual(w):
        z1, z2 = D(w), D(D(w))
        z4 = D(D(z2))
        return (w**2*(12+4*w+9*(z4-z2)) - 4*z1**2*(z1-3)
                + 12*w*(z1-w-2)*z2 - 4*u0**2*(3+u0))
    zero(residual(u0+b*r))
    test = u0+eps*r**n
    zero(residual(test).diff(eps).subs(eps,0)/r**n
         -3*u0*(n**2-1)*(3*u0*n**2-4*(u0+2)))
    f = s.Function('f')(r)
    zero(r**2*(r*(r*f).diff(r,2)).diff(r,2)-(D(D(D(D(f))))-D(D(f))))
    print("Minimal Calabi radial equation and indicial roots: exact.")

def verify_separated_axes():
    rho, axis_scale, F = s.symbols("rho axis_scale F", positive=True)
    x = rho/axis_scale
    c_sq = F/(rho*axis_scale**2)
    v = F/(axis_scale*rho**2)
    zero(c_sq-x*v)
    # The Calabi radial metric coefficient is rho/F before changing to x.
    zero((rho/F) / x.diff(rho)**2 - 1/(x*v))
    eta, A, B = s.symbols("eta A B")
    axes = [(A+B*eta).subs(eta,i) for i in (-1,1)]
    assert s.solve(axes,[A,B]) == {A:0,B:0}
    print("Enhanced separated base normalization and both regular-axis conditions: exact.")


def verify_continuation():
    x,h = s.symbols("x h", positive=True)
    # A stationary metric in a spatial orthonormal base coframe, rotating
    # the time shift to the first axis. Test the inverse on all spatial axes.
    shift = s.symbols("shift", real=True)
    metric = s.diag(-h**2, 1/h, 1/h, 1/h, 1/h)
    coframe = s.eye(5)
    coframe[0,1] = shift
    metric = coframe.T*metric*coframe
    assert (metric.inv()[1:,1:]-h*s.eye(4)).applyfunc(s.factor) == s.zeros(4)

    # Equal charges in (21). In the negative-scale branch use z=b*x;
    # in the zero-scale branch compute the full spacetime 4-form norm.
    z = s.symbols("z")
    w = 3*h**2 + 6*h*z + 2*z**2
    zero(w.subs(z, -h) + h**2)
    f = x/h
    omega = 3*h**2/x
    v = 1 + 12*h
    orbit = -f**2*omega**2 + x*v/f
    zero(orbit-h*(1+3*h))
    zero(f*omega-4*h+h)
    metric = s.Matrix([
        [-f**2, 0, 0, 0, -f**2*omega],
        [0, 1/(f*x*v), 0, 0, 0],
        [0, 0, x/f, 0, 0],
        [0, 0, 0, x/f, 0],
        [-f**2*omega, 0, 0, 0, orbit],
    ])
    zero(metric.det()+h**2)
    zero(4*metric.inv()[:4,:4].det() + 4*(1+3*h)/h)

    # Derivative for the rotating Calabi model f=rho/prod(C_i+D_i rho)^(1/3).
    constants = s.symbols("C1:4", positive=True)
    slopes = s.symbols("d1:4", positive=True)
    fs = x / s.prod(c+d*x for c,d in zip(constants,slopes))**s.Rational(1,3)
    zero(x*fs.diff(x)/fs - sum(c/(c+d*x) for c,d in zip(constants,slopes))/3)
    print("Stationary quotient inverse, end tests and positive-scale rotating lapse: exact.")


if __name__ == "__main__":
    verify_stu()
    verify_kahler()
    verify_calabi()
    verify_separated_axes()
    verify_continuation()
