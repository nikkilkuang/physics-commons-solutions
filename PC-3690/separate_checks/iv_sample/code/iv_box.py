"""Separately written rigorous box checker (Arb ball arithmetic; floats only for proposals).
A box is given in the run's coordinates (p0..p4, N01,N02,N03,N04,N12,N13,N14,N23,N24,N34),
G = N^T diag(p) N.  I use free coordinates x = (t0..t3, N..) with p_i = e^{t_i}, p4 = e^{-(t0+..+t3)}
(the det-1 surface), over the t-box obtained from the p-box by outward logs and det contraction.
For every sub-box and each physical orientation (H = G or H = G^{-1}) I try to prove that no point is a
competitor: either an energy lower bound  F > v+  (mean-value form of my own truncated split sum, all
omitted terms >= 0), or a necessary geometric condition fails on the whole sub-box."""
import math, sys, os
import numpy as np
from flint import arb, arb_mat
sys.path.insert(0, os.path.dirname(__file__))
import energy_arb as E
from lattice import short_vectors, saturated_planes, PAIRS

AX = [(0,1),(0,2),(0,3),(0,4),(1,2),(1,3),(1,4),(2,3),(2,4),(3,4)]
UNI = [(a,b) for a in range(5) for b in range(a,5)]
VPLUS = {'E3': arb('68.831070127'), 'W': arb('26.231529092')}
QSYS = {'E3': arb(79)/64, 'W': arb(159)/128}
A_LO, A_HI = arb(151)/128, arb(327)/250
DTRACE = arb('10.76')
MIRROR_C = 4 * (arb(3) / (10 * arb(2).sqrt())).cosh()
def down(x): return math.nextafter(x, -math.inf)
def up(x): return math.nextafter(x, math.inf)
def lo_f(a): return down(float(a.lower()))
def hi_f(a): return up(float(a.upper()))
def iv(l, h): return arb(l).union(arb(h))
def sigma1(j): return sum(d for d in range(1, j + 1) if j % d == 0)

# ---------------- kernel tables for outer charges (monotone lower bounds) ----------------
class Table:
    def __init__(self, name, t0, t1, ratio=1 + 2e-4):
        g = [t0]
        while g[-1] < t1: g.append(g[-1] * ratio)
        self.grid = np.array(g); self.name = name
        self.val = np.array([lo_f(E.kern(name, arb(b))) for b in g])
    def lower(self, u):
        """lower bound of K(t) for any t in [tmin, u], K decreasing; 0 beyond table."""
        k = np.searchsorted(self.grid, u, side='left')
        out = np.zeros(len(u)); ok = k < len(self.grid)
        out[ok] = np.maximum(self.val[k[ok]], 0.0)
        return out
TABLES = {}
def tables():
    if not TABLES:
        for n in ('KH3', 'KG3', 'KH1', 'KG1'): TABLES[n] = Table(n, 0.5, 30.0)
        for n in ('PG3', 'PH3'): TABLES[n] = Table(n, 0.5, 8.0)
    return TABLES

# ---------------- Gram data ----------------
def tbox_from_pbox(lo, hi):
    """t-intervals (floats, outward) for t0..t3 after det contraction; None if empty."""
    T = [[lo_f(arb(lo[i]).log()), hi_f(arb(hi[i]).log())] for i in range(5)]
    for _ in range(4):
        for i in range(5):
            others = [j for j in range(5) if j != i]
            slo = sum((arb(T[j][0]) for j in others), arb(0)); shi = sum((arb(T[j][1]) for j in others), arb(0))
            T[i][0] = max(T[i][0], lo_f(-shi)); T[i][1] = min(T[i][1], hi_f(-slo))
            if T[i][0] > T[i][1]: return None
    return [tuple(T[i]) for i in range(4)]

