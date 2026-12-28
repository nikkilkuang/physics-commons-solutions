"""(C7): ||E||_{L^2(D)} and l_N(u) at both end points of I.
On every box of an n x n grid of D:   e(z) = e0+e1 X+e2 Y+R,  jets of the residual vector e at the centre
(degree 1) and on the box (degree 2, Lagrange remainder).  int phi^2 |e0+e1 X+e2 Y|^2 is computed exactly
(moments of the Gaussian: erf, exp), the remainder R enters with mass*sup|R|^2, and the two parts are joined with the
triangle inequality in L^2(D).   usage: python3 c7.py [n processes [side [swap]]]
side: -1 (sigma=0.54), 1 (sigma=0.57), 0 (both).
swap: negative control, the packet of the other end point is used (must fail)"""
import sys, time
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from multiprocessing import Pool
from fractions import Fraction as Fr
from box_d import *
import slots
set_prec(110)
W = (arb(W1), arb(W2)); Ls = (arb(L1), arb(L2)); LsF = (Fr(18, 100), Fr(30, 100))
SY1 = [(N*W[i]).sqrt() for i in range(2)]           # y_i = SY1[i] z_i
PK = load_packets()
if 'swap' in sys.argv: PK = {s: PK[-s] for s in PK}
SIDES = {-1: fmpq(54, 100), 1: fmpq(57, 100)}

# ---- polynomials with values in Q^15:  dict (i,j)->[15 fmpq]
def pol(side):
    m, c = PK[side]
    return {k: [fmpq(v, 2**44) for v in c[k]] for k in c}, fmpq(m, 2**40)
def dop(p, i):
    """d_i p = (partial_{y_i} - y_i) p"""
    out = {}
    def add(k, v):
        if k in out: out[k] = [a+b for a, b in zip(out[k], v)]
        else: out[k] = v
    for k, v in p.items():
        if k[i] > 0:
            k2 = list(k); k2[i] -= 1
            add(tuple(k2), [a*k[i] for a in v])
        k2 = list(k); k2[i] += 1
        add(tuple(k2), [-a for a in v])
    return out
MON = [(i, j) for i in range(6) for j in range(6) if i+j <= 5]
def cmat(p):
    return arb_mat(15, len(MON), [arb(p[k][r]) if k in p else arb(0) for r in range(15) for k in MON])
POLS = {}
for sd in SIDES:
    p, lam = pol(sd)
    d1, d2 = dop(p, 0), dop(p, 1)
    POLS[sd] = dict(p=cmat(p), d=[cmat(d1), cmat(d2)], dd=[cmat(dop(d1, 0)), cmat(dop(d2, 1))], lam=lam, raw=p)

def vec_jets(C, z1, z2, deg):
    """Taylor coefficients in z of the 15-vector polynomial with coefficient matrix C"""
    R = Ring(2, deg)
    y = [R.var(0, SY1[0]*z1, one=SY1[0]), R.var(1, SY1[1]*z2, one=SY1[1])]
    pw = [[R.const(arb(1))] for _ in range(2)]
    for i in range(2):
        for _ in range(5): pw[i].append(pw[i][-1]*y[i])
    mons = [pw[0][i]*pw[1][j] for (i, j) in MON]
    Mo = arb_mat(len(MON), R.nc, [m.c[k] for m in mons for k in range(R.nc)])
    return C*Mo             # 15 x nc

def colm(A, k):
    return arb_mat(A.nrows(), 1, [A[i, k] for i in range(A.nrows())])

def residual_jets(geo, P, z1, z2, deg, side, dz):
    """Taylor coefficients (degree <= deg) of the vector e;  geo: Geo of degree deg+1; Z_0 to degree dz<=deg
    (missing coefficients of Z_0 are NOT added; the caller must take care of them)"""
    R = Ring(2, deg)
    Q = POLS[side]
    pj = vec_jets(Q['p'], z1, z2, deg)
    dj = [vec_jets(Q['d'][i], z1, z2, deg) for i in range(2)]
    ddj = [vec_jets(Q['dd'][i], z1, z2, deg) for i in range(2)]
    H = [geo.H1.trunc(deg), geo.H2.trunc(deg)]
    V = [v.trunc(deg) for v in geo.V]
    NP = [v*N for v in P.trunc(deg).c]
    HY = []
    for i in range(2):
        h2 = H[i]*2
        HY.append([[geo.Y[i][a][b].trunc(deg)*h2 for b in range(5)] for a in range(5)])
    Mm = [slots.M_on_f(geo.X, k) for k in range(R.nc)]
    Bm = [[slots.SY_on_f(HY[i], k) for k in range(R.nc)] for i in range(2)]
    fac = [(W[i]/N).sqrt() for i in range(2)]
    out = []
    for k in range(R.nc):
        s = arb_mat(15, 1)
        for (a, b) in R.pairs[k]:
            for i in range(2):
                s = s+colm(ddj[i], b)*(-(W[i]*H[i].c[a]))
                s = s+(Bm[i][a]*colm(dj[i], b)+colm(dj[i], b)*V[i].c[a])*fac[i]
            s = s+colm(pj, b)*NP[a]+Mm[a]*colm(pj, b)
        out.append(s)
    out[0][0, 0] = out[0][0, 0]-arb(Q['lam'])
    return out, pj

