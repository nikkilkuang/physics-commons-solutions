"""Local checks for the contact boundary, resolution lattices and Page flux."""

from itertools import combinations, product
from math import gcd

import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.linalg import eigvalsh


def contact_ends():
    y, a, b = sp.symbols("y a b", positive=True)
    weight, shift = sp.Function("w")(y), sp.Function("u")(y)
    coords = (y, *sp.symbols("phi psi"))
    form = weight * sp.Matrix([shift, (1-y)/a, (1+y)/b])
    dform = form.jacobian(coords).T - form.jacobian(coords)
    wedge = form.dot(sp.Matrix([dform[1, 2], dform[2, 0], dform[0, 1]]))
    assert sp.simplify(wedge + 2*weight**2/(a*b)) == 0
    # In finite-difference angular coordinates, compare volume against the
    # symbolic expression for a nonconstant weight and angular shear.
    av, bv = 5/17, 8/17
    def components(u):
        return np.exp(u/3)*np.array([np.sin(u), (1-u)/av, (1+u)/bv])
    def density(u):
        form_at = components(u)
        step = 0.00001
        deriv = (components(u+step)-components(u-step))/(2*step)
        return form_at[2]*deriv[1]-form_at[1]*deriv[2]
    volume = quad(density, -1, 1, epsrel=1e-10)[0]
    exact = -6*np.sinh(2/3)/(av*bv)
    assert abs(volume-exact) < 3e-9

    # Full angular matrices with mixed subleading terms at a conformal end.
    speeds = np.array([1., 1., 2.])
    change = np.array([[.2, .1, -.35], [.1, -.3, .21], [-.35, .21, -.05]])
    def angular(r):
        scale = np.diag(np.exp(speeds*r))
        return scale @ (np.eye(3)+np.exp(-r)*change) @ scale
    r, step = 8., 1e-5
    shape = (angular(r+step)-angular(r-step))/(4*step)
    curvatures = eigvalsh(shape, angular(r))
    assert np.max(np.abs(curvatures-speeds)) < .0001
    print(f"Contact-volume quadrature error {abs(volume-exact):.3g}; mixed end curvatures {curvatures}.")


def monopole_and_page():
    theta, n = sp.symbols("theta n", real=True)
    north = n*(1-sp.cos(theta))/2
    south = -n*(1+sp.cos(theta))/2
    assert sp.simplify(north-south) == n
    assert sp.integrate(north.diff(theta), (theta, 0, sp.pi)) == n
    assert sp.exp(2*sp.pi*sp.I*sp.Rational(1, 3)) != 1
    # Distinct real periods in a spherical exterior, with integral diagonal.
    A = sp.Matrix([[sp.Rational(1,3), sp.Rational(1,4), -sp.Rational(1,5)],
                   [sp.Rational(2,3), -sp.Rational(1,4), sp.Rational(3,5)],
                   [0,1,sp.Rational(3,5)]])
    assert sp.ones(1,3)*A == sp.ones(1,3)
    gram = A*A.T
    centered = A-sp.ones(3,3)/3
    sums = sum(gram[i,j] for i,j in combinations(range(3),2))
    assert sums == 1-sp.trace(centered*centered.T)/2
    # Direct covariance of the pairing under a non-orthogonal integral
    # change of basis. Page orientation reverses the complex orientation.
    basis = sp.Matrix([[1,2,-1],[0,1,1],[0,0,1]])
    intersection = -basis*basis.T
    periods = A*basis.T
    assert -periods*intersection.inv()*periods.T == gram
    g, G = sp.symbols("g G", positive=True)
    coeff = (4*G*g**2/sp.pi)*(2/(32*sp.pi*G))*(2*sp.pi/g)**2
    assert sp.simplify(coeff-1)==0
    print(f"Phase winding and normalized Page coefficient verified. Test sum of charge shifts {sums}.")


def difference_chain(p):
    mat = sp.zeros(p-1,p)
    for k in range(p-1):
        mat[k,k] = 1
        mat[k,k+1] = -1
    return mat