def build(xlo, xhi):
    """pack[s]: 15x16 arb_mat, col0 g(x0), col1 g(box), col 2+j dg/dx_j(box); also P box, x0, radii."""
    x0 = [(a + b) / 2 for a, b in zip(xlo, xhi)]
    rad = [max(m - a, b - m) for a, b, m in zip(xlo, xhi, x0)]
    res = {}
    for mode in ('pt', 'box'):
        if mode == 'pt':
            T = [arb(x0[i]) for i in range(4)]; S = [arb(x0[4 + k]) for k in range(10)]
        else:
            T = [iv(xlo[i], xhi[i]) for i in range(4)]; S = [iv(xlo[4 + k], xhi[4 + k]) for k in range(10)]
        P = [T[i].exp() for i in range(4)] + [(-(T[0] + T[1] + T[2] + T[3])).exp()]
        N = [[arb(1) if i == j else arb(0) for j in range(5)] for i in range(5)]
        for k, (i, j) in enumerate(AX): N[i][j] = S[k]
        M = [[arb(1) if i == j else arb(0) for j in range(5)] for i in range(5)]
        for d in range(1, 5):
            for i in range(5 - d):
                j = i + d
                M[i][j] = -sum((N[i][k] * M[k][j] for k in range(i + 1, j + 1)), arb(0))
        Pi = [1 / p for p in P]
        G = [[sum((P[i] * N[i][a] * N[i][b] for i in range(min(a, b) + 1)), arb(0)) for b in range(5)] for a in range(5)]
        Gi = [[sum((Pi[i] * M[a][i] * M[b][i] for i in range(max(a, b), 5)), arb(0)) for b in range(5)] for a in range(5)]
        res[mode] = (P, N, M, G, Gi)
    P, N, M, G, Gi = res['box']
    Pi = [1 / p for p in P]
    d0, d1 = [], []
    for i in range(4):
        d0.append([[P[i] * N[i][a] * N[i][b] - (P[4] if a == b == 4 else 0) for b in range(5)] for a in range(5)])
        d1.append([[-Pi[i] * M[a][i] * M[b][i] + Pi[4] * M[a][4] * M[b][4] for b in range(5)] for a in range(5)])
    for (k, l) in AX:
        d0.append([[P[k] * ((N[k][b] if a == l else 0) + (N[k][a] if b == l else 0)) for b in range(5)] for a in range(5)])
        X = [[M[a][k] * Gi[l][b] for b in range(5)] for a in range(5)]
        d1.append([[-(X[a][b] + X[b][a]) for b in range(5)] for a in range(5)])
    packs = []
    for s, (Gp, Gb, dl) in enumerate(((res['pt'][3], G, d0), (res['pt'][4], Gi, d1))):
        A = arb_mat(15, 16)
        for r, (a, b) in enumerate(UNI):
            A[r, 0] = Gp[a][b]; A[r, 1] = Gb[a][b]
            for j in range(14): A[r, 2 + j] = dl[j][a][b]
        packs.append(A)
    return dict(x0=x0, rad=rad, P=P, pack=packs, Gpt=(res['pt'][3], res['pt'][4]), Gbox=(G, Gi))

# ---------------- charges ----------------
def vcoef(v):
    return [v[a] * v[b] * (1 if a == b else 2) for a, b in UNI]
def bcoef(u, v):
    return [u[a] * v[a] if a == b else u[a] * v[b] + u[b] * v[a] for a, b in UNI]
class Charges:
    """charge lists per side from the float Gram at a reference point (proposal only)."""
    def __init__(self, Gf, core_q=4.5, outer_q=8.0, core_A=2.3, outer_A=3.2):
        self.side = []
        for s in range(2):
            M = Gf[s]
            V = short_vectors(M, outer_q)
            qv = [float(np.array(v) @ M @ np.array(v)) for v in V]
            core = [v for v, q in zip(V, qv) if q <= core_q]; outer = [v for v, q in zip(V, qv) if q > core_q]
            pl = saturated_planes(M, outer_A, vecs=short_vectors(M, outer_A ** 2 / 1.1 + 1.0))
            pc = [(k, a, b, A) for k, (a, b, A) in pl.items() if A <= core_A]
            po = [(k, a, b, A) for k, (a, b, A) in pl.items() if A > core_A]
            d = dict(core=core, outer=outer, pcore=pc, pouter=po)
            d['Cv'] = arb_mat([vcoef(v) for v in core]) if core else None
            d['Co'] = arb_mat([vcoef(v) for v in outer]) if outer else None
            for key, lst in (('pc', pc), ('po', po)):
                if lst:
                    d[key + 'aa'] = arb_mat([vcoef(a) for _, a, b, _ in lst])
                    d[key + 'bb'] = arb_mat([vcoef(b) for _, a, b, _ in lst])
                    d[key + 'ab'] = arb_mat([bcoef(a, b) for _, a, b, _ in lst])
            d['outer_A'] = outer_A
            self.side.append(d)

def positive_lower(x):
    return x.lower() > 0

