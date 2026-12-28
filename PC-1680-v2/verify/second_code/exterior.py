"""(C1) in the form needed by the proof:  4 r + (12 K_0^2 + 2 |Riem|_+)/4096 < TOL * 4096 * P_t   (TOL=1/2)
at all free points with s_D>=0.999999, for all t in [t_*-0.57/4096, t_*].
The closed rectangle [-1,1]x[0,1] is bisected adaptively.  Boxes that touch the edges, the corners and
infinity (-1,0) are treated by the same formulas (ext.py): all scaled quantities are bounded there.
With the argument "literal" the inequality is proved exactly as printed in (C1), with 2 sqrt(17 S^2+4 B^2)
in place of 2 |Riem|_+ (S, B: the norms defined before (5.5)); this is a stronger statement.
usage: python3 exterior.py [t-pieces processes tol_numerator tol_denominator [literal] [shift]]"""
import sys, time
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from multiprocessing import Pool
from fractions import Fraction as Fr
from ext import *
set_prec(80)
NM_H = ['A', 'P1', 'P2', 'P3', 'E', 'YF', 'YS']
NM_I = ['A', 'P1', 'P2', 'P3', 'E', 'WF', 'WS']

def quad_lower(f0, f1, f2, a, b, d):
    """lower bound of f0+f1 X+f2 Y+a X^2+b X Y+d Y^2 on |X|,|Y|<=1"""
    if a > 0 and d > 0 and b*b < 4*a*d:
        # b X Y >= -|b|(s X^2 + Y^2/s)/2, s=sqrt(a/d) (approximately; any s>0 is allowed)
        s = arb(float((a/d).sqrt().mid()))
        B = mag(b)
        a2 = lo(a-B*s/2); d2 = lo(d-B/(2*s))
    else:
        a2 = d2 = arb(-1)
    if a2 >= 0 and d2 >= 0:
        q = f0
        for l, e in ((f1, a2), (f2, d2)):
            l = mag(l)                      # l, e are exact numbers, so the comparisons are decided
            if l < 2*e:
                q = q-l*l/(4*e)            # min of l X+e X^2 inside
            elif l >= 2*e:
                q = q-l+e                  # min at |X|=1
            else:
                raise NotFinite
        return lo(q)
    return lo(f0-mag(f1)-mag(f2)+a*ZERO1+b*UNIT+d*ZERO1)

def psi_lower(TD, B, g, xc, jc, h):
    """lower bound, for all points of the box and all t, of Psi = (j+a) W^-1... = P_t j a/R^2:
         Psi = PP/(P0 (1-j)(1+ux)(1+utx)(2+cj)(e0-e1 j) A),   Phat=(W/R^2)P_t = Psi/(j+a).
       z-dependence at t=tm: Taylor degree 2 + Lagrange remainder; t-dependence: |t-tm| sup |d_t Psi|"""
    if not (g.b > 0):
        return None
    names = ['PP', 'A']
    if SHIFT:
        cen, bx = shift_mats(TD.C0, names, xc, jc, h[0], h[1], 3)
        vc = {k: mat_to_jet(cen[k], 2) for k in names}
    else:
        vc = poly_jets(TD.C0, names, xc, jc, 2)
        bx = poly_jets(TD.C0, names, g.x, g.j, 3)
    S = TD.S0
    P0 = 2*S['k']*S['k']*S['c']*(1-S['u'])
    def psi(v, x, j, deg):
        Rg = Ring(2, deg); X = Rg.var(0, x); Jv = Rg.var(1, j)
        den = (1-Jv)*(X*S['u']+1)*(X*(S['u']*S['t'])+1)*(Jv*S['c']+2)*(Jv*(-S['t']*(1-S['u']))+(1-S['u']*S['t']))*v['A']
        return v['PP']*den.inv()*(1/P0)
    f = psi(vc, xc, jc, 2)
    F = psi(bx, g.x, g.j, 3)
    r = sum((mag(F.c[F.R.pos[(i, 3-i)]])*h[0]**i*h[1]**(3-i) for i in range(4)), arb(0))
    I = f.R.pos
    q = quad_lower(f.c[0], f.c[I[(1, 0)]]*h[0], f.c[I[(0, 1)]]*h[1], f.c[I[(2, 0)]]*h[0]*h[0], f.c[I[(1, 1)]]*h[0]*h[1], f.c[I[(0, 2)]]*h[1]*h[1])
    val = q-up(r)
    if TD.dt is not None:
        # d_t Psi on box x T
        if SHIFT:
            _, b2 = shift_mats(TD.C, names, xc, jc, h[0], h[1], 0)
            _, b3 = shift_mats(TD.dC, names, xc, jc, h[0], h[1], 0)
        else:
            # value on the box: centre + first derivatives on the box
            def on_box(CC):
                a0 = poly_jets(CC, names, xc, jc, 0); a1 = poly_jets(CC, names, g.x, g.j, 1)
                return {k: recenter(a0[k], a1[k], h, UNIT, ZERO1) for k in names}
            b2, b3 = on_box(TD.C), on_box(TD.dC)
        val = val-mag(dt_psi(TD, g, b2, b3))*TD.dt
    return lo(val)
