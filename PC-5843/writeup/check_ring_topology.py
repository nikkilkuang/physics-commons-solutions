"""Check the topology bound for toric STU rings and its dipole consequences."""

from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt

import mpmath as mp
import sympy as sp


def perturbed_saddles():
    # Blow up epsilon = sign*t**(p-1), x=t*u. The divided critical equations
    # are the gradient of h/t**p. Test the Hessian for an actual smooth
    # perturbation with a z-dependent coefficient and both derivatives present.
    z = sp.symbols("z")
    mp.mp.dps = 55
    saddles = 0
    max_shift = mp.mpf(0)
    max_gradient = mp.mpf(0)
    for p, j, coeff in [(2, 2, 1), (2, 5, -2), (3, 6, 2), (4, 9, -1)]:
        polynomial = sp.legendre(j, z)
        primitive = sp.integrate(polynomial, (z, -1, z))
        assert sp.expand(j*(j+1)*primitive-(z*z-1)*sp.diff(polynomial,z)) == 0
        B = sp.lambdify(z, primitive, 'mpmath')
        P = sp.lambdify(z, polynomial, 'mpmath')
        Pz = sp.lambdify(z, sp.diff(polynomial,z), 'mpmath')
        zeros, _ = mp.gauss_quadrature(j, "legendre")
        t = mp.mpf("1.e-7")
        counts = []
        for sign in (-1, 1):
            def field(u, v):
                return (sign*u + coeff*u**p*B(v)
                        + t*u**(p+1)*(1-v*v)*(v+1/mp.mpf(3)))
            def du(u, v):
                return mp.diff(lambda s: field(s,v), u)
            def dv(u, v):
                return mp.diff(lambda s: field(u,s), v)
            count = 0
            for root in zeros:
                if sign*coeff*B(root) >= 0:
                    continue
                u0 = mp.root(-sign/(p*coeff*B(root)), p-1)
                assert B(root)*Pz(root) < 0
                u, v = mp.findroot((du, dv), (u0, root))
                xx = mp.diff(lambda s: du(s,v), u)
                xz = mp.diff(lambda s: du(u,s), v)
                zz = mp.diff(lambda s: dv(u,s), v)
                assert u > 0 and abs(v) < 1 and xx*zz-xz*xz < 0
                max_shift = max(max_shift, abs(v-root), abs(u/u0-1))
                max_gradient = max(max_gradient, abs(du(u,v)), abs(dv(u,v)))
                count += 1
            counts.append(count)
            saddles += count
        assert sum(counts) == j and abs(counts[0]-counts[1]) <= 1
    assert max_shift < mp.mpf(".001") and max_gradient < mp.mpf("1.e-45")
    print("Perturbed finite-radius saddles", saddles, "maximum rescaled shift",
          mp.nstr(max_shift,7), "maximum independent gradient residual", mp.nstr(max_gradient,5))


def det(a,b):
    return a[0]*b[1]-a[1]*b[0]


def rod_counts():
    # Each list runs outwards from the ring. Generate regular pairs of short
    # axis chains in a common integer marking, checking shared outer rods and
    # repeated axial lines. Vertex weights are computed in the local rod basis.
    horizontal = (1,0)
    lines = [(a,b) for a,b in product(range(-2,3), repeat=2)
             if gcd(a,b)==1 and (a>0 or (a==0 and b>0))]
    paths = [[horizontal]]
    level = paths.copy()
    for _ in range(3):
        level = [chain+[v] for chain in level for v in lines if abs(det(chain[-1],v))==1]
        paths.extend(level)
    cases = 0
    observed = set()
    for left, right in combinations(paths,2):
        outer = [left[-1], right[-1]]
        if abs(det(*outer)) != 1:
            continue
        vertices = list(zip(left,left[1:]))+list(zip(right,right[1:]))
        incident = sum(horizontal in edge for edge in vertices)
        for s in (-1,1):
            # The two orientations at the conformal end give both possible
            # phase parities. Generic K values lie on the two sides of K0.
            outer_signed = [outer[0], tuple(s*x for x in outer[1])]
            direction = [(1000,-1), (1000,1)]
            delta = sum(det(k,outer_signed[1])*det(outer_signed[0],k)<0
                        for k in direction)
            assert incident >= delta and (incident-delta)%2 == 0
            observed.add((sum(v==horizontal for v in outer),delta))
            # Either relative choice of local complex directions must switch
            # definiteness precisely at an incident vertex.
            for a,b in vertices:
                signs = [det(k,b)*det(a,k) for k in direction]
                assert signs[0]*signs[1] != 0
                assert (signs[0]*signs[1]<0) == (horizontal in (a,b))
            cases += 1
    assert observed == {(0,0),(0,2),(1,1)} and cases > 1000
    print("Oriented regular rod-chain pairs tested",cases,
          "outer incidence and sums of mixed-weight indicators",sorted(observed))


def flux_and_topology():
    s, v, L = sp.symbols("s v L", positive=True)
    ratio=(s*(s-1)-v)**2/(v*(s-1))
    assert sp.factor(sp.diff(ratio,v) - (1/(s-1)-s*s*(s-1)/v**2)) == 0
    assert sp.factor(ratio.subs(v,s*s/4)-(3*s-4)**2/(4*(s-1))) == 0
    cutoff=(L-3+sp.sqrt(L*(L+3)))/9
    assert sp.simplify((1+3*cutoff)**2-L*(1+2*cutoff)) == 0

    for p,q,want in ((1,1,(15,48)), (97,630,(2,242))):
        u,v=1+2*p,1+2*q
        M=u*u+u*v+v*v-u-v
        B=u*v*(u+v-1)
        R=Fraction(M*M,B)
        found=[]
        for j in range(2,want[1]+1):
            radicand=1+Fraction(4*j*(j+1),R)
            root=isqrt(radicand.numerator)
            if radicand.denominator==1 and root*root==radicand and root%2 and root>=3:
                found.append(((root-1)//2,j))
        # Enumerate instead by transverse order using integer products only.
        independent=[(n,j) for n in range(1,want[0]+1) for j in range(n+1,want[1]+1)
                     if B*j*(j+1) == M*M*n*(n+1)]
        assert found==independent==[want]
        j=want[1]
        print("Dipoles",(p,q,-1-p-q),"ratio",str(R),"least (n,j)",want,
              "b2 lower bounds general / spin",j,j if j%2 else j+1)
    assert Fraction(49,5) > 3


if __name__ == "__main__":
    perturbed_saddles()
    rod_counts()
    flux_and_topology()
