"""Separately written rigorous box checker, version 2 (Arb ball arithmetic throughout; floats only propose).

Box = the run's pre-resolve box: p0..p4 in [l_i,h_i], shears N01..N34 in [l,h];  G = N^T diag(p) N,
restricted to det G = 1.  Both physical orientations H = G and H = G^{-1} are tested.

Energy lower bound (my derivation): every kernel K_c of my split sum is convex and decreasing on the
arguments a competitor can have (vectors: q >= 79/64 > 2/pi; planes: A > 0), so for any tangent point
  K_c(q) >= alpha_c - beta_c q,  alpha_c = K(qb) - K'(qb) qb,  beta_c = -K'(qb) >= 0.
Plane area: A <= tr(g Q) / (2 sqrt(det Q)) for any PD 2x2 Q (AM-GM), g the 2x2 Gram of an integral basis.
Hence  F >= const + sum alpha_c - tr(T G) - tr(S G^{-1})  with T, S PSD, omitted charges >= 0.
The maximum of tr(TG)+tr(SG^{-1}) over the box is attained at a shear corner (each row of N and each
column of N^{-1} is affine in every single shear; PSD forms are convex) and a vertex of the log-pivot
polytope {box} cap {sum log p = 0} (p -> p, 1/p convex in log p with nonnegative weights); all 1024
corners x all vertices are evaluated in ball arithmetic.  The same maximiser bounds every geometric
quantity I use (vector lengths, plane-area upper forms, D-centre paired traces, mirror traces)."""
import math, sys, os, pickle
import numpy as np
from flint import arb, arb_mat, ctx
sys.path.insert(0, os.path.dirname(__file__))
import energy_arb as E
from lattice import short_vectors, saturated_planes
from iv_box import load_centres, AX, UNI, VPLUS, QSYS, A_LO, A_HI, DTRACE, MIRROR_C, down, up, lo_f, hi_f, sigma1

# ---------- tangent tables: (alpha_lo, beta_hi) at grid points, computed in Arb ----------
VK = ('KH3', 'KG3', 'KH1', 'KG1'); PK = ('PG3', 'PH3')
class Tangents:
    def __init__(self, path):
        if os.path.exists(path):
            self.g, self.tab = pickle.load(open(path, 'rb')); return
        self.g = {}; self.tab = {}
        for name in VK + PK:
            t0, t1 = (0.64, 40.0) if name in VK else (0.3, 12.0)
            grid = [t0]
            while grid[-1] < t1: grid.append(grid[-1] * 1.0005)
            al, be = [], []
            for b in grid:
                x = arb(b); K = E.kern(name, x); D = E.dkern(name, x)
                assert D.upper() < 0
                al.append(lo_f(K - D * x)); be.append(hi_f(-D))
            self.g[name] = np.array(grid); self.tab[name] = (np.array(al), np.array(be))
        pickle.dump((self.g, self.tab), open(path, 'wb'))
    def at(self, name, t):
        """tangent data at the grid point nearest to each t (any point is valid)."""
        g = self.g[name]; k = np.clip(np.searchsorted(g, t), 0, len(g) - 1)
        return self.tab[name][0][k], self.tab[name][1][k]

# ---------- box maximiser ----------
def quad_rows(V):
    """rows (m x 15) so that row . t15 = v^T T v with t15 = T entries over UNI."""
    return [[v[a] * v[b] * (1 if a == b else 2) for a, b in UNI] for v in V]
