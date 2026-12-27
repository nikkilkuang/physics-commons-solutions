"""Dirichlet normalization and the nonlinear estimate for all angular modes."""

from fractions import Fraction

import numpy as np
import sympy as sp
from numpy.polynomial.legendre import leggauss


def dirichlet_and_contact():
    x1, y1, x2, y2 = z = sp.symbols("x1 y1 x2 y2", real=True)
    radius = sum(x*x for x in z)
    contact = sp.Matrix([-y1, x1, -y2, x2])
    structure = sp.diag(*([sp.Matrix([[0, -1], [1, 0]])]*2))

    def dc(p):
        return -structure.T*sp.Matrix([p.diff(x) for x in z])

    def exterior_derivative(alpha):
        derivative = alpha.jacobian(z)
        return derivative.T-derivative

    def square(two_form):
        return 2*(two_form[0, 1]*two_form[2, 3]
                  -two_form[0, 2]*two_form[1, 3]+two_form[0, 3]*two_form[1, 2])

    factor = 1+x1+x2*y1
    potential = (radius-1)*factor
    assert (dc(potential)-2*factor*contact-(radius-1)*dc(factor)).applyfunc(sp.expand).is_zero_matrix
    form = exterior_derivative(dc(potential))
    assert sp.expand(form[0, 1]+form[2, 3]-sum(potential.diff(x, 2) for x in z)) == 0
    assert square(exterior_derivative(contact)) == 8
    primitive = sp.Matrix([-y1, x1, y2, -x2])/2
    anti_self_dual = exterior_derivative(primitive)
    assert anti_self_dual[0, 1]+anti_self_dual[2, 3] == 0
    assert square(anti_self_dual) == -2
    # Independent integrals on the boundary, using s=|z1|^2, polar angles.
    # The outward orientation is ds dphi1 dphi2 for this choice of parameter.
    # eta wedge d eta and primitive wedge d primitive have scalar densities 1,-1/4.
    s = sp.symbols("s", real=True)
    for coeff, expected in [((s, 1-s), 1), ((s/2, -(1-s)/2), -sp.Rational(1, 4))]:
        v, w = coeff
        assert sp.simplify(w*v.diff(s)-v*w.diff(s)) == expected
        assert sp.integrate(w*v.diff(s)-v*w.diff(s),(s,0,1)) == expected
    x, k = sp.symbols("x k", positive=True)
    S = 1+4*x
    p = k*sp.log(4*x/S)/6
    assert sp.simplify(S*x*sp.diff(p, x)-k/6) == 0
    assert sp.limit(p,x,sp.oo) == 0
    w = 1/S
    bw = S*x*w.diff(x)
    assert sp.simplify(bw.diff(x)+4/S**2) == 0
    assert sp.simplify(bw/x+4/S) == 0
    print("Euclidean Dirichlet trace and boundary contact primitive verified;"
          " helicities 4*pi^2 and -pi^2. KLR magnetic potential and the two eigenvalues of dd^c(1/S) exact.")


def angular_calculation(spins, charge, m1, m2):
    """Use coordinate exterior derivatives for the left sides of the integral identities."""
    t, u = sp.symbols("t u", real=True)
    a, b = map(sp.Rational, spins)
    q, p = (a*m1+b*m2)/2, (b*m2-a*m1)/2
    x = sp.exp(t)/4
    S = 1+sp.exp(t)
    G = (1-u*u)*(a+b+(a-b)*u)/2
    c = (1-G.diff(u,2)-2*sp.Rational(charge))/3
    weight = (1-u)**sp.Rational(abs(m1),2)*(1+u)**sp.Rational(abs(m2),2)
    profile = (1-t*t)**5*weight*(1+t*u/5+sp.I*(u*u-t/3)/4)
    deriv = [lambda f: sp.diff(f,t), lambda f: sp.I*q*f,
             lambda f: sp.diff(f,u), lambda f: sp.I*p*f]

    # Real coordinate coframe is dt, dpsi, deta, dvarphi.
    dc = [-sp.I*q*profile/S, S*profile.diff(t),
          -sp.I*(p-u*q)*profile/G, u*S*profile.diff(t)+G*profile.diff(u)]
    hess = sp.Matrix(4,4,lambda i,j: deriv[i](dc[j])-deriv[j](dc[i]))
    # The columns are the orthonormal vectors of h0/x.
    frame = sp.diag(sp.sqrt(S),1/sp.sqrt(S),sp.sqrt(G),1/sp.sqrt(G))
    frame[1,3] = -u/sp.sqrt(G)
    two_form = frame.T*hess*frame
    pairs = [(i,j) for i in range(4) for j in range(i+1,4)]

    def horizontal(f):
        return -(G*f.diff(u)).diff(u)+(p-u*q)**2*f/G

    pv = -(S*profile.diff(t)).diff(t)+q*q*profile/S
    lv = horizontal(profile)
    expr = ([two_form[i,j] for i,j in pairs]+
            [profile,profile.diff(t),profile.diff(u),profile.diff(t,u),pv,lv,G,c])
    values = sp.lambdify((t,u),expr,"numpy",cse=True)
    return values, float(q), float(p), min(float(c.subs(u,y)) for y in [-1,1])


