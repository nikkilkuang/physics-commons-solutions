# 6.3: "Points of T' are obtained, e.g., from fields sum l_i prod(y-g_j)(1,g_i') with three parabolas
# y=g_i(x), g_i''=2c_i, that meet pairwise in six points."  Which relative positions give the graph G?
import numpy as np, itertools, collections
rng = np.random.default_rng(5)
G = {('I', 'S1'), ('S1', 'M'), ('M', 'I'), ("I'", 'I'), ('S1', "I'"), ('I', 'S2'), ('S2', "I'"), ("I'", "M'"), ("M'", 'S2')}
Gv = ['M', 'S1', 'I', "I'", 'S2', "M'"]
def iso(E):
    V = sorted({a for e in E for a in e})
    if len(V) != 6 or len(E) != 9: return False
    for p in itertools.permutations(V):
        m = dict(zip(Gv, p))
        if {(m[a], m[b]) for a, b in G} == E: return True
    return False
stat = collections.Counter(); sym = collections.Counter(); n = 0
def run(c, l, b, a):
    g = [np.array([c[i], b[i], a[i]]) for i in range(3)]
    pts = {}
    for i, j in ((0, 1), (0, 2), (1, 2)):
        r = np.roots(g[i] - g[j])
        if abs(r.imag).max() > 1e-12: return None
        r = np.sort(r.real)
        pts[(i, j, 0)], pts[(i, j, 1)] = r
    xs = lambda k: sorted((x, key) for key, x in pts.items() if k in key[:2])
    E = set()
    for k in range(3):
        L = xs(k)
        o = [j for j in range(3) if j != k]
        for (x1, k1), (x2, k2) in zip(L, L[1:]):
            xm = .5*(x1 + x2); y = np.polyval(g[k], xm)
            s = l[k]*np.prod([y - np.polyval(g[j], xm) for j in o])      # xdot on parabola k
            E.add((k1, k2) if s > 0 else (k2, k1))
    order = ''.join({(0, 1): 'a', (1, 2): 'b'}[key[:2]] for x, key in xs(1))   # a: 12, b: 23 on the middle parabola
    return order, iso(E)
while n < 4000:
    c = np.sort(rng.uniform(-2, 2, 3)); l = rng.uniform(.5, 4, 3)
    r = run(c, l, rng.normal(size=3), rng.normal(size=3))
    if r is None: continue
    n += 1; stat[r] += 1
n = 0
while n < 1000:
    c = np.sort(rng.uniform(-2, 2, 3)); l = rng.uniform(.5, 4, 3)
    r = run(c, l, np.zeros(3), rng.normal(size=3))
    if r is None: continue
    n += 1; sym[r] += 1
print('order on the middle parabola (a = 12-point, b = 23-point), graph isomorphic to G ?')
print('random parabolas        :', dict(stat))
print('parabolas with g_i even :', dict(sym))
