"""(C5): for all t in I and 1/2<=s_D<=1:  eigenvalues of J_1, J_2;  ||C_i|| (both ranks);  K_0;  the loss e.
usage: python3 c5.py [n processes [sharp|controlC|controlJ]]   (n divisible by 4)
sharp: constants near the true extrema;  controlC, controlJ: negative controls with slightly false constants (must fail)"""
import sys, time
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from multiprocessing import Pool
from fractions import Fraction as Fr
from box_d import *
from adm_frame import adm_values
from slots import ismer
import slots
from c2c3 import TM, T, DT, frac_arb
set_prec(80)
BND = dict(J1lo=fmpq(7020, 10**4), J1hi=fmpq(1460, 1000), J2lo=fmpq(456, 10**4), J2hi=fmpq(89, 10),
           C1=fmpq(233, 100), C2=fmpq(483, 100), K0=fmpq(422, 1000), e=fmpq(975, 1000))
# sharper targets (argument "sharp"): boxes are divided until these hold
if 'sharp' in sys.argv:
    BND = dict(J1lo=fmpq(7030, 10**4), J1hi=fmpq(14585, 10**4), J2lo=fmpq(4569, 10**5), J2hi=fmpq(887, 100),
               C1=fmpq(190, 100), C2=fmpq(364, 100), K0=fmpq(412, 1000), e=fmpq(945, 1000))
if 'controlC' in sys.argv: BND['C1'] = fmpq(1885, 1000)       # false: the sampled supremum is 1.8911
if 'controlJ' in sys.argv: BND['J2lo'] = fmpq(4573, 10**5)    # false: the sampled minimum is 0.045708
SH = {k: [v] for k, v in BND.items()}

def eig_test(Jc, D, lower, consts):
    """Jc + X D[0] + Y D[1] + S D[2], |X|,|Y|,|S|<=1 (ball matrices).  best constant c with J>c (lower) or J<c"""
    n = Jc.nrows()
    ev, V = np.linalg.eigh((npmid(Jc)+npmid(Jc).T)/2)
    if lower: V = V[:, ::-1].copy()
    Q = fl2mat(V); Qt = Q.transpose(); QQ = Qt*Q
    B = Qt*Jc*Q
    for d in D:
        B = B+(Qt*d*Q)*UNIT
    for c in consts:
        A = B-QQ*arb(c) if lower else QQ*arb(c)-B
        if posdef(A):
            return c
    return None

def Jmats(q, idx, deg):
    """Taylor coefficients idx (list) of J_1 and J_2 as jets products; q: Geo with degree>=deg"""
    t = lambda f: f.trunc(deg)
    Gi = [[t(q.Gi[a][b]) for b in range(3)] for a in range(3)]
    H = [t(q.H1), t(q.H2)]
    w = (-Gi[0][0]).inv()
    zero = H[0]*0
    mu = (-(t(q.det))*(H[0]*H[1]).inv()).sqrt()
    Q = [[None]*5 for _ in range(5)]
    for a in range(3):
        for b in range(a, 3):
            Q[a][b] = Q[b][a] = Gi[a][b]+Gi[a][0]*Gi[0][b]*w*2
    Q[3][3] = H[0]; Q[4][4] = H[1]
    J1 = [[Q[a][b]*mu if Q[a][b] is not None else zero for b in range(5)] for a in range(5)]
    n = len(idx)
    out1 = [arb_mat(5, 5, [J1[a][b].c[k] for a in range(5) for b in range(5)]) for k in idx]
    # Gram matrix of Q x Q on the slots
    cache = {}
    def pr(a, c, b, d):
        if Q[a][c] is None or Q[b][d] is None: return None
        key = tuple(sorted((tuple(sorted((a, c))), tuple(sorted((b, d))))))
        if key not in cache:
            cache[key] = J1[a][c]*Q[b][d]
        return cache[key]
    ent = [[None]*15 for _ in range(15)]
    for r, (a, b) in enumerate(SLOTS):
        for s, (c, d) in enumerate(SLOTS):
            if s < r:
                ent[r][s] = ent[s][r]; continue
            L = [(a, c, b, d)]
            if a != b: L.append((b, c, a, d))
            if c != d: L.append((a, d, b, c))
            if a != b and c != d: L.append((b, d, a, c))
            tot = None
            for z in L:
                v = pr(*z)
                if v is not None: tot = v if tot is None else tot+v
            ent[r][s] = tot
    out2 = [arb_mat(15, 15, [ent[r][s].c[k] if ent[r][s] is not None else arb(0) for r in range(15) for s in range(15)]) for k in idx]
    return out1, out2

def Cmat(q, i, n, SY, dz, dt=False):
    """Taylor coefficients (value; z1-, z2-derivative if dz=1; t-derivative if dt) of C_i=-H_i d_i log mu-2H_i D_i on
    amplitudes;  D_i h = -(Y_i h + h Y_i^T)"""
    H2 = q.H[i].trunc(dz)*2
    dl = q.dlogmu[i].trunc(dz)*H2*(-arb(0.5))
    Yj = [[(q.Y[i][a][b].trunc(dz)*H2 if ismer(a) == ismer(b) else None) for b in range(5)] for a in range(5)]
    zero = H2*0
    Yj = [[zero if v is None else v for v in r] for r in Yj]
    return [SY(Yj, k)+identity(n)*dl.c[k] for k in range(H2.R.nc)]