class BoxMax:
    def __init__(self, pl, ph, sl, sh):
        self.pl, self.ph = pl, ph
        # pivot vertices (and 1/p), kept if the dependent pivot ball meets its interval
        V0, V1 = [], []
        for dep in range(5):
            others = [i for i in range(5) if i != dep]
            for mask in range(16):
                p = [None] * 5
                for c, i in enumerate(others): p[i] = arb(ph[i] if mask >> c & 1 else pl[i])
                prod = p[others[0]] * p[others[1]] * p[others[2]] * p[others[3]]
                d = 1 / prod
                if d.upper() < pl[dep] or d.lower() > ph[dep]: continue
                p[dep] = d
                V0.append(p); V1.append([1 / x for x in p])
        self.nv = len(V0)
        if not self.nv: return
        self.V0 = arb_mat(V0); self.V1 = arb_mat(V1)
        # shear corners
        rows = [[] for _ in range(5)]; cols = [[] for _ in range(5)]
        for mask in range(1024):
            N = [[arb(1) if i == j else arb(0) for j in range(5)] for i in range(5)]
            for k, (i, j) in enumerate(AX): N[i][j] = arb(sh[k] if mask >> k & 1 else sl[k])
            M = [[arb(1) if i == j else arb(0) for j in range(5)] for i in range(5)]
            for dd in range(1, 5):
                for i in range(5 - dd):
                    j = i + dd
                    M[i][j] = -sum((N[i][k] * M[k][j] for k in range(i + 1, j + 1)), arb(0))
            for i in range(5):
                n = N[i]; m = [M[a][i] for a in range(5)]
                rows[i].append([n[a] * n[b] * (1 if a == b else 2) for a, b in UNI])
                cols[i].append([m[a] * m[b] * (1 if a == b else 2) for a, b in UNI])
        self.R = [arb_mat(r) for r in rows]; self.C = [arb_mat(c) for c in cols]
    def max(self, T, S):
        """rigorous upper bound of max over the det-1 box of tr(T G) + tr(S G^{-1}); T,S 5x5 PSD (arb)."""
        t = arb_mat([[T[a][b]] for a, b in UNI]); s = arb_mat([[S[a][b]] for a, b in UNI])
        A = arb_mat(5, 1024); B = arb_mat(5, 1024)
        for i in range(5):
            ai = self.R[i] * t; bi = self.C[i] * s
            for k in range(1024): A[i, k] = ai[k, 0]; B[i, k] = bi[k, 0]
        Vals = self.V0 * A + self.V1 * B
        best = -math.inf
        for x in Vals.entries():
            u = float(x.upper())
            if not math.isfinite(u): return math.inf      # NaN/inf entry: no bound (reject)
            if u > best: best = u
        return up(up(best) * (1 + 2.0 ** -50))   # float conversion of the arb upper endpoint, rounded up
def mat_of_rows(rows, w):
    """sum_k w_k r_k r_k^T as a 5x5 list of arb (rows are arb/int vectors; w arb >= 0)."""
    if not rows: return [[arb(0)] * 5 for _ in range(5)]
    R = arb_mat([[w[k].sqrt() * x for x in r] for k, r in enumerate(rows)])
    P = R.transpose() * R
    return [[P[a, b] for b in range(5)] for a in range(5)]

# ---------- energy ----------
class Charges:
    def __init__(self, Gf, vq=8.0, pA=3.2):
        self.side = []
        for s in range(2):
            M = Gf[s]
            V = short_vectors(M, vq)
            pl = saturated_planes(M, pA, vecs=short_vectors(M, pA ** 2 / 1.1 + 1.0))
            self.side.append(dict(V=V, P=[(a, b) for k, (a, b, A) in pl.items()], keys=list(pl.keys()), pA=pA))
