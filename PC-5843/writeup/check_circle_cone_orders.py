"""Cone-order obstruction from the neutral moment and the circle Euler integral."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import gcd

import mpmath as mp
import sympy as sp

from check_nonspherical_inverse import surface_flux


def sign(value):
    return (value > 0) - (value < 0)


def local_characters():
    a, b = sp.symbols("a b", real=True)
    unit = sp.eye(4)
    dr, dz, dx, dy = [unit.col(i) for i in range(4)]

    def wedge(u, v):
        return u * v.T - v * u.T

    for f in (-1, 1):
        # The real bilinears in the affine spatial coframe, in angular
        # orientation dz ^ dx ^ dy.  Each rotation uses the J orientation.
        J = wedge(dr, dz) - f * wedge(dx, dy)
        psi = wedge(dr, dx) - f * wedge(dy, dz)
        psi += sp.I * (wedge(dr, dy) - f * wedge(dz, dx))
        action = sp.diag(sp.Matrix([[0, -a], [a, 0]]),
                         sp.Matrix([[0, f*b], [-f*b, 0]]))
        assert action.T * J + J * action == sp.zeros(4)
        charged = sp.conjugate(psi)
        assert sp.simplify(action.T * charged + charged * action -
                           sp.I * f * (a+b) * charged) == sp.zeros(4)
        # d mu = -contraction with J has the indicated Hessian signs.
        assert J * action == sp.diag(a, a, b, b)
        assert J[0, 1] * J[2, 3] == -f

    ell, nodes, surf, signs, end_signs, cone_sum, chi = sp.symbols(
        "ell nodes self_intersection vertex_signs end_signs cone_sum chi")
    m, n = sp.symbols("m n", nonzero=True)
    # nodes = sum sign(f_v/f_outer), signs = sum sign of both J-weights.
    moment = -ell * nodes + signs - (cone_sum - ell + end_signs)
    reciprocal = 2-chi-end_signs+1/m+1/n+signs
    stokes = 1/(m*n)-chi/ell - reciprocal/ell + surf
    reduced = sp.expand((ell*stokes).subs(ell, m+n)).simplify()
    assert sp.expand(reduced - (end_signs-2-signs+(m+n)*surf)) == 0
    assert sp.expand(moment.subs(signs, end_signs-2+ell*surf) -
                     (ell*(1-nodes+surf)-cone_sum-2)) == 0


def fan_checks():
    counts = [0, 0]
    # Resolve a diagonal cyclic cone by adjacent primitive rays.
    # Reversing a step also conjugates the J-positive weights and supplies
    # an independent signed chain test. Only the ordered fans are resolutions.
    for d in range(1, 8):
        paths = [list(range(d+1)), [0, 1, 0, 1] + list(range(2, d+1))]
        for path_number, path in enumerate(paths):
            for ell in range(-6, 7):
                if not ell:
                    continue
                for v in range(-12, 13):
                    u = d*ell-v
                    if not u or not v or gcd(abs(ell), abs(v)) != 1:
                        continue
                    if any(ell*i == v for i in path):
                        continue
                    contributions = []
                    for i, j in zip(path, path[1:]):
                        orient = j-i
                        # Compute the coefficients of (u,v)/d in two ray
                        # coordinates using their oriented determinant.
                        det = (d-i)*j - (d-j)*i
                        a = orient * F(u*j-v*(d-j), det)
                        b = orient * F((d-i)*v-i*u, det)
                        assert a.denominator == b.denominator == 1
                        assert a+b == orient*ell
                        assert gcd(int(abs(a)), int(abs(b))) == 1
                        contributions.append((int(a), int(b), orient))
                    for height in (lambda s: s-1, lambda s: 1-F(1,s)):
                        internal = sum(-sign(t)*height(abs(t))
                                       for a,b,_ in contributions for t in (a,b))
                        boundary = -sum(sign(t)*height(abs(t)) for t in (u,v))
                        assert internal == boundary
                    localized = sum(F(orient, a*b) for a,b,orient in contributions)
                    assert localized == F(d,u*v)
                    counts[path_number] += 1
    return counts


def finite_arithmetic():
    # Independently determine when the two orbifold line bundles are equal
    # from their weights on disks and their remaining integer degree.
    passing_root = 0
    excluded = 0
    example = None
    for N in range(2, 12):
        for orders in combinations_with_replacement(range(2, 19), 3):
            if any(gcd(N,a) != 1 for a in orders):
                continue
            chi = -1+sum(F(1,a) for a in orders)
            if chi >= 0:
                continue
            e = -chi/N
            residues = [pow(N,-1,a) for a in orders]
            b0 = e+sum(F(b,a) for b,a in zip(residues,orders))
            if b0.denominator != 1:
                continue
            assert all((N*b-1) % a == 0 for b,a in zip(residues,orders))
            assert -N*e == chi
            passing_root += 1
            ob = 2+sum(a-1 for a in orders)
            if ob % N:
                excluded += 1
            if orders == (3,3,8) and N == 5:
                example = (chi,e,b0,residues,ob)
    assert example == (F(-5,24),F(1,24),2,[2,2,5],13)

    j = sp.symbols("j", integer=True, positive=True)
    c = 5*j+3
    chi = sp.Rational(-1,3) + 1/c
    e = -chi/5
    bc = 3*j+2
    assert sp.simplify(e + sp.Rational(4,3) + bc/c) == 2
    assert sp.expand(5*bc - 3*c) == 1
    assert sp.expand(2+2+2+c-1 - 5*(j+1)) == 3
    assert sp.factor(e*9*c) == 3*j

    for N,cones,lower,correction in [(1,[2]*12,15,2), (2,[3]*6,8,0)]:
        cone_sum = sum(a-1 for a in cones)
        defect = sum(1-F(1,a) for a in cones)
        assert defect == 2+F(4,N)
        assert cone_sum == min(cones)*defect
        surfaces = 1 if N == 1 else 0
        square_sum = -2 if N == 1 else 0
        signed_nodes = 1+F(2+cone_sum,N)+square_sum
        assert signed_nodes+2*surfaces == lower
        assert 2*surfaces == correction
    return passing_root, excluded


def independent_integrals():
    mp.mp.dps = 72
    largest = mp.mpf(0)
    for a,b,d in [(1,1,1),(2,-1,1),(-7,5,1),(4,3,7),(-3,-2,5)]:
        # Round metric dual on the sphere cover, descending to its quotient.
        A = lambda t: d*a*(1-t)/(a*a*(1-t)+b*b*t)
        B = lambda t: d*b*t/(a*a*(1-t)+b*b*t)
        link = mp.quad(lambda t: A(t)*mp.diff(B,t)-B(t)*mp.diff(A,t), [0,1])/d
        largest = max(largest, abs(link-mp.mpf(d)/(a*b)))
    # Curvature of the unit normal circle to the fixed section of O(-2).
    local = lambda r: 2*r*r/(1+r*r)
    south = lambda s: -2*s*s/(1+s*s)
    sphere_link = mp.quad(lambda r: mp.diff(local,r)-mp.diff(south,r),[0,1])
    largest = max(largest, abs(sphere_link-2))

    # Integrate the curvature-minus-one (3,3,8) triangle in the Poincare
    # disk from its actual circle arc, separately from Gauss-Bonnet.
    A,B,C = (mp.pi/a for a in (3,3,8))
    def radius(opp, left, right):
        dist = mp.acosh((mp.cos(opp)+mp.cos(left)*mp.cos(right)) /
                        (mp.sin(left)*mp.sin(right)))
        return mp.tanh(dist/2)
    rb,rc = radius(C,A,B), radius(B,A,C)
    ox = (1+rb**2)/(2*rb)
    oy = ((1+rc**2)/(2*rc)-ox*mp.cos(A))/mp.sin(A)
    def radial_integral(t):
        dot = ox*mp.cos(t)+oy*mp.sin(t)
        R = 1/(dot+mp.sqrt(dot**2-1))
        return 2*R**2/(1-R**2)
    area = 2*mp.quad(radial_integral,[0,A/2,A])
    delta = mp.sqrt(2)
    length = 24*delta*area
    charges, _ = surface_flux([mp.mpf(1)]*3,delta,-1,area,length)
    expected = [5*mp.pi/12,10*delta*mp.pi,25*delta/12]+[mp.mpf(25)/24]*3
    actual = [area,length,area*length/(2*mp.pi**2),*charges]
    largest = max(largest,*(abs(a-b) for a,b in zip(actual,expected)))
    assert largest < mp.mpf('1e-64'), (largest, actual, expected, sphere_link)
    return largest


if __name__ == "__main__":
    local_characters()
    ordinary,signed = fan_checks()
    roots,excluded = finite_arithmetic()
    error = independent_integrals()
    print("Two spinor signs, signed Hessians and both exact weight balances passed.")
    print("Ordered cone resolutions and signed paths:",ordinary,signed)
    print("Signature/root-degree pairs passing the line test, and those failing the exterior congruence:",
          roots,excluded,"(orders 2 through 18 and root degrees 2 through 11)")
    print("The (3,3,8) degree-five root has chi=-5/24, e=1/24 and residue 13 mod 5.")
    print("Exceptional charge lines require b2 at least 15 or 8.")
    print("Five circle links, fixed sphere, doubled hyperbolic triangle and physical Page fluxes:",
          mp.nstr(error,10))