def flux_lattices():
    rng = np.random.default_rng(5843)
    largest_error = 0.
    for p in range(2,20):
        chain = difference_chain(p)
        row = sp.Matrix([[1]+[-1]*(p-1)])
        for curves, target in [(chain, p), (row, 4*sp.Rational(p-1,p))]:
            gram = curves*curves.T
            assert gram.det() == p
            chern = curves*sp.ones(p,1)
            assert chern == sp.Matrix([2-gram[i,i] for i in range(gram.rows)])
            cap_norm = (chern.T*gram.inv()*chern)[0,0]
            assert p-cap_norm == target
            # Compute the orthogonal projection in a fresh ambient basis.
            rotation = np.linalg.qr(rng.normal(size=(p,p)))[0]
            transformed = np.array(curves, dtype=float) @ rotation
            ambient = np.ones(p) @ rotation
            coefficients = np.linalg.lstsq(transformed.T,ambient,rcond=None)[0]
            residual = ambient-coefficients @ transformed
            error = abs(residual.dot(residual)-float(target))
            largest_error = max(largest_error, error)
            assert error < 1e-11
        assert chain*sp.ones(p,1)==sp.zeros(p-1,1)
        assert (sp.ones(1,p)*sp.ones(p,1))[0,0] == p
    # The rational correction before multiplying by the covering degree.
    assert 5*4*sp.Rational(4,5)/9 == sp.Rational(16,9)
    t,u,p=sp.symbols("t u p")
    flux=[t,u,p-t-u]
    shifts=[flux[1]*flux[2],flux[0]*flux[2],flux[0]*flux[1]]
    pairs=sum(shifts[i]*shifts[j] for i,j in combinations(range(3),2))
    assert sp.factor(pairs**2-p**2*sp.prod(shifts)) == 0
    print(f"Both cyclic corrections verified through p=19; largest projection error {largest_error:.3g}.")


def dot(u,v):
    return sum(a*b for a,b in zip(u,v))


def short_rows(n, norm):
    """All adjunction-compatible vectors of square two or three."""
    assert norm in (2,3)
    for support in combinations(range(n), norm):
        for positive in support:
            yield tuple(1 if i==positive else -1 if i in support else 0 for i in range(n))


def primitive_pair(a,b):
    divisor = 0
    for i,j in combinations(range(len(a)),2):
        divisor = gcd(divisor, a[i]*b[j]-a[j]*b[i])
    return divisor == 1


def spin_pair(a,b):
    return any(all((u*x+v*y)%2==1 for x,y in zip(a,b)) for u,v in [(1,0),(0,1),(1,1)])


def resolution_tests():
    # All neighbors of one square-two root meet one of its two coordinates.
    # Even with the maximum support of three such neighbors (five basis
    # vectors total), no three neighbors are pairwise orthogonal.
    center=(1,-1,0,0,0)
    neighbors=[v for v in short_rows(5,2) if dot(center,v)==-1]
    triples=[(a,b,c) for a,b,c in combinations(neighbors,3)
             if dot(a,b)==dot(a,c)==dot(b,c)==0]
    assert not triples
    # A genuine D4 embedding appears when the Chern condition is discarded.
    relaxed=[(1,-1,0,0),(0,1,-1,0),(0,0,1,-1),(0,0,1,1)]
    ordinary=sp.Matrix(relaxed)
    assert ordinary*ordinary.T == sp.Matrix([[2,-1,0,0],[-1,2,-1,-1],[0,-1,2,0],[0,-1,0,2]])
    assert ordinary*sp.ones(4,1) == sp.Matrix([0,0,0,2])
    for b,c in [(3,2),(2,3),(3,3)]:
        ordinary_count=spin_count=0
        for n in range(2,b+c):
            for v,w in product(short_rows(n,b),short_rows(n,c)):
                if dot(v,w)!=-1 or not primitive_pair(v,w):
                    continue
                ordinary_count += 1
                spin_count += spin_pair(v,w)
        assert ordinary_count and not spin_count
        print(f"Chain [{b},{c}]: {ordinary_count} ordered primitive placements in the tested dimensions, {spin_count} even complements.")
    print("D4: no Chern-compatible trivalent placement. Dropping the Chern condition admits the explicit control.")


if __name__=="__main__":
    contact_ends()
    monopole_and_page()
    flux_lattices()
    resolution_tests()