def energy_bound(obj, o, ch, G0, bm, tg):
    """rigorous lower bound of obj over the box for H = side o, tangents at the Gram G0 (floats)."""
    al3, al1 = E.scale(obj)
    const = E.finish(obj, arb(0), arb(0) if obj == 'W' else None)   # objective at zero sums
    alpha = []      # float lower bounds, each to be multiplied by its scale (al3 or al1)
    rows3 = {0: [], 1: []}; w3 = {0: [], 1: []}; rows1 = {0: [], 1: []}; w1 = {0: [], 1: []}
    a3 = []; a1 = []
    for s in (0, 1):
        Gs = G0[s]; V = ch.side[s]['V']
        if V:
            Va = np.array(V, dtype=float); q = np.einsum('ij,jk,ik->i', Va, Gs, Va)
            for name, acc, rows, w, use in (('KH3' if s == o else 'KG3', a3, rows3, w3, True),
                                            ('KH1' if s == o else 'KG1', a1, rows1, w1, obj == 'W')):
                if not use: continue
                al, be = tg.at(name, np.maximum(q, 0.64))
                acc.append(al); rows[s].extend(V); w[s].extend(be.tolist())
        kp = 'PH3' if s == o else 'PG3'
        for (a, b) in ch.side[s]['P']:
            aa, bb = np.array(a, float), np.array(b, float)
            g = np.array([[aa @ Gs @ aa, aa @ Gs @ bb], [aa @ Gs @ bb, bb @ Gs @ bb]])
            det = g[0, 0] * g[1, 1] - g[0, 1] ** 2
            if det <= 0: continue
            A0 = math.sqrt(det); Q = np.linalg.inv(g)          # proposal: optimal AM-GM weights at G0
            Qa = [[arb(Q[0, 0]), arb(Q[0, 1])], [arb(Q[0, 1]), arb(Q[1, 1])]]
            dq = Qa[0][0] * Qa[1][1] - Qa[0][1] * Qa[0][1]
            if not dq.lower() > 0: continue
            sc = 1 / (2 * dq.sqrt())
            # Cholesky of Q*sc : Q11 = l11^2, l21 = Q12/l11, l22 = sqrt(Q22 - l21^2)
            l11 = (Qa[0][0] * sc).sqrt(); l21 = Qa[0][1] * sc / l11; l22 = (Qa[1][1] * sc - l21 * l21).sqrt()
            c1 = [a[i] * l11 + b[i] * l21 for i in range(5)]; c2 = [b[i] * l22 for i in range(5)]
            j = 1
            while j * A0 <= ch.side[s]['pA']:
                al, be = tg.at(kp, np.array([j * A0]))
                m = sigma1(j)
                a3.append(np.array([m * al[0]]))
                wgt = arb(m) * arb(be[0]) * j          # K(jA) >= al - be*j*A >= al - be*j*U
                rows3[s].extend([c1, c2]); w3[s].extend([wgt, wgt]); j += 1
    def msum(parts):
        if not parts: return arb(0)
        x = np.concatenate(parts); return arb(down(math.fsum(x))) - arb(abs(math.fsum(x)) * 1e-15 + 1e-300)
    A3 = msum(a3); A1 = msum(a1)
    T = [[arb(0)] * 5 for _ in range(5)]; S = [[arb(0)] * 5 for _ in range(5)]
    for s, acc in ((0, T), (1, S)):
        m3 = mat_of_rows(rows3[s], [arb(x) if not isinstance(x, arb) else x for x in w3[s]])
        m1 = mat_of_rows(rows1[s], [arb(x) for x in w1[s]]) if obj == 'W' else None
        for a in range(5):
            for b in range(5):
                acc[a][b] = al3 * m3[a][b] + (al1 * m1[a][b] if m1 else 0)
    mx = bm.max(T, S)
    L = const + al3 * A3 + (al1 * A1 if obj == 'W' else 0) - arb(mx)
    return L

# ---------- geometric tests (all via the box maximiser) ----------
def vecT(v):
    return [[arb(v[a] * v[b]) for b in range(5)] for a in range(5)]
