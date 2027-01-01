import sys, random, itertools, math
from phi_lattice import *
def random_code(rnd, cap):
    while True:
        n = rnd.choice([2, 3, 4, 6, 8, 9, 12]); k, l = rnd.choice([(2, 2), (2, 2), (1, 3), (3, 1)]); v = lambda: tuple(rnd.randint(-2, 2) for _ in range(3))
        gs = [v() for _ in range(k)]; hs = [v() for _ in range(l-1)]; hs.append(tuple(sum(g[i] for g in gs) - sum(h[i] for h in hs) for i in range(3)))
        if any(not any(x) for x in gs + hs) or any(not any(cross(g, h)) for g in gs for h in hs): continue
        nor = set()
        for g in gs:
            for h in hs: c = cross(g, h); d = math.gcd(*c); c = tuple(x//d for x in c); nor.add(max(c, tuple(-x for x in c)))
        if len(nor) < k*l: continue
        best = min(sum(abs(det3(g, h, t)) for g in gs for h in hs) for t in itertools.product(range(-3, 4), repeat=3) if math.gcd(*t) == 1 and all(det3(g, h, t) for g in gs for h in hs))
        if best > cap: continue
        return n, gs, hs
