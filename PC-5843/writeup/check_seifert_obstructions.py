"""Contact orientations, Ricci eigenspaces and cyclic smoothings for Theorem 76."""

from math import gcd

import numpy as np
import sympy as sp


def ricci_metric():
    u,v,t,delta,k = sp.symbols("u v t delta k", positive=True)
    coords = (u,v,t)
    for curvature, area, gauge in ((0,1,-delta*u),(-k,1/(k*u*u),delta/(k*u))):
        z = sp.Matrix([0,gauge,1])
        horizontal = sp.diag(area,area,0)
        h = horizontal+z*z.T
        inv = h.inv()
        symbols = [[[sp.factor(sum(inv[i,m]*(sp.diff(h[m,j],coords[l])+sp.diff(h[m,l],coords[j])
                                          -sp.diff(h[j,l],coords[m]))/2 for m in range(3)))
                     for l in range(3)] for j in range(3)] for i in range(3)]
        ric = sp.Matrix(3,3,lambda i,j: sp.factor(sum(
            sp.diff(symbols[l][i][j],coords[l])-sp.diff(symbols[l][i][l],coords[j])
            +sum(symbols[l][i][j]*symbols[m][l][m]-symbols[m][i][l]*symbols[l][j][m]
                 for m in range(3)) for l in range(3))))
        assert ric == (delta**2*z*z.T/2+(curvature-delta**2/2)*horizontal).applyfunc(sp.factor)
        assert sp.factor(sp.diff(gauge,u)+delta*area) == 0
        polynomial = (inv*ric).charpoly()
        eig, s = polynomial.as_expr(), polynomial.gen
        assert sp.factor(eig-(s-delta**2/2)*(s-curvature+delta**2/2)**2) == 0
    print("Coordinate Christoffel and Ricci tensors give (442) and the distinct vertical eigenspace for both local geometries.")


def disk_orientation():
    u,v,r,t,c = sp.symbols("u v r t c", real=True, positive=True)
    coords = (u,v,r,t)
    connection = sp.Matrix([-v/2,u/2,0,1])
    primitive = (c+r*r)*connection
    form = sp.Matrix(4,4,lambda i,j: sp.diff(primitive[j],coords[i])-sp.diff(primitive[i],coords[j]))
    liouville = sp.Matrix([0,0,(c+r*r)/(2*r),0])
    assert (liouville.T*form-primitive.T).applyfunc(sp.factor).is_zero_matrix
    coords2 = sp.Matrix([sp.sqrt(c+r*r)*u,sp.sqrt(c+r*r)*v,
                         sp.sqrt(2)*r*sp.cos(t),sp.sqrt(2)*r*sp.sin(t)])
    jac = coords2.jacobian(coords)
    standard = sp.diag(*([sp.Matrix([[0,1],[-1,0]])]*2))
    assert (jac.T*standard*jac-form).applyfunc(sp.simplify).is_zero_matrix
    assert sp.factor(form.det()-4*r*r*(c+r*r)**2) == 0
    # From the inner collar side the same direction of radial flow is inward.
    cone = sp.Matrix(4,4,lambda i,j: sp.diff(r*connection[j],coords[i])-sp.diff(r*connection[i],coords[j]))
    assert (sp.Matrix([[0,0,r,0]])*cone-(r*connection).T).is_zero_matrix
    print("The symplectic disk form is exactly standard in the equivariant coordinates, with outward Liouville speed (c+r^2)/(2r).")


def determinant(a,b):
    return a[0]*b[1]-a[1]*b[0]


def bezout(a,b):
    if not b:
        return (1 if a>0 else -1),0
    q,r = divmod(a,b)
    x,y = bezout(b,r)
    return y,x-q*y


def smooth_fan(first,last):
    d = determinant(first,last)
    if d == 1:
        return [first,last]
    x,y = bezout(*first)
    ray = (-y,x)
    shift = determinant(ray,last)//d
    ray = tuple(ray[i]-shift*first[i] for i in range(2))
    assert determinant(first,ray) == 1 and 0 < determinant(ray,last) < d
    return [first]+smooth_fan(ray,last)


def fan_checks():
    cases = 0
    for m in range(2,41):
        for b in range(1,m):
            if gcd(b,m)>1:
                continue
            rays = smooth_fan((m,-b),(0,1))
            assert all(determinant(x,y)==1 for x,y in zip(rays,rays[1:]))
            # The independent negative continued fraction of m/b gives the chain
            # in one of its two orientations (the ray convention above reverses it).
            weights = [determinant(x,z) for x,z in zip(rays,rays[2:])]
            numerator,denominator = m,b
            expansion = []
            while denominator:
                digit = -(-numerator//denominator)
                expansion.append(digit)
                numerator,denominator = denominator, digit*denominator-numerator
            assert weights == expansion or weights[::-1] == expansion
            chain = np.diag(np.asarray(weights,dtype=float))
            if len(weights)>1:
                edge = np.diag(np.ones(len(weights)-1),1)
                chain -= edge+edge.T
            assert min(np.linalg.eigvalsh(chain))>0 and abs(np.linalg.det(chain)-m)<1e-9
            cases += 1
    print("Primitive-facet smoothings, negative continued fractions and independent chain determinants checked for",cases,"cyclic charts.")


if __name__ == "__main__":
    ricci_metric()
    disk_orientation()
    fan_checks()
