"""Test 5: my scaled formulas for (C1) against brute force (adm_point.py) at random points and at points
very near the edges."""
import sys, random
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from ext import *
from adm_point import point_quantities
def one(x, j, TD, form):
    B = Box(x, x, j, j)
    K = TD.const
    g = Geom(B, K['c'])
    g.eta_s = (g.sj/g.R, g.sa/g.R)
    v = poly_jets(TD.C, NAMES, arb(x), arb(j), 2)
    reg = regular_jets(v, K, arb(x), arb(j), 2, form)
    kn, r2, K02, S, (p1, p2, q, iD) = quantities(g, reg, form, K['c'])
    P = (4*g.th1*p2+4*g.W*q+g.th2*p1)*iD-kn*kn
    w = g.W/g.R**2
    return P/w, r2/w**2, K02/w, S/w**2
def literal_test():
    from literal_c1 import SB
    ctx.dps = 60
    random.seed(8)
    t = tstar().mid(); TD = Tdata(t); K = TD.const
    m = 0
    for _ in range(12):
        x, j = random.uniform(-.99, .99), random.uniform(.01, .99)
        if _ > 7: x, j = random.choice(((1-1e-4, .4), (-1+1e-4, 1-1e-4), (-1+1e-4, 3e-5), (.3, 1e-4), (1-1e-5, 1e-4)))
        x, j = fmpq(int(x*2**50), 2**50), fmpq(int(j*2**50), 2**50)
        S, B, _K = SB(arb(x), arb(j), t)
        for form in ('hor', 'inf'):
            g = Geom(Box(x, x, j, j), K['c']); g.eta_s = (g.sj/g.R, g.sa/g.R)
            v = poly_jets(TD.C, NAMES, arb(x), arb(j), 2)
            q = quantities(g, regular_jets(v, K, arb(x), arb(j), 2, form), form, K['c'], True)
            w = g.W/g.R**2
            m = max(m, float(abs(q[5][0]/(w*S)-1).abs_upper()), float(abs(q[5][1]/(w*B)-1).abs_upper()))
    print('scaled S, B of (5.5) against the definition from the raw metric: relative deviation <= %.1e' % m)
    assert m < 1e-30
if __name__ == '__main__':
    literal_test()
    ctx.dps = 60
    random.seed(11)
    for tt in ('0.945850540797048463206139247', '0.71'):
        t = arb(tt); TD = Tdata(t)
        if tt != '0.71':
            pts = [(random.uniform(-.99, .99), random.uniform(.01, .99)) for _ in range(5)]+[(.3, 1-1e-6), (-1+1e-5, .5), (1-1e-6, 1e-6), (-1+1e-5, 2e-5), (1-1e-5, 1-1e-5), (-1+1e-6, 1-1e-6), (0.2, 1e-7)]
            for x, j in pts:
                x, j = fmpq(int(x*2**50), 2**50), fmpq(int(j*2**50), 2**50)
                P, r2, K2, R2, _ = point_quantities(arb(x), arb(j), t)
                s = '(%.6f,%.6f)' % (int(x.p)/int(x.q), int(j.p)/int(j.q))
                for form in ('hor', 'inf'):
                    q = one(x, j, TD, form)
                    assert max(float(abs(u/v-1).abs_upper()) for u, v in zip(q, (P, r2, K2, R2))) < 1e-5
                    s += '  %s: ' % form+' '.join('%.1e' % float(abs(u/v-1).abs_upper()) for u, v in zip(q, (P, r2, K2, R2)))
                print(s, ' values P=%s r=%s K0^2=%s |Riem|=%s ratio=%s' % (P.str(4), r2.sqrt().str(4), K2.str(4), R2.sqrt().str(4), ((4*r2.sqrt()+(12*K2+2*R2.sqrt())/N)/(N*P/2)).str(3)))
