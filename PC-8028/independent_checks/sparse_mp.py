"""End-to-end check of solution.md (15)-(17) on actual random signed r-XOR instances
(reviewer's own code; independent of the run's tree samplers).

Predicate f(x) = (1 + x_1...x_r)/2 with independent literal signs, so f_a(x) = (1+e_a prod x)/2,
E f = 1/2, xi(t) = t^r/4, V(t) = r t^(r-1)/4.  Messages (16), readout (17), K field steps.
Readout g(G_1..G_K) = E[sgn(c . G + c_{K+1} G')| G_1..G_K] = erf(c.G / (sqrt2 c_{K+1})), so every
conditional mean g_j and q_j, E[g G_j] are explicit.  Prediction (11):
    sqrt(alpha) (fraction - 1/2) -> C(g) = sum_{j=1}^{K-1} sqrt(d_j) E[g G_{j+1}].
Usage: python -I sparse_mp.py r K alpha n seed c1 ... c_{K+1}
"""
import sys
import numpy as np
from scipy.special import erf

r, K, alpha, n, seed = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
c = np.array([float(a) for a in sys.argv[6:6 + K + 1]])
assert len(c) == K + 1
V = lambda q: r * q ** (r - 1) / 4.0
tot = np.sum(c ** 2)
# q_j = E[g_j^2] = (2/pi) arcsin(sum_{i<=j} c_i^2 / tot), j = 1..K (q_K is that of the readout)
q = np.array([0.0] + [2 / np.pi * np.arcsin(np.sum(c[:j] ** 2) / tot) for j in range(1, K + 1)])
d = np.array([np.nan] + [V(q[j]) - V(q[j - 1]) for j in range(1, K)])  # d_1..d_{K-1}
EgG = np.sqrt(2 / np.pi) * c[:K] / np.sqrt(tot)                       # E[g G_j], j=1..K
C_pred = float(np.sum(np.sqrt(d[1:K]) * EgG[1:K]))


def gj(j, cols):
    """g_j(G_1..G_j) = erf(sum_{i<=j} c_i G_i / sqrt(2 sum_{i>j} c_i^2))."""
    lin = sum(c[i] * cols[i] for i in range(j))
    return erf(lin / np.sqrt(2 * np.sum(c[j:] ** 2)))


rng = np.random.default_rng(seed)
m = int(round(alpha * n))
idx = rng.integers(0, n, size=(m, r))
e = rng.choice([-1.0, 1.0], size=(m, r)).prod(1)          # product of literal signs
srt = np.sort(idx, 1)
good = np.all(srt[:, 1:] != srt[:, :-1], axis=1)          # clauses with distinct vertices
S = rng.standard_normal(n)
sa = 1 / np.sqrt(alpha)


def others_prod(Z):
    pre = np.ones_like(Z)
    suf = np.ones_like(Z)
    for i in range(1, r):
        pre[:, i] = pre[:, i - 1] * Z[:, i - 1]
    for i in range(r - 2, -1, -1):
        suf[:, i] = suf[:, i + 1] * Z[:, i + 1]
    return pre * suf


Sdir = S[idx]
Udir = [None, Sdir]          # Udir[1] = seed column, Udir[j] = U^j for j>=2
Ufull = [None, S]
Hdir_prev = np.zeros((m, r))
Hfull_prev = np.zeros(n)
Z = gj(1, [Sdir])
for j in range(1, K):
    contrib = (e * good)[:, None] * others_prod(Z) / 2 * sa  # D_{v;a} f_a(Z^j) / sqrt(alpha)
    Hfull = np.bincount(idx.ravel(), weights=contrib.ravel(), minlength=n)
    Hdir = Hfull[idx] - contrib
    Udir.append((Hdir - Hdir_prev) / np.sqrt(d[j]))
    Ufull.append((Hfull - Hfull_prev) / np.sqrt(d[j]))
    Hdir_prev, Hfull_prev = Hdir, Hfull
    if j + 1 < K:
        Z = gj(j + 1, Udir[1:j + 2])
F = gj(K, Ufull[1:K + 1])
sigma = np.where(rng.random(n) < (1 + F) / 2, 1.0, -1.0)
frac_round = float(np.mean((1 + e * sigma[idx].prod(1)) / 2))
frac_ml = float(np.mean((1 + e * F[idx].prod(1)) / 2))
emp_q = [float(np.mean(gj(j, Ufull[1:j + 1]) ** 2)) for j in range(1, K + 1)]
emp_var = [float(np.var(Ufull[j])) for j in range(2, K + 1)]
print(f"r={r} K={K} alpha={alpha:g} n={n} seed={seed} c={c.tolist()}")
print(f"  predicted C(g) = {C_pred:.5f}   q = {np.round(q[1:], 5).tolist()}  emp q = {np.round(emp_q, 5).tolist()}"
      f"  Var(U^j) emp = {np.round(emp_var, 4).tolist()}")
print(f"  sqrt(alpha)(frac-1/2): rounded {np.sqrt(alpha) * (frac_round - 0.5):.5f}"
      f"   multilinear {np.sqrt(alpha) * (frac_ml - 0.5):.5f}   (repeated-vertex clauses {1 - good.mean():.2e})")