def check(z1, z2, r1, r2):
    zc = (frac_arb(z1), frac_arb(z2)); h = (frac_arb(r1), frac_arb(r2))
    bs = Base(zc, h, TM, T, DT, 4)
    qc = bs.geo_thin(1); qt = bs.geo_dt(1); qb = bs.geo_box(2)
    qb.riemann()
    Lm, Li = slots.Larb(); Lt = Lm.transpose()
    res = {}
    a1, a2 = Jmats(qc, [0], 0)
    # J(z,t) = J(z_c,t_m) + (t-t_m) d_t J(z_c,t') + sum (z-z_c)_i d_i J(z',t)
    b1, b2 = Jmats(qb, [1, 2], 1)
    c1, c2 = Jmats(qt, [qt.H1.R.lower(0).pos[(0, 0, 1)]], 0)
    b1 = [m*h[i] for i, m in enumerate(b1)]+[c1[0]*DT]
    b2 = [Lt*m*Lm*h[i] for i, m in enumerate(b2)]+[Lt*c2[0]*Lm*DT]
    J1c = a1[0]; J2c = Lt*a2[0]*Lm
    for nm, J, D, low in (('J1lo', J1c, b1, True), ('J1hi', J1c, b1, False), ('J2lo', J2c, b2, True), ('J2hi', J2c, b2, False)):
        c = eig_test(J, D, low, SH[nm])
        if c is None: return None
        res[nm] = c
    # C_i:  C^T C = value at (z_c,t_m) + (t-t_m) d_t + sum (z-z_c)_k d_k ;  test c^2 - C^T C > 0
    for i in range(2):
        for (n, SY) in ((15, slots.SY_on_f), (5, slots.SY_vec)):
            nm = 'C%d' % (i+1)
            C0 = Cmat(qc, i, n, SY, 0)[0]
            Cb = Cmat(qb, i, n, SY, 1)                      # value and two z-derivatives on the box
            Ct = Cmat(qt, i, n, SY, 0, True)                # value and t-derivative at z_c, t in T
            der = [(Cb[0].transpose()*Cb[1+k])*h[k] for k in range(2)]+[(Ct[0].transpose()*Ct[1])*DT]
            der = [d+d.transpose() for d in der]
            c = eig_test(C0.transpose()*C0, der, False, [v*v for v in SH[nm]])
            if c is None: return None
            res[nm] = SH[nm][0]
    r2, K2, R2 = adm_values(qb)
    K0 = up(up(K2).sqrt())
    if not (r2 >= 0) or not (R2 >= 0):       # squares of real numbers: replace by the nonnegative part
        r2 = interval(0, up(r2)); R2 = interval(0, up(R2))
    e = up(4*up(r2).sqrt()+(12*up(K2)+2*up(R2).sqrt())/N)
    if not (K0 < BND['K0'] and e < BND['e']): return None
    res['K0'] = K0; res['e'] = e
    return res

def work(args):
    stack = [args+(0,)]; nb = 0; maxd = 0; acc = {}
    while stack:
        a, b, ra, rb, dep = stack.pop()
        try:
            r = check(a, b, ra, rb)
        except NotFinite:
            r = None
        if r is None:
            if dep > 7: return ('FAIL', float(a), float(b), float(ra), float(rb))
            stack += [(a+sa*ra/2, b+sb*rb/2, ra/2, rb/2, dep+1) for sa in (-1, 1) for sb in (-1, 1)]
            continue
        nb += 1; maxd = max(maxd, dep)
        for k, v in r.items():
            if k not in acc: acc[k] = v
            elif k in ('J1lo', 'J2lo'): acc[k] = min(acc[k], v)
            elif k in ('K0', 'e'): acc[k] = amax(acc[k], v)
            else: acc[k] = max(acc[k], v)
    enc = {k: (('q', int(v.p), int(v.q)) if isinstance(v, fmpq) else ('a',)+tuple(int(s) for s in v.man_exp())) for k, v in acc.items()}
    return ('OK', nb, maxd, enc)
def dec(e):
    return fmpq(e[1], e[2]) if e[0] == 'q' else arb((e[1], e[2]))

if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 32
    np_ = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    assert n % 4 == 0
    t0 = time.time()
    l1, l2 = Fr(18, 100), Fr(30, 100)
    boxes = []
    for i in range(n):
        for j in range(n):
            a, b = l1*Fr(2*i+1-n, n), l2*Fr(2*j+1-n, n)
            if abs(a)+l1/n <= l1/2 and abs(b)+l2/n <= l2/2:
                continue                                         # inside s_D<=1/2
            boxes.append((a, b, l1/n, l2/n))
    assert len(boxes) == n*n-(n//2)**2
    with Pool(np_) as pool:
        out = pool.map(work, boxes, chunksize=4)
    bad = [o for o in out if o[0] != 'OK']
    print('(C5): start grid %dx%d without the inner half (%d boxes), failed: %d' % (n, n, len(boxes), len(bad)))
    for o in bad[:10]: print('   ', o)
    if not bad:
        tot = {}
        for o in out:
            for k, e in o[3].items():
                v = dec(e)
                if k not in tot: tot[k] = v
                elif k in ('J1lo', 'J2lo'): tot[k] = min(tot[k], v)
                elif k in ('K0', 'e'): tot[k] = amax(tot[k], v)
                else: tot[k] = max(tot[k], v)
        f = lambda q: '%.6g' % (int(q.p)/int(q.q))
        print('  boxes %d, max depth %d, time %.1f s' % (sum(o[1] for o in out), max(o[2] for o in out), time.time()-t0))
        print('  (C5) PROVED: %s < J_1 < %s ; %s < J_2 < %s ; ||C_1|| < %s, ||C_2|| < %s (both ranks) ; K_0 < %s ; e < %s' % (
            f(tot['J1lo']), f(tot['J1hi']), f(tot['J2lo']), f(tot['J2hi']), f(tot['C1']), f(tot['C2']), dec_hi(tot['K0'], 5), dec_hi(tot['e'], 5)))
    sys.exit(1 if bad else 0)