def dt_psi(TD, g, b2, b3):
    """d_t Psi on the box for all t in T, by hand (logarithmic derivative); b2, b3: PP, A and their t-derivatives.
    Tested against difference quotients in test_tderiv.py"""
    s, s1 = TD.S, TD.S1
    x, j = g.x, g.j
    u, t, c = s['u'], s['t'], s['c']
    p0 = 2*s['k']*s['k']*c*(1-u)
    ut, ut1 = u*t, s1['u']*t+u
    e = (1-ut)-t*(1-u)*j
    e_1 = -ut1-((1-u)-t*s1['u'])*j
    A, A1 = b2['A'].c[0], b3['A'].c[0]
    den = p0*g.b*(1+u*x)*(1+ut*x)*(2+c*j)*e*A
    dl = 2*s1['k']/s['k']+s1['c']/c-s1['u']/(1-u)+s1['u']*x/(1+u*x)+ut1*x/(1+ut*x)+s1['c']*j/(2+c*j)+e_1/e+A1/A
    return b3['PP'].c[0]/den-b2['PP'].c[0]/den*dl

LITERAL = 'literal' in sys.argv
SHIFT = 'shift' in sys.argv         # box enclosures of the polynomials by a finite Taylor shift (sharper)
def evaluate(TD, B, want=False):
    """returns (lhs upper bound, Phat lower bound) or None when an enclosure is not finite"""
    K = TD.const; c = K['c']
    g = Geom(B, c)
    xc = arb((B.x0+B.x1)/2); jc = arb((B.j0+B.j1)/2)
    h = (arb((B.x1-B.x0)/2), arb((B.j1-B.j0)/2))
    form = 'hor' if B.j1 > fmpq(1, 2) else 'inf'
    if form == 'hor':
        g.eta_s = (g.sj/g.R, g.sa/g.R)
    names = NM_H if form == 'hor' else NM_I
    if SHIFT:
        cen, bx = shift_mats(TD.C, names, xc, jc, h[0], h[1], 3)
        vc = {k: mat_to_jet(cen[k], 2) for k in names}
    else:
        vc = poly_jets(TD.C, names, xc, jc, 2)
        bx = poly_jets(TD.C, names, g.x, g.j, 3)
    rc = regular_jets(vc, K, xc, jc, 2, form)
    rb = regular_jets(bx, K, g.x, g.j, 3, form)
    reg = [recenter(p, q, h, UNIT, ZERO1).trunc(2) for p, q in zip(rc, rb)]
    for i in (0, 1, 3, 4, 5, 6):
        if not (reg[i].c[0] > 0):
            return None
    qs = quantities(g, reg, form, c, LITERAL)
    kn, r2, K02, S, (p1, p2, q, iD) = qs[:5]
    if not (r2.is_finite() and K02.is_finite() and S.is_finite() and kn.is_finite()):
        return None
    r2h, Kh, Sh = up(r2), up(K02), up(S)
    if not (r2h >= 0 and Kh >= 0 and Sh >= 0):
        return None
    Rh = up(Sh.sqrt())
    if LITERAL:
        s_, b_ = qs[5]
        Rh = up((17*s_*s_+4*b_*b_).sqrt())
    lhs = up(4*r2h.sqrt()+(12*Kh+2*Rh)/N)
    # lower bounds of Phat
    m = None
    for th in g.t1:
        v = lo(4*arb(th)*p2+arb(1-th)*p1)
        m = v if m is None else amin(m, v)
    Pb = lo(m*iD+4*g.W*q*iD-sq(kn)) if m > 0 else None
    try:
        ps = psi_lower(TD, B, g, xc, jc, h)
    except NotFinite:
        ps = None
    Pa = None
    if ps is not None and ps > 0:
        Pa = lo(ps/g.japh)
    best = Pb
    if Pa is not None and (best is None or Pa > best): best = Pa
    if best is None: return None
    if want: return lhs, best, dict(r=r2h.sqrt(), K02=Kh, Riem=Rh, Pa=Pa, Pb=Pb)
    return lhs, best

# the excluded open rectangle {s_D<0.999999} (exact rationals)
fq = lambda f: fmpq(*f.as_integer_ratio())
EXX = (fq(XC)-fmpq(999999, 10**6)*L1*fq(F33), fq(XC)+fmpq(999999, 10**6)*L1*fq(F33))
EXJ = (fq(JC)-fmpq(999999, 10**6)*L2*fq(F44), fq(JC)+fmpq(999999, 10**6)*L2*fq(F44))
def excluded(B):
    return EXX[0] < B.x0 and B.x1 < EXX[1] and EXJ[0] < B.j0 and B.j1 < EXJ[1]

