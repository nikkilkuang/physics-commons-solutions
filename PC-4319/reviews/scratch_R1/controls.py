"""Referee R1: (i) signature of the principal symbol of L on symmetric 2-tensors in dimension 4 and on static tensors with static covectors;
(ii) negative control for uniform_test_fd.py: dropping the term +3k from (3.2) must (and does) destroy the uniform estimate."""
import numpy as np
from uniform_test_fd import build, norm
def symbol(xi, static=False):
    B = [(i, j) for i in range(4) for j in range(i, 4)]
    if static: B = [(i, j) for (i, j) in B if not (i == 0 and j > 0)]
    M = []
    for (i, j) in B:
        k = np.zeros((4, 4)); k[i, j] = k[j, i] = 1 if i == j else 1/np.sqrt(2)
        t = np.trace(k); q = xi@k@xi; x2 = xi@xi
        s = .5*x2*k+.5*np.outer(xi, xi)*t-.5*(x2*t-q)*np.eye(4)
        M.append([s[a, b]*(1 if a == b else np.sqrt(2)) for (a, b) in B])
    return np.array(M)
xi = np.array([.3, -.5, .1, .8]); xi /= np.linalg.norm(xi)
S = symbol(xi); print('symbol symmetric:', np.allclose(S, S.T), ' eigenvalues (4d):', np.round(np.linalg.eigvalsh(S), 6))
xi = np.array([0, -.5, .1, .8]); xi /= np.linalg.norm(xi)
print('static tensors, static covector:', np.round(np.linalg.eigvalsh(symbol(xi, True)), 6))
ms = [1e-2, 1e-3, 1e-4, 1e-5]
for (l, par) in [(0, 'even'), (1, 'odd'), (2, 'odd'), (2, 'even'), (3, 'even')]:
    print('without the 3k term, l=%d %s, nu=-0.1:' % (l, par), ' '.join('%.3g' % norm(build(m, l, par, 24, -0.1, cosm=0.0))[0] for m in ms), flush=True)
