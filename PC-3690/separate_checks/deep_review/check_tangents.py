"""Separate check of the run's scalar tangent table (data/pivot_charts/tangent_table.txt).
Kernels derived by the reviewer from (A),(C):
 slot0 vectors of physical H:  E3: (J1 - J3/2 /4)(pi q)/(xi5 xi4);  E1: J5/2(pi q)/xi5
 slot1 vectors of H^-1:        E3: (J3/2 - J1/4)(pi q)/(xi5 xi4);   E1: J0(pi q)/xi5
 slot2 planes of H:            E3: (2/A) J_{-1}(2 pi A)/(xi5 xi4)
 slot3 planes of H^-1:         E3: (2/A) J_4(2 pi A)/(xi5 xi4)
 Wilson = zeta5 (E1 + pi/15 E3).
Support validity: for every admissible x, (alpha - beta*x)/U <= k(x) (vectors, x=q);
 planes (alpha - 2 beta A)/U <= K(A).  We test (i) at the knot itself, (ii) on a dense grid,
 with mpmath, and report the minimum slack and which knot variable convention fits.
"""
import sys, random
import mpmath as mp
mp.mp.dps = 25
path = sys.argv[1]
rows = open(path).read().split('\n')
grid, cap, U, MU = map(int, rows[0].split())
vals = [list(map(int, r.split())) for r in rows[1:] if r.strip()]
stride = cap * grid + 1
assert len(vals) == 4 * stride
xi = lambda z: mp.pi ** (-mp.mpf(z) / 2) * mp.gamma(mp.mpf(z) / 2) * mp.zeta(z)
X54 = xi(5) * xi(4); X5 = xi(5); Z5 = mp.zeta(5)
J = lambda u, x: mp.gammainc(mp.mpf(u), x) * x ** (-mp.mpf(u))
def kern(slot, o, x):
    """x = q for vectors, x = A for planes."""
    if slot == 0:
        e3 = (J(1, mp.pi * x) - J(1.5, mp.pi * x) / 4) / X54; e1 = J(2.5, mp.pi * x) / X5
    elif slot == 1:
        e3 = (J(1.5, mp.pi * x) - J(1, mp.pi * x) / 4) / X54; e1 = J(0, mp.pi * x) / X5
    elif slot == 2:
        e3 = 2 / x * J(-1, 2 * mp.pi * x) / X54; e1 = 0
    else:
        e3 = 2 / x * J(4, 2 * mp.pi * x) / X54; e1 = 0
    return e3 if o == 0 else Z5 * (e1 + mp.pi / 15 * e3)
random.seed(3690)
report = []
worst = {}
nonzero = [(s, k) for s in range(4) for k in range(stride) if any(vals[s * stride + k])]
print('nonzero knots per slot', [sum(1 for s2, k in nonzero if s2 == s) for s in range(4)],
      'k ranges', [(min(k for s2, k in nonzero if s2 == s), max(k for s2, k in nonzero if s2 == s)) for s in range(4)], flush=True)
sample = random.sample(nonzero, 160) + [min(nonzero), max(nonzero)]
for (s, k) in sample:
    a0, b0, a1, b1 = vals[s * stride + k]
    for o, (a, b) in enumerate(((a0, b0), (a1, b1))):
        if a == 0 and b == 0:
            continue
        if s < 2:
            x0 = mp.mpf(k) / grid  # q
            f = lambda q: kern(s, o, q) - (mp.mpf(a) - mp.mpf(b) * q) / U
            lo = mp.mpf(1)
        else:
            x0 = mp.sqrt(mp.mpf(k) / grid)  # A with A^2 = k/grid
            f = lambda A: kern(s, o, A) - (mp.mpf(a) - 2 * mp.mpf(b) * A) / U
            lo = mp.sqrt(mp.mpf(0.5))
        at = f(x0)
        pts = [lo + (mp.mpf(j) / 60) ** 2 * 40 for j in range(61)] + [x0 * (1 + mp.mpf(d) / 1000) for d in (-20, -5, -1, 1, 5, 20)]
        mn = min(f(p) for p in pts if p >= lo)
        key = (s, o)
        worst[key] = min(worst.get(key, mp.inf), mn)
        report.append((s, k, o, float(at), float(mn)))
for r in report[:12]:
    print(r)
print('minimum slack over grid per (slot,objective):', {k: mp.nstr(v, 6) for k, v in worst.items()})
print('min slack at knots:', min(r[3] for r in report), 'max slack at knots', max(r[3] for r in report))
