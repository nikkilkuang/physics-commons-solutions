"""Numerical check (40 digits) of the CHT metric at a random unbalanced parameter point: Ricci-flat; K, kappa, kappa_E, axes."""
import sympy as sp, mpmath as mp, time, sys
from cht_metric import *
mp.mp.dps = 40; t0 = time.time()
Hxy, Hyx = Hf(x, y), Hf(y, x)
r1, r2, r3 = sp.symbols('r1 r2 r3')
w1 = (m+n)*r1*(1+y)*o_ring/Hyx; w2 = (m+n)*r2*(1-x**2)*y/Hyx
F1 = Fpref*Fnum(x, y)/(x-y)**2; F2 = Fpref*Fnum(y, x)/(x-y)**2
J = 2*(m+n)*r3*(1-x**2)*(1-y**2)/((1-m*n)*Ph*(x-y))*jj
a = -Hyx/Hxy; Om = [1, -w1, -w2]
Ge = [[a*Om[i]*Om[j] for j in range(3)] for i in range(3)]
Ge[1][1] += -F1/Hyx; Ge[1][2] += -J/Hyx; Ge[2][2] += F2/Hyx
Lam = Lampref*Hxy/(x-y)**2
args = (x, y, m, n, l, r1, r2, r3)
fn = {(i, j): sp.lambdify(args, Ge[i][j], 'mpmath') for i in range(3) for j in range(i, 3)}
fn[3, 3] = sp.lambdify(args, Lam/Gf(x), 'mpmath'); fn[4, 4] = sp.lambdify(args, -Lam/Gf(y), 'mpmath')
sq = [sp.lambdify((m, n, l), e, 'mpmath') for e in (R1sq, R2sq, R3sq)]
def metric(X, Y, p):
    R = [mp.sqrt(f(*p)) for f in sq]; G = mp.zeros(5)
    for (i, j), f in fn.items(): G[i, j] = G[j, i] = f(X, Y, *p, *R)
    return G
h = mp.mpf(10)**(-9)
def d1(F, X, Y, i):
    e = lambda c: F(X+c*h, Y) if i == 0 else F(X, Y+c*h)
    return (8*(e(1)-e(-1))-(e(2)-e(-2)))/(12*h)
def chris(X, Y, p):
    g = metric(X, Y, p); gi = g**-1; F = lambda a, b: metric(a, b, p)
    dg = [mp.zeros(5)]*3+[d1(F, X, Y, 0), d1(F, X, Y, 1)]
    return mp.matrix([[sum(gi[c, d]*(dg[a][d, b]+dg[b][d, a]-dg[d][a, b]) for d in range(5))/2 for a in range(5) for b in range(5)] for c in range(5)])
def ricci(X, Y, p):
    G = chris(X, Y, p); F = lambda a, b: chris(a, b, p); dG = {3: d1(F, X, Y, 0), 4: d1(F, X, Y, 1)}
    R = mp.zeros(5)
    for i in range(5):
        for j in range(5):
            v = mp.mpf(0)
            for c in range(5):
                if c in dG: v += dG[c][c, 5*i+j]
                if j in dG: v -= dG[j][c, 5*i+c]
                for d in range(5): v += G[c, 5*c+d]*G[d, 5*i+j]-G[c, 5*j+d]*G[d, 5*i+c]
            R[i, j] = v
    return R
for p in [(mp.mpf('0.31'), mp.mpf('0.22'), mp.mpf('0.47')), (mp.mpf('0.2678'), mp.mpf('0.2533'), mp.mpf('0.51'))]:
    X, Y = mp.mpf('0.23'), mp.mpf('-1.7')
    R = ricci(X, Y, p); print("params", [mp.nstr(v, 5) for v in p], " max|Ric| =", mp.nstr(max(abs(v) for v in R), 3), " max|g| =", mp.nstr(max(abs(v) for v in metric(X, Y, p)), 3))
    assert max(abs(v) for v in R) < 1e-15
    found = set(); k_, o1, o2, kE = [mp.sqrt(sp.lambdify((m, n, l), e, 'mpmath')(*p)) for e in (kap2, Om_ring2, Om_pol2, kE2)]
    # horizon y=-1/m : G(K,.)=0
    eps = mp.mpf(10)**(-14)
    for X in (mp.mpf('-0.6'), mp.mpf('0.4')):
        sg = None
        for s1 in (1, -1):
            for s2 in (1, -1):
                K = mp.matrix([1, s1*o1, s2*o2]); v = metric(X, -1/p[0]+eps, p)[0:3, 0:3]*K
                if max(abs(z) for z in v) < 1e-10: print("  K signs", s1, s2, "x=%s" % mp.nstr(X, 3), "G(K,.) =", [mp.nstr(z, 3) for z in v]); sg = (s1, s2)
        assert sg is not None, "no horizon generator found"
        found.add(sg)
        # surface gravity: kappa^2 = g^{yy} (d_y N)^2/(4 N) with N = -G(K,K)
        K = mp.matrix([1, sg[0]*o1, sg[1]*o2])
        N = lambda Y: -(K.T*metric(X, Y, p)[0:3, 0:3]*K)[0]
        Y0 = -1/p[0]+mp.mpf(10)**(-12); dN = (N(Y0*(1+h**1.2))-N(Y0))/(Y0*h**1.2)
        k2 = dN**2/(4*N(Y0))/metric(X, Y0, p)[4, 4]
        print("  kappa: numeric/closed form =", mp.nstr(mp.sqrt(k2)/k_, 12)); assert abs(mp.sqrt(k2)/k_-1) < 1e-8
    assert len(found) == 1, "the horizon generator depends on x"
    # cone constants on x=+-1 (psi) and y=-1 (phi)
    for (nm, idx, pt, d, tgt) in [("x=1", 2, (1-mp.mpf(10)**(-14), mp.mpf('-2')), 0, kE), ("x=-1", 2, (-1+mp.mpf(10)**(-14), mp.mpf('-2')), 0, 1), ("y=-1", 1, (mp.mpf('0.3'), -1-mp.mpf(10)**(-14)), 1, 1)]:
        g = metric(pt[0], pt[1], p); D = d1(lambda a, b: metric(a, b, p), pt[0], pt[1], d) if False else None
        hh = mp.mpf(10)**(-16)
        q = (metric(pt[0]+(hh if d == 0 else 0), pt[1]+(hh if d == 1 else 0), p)[idx, idx]-metric(pt[0]-(hh if d == 0 else 0), pt[1]-(hh if d == 1 else 0), p)[idx, idx])/(2*hh)
        c = mp.sqrt(q**2/(4*g[idx, idx]*g[3+d, 3+d])); print("  cone constant at %s: %s  (CHT: %s)" % (nm, mp.nstr(c, 12), mp.nstr(tgt, 12))); assert abs(c-tgt) < 1e-10
print("done in %.1f s" % (time.time()-t0))
