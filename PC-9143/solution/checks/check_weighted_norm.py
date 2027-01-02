"""Direct numerical test of the central estimate (Proposition 5.4) for an open quantum map with a smooth cutoff.

Map: five-strip baker map, the strips 1 and 3 (of 0..4) are kept: (q,p) -> (5q-a, (p+a)/5), a = 1, 3.  The trapped set is C x C,
C = {sum a_j 5^-j, a_j in {1,3}} inside [1/4,3/4], at positive distance from all discontinuities, so smooth cutoffs remove them.
Return time t = 1 on strip 1 and t = 2 on strip 3, amplitude exp(beta t).  Here
   s0 = log 2/log 5 = 0.4307,   exp(Pr_beta) = (exp(2 beta) + exp(4 beta))/5.
With Xi = T(w)^(1/2), w = [(d_+ + sigma)/(d_- + sigma)]^2, sigma = N^(-1/2) (2 pi h = 1/N), the proof gives
   Q(N,n) = ||Xi A^n Xi^-1||_HS^2 = tr(T A^n T^-1 (A^n)^*)  <~  C N^(s0+) exp(n Pr_beta)     (N^(0+) from the choice of sigma, r)
as long as 5^n <~ N^(1/2); without the weight one only has ||A^n||_HS^2 ~ N * (area of points that stay n steps).
The script prints Q(N,n)/(N^s0 exp(n Pr_beta)), which must stay bounded.  For these N the quotient still grows slowly, because sigma is not
yet small compared with the distance from T to the edges of the cutoffs.  This is tested with the classical n-step formula
   Q_cl(N,n) = N * int w(rho_n)/w(rho) |amplitude along the orbit|^2 drho        (a product of one-dimensional integrals for each word):
Q/Q_cl must be nearly independent of N, and Q_cl/(N^s0 exp(n Pr_beta)) must be bounded for large N.
"""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ.setdefault(_v, '2')     # few BLAS threads, also when the script is run alone
import itertools
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import numpy as np
from scipy.linalg import cho_factor, cho_solve

beta = 0.15
s0 = np.log(2) / np.log(5)
lam = (np.exp(2 * beta) + np.exp(4 * beta)) / 5


def step(x):                                  # smooth step, 0 for x <= 0, 1 for x >= 1
    f = lambda y: np.where(y > 0, np.exp(-1 / np.maximum(y, 1e-12)), 0.0)
    return f(x) / (f(x) + f(1 - x))


def bump(x, a, b, c, d):                      # 0 outside [a,d], 1 on [b,c]
    return step((x - a) / (b - a)) * step((d - x) / (d - c))


def dist_cantor(x, depth=12):                 # distance to C, exact up to 5^-depth
    c = np.array([0.5])
    for j in range(1, depth + 1):
        c = np.concatenate([c - 5.0 ** -j, c + 5.0 ** -j])
    c = np.sort(c)                            # centres of the intervals of generation `depth`; centre = sum (a_j-2)5^-j + 1/2
    i = np.clip(np.searchsorted(c, x), 1, len(c) - 1)
    return np.minimum(np.abs(x - c[i - 1]), np.abs(x - c[i]))


def dft(M):
    j = np.arange(M) + 0.5
    return np.exp(-2j * np.pi * np.outer(j, j) / M) / np.sqrt(M)


def amp(q):
    return bump(q, .205, .24, .36, .395) * np.exp(beta) + bump(q, .605, .64, .76, .795) * np.exp(2 * beta)


def chi(p):
    return bump(p, .05, .24, .76, .95)


def classical(n, Ns, M=60000):
    """Q_cl(N,n)/(N^s0 lam^n) for all N in Ns."""
    x = (np.arange(M) + 0.5) / M
    D, tot = dist_cantor(x, 10), dict.fromkeys(Ns, 0.0)
    for word in itertools.product((1, 3), repeat=n):
        p, P, q, R = x, np.ones(M), x, np.ones(M)
        for a in word:
            P, p = P * chi(p) ** 2, (p + a) / 5                     # initial p -> final p
        for a in reversed(word):
            q = (q + a) / 5                                         # final q -> initial q
            R = R * amp(q) ** 2
        dp, dq = dist_cantor(p, 10), dist_cantor(q, 10)
        for N in Ns:
            g = N ** -0.5
            tot[N] += np.mean(P * ((dp + g) / (D + g)) ** 2) * np.mean(R * ((dq + g) / (D + g)) ** 2)
    return [N * 5.0 ** -n * tot[N] / (N ** s0 * lam ** n) for N in Ns]


