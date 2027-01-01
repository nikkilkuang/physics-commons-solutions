"""Counts for the report on the random tests: nonzero groups, groups not free over Z_n, groups with mixed exponents, values of UNI, one example,
number of planon orientations in test A (with two orientations C = W_1 is elementary), cases of test B in which C_X and W_1^X are different.
usage: count_random.py DIR SEED"""
import glob, re, sys
from math import gcd
d, seed = sys.argv[1], sys.argv[2]

def group(s):
    """'Z_2^3 x Z_4^1' -> {2: 3, 4: 1};  '0' -> {}"""
    return {int(q): int(m) for q, m in re.findall(r"Z_(\d+)\^(\d+)", s)}

def free(g, n):
    """is the group a power of Z_n ?  (same multiplicity for the full prime power of every p | n, nothing else)"""
    full, m, p = {}, n, 2
    while m > 1:
        q = 1
        while m % p == 0:
            m //= p; q *= p
        if q > 1: full[q] = 1
        p += 1
    return not g or (set(g) == set(full) and len(set(g.values())) == 1)

def mixed(g):
    """two different powers of the same prime among the cyclic factors, e.g. Z_2 x Z_4 ?"""
    from collections import Counter
    c = Counter(next(p for p in range(2, q + 1) if q % p == 0) for q in g)
    return any(v > 1 for v in c.values())

for t in "AB":
    cert = nonzero = notfree = mix = cross = 0; uni = {}; orient = {}; types = set(); example = None
    for f in sorted(glob.glob(f"{d}/{t}_*_{seed}_*.m2.txt")):
        s = open(f).read()
        if "match=" not in s: continue
        n = int(re.search(r"n=(\d+)", s).group(1)); cert += 1
        gs = [group(x) for x in re.findall(r"(?:C|W1|C_X|W1_X|C_Z|W1_Z)= (.*?) (?=C|W1|match)", s)]
        assert len(gs) == (2 if t == "A" else 4), (f, gs)
        nonzero += any(gs); notfree += any(not free(g, n) for g in gs); mix += any(mixed(g) for g in gs); types.add((n, tuple(sorted(gs[0].items()))))
        if t == "A":
            u = re.search(r"UNI=(\w+)", s).group(1); uni[u] = uni.get(u, 0) + 1
            k = re.search(r"\{(\{\{.*\}\})\}, \"seed", open(f[:-4]).read()).group(1).count("}},{{") + 1      # generated script: list of the planes
            orient[k] = orient.get(k, 0) + 1
        else: cross += gs[0] != gs[1]
        if f.endswith(f"B_4_{seed}_21.m2.txt"): example = s.splitlines()[0]
    print(f"test {t}: certified {cert}, groups not zero {nonzero}, some group not free over Z_n {notfree}, some group with mixed exponents (like Z_2 x Z_4) {mix}, different values of (n, C) {len(types)}"
          + (f", UNI (exponent of the unipotent action of T_a) {dict(sorted(uni.items()))}, number of orientations {dict(sorted(orient.items()))}" if t == "A"
             else f", C_X not isomorphic to W_1^X {cross}"))
    if example: print("  example (case 21 at n=4):", example.split(" | ")[0])