def eval_side(ch, pack):
    """per side: core vectors (q0, qbox, dq) ; core planes (A0, Abox, dA); outer uppers."""
    out = {}
    if ch['Cv'] is not None:
        R = ch['Cv'] * pack
        out['v'] = [(R[i, 0], R[i, 1], [R[i, 2 + j] for j in range(14)]) for i in range(R.nrows())]
    else: out['v'] = []
    if ch['Co'] is not None:
        R = ch['Co'] * pack[:, 1:2] if False else ch['Co'] * col(pack, 1)
        out['vo'] = np.array([hi_f(R[i, 0]) for i in range(R.nrows())])
    else: out['vo'] = np.zeros(0)
    pl = []
    if ch['pcore']:
        Ra, Rb, Rab = ch['pcaa'] * pack, ch['pcbb'] * pack, ch['pcab'] * pack
        for i in range(Ra.nrows()):
            a0, b0, c0 = Ra[i, 0], Rb[i, 0], Rab[i, 0]
            a1, b1, c1 = Ra[i, 1], Rb[i, 1], Rab[i, 1]
            A20 = a0 * b0 - c0 * c0; A21 = a1 * b1 - c1 * c1
            if not (A20.lower() > 0 and A21.lower() > 0): pl.append(None); continue
            A0 = A20.sqrt(); A1 = A21.sqrt()
            dA = [(Ra[i, 2 + j] * b1 + a1 * Rb[i, 2 + j] - 2 * c1 * Rab[i, 2 + j]) / (2 * A1) for j in range(14)]
            pl.append((A0, A1, dA))
    out['p'] = pl
    if ch['pouter']:
        c1m = col(pack, 1)
        Ra, Rb, Rab = ch['poaa'] * c1m, ch['pobb'] * c1m, ch['poab'] * c1m
        ups = []
        for i in range(Ra.nrows()):
            A2 = Ra[i, 0] * Rb[i, 0] - Rab[i, 0] * Rab[i, 0]
            ups.append(hi_f(A2.sqrt()) if A2.upper() > 0 else 0.0)
        out['po'] = np.array(ups)
    else: out['po'] = np.zeros(0)
    return out

def col(A, j):
    B = arb_mat(A.nrows(), 1)
    for i in range(A.nrows()): B[i, 0] = A[i, j]
    return B

def energy_lower(obj, o, ch, ev, rad):
    """mean-value lower bound of objective obj for H = side o; returns (L, grad_upper_list)."""
    al3, al1 = E.scale(obj)
    S3c = arb(0); S1c = arb(0); g3 = [arb(0)] * 14; g1 = [arb(0)] * 14
    tb = tables(); outer3 = []; outer1 = []
    for s in (0, 1):
        kv3 = 'KH3' if s == o else 'KG3'; kv1 = 'KH1' if s == o else 'KG1'
        kp = 'PH3' if s == o else 'PG3'
        for q0, qb, dq in ev[s]['v']:
            S3c += E.kern(kv3, q0); d3 = E.dkern(kv3, qb)
            g3 = [g + d3 * x for g, x in zip(g3, dq)]
            if obj == 'W':
                S1c += E.kern(kv1, q0); d1 = E.dkern(kv1, qb)
                g1 = [g + d1 * x for g, x in zip(g1, dq)]
        for (k, a, b, A), e in zip(ch.side[s]['pcore'], ev[s]['p']):
            if e is None: continue
            A0, A1, dA = e
            j = 1
            while j * float(A) <= ch.side[s]['outer_A']:
                m = sigma1(j)
                S3c += m * E.kern(kp, j * A0)
                dk = m * j * E.dkern(kp, j * A1)
                g3 = [g + dk * x for g, x in zip(g3, dA)]
                j += 1
        uo = ev[s]['vo']
        if len(uo):
            outer3.append(tb[kv3].lower(uo))
            if obj == 'W': outer1.append(tb[kv1].lower(uo))
        up_ = ev[s]['po']
        for (k, a, b, A), u in zip(ch.side[s]['pouter'], up_):
            if u <= 0: continue
            j = 1
            while j * A <= ch.side[s]['outer_A'] * 1.0001:
                outer3.append(np.array([sigma1(j) * tb[kp].lower(np.array([up(j * u)]))[0]])); j += 1
        # non-saturated multiples of core planes beyond outer_A are dropped (positive terms)
    o3 = down(math.fsum(np.concatenate(outer3))) if outer3 else 0.0
    o1 = down(math.fsum(np.concatenate(outer1))) if outer1 else 0.0
    S3 = S3c + arb(max(o3, 0.0)); S1 = S1c + arb(max(o1, 0.0))
    Lc = E.finish(obj, S3, S1 if obj == 'W' else None)
    grad = [al3 * a + al1 * b for a, b in zip(g3, g1)]
    loss = sum((abs(g).upper() * arb(r) for g, r in zip(grad, rad)), arb(0))
    return Lc - loss, [float(abs(g).upper()) * r for g, r in zip(grad, rad)]

