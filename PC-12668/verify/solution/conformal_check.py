"""Compare the conformal trial with the trace-free tensor/flux form.

All component formulas omit the common factor exp(-h*x+2i*psi).
This permits exact rational-function tests of the constraint.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
import sympy as sp


def check(k):
    x = sp.Symbol('x', positive=True)
    h = 1 - 1/k**2
    p = k*(1-x) + x/k
    B, e = p**2/4, sp.sqrt(3)/4
    b = e/B
    G = [p**2/(4*x*(1-x)), k**3*x/p, (1-x)/(k**3*p)]
    inv = [1/s for s in G]

    def partial(i, field):
        if i == 0:
            return sp.diff(field, x) - h*field
        if i == 1:
            return 2*sp.I*field
        return sp.S.Zero

    def connection(a, i, j):
        return sp.factor(inv[a]/2 * (
            (sp.diff(G[a], x) if i == 0 and a == j else 0)
            + (sp.diff(G[a], x) if j == 0 and a == i else 0)
            - (sp.diff(G[i], x) if a == 0 and i == j else 0)))

    gamma = [[[connection(a, i, j) for j in range(3)]
              for i in range(3)] for a in range(3)]
    w, P = x, -x
    Z = -3*w/(2*sp.I)
    H = sp.Matrix(3, 3, lambda i, j: (
        (2*w*G[i] if i == j else 0)
        + (G[j]*partial(i, Z) if j == 1 else 0)
        + (G[i]*partial(j, Z) if i == 1 else 0)))
    assert sp.factor(sum(inv[i]*H[i, i] for i in range(3))) == 0
    D = np.empty((3, 3, 3), dtype=object)
    for a, i, j in np.ndindex(3, 3, 3):
        D[a, i, j] = sp.factor(partial(a, H[i, j]) - sum(
            gamma[l][a][i]*H[l, j] + gamma[l][a][j]*H[i, l] for l in range(3)))
    divH = [sp.factor(sum(inv[j]*D[j, j, i] for j in range(3))) for i in range(3)]
    lap = sp.factor(sum(partial(i, inv[i]*partial(i, w)) for i in range(3)))
    ell = 2*w - 3*lap/(4*b**2)
    X = [0, sp.factor(b*(ell-3*w)/(2*sp.I)), 0]

    constraint_current = [sp.factor(B*inv[i]*(partial(i, P)-divH[i])+4*e*X[i])
                          for i in range(3)]
    residual = sum(partial(i, constraint_current[i]) for i in range(3))
    assert sp.factor(residual) == 0

    # Use conjugates, also for entries with arbitrary sign on the integration interval.
    sq = lambda val: val*sp.conjugate(val)
    normH = sum(inv[i]*inv[j]*sq(H[i, j]) for i, j in np.ndindex(3, 3))
    deriv = sum(inv[a]*inv[i]*inv[j]*sp.conjugate(D[a, i, j])*(
        D[a, i, j]/2 - D[i, a, j]) for a, i, j in np.ndindex(3, 3, 3))
    divX = sum(partial(i, X[i]) for i in range(3))
    normgrad = sum(inv[i]*sq(partial(i, w)) for i in range(3))
    kinetic = normH/2 + 4*sum(G[i]*sq(X[i]) for i in range(3))
    tensor = B*(deriv - 2*b**2*normH/3 + normgrad + 4*sq(divX))
    conformal = -9*B*normgrad + 6*w**2 + sp.Rational(9, 4)*B*sq(lap)/b**2
    moments = sp.lambdify(x, [sp.factor(v) for v in (tensor, conformal, kinetic)],
                          'numpy', cse=True)
    def integrate(n):
        y, weights = leggauss(n)
        nodes = (1+y)/2
        values = moments(nodes)
        return np.array([np.dot(weights * np.exp(-2*float(h)*nodes)/2, v)
                         for v in values])

    N, shortcut, K = integrate(100)
    assert np.max(abs(integrate(64)-[N, shortcut, K])) < 4e-11*max(1, K)
    assert abs(N-shortcut) < 2e-11*max(1, abs(N))
    assert K > 0 and (k == 1 or N < 0)
    print(f'k={float(k):g}: full divergence constraint zero, '
          f'N(19)={N:.12g}, N(20)={shortcut:.12g}, K={K:.12g}')


if __name__ == '__main__':
    for shape in (sp.Integer(1), sp.Rational(5, 4), sp.Integer(2), sp.Integer(4)):
        check(shape)
