"""App. B.6: a site at rest next to a moving one.  (1) two-loop term F2 for two coupled sites, exact on a time lattice (tensor algebra of dyn_loops_two.py, sites added);
(2) tree level, full memory: how fast a site at rest is dragged along by a moving neighbour.   Units T = 1: the right-hand side of (E) gets -F1 - F2.
1/chi = X, X_11 = X_22 = 1+kappa, X_12 = -kappa; slopes y1, y2 of g(ln t) at the two sites.
Formula (2.23) of the text (App. B.6): F2(site 2) = 2 chi_21^4 y1^2/(X_22+2 y2)^2 for two time steps.
python3 dyn_loops_rest.py      15 s;  stored output: dyn_loops_rest.out"""
import os
for v in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'NUMBA_NUM_THREADS'): os.environ.setdefault(v, '1')
import numpy as np, numba as nb
from dyn_loops_two import DT, contract, offdiag, fix, ren, propagator, one_loop, lattice, ell


def fullxz(F, B, C, pos, M, x, z):
    A = F[x, :, z][pos.reshape(-1)][:, pos.reshape(-1)].reshape(M, M, M, M); B = B[x, z]; C = C[x, z]
    g = DT('abcd', [(['a', 'b', 'c', 'd'], A), (['ac', 'b', 'd'], B), (['ad', 'b', 'c'], B), (['bc', 'a', 'd'], B), (['bd', 'a', 'c'], B), (['ac', 'bd'], C), (['ad', 'bc'], C)]); return contract(g, offdiag(M, ['ab', 'cd']), '', np.ones(M))


def sigma(G, mu):
    """1/2 V G G V between two sites; first pair of indices at the first site"""
    Z = contract(ren(G, 'pxry'), ren(G, 'xqys'), 'xy', mu); S = DT('pqrs')+Z+Z.rename({'r': 's', 's': 'r'})
    S = S+contract(ren(G, 'pxrs'), ren(G, 'xqrs'), 'x', mu).scale(2)+contract(ren(G, 'pqry'), ren(G, 'pqys'), 'y', mu).scale(2); return S+contract(ren(G, 'pqrs'), ren(G, 'pqrs'), '', mu).scale(2)


def two_loop_sites(G, mu, x, ta, tb=0):
    M = len(mu); n = len(G); r = 0.; S = [[sigma(G[s][t], mu) for t in range(n)] for s in range(n)]

    def f(g, s, *q):
        g = ren(g, s)
        for i, t in q: g = fix(g, i, t, M)
        return g
    for s in range(n):
        for t in range(n):
            r += contract(contract(f(G[x][s], 'ACpq', ('A', ta)), S[s][t], 'pq', mu), f(G[t][x], 'rsCB', ('B', tb)), 'Crs', mu).t[()]+contract(contract(f(G[x][s], 'ABpq', ('A', ta), ('B', tb)), S[s][t], 'pq', mu), f(G[t][x], 'rsAB', ('A', ta), ('B', tb)), 'rs', mu).t[()]
    return float(r)/4


def loops(N, X, y, p=0.):
    q = [lattice(N, lambda u, k=k: -y[k]*ell(np.asarray(u, float))) for k in range(len(y))]; M, w = q[0][0], q[0][1]; f = np.array([z[2] for z in q]); r = np.array([z[3] for z in q])
    P = propagator(f, r, w, X, p=p); n = len(y); G = [[fullxz(*P, M, x, z) for z in range(n)] for x in range(n)]; b0 = P[3][np.arange(M), 0]
    return one_loop(P[0][:, :, :, b0], *P[1:], w, M-2), [two_loop_sites(G, w, x, M-2) for x in range(n)]


@nb.njit(cache=True, fastmath=True)
def drag(N, y1, k, phi0):
    """site 2: 0 = (1+k) g2 - k g1 + J[g2], started at rest; g1 = -y1 (ln m + 1) from m = 1 on; full memory, times m = 1..N"""
    g1 = np.zeros(N+1); g = np.zeros(N+1); e = 0.
    for m in range(1, N+1): g1[m] = -y1*e; e += 1./m                                         # g1(m) = -y1 H_(m-1)
    g[1] = 0.
    for m in range(2, N+1):
        s = 0.
        for q in range(2, m): s += (g[m-q]-g[m-q+1])*g[q]
        a = g[1]+g[1]+1+k; b = k*g1[m]+g[m-1]*g[1]+s; x = g[m-1]                                # (1+k) x + 2 g(1) x - x^2 = b
        for _ in range(80): x -= (a*x-x*x-b)/(a-2*x)
        g[m] = x
    return g


if __name__ == '__main__':
    k = 1.; X = np.array([[1+k, -k], [-k, 1+k]]); c = np.linalg.inv(X); print(f'kappa={k}: chi =', c.round(4).tolist())
    print('check, two sites that are not coupled (chi=1), slopes 3 and 5:', loops(2, np.eye(2), (3., 5.)), '; one site:', loops(2, np.eye(1), (3.,)), loops(2, np.eye(1), (5.,)))
    print('steps   y1      y2     F1(1)       F1(2)       F2(1)       F2(2)     formula for F2(2)')
    Y = (1000, 333), (1000, 33.3), (1000, 10), (1000, 3.3), (1000, 0), (5000, 0), (1000, 44), (1.5, 0)
    for N, ys, p in ((2, Y, 0.), (2, ((300, 0),), 0.), (3, ((300, 0), (1000, 0), (1000, 44), (1.5, 0)), 0.), (5, ((100, 0), (300, 0), (300, 25), (1.5, 0)), 30.), (8, ((100, 0), (300, 0), (300, 25), (1.5, 0)), 30.)):
        for y1, y2 in ys: F1, F2 = loops(N, X, (y1, y2), p); print(f'{N:3d} {y1:7g} {y2:7g}  {F1[0]:10.4g}  {F1[1]:10.4g}  {F2[0]:10.4g}  {F2[1]:10.4g}   {2*c[1, 0]**4*y1**2/(X[1, 1]+2*y2)**2:10.4g}', flush=True)
    print('\nsite 2 at rest at the start, site 1 with constant slope y1 (tree level, full memory, kappa=1).  Slope y2 of site 2, estimate (kappa y1 ln t/zeta(2))^(1/2), and the formula for F2 with this y2, relative to y1^2 and y2^2')
    N = 3000; z2 = np.pi**2/6
    for y1 in (100., 1000., 10000.):
        g = drag(N, y1, k, 0.)
        for m in (4, 10, 30, 100, 300, 1000, 2900):
            a, b = int(m/1.15), int(np.ceil(m*1.15)); a = max(a, 1); b = min(max(b, a+1), N); y2 = -(g[b]-g[a])/(ell(b)-ell(a)); F = 2*c[1, 0]**4*y1**2/(X[1, 1]+2*y2)**2
            print(f'  y1={y1:7g} ln t={np.log(m):5.2f}  y2={y2:7.1f}  estimate {np.sqrt(k*y1*np.log(m)/z2):7.1f}   F2/y1^2={F/y1**2:.1e}  F2/y2^2={F/y2**2:.1e}')
