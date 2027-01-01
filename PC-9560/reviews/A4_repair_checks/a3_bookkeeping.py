#!/usr/bin/env python3
"""a3: number of applications of the MOTS theorem and the error integral in A.4, Step 1.
(i)  b_1 of the two-fold cover used in [HKK, Prop. 2.1] (dual to one S^1xS^2 summand) from a cell complex: 2b-1.
(ii) worst case over all splittings b_out + b_in <= 2b-1, kept side = the one with b_1 <= b-1 (HKK's choice).
(iii) error I -> 2 I + e_i per later cover: final error <= sum 2^(N-i) e_i; choice e_i = eps 2^(-Nmax)."""
import numpy as np, random
from functools import lru_cache
ok = True
def b1_double_cover(b, orders):
    """pi_1 = <x_1..x_b, y_1..y_m | y_j^{p_j}>, double cover x_1 -> 1 in Z_2, all other generators -> 0"""
    m = len(orders); E = 2*(b+m); V = 2
    d1 = np.zeros((V, E)); d2 = np.zeros((E, 2*m))
    for e in range(b+m):
        for sh in (0, 1):
            tgt = (sh+(1 if e == 0 else 0)) % 2
            d1[tgt, 2*e+sh] += 1; d1[sh, 2*e+sh] -= 1
    for j, p in enumerate(orders):
        for sh in (0, 1): d2[2*(b+j)+sh, 2*j+sh] += p        # y_j^p lifts to p times the loop on each sheet
    assert np.allclose(d1@d2, 0)
    r2 = np.linalg.matrix_rank(d2) if m else 0
    return E-np.linalg.matrix_rank(d1)-r2
for b in range(1, 8):
    for orders in ([], [2], [3, 5], [2, 2, 7]): ok &= b1_double_cover(b, orders) == 2*b-1
print("b_1(double cover) = 2 b - 1 for b = 1..7, with and without finite summands:", ok)

@lru_cache(None)
def worst(b):                                                  # max number of covers starting with first Betti number b
    if b == 0: return 0
    best = 0
    for bout in range(2*b):
        for bin_ in range(2*b-bout):
            for kept in {x for x in (bout, bin_) if x <= b-1}: best = max(best, 1+worst(kept))
    return best
print("max number of two-fold covers for b = 0..8:", [worst(b) for b in range(9)], "(claim: <= b)")
ok &= all(worst(b) <= b for b in range(9))
print("  every splitting has a side with b_1 <= b-1:", all(min(o, 2*b-1-o) <= b-1 for b in range(1, 9) for o in range(2*b)))
print("  but the OUTER side alone can have b_1 = 2b-1 >= b (e.g. b = 1: b_out = 1, b_in = 0): the side has to be chosen as in [HKK]")

rnd = random.Random(3)
for trial in range(20000):
    b, nonor = rnd.randint(0, 8), rnd.randint(0, 1); Nmax, eps = 1+b, 1.0
    I = V = 0.0; n = 0
    if nonor:                                                  # additional cut; b_1 does not increase
        n += 1; I += eps*2.0**-Nmax; b = rnd.randint(0, b)
    while b:
        I *= 2; I += eps*2.0**-Nmax; n += 1                    # cover, then change of K
        o = rnd.randint(0, 2*b-1); i = rnd.randint(0, 2*b-1-o)
        b = rnd.choice([x for x in (o, i) if x <= b-1])
        I *= rnd.choice([1.0, rnd.random()])                   # restriction to the kept side
    ok &= (n <= Nmax) and (I < eps)
print("20000 random runs: number of applications <= 1 + b_1, final error < eps with e_i = eps 2^-(1+b_1):", ok)
print("ALL OK" if ok else "CHECK FAILED")