# ---------------- exact D centres ----------------
from fractions import Fraction
def idet(M):
    M = [[Fraction(x) for x in r] for r in M]; n = len(M); d = Fraction(1)
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None: return Fraction(0)
        if p != c: M[c], M[p] = M[p], M[c]; d = -d
        d *= M[c][c]
        for r in range(c + 1, n):
            f = M[r][c] / M[c][c]
            for k in range(c, n): M[r][k] -= f * M[c][k]
    return d
def iadj(M):
    n = 5
    return [[int((-1) ** (i + j) * idet([[M[r][c] for c in range(n) if c != i] for r in range(n) if r != j])) for j in range(n)] for i in range(n)]
def is_d5(M):
    """integral symmetric M (primitive) is a Gram matrix of the root lattice D5."""
    if any(M[i][j] != M[j][i] for i in range(5) for j in range(5)): return False
    if idet(M) != 4 or any(M[i][i] % 2 for i in range(5)): return False
    Mf = np.array(M, dtype=float)
    if np.min(np.linalg.eigvalsh(Mf)) <= 0: return False
    roots = [v for v in short_vectors(Mf, 2.0 + 1e-6)
             if sum(M[a][b] * v[a] * v[b] for a in range(5) for b in range(5)) == 2]
    return len(roots) >= 20      # >= 40 roots: rank-5 even lattice with 40 roots of det 4 is D5