def tpieces(n):
    """[t_*-0.57/N, t_*] in n pieces: centre (exact number) and radius.  The radius is enlarged by the error of t_*
    and of the rounding; it is checked that every piece contains both of its end points (as balls)."""
    out = []
    for i in range(n):
        s0, s1 = fmpq(57, 100)*fmpq(i, n), fmpq(57, 100)*fmpq(i+1, n)        # sigma runs through [s0,s1]
        z = t_of_sigma((s0+s1)/2)
        tm = z.mid()
        dt = up(arb((s1-s0)/2)/N+4*mag(z-tm))
        T = tm+UNIT*dt
        assert tm.is_exact() and T.contains(t_of_sigma(s0)) and T.contains(t_of_sigma(s1))
        out.append((tm, dt))
    return out
_TD = {}
def get_TD(n, i):
    if (n, i) not in _TD:
        tm, dt = tpieces(n)[i]
        _TD[(n, i)] = Tdata(tm, dt)
    return _TD[(n, i)]

def work(args):
    n, i, bx, tol, maxdepth = args
    TD = get_TD(n, i)
    tolq = arb(fmpq(*tol))
    stack = [(Box(*[fmpq(*z) for z in bx]), 0)]
    acc = 0; exc = 0; fail = []; worst = None; Pmin = None; deep = 0; where = None
    while stack:
        B, d = stack.pop()
        if excluded(B):
            exc += 1; continue
        try:
            r = evaluate(TD, B)
        except NotFinite:
            r = None
        if r is not None and r[1] > 0 and r[0] < tolq*N*r[1]:
            acc += 1; deep = max(deep, d)
            q = up(r[0]/(N*r[1]))
            if worst is None or q > worst: worst = q; where = tuple(float(int(z.p)/int(z.q)) for z in (B.x0, B.x1, B.j0, B.j1))
            if Pmin is None or r[1] < Pmin: Pmin = r[1]
            continue
        if d >= maxdepth:
            fail.append(tuple(float(int(z.p)/int(z.q)) for z in (B.x0, B.x1, B.j0, B.j1)))
            if len(fail) > 20: break
            continue
        xm, jm = (B.x0+B.x1)/2, (B.j0+B.j1)/2
        # split the direction that is longer (x-range is 2, j-range is 1)
        if (B.x1-B.x0) >= 2*(B.j1-B.j0):
            stack += [(Box(B.x0, xm, B.j0, B.j1), d+1), (Box(xm, B.x1, B.j0, B.j1), d+1)]
        else:
            stack += [(Box(B.x0, B.x1, B.j0, jm), d+1), (Box(B.x0, B.x1, jm, B.j1), d+1)]
    f = lambda v: None if v is None else tuple(int(z) for z in v.man_exp())
    return acc, exc, fail, f(worst), f(Pmin), deep, where

if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    np_ = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    tol = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1, 2)
    t0 = time.time()
    m = 8
    start = [((Fr(2*i, m)-1).as_integer_ratio(), (Fr(2*i+2, m)-1).as_integer_ratio(), Fr(j, m).as_integer_ratio(), Fr(j+1, m).as_integer_ratio()) for i in range(m) for j in range(m)]
    jobs = [(n, i, b, tol, 24) for i in range(n) for b in start]
    with Pool(np_) as pool:
        out = pool.map(work, jobs, chunksize=1)
    fails = [(j[1],)+f for j, o in zip(jobs, out) for f in o[2]]
    acc = sum(o[0] for o in out); exc = sum(o[1] for o in out)
    wl = [(arb(o[3]), o[6]) for o in out if o[3] is not None]
    W_ = wl[0]
    for q in wl:
        if q[0] > W_[0]: W_ = q
    pl = [arb(o[4]) for o in out if o[4] is not None]
    Pm = pl[0]
    for q in pl: Pm = amin(Pm, q)
    print(('(C1) literal form with sqrt(17S^2+4B^2), ' if LITERAL else '(C1) with |Riem|_+, ')+'TOL=%d/%d: %d t-pieces, accepted boxes %d, excluded boxes (inside s_D<0.999999) %d, failed %d, max depth %d, %.1f s' % (
        tol[0], tol[1], n, acc, exc, len(fails), max(o[5] for o in out), time.time()-t0))
    for f in fails[:20]: print('   FAILED t-piece %d box x in [%.6f,%.6f], j in [%.6f,%.6f]' % f)
    if not fails:
        print('(C1) PROVED: loss/(4096 P_t) <= %s (box %s), Phat=(W/R^2)P_t >= %s, W=ja/(j+a)' % (dec_hi(W_[0], 5), W_[1], dec_lo(Pm*10**5, 3)+'e-5'))
    sys.exit(1 if fails else 0)
