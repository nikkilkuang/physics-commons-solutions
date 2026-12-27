"""Check the electric-charge congruence and rank-one obstruction on an STU ring."""
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt

import mpmath as mp
import sympy as sp


def off_diagonal(vector):
    a, b, c = vector
    return sp.Matrix([[0, c, b], [c, 0, a], [b, a, 0]])


def intrinsic_and_lattice_identities():
    x, y = sp.symbols('x y', positive=True)
    shares = [x, y, 1 - x - y]
    delta = 1 - 4*sum(a*b for a, b in combinations(shares, 2))
    dipoles = [v*(1-2*v)/delta for v in shares]
    triangular = [p*(1+2*p) for p in dipoles]
    assert sp.factor(sum(dipoles) + 1) == 0
    for i in (1, 2):
        assert sp.factor(triangular[i]*shares[0] - triangular[0]*shares[i]) == 0

    a, b = sp.symbols('a b', integer=True, positive=True)
    m = (a, b, -2-a-b)
    coefficients = sp.Matrix([v*(v+1)/2 for v in m])
    B = off_diagonal(m)
    assert sp.factor(B.det() - 2*sp.prod(m)) == 0
    assert all(sp.factor(v + sp.prod(m)/2) == 0 for v in B*coefficients)
    # Recover the annihilator independently from the two allowed angle generators.
    angle_map = B*sp.Matrix([[1, 0], [0, 1], [-1, -1]])
    normal = angle_map[:, 0].cross(angle_map[:, 1])
    assert all(sp.factor(entry) == 0 for entry in normal.cross(coefficients))
    assert sp.factor(normal[0]/coefficients[0]) == -4

    A, C = sp.symbols('A C', positive=True)
    p = (A, C, -1-A-C)
    D = -sp.prod(p)
    theta = 2*sum(v*v for v in p) - 1
    covector = sp.Matrix([v*(1+2*v)/D for v in p])
    r = sp.Matrix([-v for v in p])
    assert sp.factor(sum(covector) - theta/D) == 0
    assert sp.factor(theta/D - 4/A - 4/C + (4*A*C-1)/D) == 0
    positive = sp.Poly(sp.expand((7*D-theta).subs({A:1+x, C:1+y})), x, y)
    assert positive.eval({x:0, y:0}) == 0 and all(val>0 for val in positive.coeffs())
    # Rank-one absolute classes allow three exact changes with sum zero, and two
    # independent mixed pairings of these changes with the determinant curvature.
    u, v, total = sp.symbols('u v total')
    mixed = sp.Matrix([u, v, -u-v])
    gram = total*r*r.T + r*mixed.T + mixed*r.T
    charge = -sp.Matrix([gram[1, 2], gram[0, 2], gram[0, 1]])
    assert sp.factor(covector.dot(charge)-total) == 0
    print('Exact STU scalar/dipole identities, the primitive Wilson-line annihilator,',
          'the rank-one projection and both uniform charge bounds passed.')


def all_curvature_signs():
    a, b, c = sp.symbols('a b c', nonzero=True)
    direction = sp.Matrix([a, b, 1-a-b])
    flux = direction.applyfunc(lambda z: c*z*(1-2*z))
    one = sp.ones(3, 1)
    assert all(sp.expand(entry)==0 for entry in
               off_diagonal(flux)*direction-2*c*sp.prod(direction)*one)
    inputs = [(1,1,8), (1,1,1), (1,1,4), (1,2,3), (2,sp.sqrt(2),3)]
    cases = set()
    for data in inputs:
        y = sp.Matrix(data)/sum(data)
        m = y.applyfunc(lambda v: sp.factor(v*(1-2*v)))
        m_total = sp.simplify(sum(m))
        if off_diagonal(m).det()==0:
            assert m[2]==0 and m[0]==m[1] and m[0]!=0
            for weight in [sp.Matrix([1,0,1]),sp.Matrix([0,1,1])]:
                assert off_diagonal(m)*weight==m[0]*one
            cases.add('one zero dipole')
        else:
            normal = off_diagonal(m).inv()*one
            assert all(sp.simplify(v)==0 for v in normal/sum(normal)-y)
        lam = sp.simplify((off_diagonal(m)*y)[0])
        if m_total==0:
            h=sp.Matrix([1/m[0],0,0])
            N=off_diagonal(y)-lam*(h*one.T+one*h.T)
            cases.add('flat')
        else:
            N=off_diagonal(y)-lam/m_total*(one*one.T)
            cases.add('sphere' if m_total<0 else 'hyperbolic')
        assert all(sp.simplify(v)==0 for v in N*m)
        # Unmeasured holonomy changes pairings by m v^t+v m^t. The two
        # independent changes which leave the gauging connection fixed cancel.
        for shift in (sp.Matrix([1,-1,0]), sp.Matrix([2,1,-3])):
            variation = m*shift.T + shift*m.T
            assert sp.simplify(sp.trace(off_diagonal(y)*variation)) == 0
    assert cases=={'sphere','flat','hyperbolic','one zero dipole'}
    print('Positive normal for every curvature sign, both singular pair-sum laws,',
          'two Wilson-line variations and a quadratic magnetic-period field passed.')