def moments(yc, hy):
    """(1/sqrt(pi)) int_{yc-hy}^{yc+hy} e^{-y^2} X^k dy, X=(y-yc)/hy, k=0,1,2"""
    a, b = yc-hy, yc+hy
    ea, eb = (-a*a).exp(), (-b*b).exp()
    sp = arb.pi().sqrt()
    I0 = (b.erf()-a.erf())/2 if abs(float(yc)) < 2 else ((a.erfc()-b.erfc())/2 if float(yc) > 0 else ((-b).erfc()-(-a).erfc())/2)
    J1 = (ea-eb)/(2*sp)
    J2 = (a*ea-b*eb)/(2*sp)+I0/2
    return I0, (J1-yc*I0)/hy, (J2-2*yc*J1+yc*yc*I0)/(hy*hy)

def smooth(x):
    """S(x), S'(x), S''(x) for |x| >= 0 (ball x): S=1-s(v), v=(x-0.85)/0.15, s=6v^5-15v^4+10v^3 on 0<=v<=1"""
    v = (x-arb(fmpq(85, 100)))/arb(fmpq(15, 100))
    if v <= 0: return arb(1), arb(0), arb(0)
    # clip v to [0,1]: S, S', S'' are continuous, constant (1,0,0) for v<=0 and (0,0,0) for v>=1
    a = lo(v); b = up(v)
    a = a if a > 0 else arb(0); b = b if b < 1 else arb(1)
    v = interval(a, b)
    s = v**3*(10-15*v+6*v*v); s1 = 30*v**2*(1-v)**2; s2 = 60*v*(1-v)*(1-2*v)
    s = interval(amax(lo(s), arb(0)), amin(up(s), arb(1)))
    f = arb(fmpq(100, 15))
    return 1-s, -s1*f, -s2*f*f

def box(args):
    side, i, j, n = args
    t = t_of_sigma(SIDES[side])
    zq = (LsF[0]*Fr(2*i+1-n, n), LsF[1]*Fr(2*j+1-n, n)); hq = (LsF[0]/n, LsF[1]/n)
    fa = lambda q: arb(fmpq(q.numerator, q.denominator))
    zc = (fa(zq[0]), fa(zq[1])); h = (fa(hq[0]), fa(hq[1]))
    zb = (zc[0]+h[0]*UNIT, zc[1]+h[1]*UNIT)
    # base functions, thin t:  centre degree 3, box degree 4
    p = params(t, asqrt)
    x, jj = xj_jets(zc[0], zc[1], 3); cen = base_list(frame_metric(x, jj, p)); Pc = P_raw(x, jj, p)
    x, jj = xj_jets(zb[0], zb[1], 4); top = base_list(frame_metric(x, jj, p)); Pt = P_raw(x, jj, p)
    bx = [recenter(c, q, h, UNIT, ZERO1) for c, q in zip(cen, top)]; Pb = recenter(Pc, Pt, h, UNIT, ZERO1)
    gc = Geo(None, None, None, 2, base=base_unlist([f.trunc(2) for f in cen]))
    gb = Geo(None, None, None, 3, base=base_unlist([f.trunc(3) for f in bx]))
    ec, pc = residual_jets(gc, Pc, zc[0], zc[1], 1, side, 0)
    eb, pb = residual_jets(gb, Pb, zb[0], zb[1], 2, side, 1)
    # Z_0 p / N: value at the centre, first derivatives on the box
    Lm, Li = slots.Larb()
    gc.riemann(); gb.riemann()
    Z0c = Li*Z0_slots_jets(gc, 0)[0]*Lm
    Zb = [Li*m*Lm for m in Z0_slots_jets(gb, 1)]
    e0 = ec[0]+(Z0c*colm(pc, 0))*(arb(1)/N)
    zr = [(Zb[1+k]*colm(pb, 0)+Zb[0]*colm(pb, 1+k))*(h[k]/N) for k in range(2)]
    e1 = ec[1]*h[0]; e2 = ec[2]*h[1]
    # exact part: midpoints; everything else goes to R
    m0 = [e0[k, 0].mid() for k in range(15)]; m1 = [e1[k, 0].mid() for k in range(15)]; m2 = [e2[k, 0].mid() for k in range(15)]
    R2 = arb(0)
    for k in range(15):
        r = mag(e0[k, 0]-m0[k])+mag(e1[k, 0]-m1[k])+mag(e2[k, 0]-m2[k])+mag(zr[0][k, 0])+mag(zr[1][k, 0])
        r = r+mag(eb[3][k, 0])*h[0]*h[0]+mag(eb[4][k, 0])*h[0]*h[1]+mag(eb[5][k, 0])*h[1]*h[1]
        R2 = R2+r*r
    mx = moments(zc[0]*SY1[0], h[0]*SY1[0]); my = moments(zc[1]*SY1[1], h[1]*SY1[1])
    mass = mx[0]*my[0]
    d = lambda a, b: sum((u*v for u, v in zip(a, b)), arb(0))
    A = (d(m0, m0)*mass+d(m1, m1)*mx[2]*my[0]+d(m2, m2)*mx[0]*my[2]
         + 2*d(m0, m1)*mx[1]*my[0]+2*d(m0, m2)*mx[0]*my[1]+2*d(m1, m2)*mx[1]*my[1])
    Bq = R2*mass
    # commutator [A_N, chi_D] phi p = phi * comm
    Cq = arb(0)
    ax = [zb[k] if zq[k] > 0 else -zb[k] for k in range(2)]        # |z_k| (boxes do not cross 0: n even)
    sm = [smooth(ax[k]/Ls[k]) for k in range(2)]
    if not (sm[0][1].is_zero() and sm[1][1].is_zero()):
        Q = POLS[side]
        com = arb_mat(15, 1)
        p0 = colm(pb, 0)
        for k in range(2):
            sg = 1 if zq[k] > 0 else -1
            o = sm[1-k][0]
            c1 = sm[k][1]*o*sg/Ls[k]; c2 = sm[k][2]*o/Ls[k]**2
            dk = vec_jets(Q['d'][k], zb[0], zb[1], 0)
            H = gb.H[k].c[0]
            Bk = slots.SY_on_f(gb.Y[k], 0)*(2*H)+identity(15)*gb.V[k].c[0]
            com = com+(p0*(-(H*c2))+dk*(-(2*H*c1*SY1[k]))+(Bk*p0)*c1)*(arb(1)/N)
        Cq = sum((mag(com[k, 0])*mag(com[k, 0]) for k in range(15)), arb(0))*mass
    en = lambda x: tuple(int(s) for s in up(x).man_exp())
    return en(A), en(Bq), en(Cq), float(up(mass)), en(mass)

