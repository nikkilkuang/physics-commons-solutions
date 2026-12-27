"""Horizon collapse, selection of the Calabi fiber, and the minimal radial equation."""
import itertools

import mpmath as mp
import sympy as sp


def general_kahler_collar():
    x, p, y, z = sp.symbols("x p y z", real=True)
    coordinates = (x, p, y, z)
    q = sp.Function("Q")(x)
    intercept = sp.Function("b")(y, z)
    area = x + intercept
    # The unit-period Nil bundle has connection dp+y dz and curvature dy^dz.
    coframe = sp.eye(4)
    coframe[1, 3] = y
    h = coframe.T * sp.diag(1/q, q, area, area) * coframe
    j = sp.zeros(4)
    j[0, 1], j[1, 0], j[2, 3], j[3, 2] = 1, -1, area, -area
    j = coframe.T * j * coframe
    complex_structure = h.inv() * j.T
    assert sp.simplify(complex_structure**2 + sp.eye(4)) == sp.zeros(4)
    for i, k, l in itertools.combinations(range(4), 3):
        assert sp.simplify(j[k, l].diff(coordinates[i]) +
                           j[l, i].diff(coordinates[k]) +
                           j[i, k].diff(coordinates[l])) == 0
    # Nijenhuis tensor from the coordinate definition, with arbitrary Q and b.
    for i, k in itertools.combinations(range(4), 2):
        for a in range(4):
            nij = sum(complex_structure[d, i]*complex_structure[a, k].diff(coordinates[d]) -
                      complex_structure[d, k]*complex_structure[a, i].diff(coordinates[d]) -
                      complex_structure[a, d]*(complex_structure[d, k].diff(coordinates[i]) -
                                               complex_structure[d, i].diff(coordinates[k]))
                      for d in range(4))
            assert sp.simplify(nij) == 0
    dx = sp.eye(4)[:, 0]
    m = sp.simplify(complex_structure * h.inv() * dx)
    assert m == sp.eye(4)[:, 1] and h.diff(p) == sp.zeros(4)
    assert (dx.T * h.inv() * dx)[0] == q
    assert sp.simplify(h*m/q) == sp.Matrix([0, 1, 0, y])
    density = sp.factor(h.det())
    assert density == area**2
    laplace_x = sp.factor((area*q).diff(x)/area)
    assert sp.simplify(laplace_x - q.diff(x) - q/area) == 0
    b = 1 + sp.cos(2*sp.pi*y)*sp.cos(2*sp.pi*z)/4
    assert sp.integrate(x + b, (y, 0, 1), (z, 0, 1)) == 1 + x
    assert sp.simplify(b.subs({y: 0, z: 0}) - b.subs({y: 0, z: sp.Rational(1, 2)})) == sp.Rational(1, 2)
    print("Variable-intercept compact Kähler collar: dJ and Nijenhuis vanish, "
          "M=partial_p, norm Q(x), integrated transverse density 1+x; "
          "two intercepts differ by 1/2.")


def cone_test():
    r, y, u, v, a, b, slope = sp.symbols("rho eta u v A B slope", real=True)
    g = (1-y**2)*(a+b*y)
    h = sp.diag(1/r, r, r/g, r*g)
    coframe = sp.eye(4)
    coframe[1, 3] = y
    h = coframe.T * h * coframe
    m = sp.Matrix([0, u, 0, v])
    moment = r*(u+v*y)
    dm = sp.Matrix([moment.diff(r), 0, moment.diff(y), 0])
    length = sp.factor((m.T*h*m)[0])
    assert sp.simplify((dm.T*h.inv()*dm)[0] - length) == 0
    residual = sp.Poly(sp.expand((length-slope*moment)/r), y)
    assert residual.nth(3) == -b*v**2
    assert sp.factor(residual.nth(2).subs(b, 0) - (1-a)*v**2) == 0
    assert sp.simplify((length-2*moment).subs({a:1, b:0, u:1, v:1})) == 0
    # Independently evaluate the ratio at regular points for integer oblique directions.
    counts = 0
    for a0, b0 in [(sp.Rational(1,3), 0), (sp.Rational(1,3), sp.Rational(1,12))]:
        for u0, v0 in itertools.product(range(-3, 4), repeat=2):
            if v0 == 0:
                continue
            ratios = set()
            for y0 in map(sp.Rational, ["-3/4", "-1/2", "-1/4", "0", "1/4", "1/2", "3/4"]):
                val = {a:a0, b:b0, u:u0, v:v0, r:1, y:y0}
                if moment.subs(val):
                    ratios.add(sp.cancel(length.subs(val)/moment.subs(val)))
            assert len(ratios) > 1
            counts += 1
    print("Cone polynomial selects the Reeb field on", counts, "oblique tests. "
          "The flat cone A=1, B=0 has norm=2*moment for u=v=1.")


