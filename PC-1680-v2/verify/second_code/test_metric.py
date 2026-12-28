"""Test 1: the typed metric is Ricci flat (ball arithmetic, 60 digits, exact jets)."""
import sys, random
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from flint import arb, ctx
from tay import Ring, Jet
from psmetric import raw_metric, params
import geom
ctx.dps = 60

def metric_jets(x, j, t, d, p=None):
    """5x5 matrix of jets in (x,j) of the mostly plus metric, coordinates (X0,phi,psi,x,j)"""
    R = Ring(2, d)
    if p is None:
        p = params(t, lambda z: z.sqrt())
    X = R.var(0, x); Jv = R.var(1, j)
    y = -1-Jv*p['c']
    G, gxx, gyy = raw_metric(X, y, p['la'], p['nu'], p['sqnu'], p['k'], p['C'])
    z = X*0
    g = [[z]*5 for _ in range(5)]
    for a in range(3):
        for b in range(3):
            g[a][b] = G[a][b]
    g[3][3] = gxx
    g[4][4] = gyy*p['c']**2
    return g, p

if __name__ == '__main__':
    random.seed(1)
    for trial in range(4):
        x = arb(random.uniform(-0.9, 0.9)); j = arb(random.uniform(0.1, 0.9))
        t = arb(random.uniform(0.3, 0.99)) if trial else arb('0.945850540797048463206139247')
        g, p = metric_jets(x, j, t, 2)
        gi, det = geom.mat_inv_block(g)
        G = geom.christoffel(g, gi)
        R = geom.riemann_up(G)
        Ric = geom.ricci(R)
        m = max(float(Ric[a][b].c[0].abs_upper()) for a in range(5) for b in range(5))
        Rl = geom.lower_first(g, R)
        size = max(float(Rl[a][b][c][d].c[0].abs_upper()) for a in range(5) for b in range(5) for c in range(5) for d in range(5))
        # det G_IJ = - rho^2
        y = -1-j*p['c']
        from psmetric import Gf
        rho2 = -4*p['k']**4*Gf(x, p['la'], p['nu'])*Gf(y, p['la'], p['nu'])/((x-y)**4*(1-p['nu'])**2)
        print('x=%.4f j=%.4f t=%.6f  max|Ric| <= %.2e   max|Riem| = %.3e   det+rho^2: %s' % (float(x), float(j), float(t), m, size, (det.c[0]+rho2).str(3)))
        assert m < 1e-40 and float((det.c[0]+rho2).abs_upper()) < 1e-40 and size > 1e-3
