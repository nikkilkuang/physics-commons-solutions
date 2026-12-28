"""(C2) and (C3) on closed D for all t in I.   Boxes are bisected adaptively.
usage: python3 c2c3.py [n1 n2 processes [controlP|controlXi]]
controlP, controlXi: negative controls.  A constant is replaced by a slightly false one; the program must then fail."""
import sys, time
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from multiprocessing import Pool
from fractions import Fraction as Fr
import numpy as np
from box_d import *
import slots
set_prec(80)

DT = arb(fmpq(15, 1000))/N                 # radius of the t ball
TM = t_of_sigma(fmpq(555, 1000))
T = TM+UNIT*DT
T2 = t_of_sigma(fmpq(54, 100))             # largest t in I
assert T.contains(t_of_sigma(fmpq(57, 100))) and T.contains(T2)
AL = (arb(AL1), arb(AL2)); W = (arb(W1), arb(W2)); GAM = arb(GAMMA)
CT = [fmpq(-m, 10**4) for m in (3265, 3266, 3267, 3268, 3269, 3270, 3272, 3274, 3276, 3278, 3280, 3282, 3285)]
CV = [fmpq(-m, 10**4) for m in (556, 557, 558, 559, 560, 562, 564, 566, 568, 570)]

PMIN = fmpq(3700, 10**4)
if 'controlP' in sys.argv: PMIN = fmpq(3718, 10**4)          # false: the sampled minimum is 0.37166
if 'controlXi' in sys.argv: CT = [fmpq(-3262, 10**4)]        # false: the sampled minimum is -0.32635

def frac_arb(q):
    return arb(fmpq(q.numerator, q.denominator))

def scal_lower(pc, pt, h, zc):
    """s(z)=N(P-V_al) at t=T2.  On the box z=zc+(h1 X,h2 Y), |X|,|Y|<=1:
         s >= s0 + s1 X + s2 Y + a X^2 + e Y^2 + qlo,   a,e >= 0 (exact numbers).   returns s0,s1,s2,a,e,qlo"""
    R4 = pt.R; R3 = pc.R
    c = lambda a, b: pc.c[R3.pos[(a, b)]]
    NA = [N*AL[i]*W[i]**2 for i in range(2)]
    s0 = N*c(0, 0)-NA[0]*zc[0]**2-NA[1]*zc[1]**2
    s1 = (N*c(1, 0)-2*NA[0]*zc[0])*h[0]
    s2 = (N*c(0, 1)-2*NA[1]*zc[1])*h[1]
    a = (N*c(2, 0)-NA[0])*h[0]**2
    b = N*c(1, 1)*h[0]*h[1]
    d = (N*c(0, 2)-NA[1])*h[1]**2
    # a X^2 + b X Y + d Y^2 >= (1-th) a X^2 + (d - b^2/(4 th a)) Y^2  for 0<th<=1, a>0
    A2 = E2 = arb(0)
    q = None
    if a > 0:
        for th in (fmpq(1, 8), fmpq(1, 2), fmpq(1)):
            e = d-b*b/(4*arb(th)*a)
            if e >= 0 or th == 1:
                A2 = lo(a*arb(1-th)); A2 = A2 if A2 > 0 else arb(0)
                E2 = lo(e)
                q = arb(0)
                if not (E2 >= 0):
                    q = E2; E2 = arb(0)
                break
    else:
        q = lo(a*ZERO1+b*UNIT+d*ZERO1)
    rem = arb(0)
    for (i, j), k in R3.pos.items():
        if i+j == 3:
            rem = rem+mag(N*pc.c[k])*h[0]**i*h[1]**j
    for (i, j), k in R4.pos.items():
        if i+j == 4:
            rem = rem+mag(N*pt.c[k])*h[0]**i*h[1]**j
    return s0, s1, s2, A2, E2, q-up(rem)

def affine(s, m1, m2):
    """an affine lower bound s0'+s1' X+s2' Y of s on the box.  a X^2 >= a(2 X0 X - X0^2) for every X0;
    X0 is chosen (floating point) for the extra slopes m1, m2"""
    s0, s1, s2, a, e, q = s
    out0 = s0+q; ss = []
    for sl, m, a_ in ((s1, m1, a), (s2, m2, e)):
        if a_ > 0:
            X0 = max(-1.0, min(1.0, -(float(sl.mid())+m)/(2*float(a_))))
            X0 = arb(X0)
            out0 = out0-a_*X0*X0
            sl = sl+2*a_*X0
        ss.append(sl)
    return out0, ss[0], ss[1]

