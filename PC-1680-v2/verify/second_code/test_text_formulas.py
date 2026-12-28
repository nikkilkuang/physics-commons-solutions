"""Test 8 (sampling): explicit formulas of the text of Part 5 that I did not use as input:
(5.2) with signs, the coordinate form of K; (5.4); (5.7) with mu = const H R^-4; ell_b, omega and P_t of 5.2 up to the
normalisation of the undisplayed polynomials; the data of the contact point."""
import sys, random
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from flint import arb, ctx
ctx.dps = 60
import geom
from tay import Ring, Jet
from psmetric import *
from test_metric import metric_jets
from data import *
from ops_d import *
random.seed(21)
mx = lambda *v: max(float(abs(q).abs_upper()) for q in v)
t = tstar().mid()
dev = dict(K=0, kn=0, P=0, N=0, mu=0, V=0, X=0)
c4 = [0, 0, 0]
mus = []
for trial in range(8):
    x, j = arb(random.uniform(-.95, .95)), arb(random.uniform(.05, .95))
    g, p = metric_jets(x, j, t, 2)
    gi, det = geom.mat_inv_block(g)
    Gam = geom.christoffel(g, gi)
    f = [[g[1][1], g[1][2]], [g[1][2], g[2][2]]]
    d = (f[0][0]*f[1][1]-f[0][1]*f[0][1]).inv()
    fi = [[f[1][1]*d, -(f[0][1]*d)], [-(f[0][1]*d), f[0][0]*d]]
    om = [-(fi[A][0]*g[0][1]+fi[A][1]*g[0][2]) for A in (0, 1)]
    L2 = -(g[0][0]-(f[0][0]*om[0]*om[0]+f[0][1]*om[0]*om[1]*2+f[1][1]*om[1]*om[1]))
    L = L2.sqrt()
    n = [1/L, om[0]/L, om[1]/L]                       # n = (T+om^A m_A)/L as jets
    k = [arb(0), arb(2), arb(-1)]
    nn = [(n[a] if isinstance(n[a], Jet) else n[a]) for a in range(3)]
    V = [fi[A][0].c[0]*k[1]+fi[A][1].c[0]*k[2] for A in (0, 1)]
    kn = (k[1]*om[0].c[0]+k[2]*om[1].c[0])/L.c[0]
    dev['kn'] = max(dev['kn'], mx(kn-sum((k[a]*nn[a].c[0] for a in range(3)), arb(0))))
    P = sum((gi[a][b].c[0]*k[a]*k[b] for a in range(3) for b in range(3)), arb(0))
    dev['P'] = max(dev['P'], mx(P-(k[1]*V[0]+k[2]*V[1]-kn*kn)))
    kup = [sum((gi[a][b].c[0]*k[b] for b in range(3)), arb(0)) for a in range(3)]
    for i in (0, 1):
        K = []
        for A in (0, 1):
            # g(nabla_i n, m_A)
            s = sum((g[a][1+A].c[0]*(nn[a].diff(i).c[0]+sum((Gam[a][3+i][b].c[0]*nn[b].c[0] for b in range(3)), arb(0))) for a in range(3)), arb(0))
            form = (f[A][0].c[0]*om[0].diff(i).c[0]+f[A][1].c[0]*om[1].diff(i).c[0])/(2*L.c[0])
            K.append(form); dev['K'] = max(dev['K'], mx(s-form))
        for A in (0, 1):
            s = sum((kup[c]*Gam[3+i][c][1+A].c[0] for c in range(3)), arb(0))*g[3+i][3+i].c[0]
            form = -(V[0]*f[A][0].diff(i).c[0]+V[1]*f[A][1].diff(i).c[0]+2*kn*K[A])/2
            dev['N'] = max(dev['N'], mx(s-form))
    # (5.4)
    a = 1-x*x; s0, v0 = a.sqrt(), j.sqrt(); c = p['c']; R0 = 1+x+c*j
    d0 = s0 if float(s0) < float(v0) else v0
    for q, (l, r) in enumerate(((d0*s0/R0, 1/(2*c).sqrt()), (d0*v0/R0, 1/c), (d0*d0/R0, 1/c))):
        c4[q] = max(c4[q], float(l/r))
    # full determinant: sqrt(-det g) = const H R^-4
    full = (-det.c[0]*g[3][3].c[0]*g[4][4].c[0]).sqrt()
    mus.append(full*R0**4/Hf(x, -1-c*j, p['la'], p['nu']))
print('(5.2) with signs: K %.1e, k(n) %.1e, P_t %.1e, g(nabla_k# m_A,d_i) %.1e' % (dev['K'], dev['kn'], dev['P'], dev['N']))
assert max(dev.values()) < 1e-30 and max(c4) <= 1
print('(5.4): largest quotients left/right %.4f %.4f %.4f (<=1)' % tuple(c4))
print('sqrt(-det g) R^4/H at 8 points: relative spread %.1e' % mx(*[m/mus[0]-1 for m in mus]))
# (5.7) at two points of D: -k^c Gam^i_{ca} = H_i w_ia/2, -k^c Gam^a_{ci} = -G^{ab} w_ib/2 (compare with brute force)
from test_ops import bigmetric
m = 0
for z1, z2 in ((.1, -.2), (-.15, .07)):
    p = params(t, asqrt); gg = bigmetric(arb(z1), arb(z2), p, 2)
    gi, det = geom.mat_inv_block(gg); Gam = geom.christoffel(gg, gi)
    q = Geo(arb(z1), arb(z2), p, 2)
    for i in (0, 1):
        for a in range(3):
            s = -sum((q.kup[c].c[0]*Gam[3+i][c][a].c[0] for c in range(3)), arb(0))
            m = max(m, mx(s-q.H[i].c[0]*q.w[i][a].c[0]/2))
            s = -sum((q.kup[c].c[0]*Gam[a][c][3+i].c[0] for c in range(3)), arb(0))
            m = max(m, mx(s+sum((q.Gi[a][b].c[0]*q.w[i][b].c[0] for b in range(3)), arb(0))/2))
print('(5.7) off-diagonal blocks: %.1e' % m)
assert m < 1e-30 and mx(*[q/mus[0]-1 for q in mus]) < 1e-30
# contact point of 5.8
xs, js = arb('-0.266270940680475234471623757'), arb('0.634977326662404954176291670')
R = Ring(2, 2, 1); pj = params(R.var(2, tstar().mid()), lambda f: f.sqrt())
P = P_raw(R.var(0, xs), R.var(1, js), pj)
c = {a: P.c[i] for i, a in enumerate(R.idx)}
print('at the point (x\',j\',t\') of 5.8: P=%s P_x=%s P_j=%s P_xx/2=%s P_xj=%s P_jj/2=%s P_t=%s' % tuple(c[a].str(6) for a in ((0,0,0),(1,0,0),(0,1,0),(2,0,0),(1,1,0),(0,2,0),(0,0,1))))
h = c[(2, 0, 0)]*arb(F33)**2, c[(1, 1, 0)]*arb(F33)*arb(F44), c[(0, 2, 0)]*arb(F44)**2
print('   in z-units: P = %s z1^2 + %s z1 z2 + %s z2^2;  w_1^2=%.8f, w_2^2=%.8f' % (h[0].str(8), h[1].str(4), h[2].str(8), 0.23284483**2, 0.08356263**2))
