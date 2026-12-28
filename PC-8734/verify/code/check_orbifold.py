"""Boundary conditions of the symmetric orbifold X^N/S_N for which the error of Theorem 2 is uniform in c = N c_X.

A boundary condition u of X, taken for all N copies, and an irreducible representation rho of S_N give a boundary condition of X^N/S_N with
    Z_rho(q) = (1/N!) sum_sigma chi_rho(sigma)^2 prod_(cycles of length l) Z_u(l; q),   g_rho = g_u^N d_rho/sqrt(N!)        (arXiv:2110.05491, Section 3 and 4.1.1).
Checked for all rho with N <= NMAX: (i) Z_rho has non-negative integer multiplicities and one ground state, (ii) 1 <= Z_rho/ground state <= (Z_u/ground state)^N,
(iii) g_rho from the limit of a long closed channel, (iv) max_rho d_rho >= sqrt(N!/p(N)), so that log g_rho - N log g_u = O(sqrt N) for this rho.
X = four free bosons and four free fermions with Dirichlet conditions (T^4, c = 6, momentum and winding modes left out), and X = Ising with the fixed condition (c = 1/2).

Usage: python3 check_orbifold.py [NMAX = 10]        (a few seconds)
"""
import json, math, sys
from fractions import Fraction
from functools import lru_cache
import numpy as np

def partitions(n, m=None):
    m = n if m is None else m
    if n == 0: yield (); return
    for k in range(min(n, m), 0, -1):
        for p in partitions(n - k, k): yield (k,) + p
@lru_cache(None)
def chi(lam, mu):                                                                 # character of the representation lam on the cycle type mu (Murnaghan-Nakayama, with first-column hook lengths)
    if not mu: return 1
    b = [lam[i] + len(lam) - 1 - i for i in range(len(lam))]; k, out = mu[0], 0
    for i, x in enumerate(b):
        y = x - k
        if y >= 0 and y not in b:
            sign = (-1)**sum(y < z < x for z in b); c = sorted([z for j, z in enumerate(b) if j != i] + [y], reverse=True); out += sign*chi(tuple(v for v in (c[j] - (len(c) - 1 - j) for j in range(len(c))) if v > 0), mu[1:])
    return out
def size(mu): return math.prod(k**mu.count(k)*math.factorial(mu.count(k)) for k in set(mu))      # order of the centralizer

M = 24                                                                            # q-series in powers of q^(1/2) up to q^(M/2)
def mul(a, b): c = [0]*(M + 1); [c.__setitem__(i + j, c[i + j] + x*y) for i, x in enumerate(a) if x for j, y in enumerate(b[:M + 1 - i]) if y]; return c
def series(X, l):                                                                 # Tr (-1)^((l-1)F) q^(l L_0) over the states of the strip of X; the energies are in units of 1/2
    s = [1] + [0]*M
    if X == 'T4':
        for _ in range(4):
            for n in range(1, M + 1):
                if l*(2*n - 1) <= M: s = mul(s, [1] + [0]*(l*(2*n - 1) - 1) + [(-1)**(l - 1)] + [0]*(M - l*(2*n - 1)))
                if 2*l*n <= M: s = mul(s, [int(j % (2*l*n) == 0) for j in range(M + 1)])
    else:                                                                         # vacuum character of the Ising model, (1/2)[prod(1 + q^(n-1/2)) + prod(1 - q^(n-1/2))]
        a, b = [1] + [0]*M, [1] + [0]*M
        for n in range(1, M + 1):
            if l*(2*n - 1) <= M: e = [0]*(l*(2*n - 1) - 1); r = [0]*(M - l*(2*n - 1)); a, b = mul(a, [1] + e + [1] + r), mul(b, [1] + e + [-1] + r)
        s = [(x + y)//2 for x, y in zip(a, b)]
    return s
def number(X, l, w):                                                              # the same trace with the ground-state energy, for q = exp(-w)
    n = np.arange(1, 20000); q = l*w; F = (-1)**(l - 1)
    if X == 'T4': return math.exp(q/4)*math.exp(4*float(np.sum(np.log1p(F*np.exp(-q*(n - .5))) - np.log1p(-np.exp(-q*n)))))
    return math.exp(q/48)*.5*(math.exp(float(np.sum(np.log1p(np.exp(-q*(n - .5)))))) + math.exp(float(np.sum(np.log1p(-np.exp(-q*(n - .5)))))))

if __name__ == '__main__':
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 10; out = []
    for X, c in (('T4', 6), ('Ising', .5)):
        S = {l: series(X, l) for l in range(1, nmax + 1)}
        w0 = .02; lg = .5*(math.log(number(X, 1, w0)) - 4*math.pi**2*c/(24*w0)) + (0 if X == 'Ising' else 0)       # log g_u from Z_u -> g_u^2 exp(4 pi^2 c/(24 w)), for a theory without zero modes
        for N in range(2, nmax + 1):
            P = list(partitions(N)); assert sum(chi(r, (1,)*N)**2 for r in P) == math.factorial(N)
            prod = {}
            for mu in P:
                a = [1] + [0]*M
                for l in mu: a = mul(a, S[l])
                prod[mu] = a
            top = [1] + [0]*M
            for _ in range(N): top = mul(top, S[1])
            worst = 0; Zu = number(X, 1, math.pi)*math.exp(-math.pi*c/24)
            for r in P:
                z = [sum(Fraction(chi(r, mu)**2*prod[mu][k], size(mu)) for mu in P) for k in range(M + 1)]
                assert z[0] == 1 and all(x.denominator == 1 and 0 <= x <= y for x, y in zip(z, top))                 # integers, one ground state, at most the multiplicity in H_u^N at every level
                Z = sum(chi(r, mu)**2/size(mu)*math.prod(number(X, l, math.pi) for l in mu)*math.exp(-math.pi*c*N/24) for mu in P)   # q = exp(-pi): a square annulus
                assert 1 - 1e-12 <= Z <= Zu**N*(1 + 1e-12); worst = max(worst, math.log(Z)/N)
            r = max(P, key=lambda r: chi(r, (1,)*N)); d = chi(r, (1,)*N); gap = math.log(d) - .5*math.lgamma(N + 1); assert gap >= -.5*math.log(len(P)) - 1e-12
            w = .02; Zs = sum(chi(r, mu)**2/size(mu)*math.exp(sum(math.log(number(X, l, w)) - 4*math.pi**2*c/(24*w) for l in mu)) for mu in P); g = .5*math.log(Zs)
            out.append(dict(X=X, N=N, representations=len(P), largest=list(r), d=d, shift=gap, trivial=-.5*math.lgamma(N + 1), log_g_minus_N_log_gu=g - N*lg, logZ_per_copy=worst, logZu=math.log(Zu)))
            print(f'{X}, N = {N}: {len(P)} representations, integers, one ground state; square annulus: largest (log Z_rho)/N = {worst:.4f} <= log Z_u = {math.log(Zu):.4f} (ground state taken out); '
                  f'largest d_rho = {d}: log g_rho - N log g_u = {gap:.3f} (closed channel: {g - N*lg:.3f}; bound -{.5*math.log(len(P)):.3f}), trivial representation {-.5*math.lgamma(N + 1):.3f}', flush=True)
    json.dump(out, open('../data/orbifold.json', 'w'))