def rot_test(consts, s, M, E, D0, n):
    """largest c in consts with  s(z) I + sym M(z) + E(z) - D0 - c > 0 on the box"""
    Mc, M1, M2, RM, Mt = M
    A0 = Mc+E-D0
    mid = npmid(A0); mid = (mid+mid.T)/2
    ev, V = np.linalg.eigh(mid)
    V = V[:, ::-1].copy()                  # largest eigenvalue first
    Q = fl2mat(V); Qt = Q.transpose()
    QQ = Qt*Q
    D1 = Qt*M1*Q; D2 = Qt*M2*Q
    s0, s1, s2 = affine(s, float(D1[n-1, n-1].mid()), float(D2[n-1, n-1].mid()))
    B = Qt*(A0+RM)*Q+QQ*s0
    B = B+(D1+QQ*s1)*UNIT+(D2+QQ*s2)*UNIT+(Qt*Mt*Q)*UNIT
    for c in consts:
        if posdef(B-QQ*arb(c)):
            return c
    return None

def smallC(q, n, SY, eye):
    """C_i on the box"""
    return [eye*(-(q.H[i].c[0]*q.dlogmu[i].c[0]))+SY(q.Y[i], 0)*(2*q.H[i].c[0]) for i in range(2)]

def check(z1, z2, r1, r2):
    """box centre and half widths as Fractions"""
    zc = (frac_arb(z1), frac_arb(z2)); h = (frac_arb(r1), frac_arb(r2))
    bs = Base(zc, h, TM, T, DT, 4)
    cen, box = bs.cen, bs.box
    qc = bs.geo_thin(2)            # centre, t=t_m
    qt = bs.geo_dt(2)              # centre, one t-derivative, t in T
    qb = bs.geo_box(3)             # whole box, t in T
    # ---- (C2)
    H = []
    for i, f in enumerate((6, 7)):
        a = cen[f]; b = box[f]
        v = a.c[0]+a.c[1]*h[0]*UNIT+a.c[2]*h[1]*UNIT+sum((b.c[3+m]*h[0]**(2-m)*h[1]**m*(UNIT if m == 1 else ZERO1) for m in range(3)), arb(0))
        H.append(v)
    ok = bool(H[0] > fmpq(829, 1000) and H[0] < fmpq(1175, 1000) and H[1] > fmpq(968, 1000) and H[1] < fmpq(10045, 10**4))
    pc, pt = P_center_box(zc[0], zc[1], h, T2, 4)
    s = scal_lower(pc, pt, h, zc)
    t0_, t1_, t2_ = affine(s, 0.0, 0.0)
    slow = t0_-mag(t1_)-mag(t2_)
    ok = ok and bool(slow > PMIN)
    if not ok:
        return None
    # ---- (C3)
    Hb = H
    den = [1/(4*N*(Hb[i]-AL[i])) for i in range(2)]
    qb.riemann()
    res = []
    Lm, Li = slots.Larb()
    e15 = identity(15); e5 = identity(5)
    R1 = qc.X[0][3].R; R2 = qb.X[0][3].R
    i10, i01 = R1.pos[(1, 0)], R1.pos[(0, 1)]
    pT = qt.X[0][3].R.pos
    iS = pT[(0, 0, 1)]; iSz = [(pT[(1, 0, 1)], h[0]), (pT[(0, 1, 1)], h[1])]
    sec = [(R2.pos[(2, 0)], h[0]**2), (R2.pos[(1, 1)], h[0]*h[1]), (R2.pos[(0, 2)], h[1]**2)]
    for (n, Mf, SY, eye, Z) in ((15, slots.M_on_f, slots.SY_on_f, e15, Li*Z0_slots(qb)*Lm), (5, slots.M_vec, slots.SY_vec, e5, Z0_vec(qb))):
        Mc = symmetrize(Mf(qc.X, 0)); M1 = symmetrize(Mf(qc.X, i10))*h[0]; M2 = symmetrize(Mf(qc.X, i01))*h[1]
        # Taylor formula in z at fixed t (second order remainder RM on the box, t in T); the value and the
        # slopes at the centre depend on t:  f(t) = f(t_m)+(t-t_m) f'(t'), |t-t_m|<=DT
        Mt = symmetrize(Mf(qt.X, iS))*DT
        RM = None
        for k, w in iSz:
            q = ballmat(symmetrize(Mf(qt.X, k)))*(w*DT)
            RM = q if RM is None else RM+q
        for k, w in sec:
            q = ballmat(symmetrize(Mf(qb.X, k)))*w
            RM = q if RM is None else RM+q
        C = smallC(qb, n, SY, eye)
        CC = C[0]*C[0].transpose()*den[0]+C[1]*C[1].transpose()*den[1]
        D0 = [[arb(0)]*n for _ in range(n)]
        if n == 15:
            for i in range(1, 15): D0[i][i] = GAM
        D0 = arb_mat(D0)
        for zz in (Z, None):
            E = -CC if zz is None else symmetrize(zz)*(arb(1)/N)-CC
            c = rot_test(CT if n == 15 else CV, s, (Mc, M1, M2, RM, Mt), E, D0, n)
            if c is None:
                return None
            res.append(c)
    return [lo(H[0]), up(H[0]), lo(H[1]), up(H[1]), lo(slow)], res

