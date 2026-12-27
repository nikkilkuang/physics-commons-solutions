"""The transverse Killing equation and the neutral five-dimensional Dirac bilinears."""

from itertools import combinations, combinations_with_replacement

import mpmath as mp
import sympy as sp


def horizon_equation():
    """Keep independent first jets of the angular metric and the rotation one-form."""
    n = 3
    r = sp.Symbol("r")
    coordinates = sp.symbols("x y z")
    x, y, z = coordinates
    potential = x * y + z**2 + x**2 * z
    triad = sp.Matrix([[1, x, y], [0, 1, z], [0, 0, 1]])
    metric = triad.T * triad
    gradient = sp.Matrix([sp.diff(potential, a) for a in coordinates])
    vector = -metric.inv() * gradient
    drift = sp.Matrix([1 + x*y, z + x, x*z - 2])
    radial_jet = sp.Matrix([[x, y, z], [y, z*x, x], [z, x, z - 2]])
    spatial = metric + r * radial_jet
    mixed = r * drift + r**2 * sp.Matrix([3*y, x, 2*z])
    for i, j in combinations_with_replacement(range(n), 2):
        lie = r**2 * (x + z) * sp.diff(spatial[i, j], r)
        for a, coord in enumerate(coordinates):
            lie += r * vector[a] * sp.diff(spatial[i, j], coord)
            lie += r * sp.diff(vector[a], coordinates[i]) * spatial[a, j]
            lie += r * sp.diff(vector[a], coordinates[j]) * spatial[i, a]
        lie += gradient[i] * mixed[j] + gradient[j] * mixed[i]
        hessian = sp.diff(gradient[i], coordinates[j])
        for a, coord in enumerate(coordinates):
            first_kind = (sp.diff(metric[j, a], coordinates[i])
                          + sp.diff(metric[i, a], coordinates[j])
                          - sp.diff(metric[i, j], coord)) / 2
            hessian += first_kind * vector[a]
        predicted = drift[i] * gradient[j] + drift[j] * gradient[i] - 2*hessian
        assert sp.expand(sp.diff(lie, r).subs(r, 0) - predicted) == 0
    print("Affine horizon drift equation checked in all six angular components.")


def clifford_basis():
    ident, s1, s2, s3 = sp.eye(2), sp.Matrix([[0, 1], [1, 0]]), sp.Matrix(
        [[0, -sp.I], [sp.I, 0]]), sp.diag(1, -1)
    kron = sp.kronecker_product
    gamma = [kron(s3, ident)] + [sp.I*kron(s1, s) for s in (s1, s2, s3)]
    gamma.append(sp.I*kron(s2, ident))
    metric = sp.diag(1, -1, -1, -1, -1)
    for i in range(5):
        for j in range(5):
            assert gamma[i]*gamma[j] + gamma[j]*gamma[i] == 2*metric[i,j]*sp.eye(4)
    pairs = [gamma[i]*gamma[j] for i, j in combinations(range(5), 2)]
    basis = [sp.eye(4), *gamma, *pairs]
    gram = sp.Matrix([[(a*b).trace() for b in basis] for a in basis])
    assert gram.rank() == 16
    kahler = 2*(gamma[1]*gamma[2] - gamma[3]*gamma[4])
    assert kahler.eigenvals() == {0: 2, 4*sp.I: 1, -4*sp.I: 1}
    for v in (sp.Matrix([1, 2*sp.I, 1-sp.I, 3]), sp.Matrix([1, 0, 1, 0])):
        adj = v.H * gamma[0]
        moments = sp.Matrix([(adj*a*v)[0].expand() for a in basis])
        density = sum((a*c for a, c in zip(basis, gram.inv()*moments)), sp.zeros(4))
        assert density == (v*adj).applyfunc(sp.expand)
        current = moments[1:6, :]
        assert (current.T * metric * current)[0] == moments[0]**2
    assert moments[0] == 0 and current[0] > 0
    print("Neutral Clifford trace rank 16, Kähler eigenspace dimensions 1,2,1, and null and timelike spinor densities recovered exactly.")


def independent_metric():
    """Use direct pullback of a five-metric by an infinitesimal coordinate map."""
    mp.mp.dps = 55
    q = mp.matrix([mp.mpf(1)/7, -mp.mpf(2)/9, mp.mpf(3)/8])
    drift = mp.matrix([mp.mpf(3)/11, -mp.mpf(5)/13, mp.mpf(2)/7])
    def scalar(y):
        return mp.sin(y[0] - y[2]) + y[0]*y[1] + y[2]**3
    def triad(y):
        return mp.matrix([[1+y[0]**2, y[1], 0], [0, mp.exp(y[2]), y[0]],
                          [0, 0, 1+y[1]**2]])
    def differentiate(function, y, i):
        e = mp.matrix([int(k == i) for k in range(len(y))])
        return mp.diff(lambda z: function(y+z*e), 0)
    def grad(y):
        return mp.matrix([differentiate(scalar, y, i) for i in range(3)])
    def angular(y):
        frame = triad(y)
        return frame.T * frame
    def five_metric(p):
        r, y = p[1], p[2:5, :]
        g = mp.zeros(5)
        g[0,0], g[0,1], g[1,0] = -r**2*(1+y[0]**2), 1, 1
        for i in range(3):
            g[0,2+i] = g[2+i,0] = r*drift[i] + r**2*(i+y[2])
        g[2:5,2:5] = angular(y) + r*mp.diag([1, 2, 3])
        return g
    def disp(p):
        r, y = p[1], p[2:5,:]
        return mp.matrix([scalar(y), r*r*mp.cos(y[0]), *(-r*mp.lu_solve(angular(y),grad(y)))])
    def pullback(r, t):
        p = mp.matrix([0, r, *q])
        w = disp(p)
        jac = mp.eye(5)
        for i in range(5):
            e = mp.matrix([int(k == i) for k in range(5)])
            for a in range(5):
                jac[a,i] += t*mp.diff(lambda z: disp(p+z*e)[a],0)
        g = five_metric(p+t*w)
        return jac.T*g*jac
    step = mp.mpf('1e-8')
    cross = (pullback(step,step)-pullback(step,-step)-pullback(-step,step)
             +pullback(-step,-step))/(4*step**2)
    g = angular(q)
    gradient = grad(q)
    raised = mp.lu_solve(g, gradient)
    err = mp.mpf(0)
    for i in range(3):
        for j in range(3):
            hess = differentiate(lambda y: grad(y)[i],q,j)
            for a in range(3):
                hess -= raised[a]*(differentiate(lambda y: angular(y)[a,j],q,i)
                                    +differentiate(lambda y: angular(y)[a,i],q,j)
                                    -differentiate(lambda y: angular(y)[i,j],q,a))/2
            err = max(err,abs(cross[i+2,j+2]+2*hess-drift[i]*gradient[j]-drift[j]*gradient[i]))
    assert err < mp.mpf('1e-13')
    print("Independent five-metric pullback maximum absolute discrepancy:", mp.nstr(err,8))


if __name__ == "__main__":
    horizon_equation()
    clifford_basis()
    independent_metric()