Z5 = [[arb(0)] * 5 for _ in range(5)]
def geometry(forest, bm, ch, G0, pl, ph, centres):
    lg = math.log(0.75)
    # reduction inequalities on the pivots (box endpoints; exact floats -> arb)
    if arb(ph[1]) < arb(3) / 4 * arb(pl[0]): return 'domain:p1>=3p0/4'
    if arb(ph[2]) < 1: return 'domain:p2>=1'
    if arb(ph[3]) < arb(3) / 4 * arb(pl[2]): return 'domain:p3>=3p2/4'
    if arb(ph[4]) < arb(3) / 4 * arb(pl[3]): return 'domain:p4>=3p3/4'
    A2lo, A2hi = arb(pl[0]) * arb(pl[1]), arb(ph[0]) * arb(ph[1])
    if A2hi.upper() <= (A_LO * A_LO).lower(): return 'domain:A<=151/128'
    if A2lo.lower() >= (A_HI * A_HI).upper(): return 'domain:A>=327/250'
    Alow = A2lo.sqrt().lower()
    q = arb(max(lo_f(QSYS[forest]), lo_f(4 * Alow ** 4 / 9)))
    for s in (0, 1):
        V = ch.side[s]['V']
        if not V: continue
        Va = np.array(V, float); qs = np.einsum('ij,jk,ik->i', Va, G0[s], Va)
        for k in np.argsort(qs)[:3]:
            if qs[k] > float(q.mid()) * 1.3: break
            T = vecT(V[k])
            u = bm.max(T, Z5) if s == 0 else bm.max(Z5, T)
            if arb(u) <= q: return 'systole:side%d' % s
    for s in (0, 1):
        cand = []
        for key, (a, b) in zip(ch.side[s]['keys'], ch.side[s]['P']):
            if s == 0 and key == (1, 0, 0, 0, 0, 0, 0, 0, 0, 0): continue
            aa, bb = np.array(a, float), np.array(b, float); g = G0[s]
            d = (aa @ g @ aa) * (bb @ g @ bb) - (aa @ g @ bb) ** 2
            if d > 0: cand.append((math.sqrt(d), a, b))
        for A0, a, b in sorted(cand)[:3]:
            if A0 > float(Alow) * 1.2: break
            aa, bb = np.array(a, float), np.array(b, float); g = G0[s]
            gg = np.array([[aa @ g @ aa, aa @ g @ bb], [aa @ g @ bb, bb @ g @ bb]]); Q = np.linalg.inv(gg)
            Qa = [[arb(Q[0, 0]), arb(Q[0, 1])], [arb(Q[0, 1]), arb(Q[1, 1])]]
            dq = Qa[0][0] * Qa[1][1] - Qa[0][1] ** 2; sc = 1 / (2 * dq.sqrt())
            W = [[sc * (a[i] * a[j] * Qa[0][0] + (a[i] * b[j] + b[i] * a[j]) * Qa[0][1] + b[i] * b[j] * Qa[1][1]) for j in range(5)] for i in range(5)]
            u = bm.max(W, Z5) if s == 0 else bm.max(Z5, W)
            if arb(u) < Alow: return 'least_area:side%d' % s
    g0 = np.array([G0[0][a, b] for a, b in UNI]); g1 = np.array([G0[1][a, b] for a, b in UNI])
    for c in sorted(centres, key=lambda c: c.f0 @ g0 + c.f1 @ g1)[:3]:
        if c.f0 @ g0 + c.f1 @ g1 > 10.76 + 0.3: break
        u = bm.max(c.T0, c.T1)
        if arb(u) <= DTRACE: return 'Dcentre:' + c.kind
    U = [v for v in ch.side[0]['V'] if math.gcd(*v) == 1]; W = [w for w in ch.side[1]['V'] if math.gcd(*w) == 1]
    qu = {v: float(np.array(v) @ G0[0] @ np.array(v)) for v in U}; qw = {w: float(np.array(w) @ G0[1] @ np.array(w)) for w in W}
    cand = sorted((qu[v] * qw[w], v, w) for v in U if qu[v] < 4 for w in W if qw[w] < 4.6 / qu[v]
                  and abs(sum(x * y for x, y in zip(v, w))) == 2)
    for _, v, w in cand[:3]:
        lam = arb(math.sqrt(qu[v] / qw[w]))
        u = bm.max(vecT(v), [[lam * lam * x for x in r] for r in vecT(w)])
        if arb(u) <= MIRROR_C * lam: return 'mirror'
    return None

