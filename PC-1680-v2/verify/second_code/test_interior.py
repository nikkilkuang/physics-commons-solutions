"""Test 7 (sampling, not a proof).
(a) enclosures on random boxes of D (Base, Geo: G, X, Y, V, H and their derivatives) contain the values at random
    points of the box for random t in I;   (b) eigenvalues and norms of (C2),(C3),(C5) at random points against the
    certified constants;  (c) ||phi_N e|| of (C7) by Gauss-Hermite quadrature."""
import sys, random
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import numpy as np
from multiprocessing import Pool
from fractions import Fraction as Fr
from c2c3 import *
import explore_d

def contain(args):
    seed, = args
    random.seed(seed)
    ctx.prec = 100
    n = random.choice((24, 48, 96))
    i, j = random.randrange(n), random.randrange(n)
    zq = (Fr(18, 100)*Fr(2*i+1-n, n), Fr(30, 100)*Fr(2*j+1-n, n)); hq = (Fr(18, 100)/n, Fr(30, 100)/n)
    zc = tuple(frac_arb(q) for q in zq); h = tuple(frac_arb(q) for q in hq)
    bs = Base(zc, h, TM, T, DT, 4)
    qb = bs.geo_box(3); qb.riemann()
    bad = 0; tot = 0; tight = []
    for _ in range(4):
        u = [random.choice((-1, 1, random.uniform(-1, 1))) for _ in range(3)]
        z = (zc[0]+h[0]*u[0], zc[1]+h[1]*u[1]); t = (TM+DT*u[2]).mid()
        q = Geo(z[0], z[1], params(t, asqrt), 3); q.riemann()
        L = []
        for a in range(3):
            for b in range(3): L.append((q.G[a][b], qb.G[a][b]))
        for a in range(5):
            for b in range(5):
                L.append((q.X[a][b], qb.X[a][b]))
                for k in range(2): L.append((q.Y[k][a][b], qb.Y[k][a][b]))
        for k in range(2): L += [(q.V[k], qb.V[k]), (q.H[k], qb.H[k]), (q.dlogmu[k], qb.dlogmu[k])]
        for key in q.Raibj: L.append((q.Raibj[key], qb.Raibj[key]))
        L.append((q.R3434, qb.R3434))
        for f, g in L:
            for x, y in zip(f.c, g.c):
                tot += 1
                if not y.overlaps(x) or not (y.contains(x) or (y-x).contains(0)): bad += 1
        # P at t2 and the affine lower bound of s
        pc, pt = P_center_box(zc[0], zc[1], h, T2, 4)
        s = scal_lower(pc, pt, h, zc)
        for m in (0.0, 0.7, -2.0):
            a0, a1, a2 = affine(s, m*float(h[0]), -m*float(h[1]))
            x, jj = xj_jets(z[0], z[1], 0)
            val = N*(P_raw(x, jj, params(T2, asqrt)).c[0]-AL[0]*W[0]**2*z[0]*z[0]-AL[1]*W[1]**2*z[1]*z[1])
            low = a0+a1*u[0]+a2*u[1]
            tot += 1
            if low > val: bad += 1
            tight.append(float(val-low))
    return bad, tot, max(tight)

if __name__ == '__main__':
    with Pool(8) as p:
        r = p.map(contain, [(s,) for s in range(400)], chunksize=8)
        print('(a) enclosure test: %d comparisons, %d failures; largest gap of the affine lower bound of N(P-V_alpha): %.2e' % (sum(x[1] for x in r), sum(x[0] for x in r), max(x[2] for x in r)))
        assert sum(x[0] for x in r) == 0
        random.seed(77)
        pts = []
        for _ in range(4000):
            if random.random() < .5: z = (random.uniform(-.18, .18), random.uniform(-.3, .3))
            else: z = (random.gauss(0, .02), random.gauss(-.01, .04))
            if random.random() < .2: z = (random.choice((-.18, .18)), z[1])
            elif random.random() < .2: z = (z[0], random.choice((-.3, .3)))
            if abs(z[0]) <= .18 and abs(z[1]) <= .3:
                m = random.randrange(540, 571); pts.append((z[0], z[1], fmpq(m, 1000)))
        q = np.array(p.map(explore_d.point, pts, chunksize=16))
    o = q[np.maximum(abs(q[:, 0])/.18, abs(q[:, 1])/.3) >= .5]
    print('(b) %d points, t in I: H1 in (%.6f,%.6f) H2 in (%.6f,%.6f) min N(P-V_a)=%.6f; min Xi_N-gamma S0: %.6f, %.6f (Z0=0); covectors %.6f, %.6f (Z0=0)' % (
        len(q), q[:, 3].min(), q[:, 3].max(), q[:, 4].min(), q[:, 4].max(), q[:, 2].min(), *[q[:, k].min() for k in (5, 6, 7, 8)]))
    print('    overlap %d points: J1 in (%.6f,%.6f), J2 in (%.6f,%.6f), |C1|<=%.5f, |C2|<=%.5f (tensors), %.5f, %.5f (covectors)' % (
        len(o), o[:, 9].min(), o[:, 10].max(), o[:, 11].min(), o[:, 12].max(), *[o[:, k].max() for k in (13, 14, 15, 16)]))
    # the sampled extrema must respect the certified (sharp) constants of c2c3.py and c5.py
    assert q[:, 3].min() > .829170 and q[:, 3].max() < 1.174263 and q[:, 4].min() > .968325 and q[:, 4].max() < 1.003930 and q[:, 2].min() > .37133
    assert min(q[:, 5].min(), q[:, 6].min()) > -.3268 and min(q[:, 7].min(), q[:, 8].min()) > -.0557
    assert o[:, 9].min() > .7030 and o[:, 10].max() < 1.4585 and o[:, 11].min() > .04569 and o[:, 12].max() < 8.87 and max(o[:, 13].max(), o[:, 15].max()) < 1.90 and max(o[:, 14].max(), o[:, 16].max()) < 3.64
    # (c)
    from c7 import *
    x, w = np.polynomial.hermite.hermgauss(24)
    Lm, Li = slots.Larb()
    for side in (-1, 1):
        p_ = params(t_of_sigma(SIDES[side]), asqrt); s = 0.0
        for a, wa in zip(x, w):
            for b, wb in zip(x, w):
                z = (arb(float(a))/SY1[0], arb(float(b))/SY1[1])
                g = Geo(z[0], z[1], p_, 2); g.riemann()
                X, Jj = xj_jets(z[0], z[1], 1)
                ec, pc = residual_jets(Geo(None, None, None, 1, base=(tuple([[[g.G[i][j].trunc(1) for j in range(3)] for i in range(3)], g.H1.trunc(1), g.H2.trunc(1)]))), P_raw(X, Jj, p_), z[0], z[1], 0, side, 0)
                e = ec[0]+(Li*Z0_slots(g)*Lm*colm(pc, 0))*(arb(1)/N)
                s += wa*wb/np.pi*sum(float(e[k, 0])**2 for k in range(15))
        print('(c) side %d: ||phi_N e||_{L^2(R^2)} by 24x24 Gauss-Hermite quadrature (no proof): %.7f' % (side, s**.5))
