"""Test 2: my block formulas for Christoffel symbols and curvature against brute force."""
import sys, random
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from flint import arb, ctx
ctx.dps = 50
import geom
from ops_d import *
random.seed(3)

def bigmetric(z1, z2, p, d):
    x, j = xj_jets(z1, z2, d)
    G, H1, H2 = frame_metric(x, j, p)
    z = G[0][0]*0
    g = [[z]*5 for _ in range(5)]
    for a in range(3):
        for b in range(3):
            g[a][b] = G[a][b]
    g[3][3] = H1.inv(); g[4][4] = H2.inv()
    return g

def dev(a, b):
    if a is None and b is None: return 0.0
    if a is None: return float(abs(b.c[0]).abs_upper())
    if b is None: return float(abs(a.c[0]).abs_upper())
    return float((a.c[0]-b.c[0]).abs_upper())

if __name__ == '__main__':
    for trial in range(3):
        z1, z2 = arb(random.uniform(-.18, .18)), arb(random.uniform(-.3, .3))
        t = t_of_sigma(fmpq(55, 100))
        p = params(t, asqrt)
        g = bigmetric(z1, z2, p, 2)
        gi, det = geom.mat_inv_block(g)
        Gam = geom.christoffel(g, gi)
        Rm = geom.lower_first(g, geom.riemann_up(Gam))
        q = Geo(z1, z2, p, 2)
        q.riemann()
        mR = max(dev(Rm[a][b][c][d], q.Rlow(a, b, c, d)) for a in range(5) for b in range(5) for c in range(5) for d in range(5))
        # X, Y, V
        kk = q.k+[arb(0), arb(0)]
        mX = 0; mY = 0
        for a in range(5):
            for pp in range(5):
                s = sum((q.kup[c].c[0]*Gam[pp][c][a].c[0] for c in range(3)), arb(0))
                mX = max(mX, float((s-q.X[a][pp].c[0]).abs_upper()))
                for i in range(2):
                    mY = max(mY, float((Gam[pp][3+i][a].c[0]-q.Y[i][a][pp].c[0]).abs_upper()))
        mV = 0
        for i in range(2):
            s = sum((gi[a][b].c[0]*Gam[3+i][a][b].c[0] for a in range(5) for b in range(5)), arb(0))
            mV = max(mV, float((s-q.V[i].c[0]).abs_upper()))
        x, j = xj_jets(z1, z2, 2)
        P = P_raw(x, j, p)
        P2 = sum((q.kup[a].c[0]*q.k[a] for a in range(3)), arb(0))
        mu2 = -det.c[0]
        print('z=(%.3f,%.3f) Riem %.1e  X %.1e  Y %.1e  V %.1e   P %.1e ; N*P=%.6f mu=%.6f' % (float(z1), float(z2), mR, mX, mY, mV, float((P.c[0]-P2).abs_upper()), 4096*float(P2), float(mu2.sqrt())))
        assert max(mR, mX, mY, mV, float((P.c[0]-P2).abs_upper())) < 1e-15