def prim(M):
    g = 0
    for r in M:
        for x in r: g = math.gcd(g, abs(x))
    return [[x // g for x in r] for r in M]
def d_type(M):
    """'D5' if M is proportional to an integral copy of D5, 'D5*' if of D5*, else None."""
    if is_d5(prim(M)): return 'D5'
    if is_d5(prim(iadj(M))): return 'D5*'
    return None
class Centre:
    def __init__(self, M, kind):
        self.M = M; self.kind = kind
        d = idet(M); assert d > 0
        s = (arb(d.numerator) / arb(d.denominator)) ** (arb(1) / 5)
        C = [[arb(M[i][j]) / s for j in range(5)] for i in range(5)]
        A = iadj(M)   # M^{-1} = adj/det ; C^{-1} = s * M^{-1}
        Ci = [[s * arb(A[i][j]) * arb(d.denominator) / arb(d.numerator) for j in range(5)] for i in range(5)]
        self.row0 = [Ci[a][b] * (1 if a == b else 2) for a, b in UNI]   # coefficient on G
        self.row1 = [C[a][b] * (1 if a == b else 2) for a, b in UNI]    # on G^{-1}
        self.f0 = np.array([float(x.mid()) for x in self.row0]); self.f1 = np.array([float(x.mid()) for x in self.row1])
def load_centres(input_txt, aux_bin):
    import struct
    toks = open(input_txt).read().split()
    shear, nc, nk, np_, ng, ns = map(int, toks[:6]); pos = 6
    pos += 30 + 20 + 2 * nc + 6 * nk + 7 * np_
    cents, rejected = [], 0
    f1, f4 = 4 ** 0.2, 4 ** 0.8
    for c in range(ng):
        T = [float(x) for x in toks[pos:pos + 50]]; pos += 50
        T1 = np.array(T[25:]).reshape(5, 5)
        ok = False
        for f in (f1, f4):
            Mf = T1 * f; M = np.rint(Mf).astype(int)
            if np.max(np.abs(Mf - M)) < 1e-6:
                t = d_type(M.tolist())
                if t: cents.append(Centre(M.tolist(), t)); ok = True; break
        if not ok: rejected += 1
    raw = open(aux_bin, 'rb').read()
    types, num = struct.unpack_from('<II', raw, 0); off = 8 + 64
    kinds = {}
    for r in range(num):
        kind, = struct.unpack_from('<i', raw, off); off += 4
        g = struct.unpack_from('<15h', raw, off); off += 30
        off += 30 + 120
        M = [[0] * 5 for _ in range(5)]; k = 0
        for i in range(5):
            for j in range(i + 1):
                M[i][j] = M[j][i] = g[k]; k += 1
        kinds.setdefault(kind, []).append(M)
    assert off == len(raw)
    aux = []
    for kind, Ms in sorted(kinds.items()):
        t0 = d_type(Ms[0])
        for M in Ms:
            if t0 and d_type(M) == t0: aux.append(Centre(M, t0))
    return cents, aux, rejected, {k: (len(v), d_type(v[0])) for k, v in kinds.items()}

# ---------------- geometric tests ----------------
def mv_upper(v0, vb, dv, rad):
    mv = v0 + sum((abs(d) * arb(r) for d, r in zip(dv, rad)), arb(0))
    return min(float(vb.upper()), float(mv.upper())), (vb if vb.upper() < mv.upper() else mv)

def geometry(B, ch, ev, forest, centres, xlo, xhi):
    T = [iv(xlo[i], xhi[i]) for i in range(4)]
    L34 = arb(3) / 4; lg = L34.log()
    tests = [('p1>=3p0/4', T[1] - T[0] - lg), ('p2>=1', T[2]), ('p3>=3p2/4', T[3] - T[2] - lg),
             ('p4>=3p3/4', -(T[0] + T[1] + T[2] + 2 * T[3]) - lg)]
    for name, x in tests:
        if x.upper() < 0: return 'domain:' + name
    Abox = ((T[0] + T[1]) / 2).exp()
    if Abox.upper() <= A_LO: return 'domain:A<=151/128'
    if Abox.lower() >= A_HI: return 'domain:A>=327/250'
    Alow = Abox.lower()
    q = arb(max(lo_f(QSYS[forest]), lo_f(4 * Alow ** 4 / 9)))
    for s in (0, 1):
        for (q0, qb, dq) in ev[s]['v']:
            u, _ = mv_upper(q0, qb, dq, B['rad'])
            if arb(u) <= q: return 'systole:side%d' % s
    for s in (0, 1):
        for (k, a, b, A), e in zip(ch.side[s]['pcore'], ev[s]['p']):
            if e is None: continue
            if s == 0 and k == (1, 0, 0, 0, 0, 0, 0, 0, 0, 0): continue   # the marked plane e0^e1
            u, _ = mv_upper(e[0], e[1], e[2], B['rad'])
            if arb(u) < Alow: return 'least_area:side%d' % s
    # D centres: pick by float paired trace at x0
    g0 = np.array([float(B['pack'][0][r, 0].mid()) for r in range(15)]); g1 = np.array([float(B['pack'][1][r, 0].mid()) for r in range(15)])
    best = sorted(centres, key=lambda c: c.f0 @ g0 + c.f1 @ g1)[:4]
    for c in best:
        if c.f0 @ g0 + c.f1 @ g1 > 10.76 + 0.5: break
        v0 = sum((c.row0[r] * B['pack'][0][r, 0] + c.row1[r] * B['pack'][1][r, 0] for r in range(15)), arb(0))
        vb = sum((c.row0[r] * B['pack'][0][r, 1] + c.row1[r] * B['pack'][1][r, 1] for r in range(15)), arb(0))
        dv = [sum((c.row0[r] * B['pack'][0][r, 2 + j] + c.row1[r] * B['pack'][1][r, 2 + j] for r in range(15)), arb(0)) for j in range(14)]
        u, _ = mv_upper(v0, vb, dv, B['rad'])
        if arb(u) <= DTRACE: return 'Dcentre:' + c.kind
    # integral reflection mirrors: G[u] + l^2 G^{-1}[w] > 4 l cosh(3/(10 sqrt2)) at a competitor
    U = [(v, e) for v, e in zip(ch.side[0]['core'], ev[0]['v']) if math.gcd(*v) == 1]
    W = [(w, e) for w, e in zip(ch.side[1]['core'], ev[1]['v']) if math.gcd(*w) == 1]
    cand = []
    for v, ev_ in U:
        qv = float(ev_[0].mid())
        for w, ew in W:
            if abs(sum(a * b for a, b in zip(v, w))) != 2: continue
            qw = float(ew[0].mid())
            if qv * qw < 4.6: cand.append((qv * qw, v, ev_, w, ew))
    for _, v, ev_, w, ew in sorted(cand, key=lambda t: t[0])[:6]:
        lam = arb(math.sqrt(float(ev_[0].mid()) / float(ew[0].mid())))
        uu, _ = mv_upper(*ev_, B['rad']); uw, _ = mv_upper(*ew, B['rad'])
        if arb(uu) + lam * lam * arb(uw) <= MIRROR_C * lam: return 'mirror'
    return None

def clip_vectors(ev, ch, P):
    """replace box enclosures of q by their intersection with the exact positive floor."""
    for s in (0, 1):
        new = []
        for v, (q0, qb, dq) in zip(ch.side[s]['core'], ev[s]['v']):
            if s == 0:
                k = max(i for i in range(5) if v[i] != 0); fl = P[k] * v[k] * v[k]
            else:
                k = min(i for i in range(5) if v[i] != 0); fl = v[k] * v[k] / P[k]
            lo = max(float(qb.lower()), lo_f(fl)) if qb.is_finite() else lo_f(fl)
            hi = float(qb.upper()) if qb.is_finite() else math.inf
            if not math.isfinite(hi): hi = 1e300
            new.append((q0, iv(lo, up(hi)) if hi < 1e300 else qb, dq))
        ev[s]['v'] = new
    return ev

def check_box(lo, hi, forest, centres, budget=64, maxdepth=10, charges=None):
    forest = 'W' if forest == 'Wilson' else forest
    obj = forest
    orients = (0, 1)
    tb = tbox_from_pbox(lo[:5], hi[:5])
    rec = dict(subboxes=0, closed={}, energy_min_margin=None, top=None, fail=None)
    if tb is None:
        rec['closed']['det_empty'] = 1; rec['status'] = 'PASS'; return rec
    xlo = [t[0] for t in tb] + list(lo[5:]); xhi = [t[1] for t in tb] + list(hi[5:])
    if charges is None:
        B0 = build(xlo, xhi)
        Gf = [np.array([[float(B0['Gpt'][s][a][b].mid()) for b in range(5)] for a in range(5)]) for s in (0, 1)]
        charges = Charges(Gf)
    stack = [(xlo, xhi, set(orients), 0)]
    while stack:
        xl, xh, need, depth = stack.pop()
        rec['subboxes'] += 1
        B = build(xl, xh)
        ev = [eval_side(charges.side[s], B['pack'][s]) for s in (0, 1)]
        ev = clip_vectors(ev, charges, B['P'])
        g = geometry(B, charges, ev, forest, centres, xl, xh)
        if g:
            rec['closed'][g] = rec['closed'].get(g, 0) + 1
            if depth == 0 and rec['top'] is None: rec['top'] = {'geometry': g}
            continue
        losses = [0.0] * 14; left = set(); Ls = {}
        for o in sorted(need):
            L, contrib = energy_lower(obj, o, charges, ev, B['rad'])
            m = L - VPLUS[obj]; Ls[o] = m
            if m.lower() > 0:
                key = 'energy:o%d' % o; rec['closed'][key] = rec['closed'].get(key, 0) + 1
                mm = float(m.lower())
                rec['energy_min_margin'] = mm if rec['energy_min_margin'] is None else min(rec['energy_min_margin'], mm)
            else:
                left.add(o); losses = [max(a, b) for a, b in zip(losses, contrib)]
        if depth == 0:
            rec['top'] = {'energy_margin_o%d' % o: float(Ls[o].lower()) if Ls[o].is_finite() else None for o in Ls}
        if not left: continue
        if depth >= maxdepth or rec['subboxes'] >= budget:
            rec['fail'] = dict(depth=depth, xl=xl, xh=xh, need=sorted(left),
                               margins={o: (float(Ls[o].mid()), float(Ls[o].rad())) for o in left})
            rec['status'] = 'INCONCLUSIVE'; return rec
        # split the coordinate with the largest first-order loss (scaled width as fallback)
        j = int(np.argmax(losses)) if max(losses) > 0 else int(np.argmax([b - a for a, b in zip(xl, xh)]))
        m = (xl[j] + xh[j]) / 2
        a_h = list(xh); a_h[j] = m; b_l = list(xl); b_l[j] = m
        stack.append((list(xl), a_h, set(left), depth + 1)); stack.append((b_l, list(xh), set(left), depth + 1))
    rec['status'] = 'PASS'; return rec