def work(args):
    """adaptive bisection of one starting box; returns summary"""
    z1, z2, r1, r2 = args
    stack = [(z1, z2, r1, r2, 0)]
    ex = [Ext() for _ in range(5)]
    cmin = [None]*4
    nb = 0; maxd = 0
    while stack:
        a, b, ra, rb, dep = stack.pop()
        try:
            r = check(a, b, ra, rb)
        except NotFinite:
            r = None
        if r is None:
            if dep > 8:
                return ('FAIL', float(a), float(b), float(ra), float(rb))
            for sa in (-1, 1):
                for sb in (-1, 1):
                    stack.append((a+sa*ra/2, b+sb*rb/2, ra/2, rb/2, dep+1))
            continue
        nb += 1; maxd = max(maxd, dep)
        for e, v in zip(ex, r[0]): e.add(v)
        cmin = [v if w is None or v < w else w for v, w in zip(r[1], cmin)]
    return ('OK', nb, maxd, [(str(e.lo.man_exp()), str(e.hi.man_exp())) for e in ex], [(int(c.p), int(c.q)) for c in cmin])

def me(s):
    a, b = s.strip('()').split(',')
    from flint import fmpz
    return arb((int(a), int(b)))

if __name__ == '__main__':
    n1 = int(sys.argv[1]) if len(sys.argv) > 1 else 24
    n2 = int(sys.argv[2]) if len(sys.argv) > 2 else 24
    np_ = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    t0 = time.time()
    boxes = [(Fr(18, 100)*Fr(2*i+1-n1, n1), Fr(30, 100)*Fr(2*j+1-n2, n2), Fr(18, 100)/n1, Fr(30, 100)/n2) for i in range(n1) for j in range(n2)]
    with Pool(np_) as pool:
        out = pool.map(work, boxes, chunksize=4)
    bad = [o for o in out if o[0] != 'OK']
    print('(C2),(C3): start grid %dx%d, failed: %d' % (n1, n2, len(bad)))
    for o in bad[:10]: print('   ', o)
    if not bad:
        ex = [Ext() for _ in range(5)]
        for o in out:
            for e, (a, b) in zip(ex, o[3]): e.add(me(a)); e.add(me(b))
        cm = [min(fmpq(*o[4][k]) for o in out) for k in range(4)]
        print('  boxes %d, max depth %d, time %.1f s' % (sum(o[1] for o in out), max(o[2] for o in out), time.time()-t0))
        print('  (C2) PROVED: H1 in (%s,%s)  H2 in (%s,%s)  N(P-V_alpha) > %s   for all t in I (uses d_t P<0 on D x I, see dtp_sign.py)' % (
            dec_lo(ex[0].lo, 6), dec_hi(ex[1].hi, 6), dec_lo(ex[2].lo, 6), dec_hi(ex[3].hi, 6), dec_lo(ex[4].lo, 5)))
        print('  (C3) PROVED: Xi_N-gamma S0 >= %s (tensors), %s (tensors, Z0=0); Xi_N >= %s (covectors), %s (covectors, Z0=0)' % tuple('%.4f' % (int(c.p)/int(c.q)) for c in cm))
    sys.exit(1 if bad else 0)