def radial_equation():
    v = sp.symbols("v0:7")
    n, a, e, z = sp.symbols("n A epsilon z")
    def D(p):
        return sum(p.diff(v[i])*v[i+1] for i in range(6))
    grad = 2*v[0]+v[1]
    ric_v = -D(grad)/2
    ric_h = (2*a-grad)/2
    r = 2*(ric_v+ric_h)
    phi = D(v[0]*(D(r)-r))/2 - sp.Rational(8,3)*ric_v*ric_h
    current = v[0]*(D(phi)-2*phi + ric_v*(D(r)-r))
    master = sp.expand(D(current)-current)
    assert master.diff(v[6]) == -v[0]**2/2
    assert sp.simplify(master.subs({v[0]:1+z, **{x:z for x in v[1:]}})) == 0
    cone = {v[0]:1, **{x:0 for x in v[1:]}}
    indicial = sp.factor(sum(master.diff(v[j]).subs(cone)*n**j for j in range(7)))
    expected = -n*(n-1)**2*(n+1)*(3*n**2-4-8*a)/6
    assert sp.factor(indicial-expected) == 0
    print("Homogeneous sixth-order coefficient =", master.diff(v[6]),
          "; indicial polynomial =", indicial)
    # Cross check via ordinary x derivatives for the inhomogeneous angular metric.
    x, y, b = sp.symbols("x eta B", positive=True)
    f = x**2*sp.Function("v")(x)
    g = (1-y**2)*(a+b*y)
    vertical = -(f.diff(x)/x).diff(x)/2
    horizontal = (-g.diff(y, 2)-f.diff(x)/x)/(2*x)
    r = 2*(vertical+horizontal)
    def div(radial, angular):
        return ((f*radial).diff(x) + (g*angular).diff(y))/x
    def lap(q):
        return div(q.diff(x), q.diff(y))
    lhs = 2*x**3*(lap(lap(r)/2 - sp.Rational(8,3)*vertical*horizontal) +
                  div(vertical*r.diff(x), horizontal*r.diff(y)))
    assert sp.simplify(lhs.diff(y, 2) + 48*b**2*x**2*sp.Function("v")(x).diff(x, 2)) == 0
    print("Inhomogeneous minimal equation: the eta-squared coefficient is -24*B^2*x^2*v''.")


def reference_metric():
    # Gutowski--Reall, hep-th/0401042, equations in its physical area radius.
    mp.mp.dps = 70
    max_error = mp.mpf(0)
    number = 0
    for ell, r0 in [(mp.mpf(1), mp.mpf("0.7")),
                    (mp.mpf("1.5"), mp.mpf(2)),
                    (mp.mpf("3.2"), mp.mpf("0.1"))]:
        a = 1/(1+3*(r0/ell)**2)
        alpha = ell**2*(1-a)/12
        for multiple in map(mp.mpf, ["1.0001", "1.04", "1.3", "2.2", "5"]):
            r = multiple*r0
            u = lambda radius: (1-(r0/radius)**2)**2*(1+2*(r0/ell)**2+(radius/ell)**2)
            lapse = lambda radius: 1-(r0/radius)**2
            f = lapse(r)
            psi = -r**2/(2*ell)*(1+2*(r0/r)**2+3*r0**4/(2*r**2*(r**2-r0**2)))
            lam = 1+r0**6/(ell**2*r**4)-r0**8/(4*ell**2*r**6)
            # h=f*g_ij+g_ti*g_tj/f, in the Hopf and radial directions.
            hopf_norm = a**2*(f*r**2*lam/4+f**3*psi**2)
            x = a*(r**2-r0**2)/4
            norm = (a*r/2)**2*u(r)/f
            direct_log = u(r)*mp.diff(lambda w: mp.log(lapse(w)), r)**2
            predicted_log = (1-f)**2*(1+(4*alpha/ell**2-1)*f)/alpha
            def regular_arclength(t):
                radius = mp.sqrt(r0**2+t**2)
                return 1/mp.sqrt(1+2*(r0/ell)**2+(radius/ell)**2)
            distance = mp.quad(regular_arclength, [0, mp.sqrt(r**2-r0**2)])
            predicted_distance = ell*mp.asinh(2*mp.sqrt(x)/ell)
            for measured, formula in [(hopf_norm, x*(1+4*x/ell**2)),
                                      (norm, hopf_norm), (direct_log, predicted_log),
                                      (distance, predicted_distance)]:
                max_error = max(max_error, abs(measured-formula)/(1+abs(formula)))
            number += 1
    assert max_error < mp.mpf("1e-62")
    print("Five-dimensional metrics at", number, "radii: axial and gradient norms, "
          "logarithmic lapse norm, and radial distance; maximum scaled discrepancy",
          mp.nstr(max_error, 12))


if __name__ == "__main__":
    general_kahler_collar()
    cone_test()
    radial_equation()
    reference_metric()