def integrated(values, q, p, count):
    nodes, weights = leggauss(count)
    T,U = np.meshgrid(nodes,nodes,indexing="ij")
    vals = values(T,U)
    forms = vals[:6]
    v, vt, vu, vtu, pv, lv, G, c = vals[6:]
    S = 1+np.exp(T)
    x = np.exp(T)/4
    square = lambda w: abs(w)**2
    def total(density):
        return float(np.sum(weights[:,None]*weights[None,:]*density))
    horizontal = G*square(vu)+(p-U*q)**2/G*square(v)
    horizontal_t = G*square(vtu)+(p-U*q)**2/G*square(vt)
    radial = S*square(vt)+q*q*square(v)/S
    weighted_hessian = total(sum(square(vv) for vv in forms)/S)
    trace = forms[0]+forms[-1]
    assert total(square(trace-(-pv+S*vt-lv))) < 1e-22
    direct = total(square(trace)+2*((-2*x-(1-c)/2)*radial-2*x*horizontal))
    coercive = total(square(pv)+square(lv)-q*q*square(v)
                     +2*(S*horizontal_t+q*q*horizontal/S)+c*radial)
    hessian_identity = total((square(pv)+square(lv))/S+S*square(vt)
                             +2*horizontal_t+2*q*q*horizontal/S**2
                             -2*q*q*(S-1)*square(v)/S**2)
    assert abs(direct-coercive) <= 1e-10*coercive
    assert abs(weighted_hessian-hessian_identity) <= 1e-10*weighted_hessian
    return np.array([coercive,weighted_hessian,total(horizontal+radial)])


def radial_spectrum():
    y, q = sp.symbols("y q", positive=True)
    S = 1+y
    def P(v):
        return -y*sp.diff(S*y*sp.diff(v,y),y)+q*q*v/S
    edge = 1/S
    log_state = (q-1)*sp.log(y)-q*sp.log(S)
    assert sp.simplify(P(edge)/edge-(1+(q*q-1)/S)) == 0
    slope = sp.factor(y*sp.diff(log_state,y))
    assert sp.simplify(-y*sp.diff(S*slope,y)-S*slope**2+q*q/S-(2*q-1)) == 0
    a, b, u, n, m = sp.symbols("a b u n m", real=True)
    A = (a+b+(a-b)*u)/2
    G = (1-u*u)*A
    opposite = (a*n*(1+u)+b*m*(1-u))/2
    assert sp.simplify(opposite-A-(a*(n-1)*(1+u)+b*(m-1)*(1-u))/2) == 0
    assert sp.simplify(A**2/G-A/(1-u*u)) == 0
    # Smooth single-axis ground state at equal spins.
    L = lambda z: -(a*(1-u*u)*z.diff(u)).diff(u)+(a/2)**2*(1+u)**2*z/(a*(1-u*u))
    Y = sp.sqrt(1-u)
    assert sp.simplify(L(Y)-a*Y/2) == 0
    print("Positive radial supersolution and the |q|>1 eigenfunction verified;"
          " the opposite-weight angular gap and the saturating Hopf harmonic agree.")


def long_collar_test():
    u = sp.symbols("u", real=True)
    bump = (1-u*u)**5
    profile = sp.lambdify(u,[bump,bump.diff(u),bump.diff(u,2)],"numpy")
    nodes, weights = leggauss(44)
    v, first, second = profile(nodes)
    c = .49
    q = angular = .025
    results = []
    for length in [40,400,4000,40000]:
        t = length*(nodes-3)/2
        s1 = np.exp(t)
        S = 1+s1
        vt = (2/length)*first
        vtt = (2/length)**2*second
        pv = -S*vtt-s1*vt+q*q*v/S
        kinetic = S*vt**2+q*q*v**2/S
        energy = pv**2+(angular**2-q*q)*v**2+(2*angular+c)*kinetic
        ratio = np.dot(weights,kinetic+angular*v**2)/np.dot(weights,energy)
        pv0 = -S*vtt-s1*vt
        ratio0 = np.dot(weights,pv0**2/S+S*vt**2)/np.dot(weights,pv0**2+c*S*vt**2)
        results.append((ratio0,ratio))
    limits = np.array([100/49,13120/173])
    assert np.all(np.diff(results,axis=0)>0)
    assert np.all(np.array(results[-1])<limits)
    assert np.max(1-np.array(results[-1])/limits)<5e-5
    print("Adversarial long inner collar at length 40000: metric and magnetic "
          "energy ratios", *(f"{v:.10g}" for v in results[-1]),
          "approach 100/49 and 13120/173.")


def charged_checks():
    cases = [(("301/1000","299/1000"),"-3/20",2,-2),
             (("5/17","8/17"),"0",2,0),
             (("1/20","1/20"),"-37/200",1,0)]
    for spins,charge,m1,m2 in cases:
        values,q,p,cmin = angular_calculation(spins,charge,m1,m2)
        first = integrated(values,q,p,30)
        final = integrated(values,q,p,50)
        assert np.allclose(first,final,rtol=2e-12,atol=5e-14)
        a,b = (float(Fraction(s)) for s in spins)
        gap = min(a,b)/2
        kh = max(1,1/cmin)
        kb = (1+gap)/(gap*(gap**2+2*gap+cmin))
        Q, hessian, energy = final
        assert hessian <= kh*Q and energy <= kb*Q
        print(f"m=({m1},{m2}), q={q:.8g}: Q={Q:.11g}, "
              f"weighted Hessian/Q={hessian/Q:.9g}, gradient/Q={energy/Q:.9g}")
    gap,cmin = Fraction(1,40),Fraction(49,100)
    kb = (1+gap)/(gap*(gap**2+2*gap+cmin))
    assert max(1,1/cmin)==Fraction(100,49)
    assert 2*kb==Fraction(26240,173)
    assert 2/(12*gap)==Fraction(20,3)
    print("All-mode constants at (259): 100/49 and 26240/173; "
          "in the quadrupole symmetry class the two tests use 49/100 and 20/3.")


if __name__ == "__main__":
    dirichlet_and_contact()
    radial_spectrum()
    charged_checks()
    long_collar_test()
