"""Reviewer's own Burnside count (written from scratch) of unlabeled simple graphs on n vertices
with every degree in [DMIN, DMAX], by number of edges.
usage: my_burnside.py n [dmin dmax]
"""
import sys
from math import gcd, comb, factorial
from fractions import Fraction
from collections import defaultdict

def partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield []
        return
    for k in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - k, k):
            yield [k] + rest

def z_lambda(lam):
    z = 1
    cnt = defaultdict(int)
    for l in lam:
        cnt[l] += 1
    for l, m in cnt.items():
        z *= l ** m * factorial(m)
    return z

def padd(a, b, shift, mult, hs=0):
    # a += mult * x^shift * b   (polys as dicts)
    for e, c in b.items():
        k = (e[0] + shift, e[1] + hs); a[k] = a.get(k, 0) + mult * c

def fixed_count(lam, dmin, dmax):
    """Polynomial (dict edges->count) of lam-invariant graphs with degrees in [dmin,dmax]."""
    # state: tuple of sorted ((length, degree), count) ; value: poly dict
    init = defaultdict(int)
    for l in lam:
        init[(l, 0)] += 1
    start = tuple(sorted(init.items()))
    layer = {start: {(0, 0): 1}}
    total = {}
    while layer:
        nxt = {}
        for state, poly in layer.items():
            if not state:
                padd(total, poly, 0, 1, 0)
                continue
            # pick the class with smallest (length, degree)
            (l, d), c = state[0]
            rest = list(state[1:]) + ([((l, d), c - 1)] if c > 1 else [])
            rest.sort()
            # enumerate connection choices to each remaining class
            # partial: list of (deg_i, edges, weight, newclasses dict)
            partial = [(d, 0, 1, defaultdict(int))]
            for (m, e), cc in rest:
                g = gcd(l, m); ci = m // g; cj = l // g; eo = l * m // g  # per-orbit contribution to i, to j; edges per orbit
                new_partial = []
                for (di, ed, w, nc) in partial:
                    # distribute cc cycles among k = 0..g orbits each
                    def rec(kidx, remaining, di2, ed2, w2, assign):
                        if kidx > g:
                            if remaining == 0:
                                nc2 = defaultdict(int, nc)
                                for k, num in assign:
                                    if num:
                                        nc2[(m, e + k * cj)] += num
                                new_partial.append((di2, ed2, w2, nc2))
                            return
                        k = kidx
                        maxnum = remaining
                        for num in range(0, maxnum + 1):
                            if num and (e + k * cj > dmax or di2 + num * k * ci > dmax):
                                break
                            rec(kidx + 1, remaining - num, di2 + num * k * ci, ed2 + num * k * eo,
                                w2 * comb(remaining, num) * comb(g, k) ** num, assign + [(k, num)])
                    rec(0, cc, di, ed, w, [])
                partial = new_partial
            # internal orbits of cycle i
            a_max = (l - 1) // 2
            for (di, ed, w, nc) in partial:
                for a in range(a_max + 1):
                    for b in ((0, 1) if l % 2 == 0 else (0,)):
                        dfin = di + 2 * a + b
                        if dfin < dmin or dfin > dmax:
                            continue
                        edges = ed + a * l + b * (l // 2)
                        wt = w * comb(a_max, a)
                        key = tuple(sorted((k, v) for k, v in nc.items() if v))
                        tgt = nxt.setdefault(key, {})
                        padd(tgt, poly, edges, wt, l if dfin >= 3 else 0)
        layer = nxt
    return total

def count(n, dmin, dmax):
    acc = defaultdict(Fraction)
    for lam in partitions(n):
        F = fixed_count(lam, dmin, dmax)
        z = z_lambda(lam)
        for e, c in F.items():
            acc[e] += Fraction(c, z)
    out = {}
    for e in sorted(acc):
        assert acc[e].denominator == 1, (n, e, acc[e])
        if acc[e]:
            out[e] = int(acc[e])
    return out

if __name__ == '__main__':
    n = int(sys.argv[1]); dmin = int(sys.argv[2]) if len(sys.argv) > 2 else 2; dmax = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    r = count(n, dmin, dmax)
    print(n, sum(r.values()), r)
