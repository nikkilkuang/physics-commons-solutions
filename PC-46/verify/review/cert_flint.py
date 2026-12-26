"""Independent rigorous re-check (arb ball arithmetic, python-flint) of the computer-assisted step behind (30c):
positivity of the two cleared kappa-hat sources  F1 = g(q) + (2c/5) d(q),  F2 = d(q)  of (30b) with alpha = 9(1+c)/50,
and of Pz, Pt in (30e), on the pressure-restricted region (30d), for beta in [(s-1)/(s+2), 1/2] and q in [0, 12/5].

Differences from the run's checker: arb balls instead of dyadic intervals; I1, I2 enclosed by monotonicity in c and
rigorous arb integration at the box endpoints (no Gauss series); q handled by adaptive subdivision rather than the
exact quadratic-vertex test; beta endpoints as in the proof (the polynomials are affine in beta, checked symbolically
in check_sources.py). Also checks alpha=0 (eta=0) on the same region.
"""
import sys, time
from functools import lru_cache
from flint import arb, acb, fmpq, ctx

ctx.prec = 96
Q = lambda n, d=1: arb(fmpq(n, d))
def iv(lo, hi):
    return Q(lo.p, lo.q).union(Q(hi.p, hi.q)) if isinstance(lo, fmpq) else None

@lru_cache(None)
def In(n, cq):  # cq: fmpq point value of c
    a = arb(cq)*2
    f = lambda x, an: x**2*(1 - x)**2/(1 - a*x)**n
    v = acb.integral(f, 0, 1)*30
    return v.real

def Iint(n, clo, chi):
    lo, hi = In(n, clo), In(n, chi)
    return lo.union(hi)  # I_n increasing in c on [0,1/2)

def polys(c, s, beta, q, I1, I2, al):
    b = 1 - 2*c
    g2 = s**2*(c*(c + 1 + s + (1 + 2*c)*(2 - s)*beta) + al*((2*b*beta + 2*b*s*(1 - beta) - 2*c*s)*I1 + (b*(b + 2*c*beta) - b*s*(1 - beta))*I2))
    g1 = -8*c*s**2*(c + 1) + 4*c*b*s - al*(8*b*s**2*I1 + 2*b**2*s*I2)
    g0 = 24*c**2*s**2 + 12*b*(1 + b) + 12*c*b*s
    d2 = -s**2*(c*beta + al*(I1 - b*(1 - beta)*I2))
    d1 = 4*c*s - 2*al*b*s*I2
    d0 = 12*b + 12*c*s
    g = (g2*q + g1)*q + g0
    d = (d2*q + d1)*q + d0
    return g + Q(2, 5)*c*d, d

def box_ok(clo, chi, slo, shi, high, qdepth=10):
    c = Q(clo.p, clo.q).union(Q(chi.p, chi.q)); s = Q(slo.p, slo.q).union(Q(shi.p, shi.q))
    b = 1 - 2*c
    if high:
        if (1568*s**2 - 961*b*(s + 2)**2) > 0:
            return 'excl'
    else:
        if (s - 4 + 24*c/5 + 96*c**2/25 + 128*c**3/25) > 0:
            return 'excl'
    I1, I2 = Iint(1, clo, chi), Iint(2, clo, chi)
    # L-hat numerator pieces
    zz = c*(s - 1)
    Pz = 12*c**2*(5 - 12*c) + zz*(576*c**2 - 720*c + 200) + zz**2*(80*c - 60)
    Pt = 5*(24*c**2 - 33*c + 10 + zz*(3 - 8*c))
    # region 1 (c<=1/4): L-hat >= 0 is analytic (concave Pz, affine Pt, positive endpoints; see check_lhat_endpoints)
    if high and not (Pz > 0 and Pt > 0):
        return False
    al = 9*(1 + c)/50
    betas = [(s - 1)/(s + 2), Q(1, 2)]
    minval = [None, None]
    # adaptive q subdivision on [0, 12/5]
    stack = [(fmpq(0), fmpq(12, 5), 0)]
    while stack:
        qa, qb, dep = stack.pop()
        q = Q(qa.p, qa.q).union(Q(qb.p, qb.q))
        ok = True
        for beta in betas:
            for alpha in (al, Q(0)):
                F1, F2 = polys(c, s, beta, q, I1, I2, alpha)
                if not (F1 > 0 and F2 > 0):
                    ok = False
                    break
                lo1, lo2 = float(F1.lower()), float(F2.lower())
                minval[0] = lo1 if minval[0] is None else min(minval[0], lo1)
                minval[1] = lo2 if minval[1] is None else min(minval[1], lo2)
            if not ok:
                break
        if not ok:
            if dep >= qdepth:
                return False
            mid = (qa + qb)/2
            stack += [(qa, mid, dep + 1), (mid, qb, dep + 1)]
    return minval

def run():
    t0 = time.time()
    Cs = fmpq(7081, 17298)
    rects = [(fmpq(0), fmpq(1, 4), False), (fmpq(1, 4), Cs, True)]
    stats = dict(acc=0, excl=0, maxdep=0)
    gmin = [None, None]
    for (c0, c1, high) in rects:
        stack = [(c0, c1, fmpq(1), fmpq(4), 0)]
        W = c1 - c0
        while stack:
            clo, chi, slo, shi, dep = stack.pop()
            res = box_ok(clo, chi, slo, shi, high)
            if res == 'excl':
                stats['excl'] += 1; continue
            if res:
                stats['acc'] += 1; stats['maxdep'] = max(stats['maxdep'], dep)
                for i in range(2):
                    gmin[i] = res[i] if gmin[i] is None else min(gmin[i], res[i])
                continue
            if dep > 40:
                print('FAIL at', clo, chi, slo, shi, high); sys.exit(1)
            if (chi - clo)/W >= (shi - slo)/3:
                m = (clo + chi)/2; stack += [(clo, m, slo, shi, dep + 1), (m, chi, slo, shi, dep + 1)]
            else:
                m = (slo + shi)/2; stack += [(clo, chi, slo, m, dep + 1), (clo, chi, m, shi, dep + 1)]
    print('CERTIFIED: accepted', stats['acc'], 'excluded', stats['excl'], 'max depth', stats['maxdep'],
          'min lower bounds F1,F2 =', gmin[0], gmin[1], 'time', round(time.time() - t0, 1))

if __name__ == '__main__':
    run()