def ell_lower(side):
    """lower bound of l_N(u) = int kappa_c phi^2 p_0"""
    raw = POLS[side]['raw']
    c = {k: arb(v[0]) for k, v in raw.items()}
    main = c[(0, 0)]+(c[(2, 0)]+c[(0, 2)])/2
    a = [arb(fmpq(48, 100))*Ls[i]*SY1[i] for i in range(2)]
    sp = arb.pi().sqrt()
    def out(a):       # (1/sqrt pi) int_{|y|>a} |y|^k e^{-y^2}
        e = (-a*a).exp()/sp
        return [a.erfc(), e, a*e+a.erfc()/2, (a*a+1)*e]
    full = [arb(1), 1/sp, arb(1)/2, 1/sp]
    o = [out(q) for q in a]
    tail = sum((mag(v)*(o[0][i]*full[j]+full[i]*o[1][j]) for (i, j), v in c.items()), arb(0))
    return lo(main-up(tail))

if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 80
    np_ = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    assert n % 2 == 0
    A = [arb(fmpq(48, 100))*Ls[i]*SY1[i] for i in range(2)]
    eps = up(sum((a.erfc() for a in A), arb(0)).sqrt())
    allok = True
    which = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    for side in ((-1, 1) if which == 0 else (which,)):
        t0 = time.time()
        with Pool(np_) as pool:
            out = pool.map(box, [(side, i, j, n) for i in range(n) for j in range(n)], chunksize=16)
        de = lambda e: arb(e)
        sA = sum((de(o[0]) for o in out), arb(0)); sB = sum((de(o[1]) for o in out), arb(0)); sC = sum((de(o[2]) for o in out), arb(0))
        mass = sum((de(o[4]) for o in out), arb(0))
        lam = arb(POLS[side]['lam'])
        crop = up(mag(lam)*eps)
        nA, nB, nC = [up(up(s).sqrt()) for s in (sA, sB, sC)]
        tot = up(nA+nB+nC+crop)
        el = ell_lower(side)
        ok = bool(tot < fmpq(125, 10**5)) and bool(el > fmpq(98, 100))
        allok &= ok
        print('sigma=%.2f: ||phi e_lin|| <= %s, remainder <= %s, commutator <= %s, |lambda| eps <= %s ; ||E|| <= %s (needed < 0.00125) ; l_N(u) >= %s (needed > 0.98) : %s  (%d boxes, mass %.12f, %.1f s)' % (
            float(int(SIDES[side].p)/int(SIDES[side].q)), dec_hi(nA, 7), dec_hi(nB, 7), dec_hi(nC, 7), dec_hi(crop, 7), dec_hi(tot, 7), dec_lo(el, 6), ok, n*n, float(mass), time.time()-t0))
    print('(C7) %s for sigma=%s' % ('PROVED' if allok else 'NOT PROVED', {0: '0.54 and 0.57', -1: '0.54', 1: '0.57'}[which]))
    sys.exit(0 if allok else 1)
