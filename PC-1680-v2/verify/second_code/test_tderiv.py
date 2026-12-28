"""Test 9: all t-derivatives used in the certificates against symmetric difference quotients of thin evaluations
(100 digits, step 1e-20):  d_t of G_ab, H_i and of their z-derivatives on D (Base.der), d_t P (dtp_sign.py),
d_t of the polynomial coefficients (Tdata.dC) and d_t Psi (exterior.py).
Also the second formula of P_t (Psi) against the brute force value."""
import sys, random
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import exterior as ex
from exterior import *
from box_d import *
from dtp_sign import dtP_jets
from adm_point import point_quantities
from flint import ctx
ctx.dps = 100
random.seed(33)
e = arb(10)**-20
rel = lambda a, b: float((abs(a-b)/(1+abs(b))).abs_upper())
t0 = t_of_sigma(fmpq(555, 1000)).mid()
m = [0.0]*4; cnt = 0
for _ in range(6):
    z = (arb(random.uniform(-.18, .18)), arb(random.uniform(-.3, .3)))
    b = Base(z, (arb(0), arb(0)), t0, t0, arb(0), 4, box=False)
    f = [base_list(frame_metric(*xj_jets(z[0], z[1], 3), params(t0+s*e, asqrt))) for s in (1, -1)]
    for d, fp, fm in zip(b.der, *f):
        for u, v, w in zip(d.c, fp.c, fm.c):
            m[0] = max(m[0], rel((v-w)/(2*e), u)); cnt += 1
    P = [P_raw(*xj_jets(z[0], z[1], 3), params(t0+s*e, asqrt)) for s in (1, -1)]
    for u, v, w in zip(dtP_jets(z[0], z[1], 3, t0).c, P[0].c, P[1].c):
        m[1] = max(m[1], rel((v-w)/(2*e), u)); cnt += 1
print('on D: d_t of the base functions and of their z-derivatives: relative deviation <= %.1e ; d_t P: %.1e   (%d comparisons)' % (m[0], m[1], cnt))
TD = Tdata(t0, arb(0)); Tp = Tdata(t0+e); Tm = Tdata(t0-e); T0 = Tdata(t0)
for k in NAMES:
    for u, v, w in zip(TD.dC[k].entries(), Tp.C[k].entries(), Tm.C[k].entries()):
        m[2] = max(m[2], rel((v-w)/(2*e), u))
mp = 0.0; q = 0.0
for _ in range(12):
    x, j = fmpq(random.randrange(-2**20+1, 2**20), 2**20), fmpq(random.randrange(1, 2**20), 2**20)
    B = Box(x, x, j, j); xa, ja_ = arb(x), arb(j); h0 = (arb(0), arb(0))
    def psi(TT): return psi_lower(TT, B, Geom(B, TT.const['c']), xa, ja_, h0)
    b2, b3 = [poly_jets(C, ['PP', 'A'], xa, ja_, 0) for C in (TD.C, TD.dC)]
    d = ex.dt_psi(TD, Geom(B, TD.const['c']), b2, b3)
    dq = (psi(Tp)-psi(Tm))/(2*e)
    m[3] = max(m[3], rel(dq, d)); q = max(q, float(abs(d)))
    P = point_quantities(xa, ja_, t0)[0]
    a = 1-xa*xa; c = T0.S['c']; R = 1+xa+c*ja_
    mp = max(mp, float(abs(psi(T0)/(P*ja_*a/(R*R))-1).abs_upper()))
print('exterior: d_t of the polynomial coefficients: relative deviation <= %.1e ; d_t Psi: %.1e (largest |d_t Psi| %.3f)' % (m[2], m[3], q))
print('exterior: Psi against P_t j(1-x^2)/R^2 (brute force): relative deviation <= %.1e' % mp)
assert max(m) < 1e-15 and mp < 1e-40
