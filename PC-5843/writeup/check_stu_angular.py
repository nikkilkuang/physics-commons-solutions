"""STU traceless angular operator, a spacetime Maxwell test and parameter positivity."""
from itertools import permutations

import sympy as sp


def indicial_and_square():
    C, D, m, l, s, d, e, g, n, x = sp.symbols("C D m L s d e g n x", nonzero=True)
    u = x*(C+D*x)
    E = lambda p: x*sp.diff(p, x)
    V = lambda p: sp.diff(u*sp.diff(p, x), x)
    lap = lambda p: V(p)+(u*sp.diff(p, x)-l*p)/x
    regular = lambda p: -E((C+D*x)*E(p))
    p = sp.Function("p")(x)
    geometric = lap(lap(p)+D*p)+2*(C-1)*V(p)/(3*x)
    positive = regular(regular(p))+(2*l+(C+2)/3)*regular(p)+l*l*p
    assert sp.expand(x*x*geometric-positive) == 0
    d_s = lambda v: C*v*(v+1)-m*m/C-l
    cone = d_s(s-1)*d_s(s)+2*(C-1)*(C*s**2-m*m/C)/3
    normalized = sp.cancel((cone/C**2).subs({m: C*g, l: C*(e-g**2)}).subs(C, 1/(1-d)))
    assert sp.factor(normalized-((s*s-e)**2-s*s+2*d*(s*s-g*g)/3)) == 0
    S = sp.symbols("S")
    quadratic = (S-e)**2-S+2*d*(S-g*g)/3
    disc = (1-2*d/3)**2+4*(1-2*d/3)*e+8*d*g*g/3
    assert sp.factor(sp.discriminant(quadratic, S)-disc) == 0
    assert sp.factor(cone.subs({m: 0, s: n})-((C*n*n-l)**2-C*(C+2)*n*n/3)) == 0
    # Cone mode in a genuine tensor multiplet at a positive regular squashing.
    example = sp.factor(cone.subs({m: 0, l: 2, s: 1}))
    assert sp.factor(example-2*(C-1)*(C-6)/3) == 0
    print("Traceless STU neutral radial factorization and charged indicial "
          "quadratic are exact. The dipole has a cone resonance at C=6.")


def spacetime_maxwell():
    # Forms and the metric are in (t,x,psi,y,phi), with d sigma=dy wedge dphi.
    t, x, psi, y, phi = coordinates = sp.symbols("t x psi y phi", real=True)
    dt, dx, dpsi, dy, dphi = [sp.eye(5)[:, i] for i in range(5)]
    sigma = dpsi+y*dphi
    harmonic = (1-y*y)*sp.cos(2*phi)
    dcY = -harmonic.diff(phi)*dy/(1-y*y)+(1-y*y)*harmonic.diff(y)*dphi
    L = 6
    def exterior(alpha):
        j = alpha.jacobian(coordinates)
        return j.T-j

    def wedge_dual(A, B):
        result = sp.zeros(5, 1)
        for indices in permutations(range(5)):
            i, j, k, l, m = indices
            if j < k and l < m:
                result[i] += sp.LeviCivita(*indices)*A[j, k]*B[l, m]
        return result

    for C, radial, y0 in [(sp.Integer(3), sp.Rational(1, 2), sp.Rational(1, 3)),
                          (sp.Integer(11), sp.Integer(2), sp.Rational(-2, 5))]:
        mu = (C-1)/12
        U = x*(C+4*x)
        f = x/(x+mu)
        omega = 2*x+6*mu+3*mu**2/x
        theta = dt+omega*sigma
        density = x/f
        inv = sp.diag(-1/f**2, f*U, 0, f*(1-y*y)/x, 0)
        fiber = dpsi-omega*dt
        direction = dphi-y*dpsi
        inv += f/U*(fiber*fiber.T)+f/(x*(1-y*y))*(direction*direction.T)
        point = {x: radial, y: y0, phi: sp.pi/8}
        F = exterior(f*theta-2*(x+2*mu)*sigma)

        def divergence(B):
            # Differentiate before evaluation, but avoid expanding the
            # complete rational raised tensor away from the test point.
            result = sp.zeros(5, 1)
            pr = lambda a: a.subs(point)
            gi, fb, den = pr(inv), pr(B), pr(density)
            for j, coord in enumerate(coordinates):
                if coord in (t, psi):
                    continue
                dgi, dfb = pr(inv.diff(coord)), pr(B.diff(coord))
                derivative = (pr(density.diff(coord))*gi*fb*gi
                              +den*(dgi*fb*gi+gi*dfb*gi+gi*fb*dgi))
                result += derivative[j, :].T
            return result.applyfunc(sp.simplify)

        bg = divergence(F)
        source = wedge_dual(F.subs(point), F.subs(point))
        assert not source.is_zero_matrix
        orientation = 1 if (bg-source).applyfunc(sp.simplify).is_zero_matrix else -1
        assert (bg-orientation*source).applyfunc(sp.simplify).is_zero_matrix
        fourth = sp.symbols("fourth")
        delta = x-radial
        poly = 3-2*delta+delta**2/2+delta**3/3+fourth*delta**4/24
        lapp = lambda v: ((x*U*v.diff(x)).diff(x)-L*v)/x
        op = lapp(lapp(poly)+4*poly)+2*(C-1)*(U*poly.diff(x)).diff(x)/(3*x)
        selected = sp.solve(sp.factor(op.subs(x, radial)), fourth)[0]
        for offset in (0, 1):
            p = poly.subs(fourth, selected+offset)
            scalar = -f*lapp(p)*harmonic/2
            field = exterior(f*scalar*theta+U*p.diff(x)*harmonic*sigma+p*dcY)
            test = divergence(field-2*scalar*F)+orientation*wedge_dual(F.subs(point), field.subs(point))
            assert test.applyfunc(sp.simplify).is_zero_matrix == (offset == 0)
    print("All five traceless spacetime Maxwell--Chern--Simons components vanish "
          "at two independent points with selected fourth radial derivatives. "
          "Changing that derivative by one gives a nonzero residual at both.")


def connected_parameters():
    a, b, t, d, c2 = sp.symbols("a b t d c2")
    delta = 1-2*a+b
    A = 1-a*a-b*b+a*b
    assert sp.factor(A-2*delta+delta**2-3*a*(a-b)) == 0
    variation = -2*A*d*t**2+4*c2*t**3/3-d**2*t**4
    assert sp.factor(variation.diff(t)+4*t*d*(A+t**2*d-t*c2/d)) == 0
    k1, k2 = sp.symbols("k1 k2")
    ks = [k1, k2, -k1-k2]
    d0 = sum(k*k for k in ks)/6
    disc = sp.prod((ks[i]-ks[j])**2 for i in range(3) for j in range(i))
    assert sp.factor(27*(4*d0**3-sp.prod(ks)**2)-disc) == 0
    print("The scalar-charge contraction preserves the regular four-parameter "
          "domain, including the cubic discriminant bound.")


if __name__ == "__main__":
    indicial_and_square()
    spacetime_maxwell()
    connected_parameters()
