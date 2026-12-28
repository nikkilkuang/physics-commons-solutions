"""Theorem 3 (all or nothing), exact arithmetic (characters of S_n from the Murnaghan-Nakayama rule below).

Part 1: truncated sums violate positivity at finite k.  Moments m_n = Tr rho_R^n for R = C^k, black hole dimension D:
          full:     (1/(kD)^n) sum_{pi in S_n} k^{c(pi^-1 z)} D^{c(pi)}            (w = 1)
          Hawking:  k^{1-n}
          trunc:    k^{1-n} + D^{1-n}  (Hawking + fully connected only), m_1 = 1
        Test: Hankel determinant m_1 m_3 - m_2^2 >= 0 (Cauchy-Schwarz for a positive operator).
Part 2: scan of all multiplicative weights w(cycle type) = prod w_j, w_j in {0,+1,-1} (j = 2..n), for the operator
          P_n(w) = sum_{pi in S_n} w(pi) D^{c(pi)} pi   on (C^k)^{(x) n}, k >= n.
        P_n >= 0 iff every character coefficient chat_lambda = sum_pi w(pi) D^{c(pi)} chi_lambda(pi) is >= 0
        (positivity of the n-fold inner product).

usage: check3_all_or_nothing.py 1 | 2 D nmax
"""

import itertools, sys
from fractions import Fraction as Fr
from functools import lru_cache
from math import factorial


def partitions(n, m=None):
    m = n if m is None else m
    if n == 0:
        yield ()
        return
    for a in range(min(n, m), 0, -1):
        for r in partitions(n - a, a):
            yield (a,) + r


@lru_cache(None)
def chi(lam, mu):  # Murnaghan-Nakayama with beta numbers
    if not mu:
        return 1
    r, rest = mu[0], mu[1:]
    L = len(lam)
    beta = [lam[i] + L - 1 - i for i in range(L)]
    s = 0
    for i, b in enumerate(beta):
        c = b - r
        if c >= 0 and c not in beta:
            sign = (-1) ** sum(1 for x in beta if c < x < b)
            nb = sorted([x for j, x in enumerate(beta) if j != i] + [c], reverse=True)
            nl = tuple(v for v in (nb[j] - (L - 1 - j) for j in range(L)) if v > 0)
            s += sign * chi(nl, rest)
    return s


def classsize(mu):
    z = 1
    for a in set(mu):
        m = mu.count(a)
        z *= a**m * factorial(m)
    return factorial(sum(mu)) // z


def part1():
    from sympy import symbols, factor, simplify

    k, D = symbols('k D', positive=True)

    def cyc(p):
        seen = set()
        c = 0
        for i in range(len(p)):
            if i not in seen:
                c += 1
                while i not in seen:
                    seen.add(i)
                    i = p[i]
        return c

    def full(n):
        z = [(i + 1) % n for i in range(n)]
        t = 0
        for p in itertools.permutations(range(n)):
            inv = [0] * n
            for i in range(n):
                inv[p[i]] = i
            t += k ** cyc([inv[z[i]] for i in range(n)]) * D ** cyc(p)
        return t / (k * D) ** n

    f = [full(n) for n in (1, 2, 3)]
    # normalisation Tr G fluctuates: E[(Tr rho)^2] != 1, so compare the un-normalised planar part as well
    pl = [1, 1 / k + 1 / D, 1 / k**2 + 3 / (k * D) + 1 / D**2]
    tr = [1, 1 / k + 1 / D, 1 / k**2 + 1 / D**2]
    print('m1*m3-m2^2  planar, all weights one :', factor(simplify(pl[0] * pl[2] - pl[1] ** 2)))
    print('m1*m3-m2^2  Hawking + fully connected:', factor(simplify(tr[0] * tr[2] - tr[1] ** 2)))
    print('exact m3 (w=1, incl. crossing) - planar:', factor(simplify(f[2] - pl[2])))


def scan(D, nmax):
    surv = [()]  # w_2, w_3, ...
    for n in range(2, nmax + 1):
        parts = list(partitions(n))
        cs = {mu: classsize(mu) for mu in parts}
        new = []
        ch = {lam: [chi(lam, mu) for mu in parts] for lam in parts}
        for w in surv:
            for wn in (0, 1, -1):
                ww = w + (wn,)
                wt = []
                for mu in parts:
                    x = 1
                    for a in mu:
                        if a > 1:
                            x *= ww[a - 2]
                    wt.append(x * D ** len(mu) * cs[mu])
                if all(sum(a * b for a, b in zip(wt, ch[lam])) >= 0 for lam in parts):
                    new.append(ww)
        surv = new
        print('D=%d n=%2d survivors %d' % (D, n, len(surv)), surv if len(surv) <= 6 else '', flush=True)
    return surv


if __name__ == '__main__':
    if sys.argv[1] == '1':
        part1()
    else:
        scan(int(sys.argv[2]), int(sys.argv[3]))