def model(N):
    M = N // 5
    q = (np.arange(N) + 0.5) / N
    F, f = dft(N), dft(M)
    X = F.conj().T @ (chi(q)[:, None] * (F * amp(q)[None, :]))      # chi(p) amp(q)
    Y = np.zeros((N, N), complex)
    for a in range(5):
        Y[a * M:(a + 1) * M] = f @ X[a * M:(a + 1) * M]
    return q, F.conj().T @ Y


def antiwick(N, q, a, b):
    """T(w) for w(q0,p0) = a(p0) b(q0) with periodised Gaussian coherent states (half-integer lattice: psi(q+1) = -psi(q))."""
    L = int(np.ceil(2.6 * np.sqrt(N)))
    g = (np.arange(L) + 0.5) / L
    n = (2 * N) ** 0.25 / np.sqrt(N)                                # normalisation of exp(-pi N x^2) on the lattice
    G = {m: n * np.exp(-np.pi * N * (q[:, None] + m - g[None, :]) ** 2) for m in (-1, 0, 1)}
    k = np.arange(-3 * N, 3 * N + 1)
    ahat = np.exp(2j * np.pi * np.outer(k, g)) @ a(g)               # sum over p0
    idx = np.arange(N)[:, None] - np.arange(N)[None, :]
    T = np.zeros((N, N), complex)
    for m in G:
        for l in G:
            if abs(m - l) <= 2:
                T += (-1) ** (m + l) * ((G[m] * b(g)[None, :]) @ G[l].T) * ahat[idx + N * (m - l) + 3 * N]
    return T * N / L ** 2


def measure(N):
    """Q(N,n) and ||A^n||_HS^2 for n = 1..4."""
    t0 = time.time()
    q, A = model(N)
    sig = N ** -0.5
    T = antiwick(N, q, lambda p: (dist_cantor(p) + sig) ** 2, lambda x: (dist_cantor(x) + sig) ** -2.0)
    c = cho_factor((T + T.conj().T) / 2, lower=True)
    B, Q, U = np.eye(N), [], []
    for n in range(1, 5):
        B = A @ B
        Q.append(float(np.real(np.sum((T @ B) * cho_solve(c, B.conj().T).T))))     # tr(T B T^-1 B^*)
        U.append(float(np.linalg.norm(B) ** 2))
    return Q, U, time.time() - t0


def unit_error(N):
    one = lambda x: np.ones_like(x)
    return float(np.abs(antiwick(N, (np.arange(N) + 0.5) / N, one, one) - np.eye(N)).max())


long = '--long' in sys.argv
Ns = [500, 1000, 2000, 4000] if long else [500, 1000, 1500]
with ThreadPoolExecutor(1 if long else 3) as pool:        # numpy releases the GIL in the matrix operations
    jobs = [pool.submit(measure, N) for N in reversed(Ns)]
    print(f'resolution of identity: |T(1)-I| = {unit_error(500):.1e}')
    out = [j.result() for j in reversed(jobs)]
res, un = {}, {}
for N, (Q, U, sec) in zip(Ns, out):
    for n in range(1, 5):
        res[N, n], un[N, n] = Q[n - 1], U[n - 1]
    print(f'N = {N:5d} ({sec:5.1f} s): Q/(N^s0 e^(n Pr)) =', ' '.join(f'{res[N, n] / (N ** s0 * lam ** n):7.3f}' for n in range(1, 5)),
          '   unweighted:', ' '.join(f'{un[N, n] / (N ** s0 * lam ** n):7.3f}' for n in range(1, 5)))
print(f's0 = {s0:.4f}, exp(Pr_beta) = {lam:.4f}')
ok = True
for n in range(1, 4):
    cl = classical(n, Ns)
    obs = [res[N, n] / (N ** s0 * lam ** n) for N in Ns]
    ratio = [o / c for o, c in zip(obs, cl)]
    print(f'n = {n}: classical', ' '.join(f'{c:.3f}' for c in cl), '  observed/classical', ' '.join(f'{r:.3f}' for r in ratio))
    ok &= max(ratio) / min(ratio) < 1.08
far = classical(4, [10 ** 4, 10 ** 5, 10 ** 6])
print('n = 4, N = 10^4, 10^5, 10^6: classical', ' '.join(f'{c:.3f}' for c in far))
ok &= max(far) / min(far) < 1.05
for n in (2, 3):
    a, b = (np.polyfit(np.log(Ns), [np.log(t[N, n]) for N in Ns], 1)[0] for t in (res, un))
    print(f'n = {n}: fitted exponent of N over this range: weighted {a:.3f}, unweighted {b:.3f}')
    ok &= b > 0.9 and a < 0.6
print('OK' if ok else 'FAILED')
sys.exit(0 if ok else 1)