def cap_integrals():
    # On a disk times the sphere let s be squared disk radius, x=(1-cos theta)/2,
    # and t,phi have period 1. The entries below are potentials along t and phi.
    # Nonzero interior perturbations of both entries exercise transgression.
    mp.mp.dps = 70
    roots, weights = mp.gauss_quadrature(10, 'legendre')
    points = [((u+1)/2, w/2) for u, w in zip(roots, weights)]
    worst = mp.mpf(0)
    for flux, twist, winding in [((1, 1, -4), mp.sqrt(3), 0),
                                  ((2, 4, -8), 2+mp.sqrt(2), 1),
                                  ((7, 73, -82), -mp.pi/3, -2),
                                  ((-1,), mp.sqrt(5), 0)]:
        if len(flux)==3:
            angle = [mp.sqrt(2)/3+winding, -mp.sqrt(5)/11,
                     mp.sqrt(5)/11-mp.sqrt(2)/3-winding]
        else:
            angle = [mp.mpf(1)/2]  # the other lift of the square root on the inner face
        count = len(flux)
        integral = mp.matrix(count)
        for s, ws in points:
            for x, wx in points:
                def potential(u, z, i):
                    edge = u*(2-u)
                    bump = u*(1-u)**2*z*(1-z)
                    At = edge*(angle[i]+flux[i]*twist*(z-mp.mpf('0.5'))) + (i+1)*bump
                    Ap = flux[i]*z+(i+2)*bump*(1+z*z)
                    return At, Ap
                deriv = []
                for i in range(count):
                    row = []
                    for component in (0, 1):
                        row.append(mp.diff(lambda u: potential(u,x,i)[component],s))
                        row.append(mp.diff(lambda z: potential(s,z,i)[component],x))
                    deriv.append(row)
                for i, (it, ix, ip, iz) in enumerate(deriv):
                    for j, (jt, jx, jp, jz) in enumerate(deriv):
                        integral[i,j] += ws*wx*(it*jz-ix*jp+jt*iz-jx*ip)
        for i in range(count):
            for j in range(count):
                worst = max(worst, abs(integral[i,j] -flux[i]*angle[j]-flux[j]*angle[i]))
        if count==1:
            worst = max(worst,abs(integral[0,0]+1))
        else:
            tri = [k*(k+1)//2 for k in flux]
            div = gcd(*tri)
            cap_charge = [integral[1,2],integral[0,2],integral[0,1]]
            worst = max(worst, abs(sum((a//div)*b for a,b in zip(tri,cap_charge))))
            worst = max(worst, abs(sum(integral)))
    assert worst < mp.mpf('1e-58')
    print('Direct 4D curvature-pair integrations for twisted caps, shifted gauges',
          'and the half-period root; largest discrepancy',mp.nstr(worst,9))


def rational_charge_test():
    q = Fraction(819, 6050)
    assert 0 < q < Fraction(1, 7) < Fraction(1, 4)
    passing = []
    examined = 0
    for outer in range(4, 83):
        for first in range(1, (outer-2)//2+1):
            examined += 1
            flux = (first, outer-2-first, -outer)
            tri = [k*(k+1)//2 for k in flux]
            primitive = [v//gcd(*tri) for v in tri]
            if (sum(primitive)*q).denominator == 1:
                passing.append((flux, primitive))
    assert passing == [((7, 73, -82), [28, 2701, 3321])]
    # Independent test by the sum and product of the two positive pole fluxes.
    for h in (80, 81, 82):
        s, product = h-2, (h-1)**2-q.denominator
        discriminant = s*s-4*product
        assert discriminant == {80:5320,81:4841,82:4356}[h]
        assert (isqrt(discriminant)**2==discriminant) == (h==82)
    assert 79**2-3*79+4 < q.denominator
    # Check a second flux choice isolates the primitive (as opposed to scaled) test.
    flux = (2, 2, -6)
    primitive = (1, 1, 5)
    trial = Fraction(1,21)
    assert (sum(v*(v+1)//2 for v in flux)*trial).denominator == 1
    assert (sum(primitive)*trial).denominator == 3
    print('At q=819/6050 the first possible absolute flux is 82;',examined,
          'sorted triples checked, only (7,73,-82) passes. Independent endpoint discriminants passed.')


if __name__=='__main__':
    intrinsic_and_lattice_identities()
    all_curvature_signs()
    cap_integrals()
    rational_charge_test()