def centre_tensors(centres):
    for c in centres:
        c.T0 = [[c.row0[UNI.index((min(a, b), max(a, b)))] / (1 if a == b else 2) for b in range(5)] for a in range(5)]
        c.T1 = [[c.row1[UNI.index((min(a, b), max(a, b)))] / (1 if a == b else 2) for b in range(5)] for a in range(5)]

def gram_float(pl, ph, sl, sh):
    p = np.array([(a + b) / 2 for a, b in zip(pl, ph)]); p = p / np.prod(p) ** 0.2
    N = np.eye(5)
    for k, (i, j) in enumerate(AX): N[i, j] = (sl[k] + sh[k]) / 2
    G = N.T @ np.diag(p) @ N
    return [G, np.linalg.inv(G)]

def check_box(lo, hi, forest, centres, tg, budget=48, maxdepth=12):
    forest = 'W' if forest == 'Wilson' else forest
    rec = dict(subboxes=0, closed={}, energy_min_margin=None, top={}, fail=None)
    pl, ph, sl, sh = list(lo[:5]), list(hi[:5]), list(lo[5:]), list(hi[5:])
    G0 = gram_float(pl, ph, sl, sh)
    ch = Charges(G0)
    stack = [(pl, ph, sl, sh, {0, 1}, 0)]
    while stack:
        pl, ph, sl, sh, need, depth = stack.pop()
        rec['subboxes'] += 1
        bm = BoxMax(pl, ph, sl, sh)
        if bm.nv == 0:
            rec['closed']['det_empty'] = rec['closed'].get('det_empty', 0) + 1
            if depth == 0: rec['top']['geometry'] = 'det_empty'
            continue
        G0s = gram_float(pl, ph, sl, sh)
        g = geometry(forest, bm, ch, G0s, pl, ph, centres)
        if g:
            rec['closed'][g] = rec['closed'].get(g, 0) + 1
            if depth == 0: rec['top']['geometry'] = g
            continue
        left = set(); Ls = {}
        for o in sorted(need):
            L = energy_bound(forest, o, ch, G0s, bm, tg)
            m = L - VPLUS[forest]; Ls[o] = m
            if depth == 0: rec['top']['energy_margin_o%d' % o] = float(m.lower())
            if m.lower() > 0:
                key = 'energy:o%d' % o; rec['closed'][key] = rec['closed'].get(key, 0) + 1
                mm = float(m.lower())
                rec['energy_min_margin'] = mm if rec['energy_min_margin'] is None else min(rec['energy_min_margin'], mm)
            else: left.add(o)
        if not left: continue
        if depth >= maxdepth or rec['subboxes'] >= budget:
            rec['fail'] = dict(depth=depth, pl=pl, ph=ph, sl=sl, sh=sh, need=sorted(left),
                               margins={o: float(Ls[o].lower()) for o in left})
            rec['status'] = 'INCONCLUSIVE'; return rec
        # split the relatively widest coordinate (pivots by log-width)
        wid = [math.log(ph[i] / pl[i]) * 1.5 for i in range(5)] + [sh[k] - sl[k] for k in range(10)]
        j = int(np.argmax(wid))
        if j < 5:
            m = math.sqrt(pl[j] * ph[j]); A = (pl, ph[:j] + [m] + ph[j + 1:], sl, sh); B = (pl[:j] + [m] + pl[j + 1:], ph, sl, sh)
        else:
            k = j - 5; m = (sl[k] + sh[k]) / 2; A = (pl, ph, sl, sh[:k] + [m] + sh[k + 1:]); B = (pl, ph, sl[:k] + [m] + sl[k + 1:], sh)
        stack.append((*A, set(left), depth + 1)); stack.append((*B, set(left), depth + 1))
    rec['status'] = 'PASS'; return rec
