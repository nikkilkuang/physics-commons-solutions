"""Random test B (one Macaulay2 script per case; usage: gen_randomB.py n seed count outdir): S_X = ker(Q -> G) with mixed exponents; S_Z = Ext^2(S_X, R_n) computed in random_tests.m2.
Prediction: C(S_X) = W_1(S_Z), C(S_Z) = W_1(S_X)."""
import random, sys
from math import gcd
def fm(x): return "{" + ",".join(fm(y) if isinstance(y, (list, tuple)) else str(y) for y in x) + "}"
n, seed, count, outdir = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
rng = random.Random(7919*n + seed)
divs = [d for d in range(2, n+1) if n % d == 0]
for c in range(count):
    mm = rng.choice([1, 1, 1, 2])
    pool = [(a*mm, b*mm) for a in (0, 1) for b in (0, 1)]     # slopes: u, v in {1, t^mm}
    k = rng.choice([2, 2, 3, 3, 4])
    pls = rng.sample(pool, k)
    orient, q = [], []
    for a in range(k):
        for _ in range(rng.choice([1, 1, 2])):
            orient.append(a); q.append(rng.choice(divs))
    g = [rng.choice(divs) for _ in range(rng.randint(1, 2))]
    M = [[((gi//gcd(gi, qj))*rng.randint(0, gi-1) % gi, (gi//gcd(gi, qj))*rng.randint(0, gi-1) % gi if mm == 2 else 0) for qj in q] for gi in g]
    open(f"{outdir}/B_{n}_{seed}_{c}.m2", "w").write('load "random_tests.m2"\n' + f'testB({n}, {mm}, {fm(pls)}, {fm(orient)}, {fm(q)}, {fm(g)}, {fm(M)}, "seed={seed} case={c}");\n')
