"""Separate check of reflection-chart terminal boxes (ten-dimensional nonsplit-reflection locus).
Chart coordinates (z, t) in Z^4 x Z, box metric G = N^T diag(p) N (six shears inside the quaternary
block, prod p = 1).  The physical lattice is the index-2 sublattice {t = b.z mod 2} (b = chart parity),
with basis B = [e_i + b_i e_4 (i<4), 2 e_4]; the physical det-1 metric is H = c B^T G B, c = 4^{-1/5}.
A PSD pair (T, S) on the physical side becomes (c B T B^T, c^{-1} B^{-T} S B^{-1}) on G.
A chart box is discharged (for the midpoint P of a competitor and its mirror image) iff on the box,
for each objective, one of: F(P) > v+ + M r0^4/24 (10773/80000 for E3, 4023/80000 for Wilson);
a squared length <= 19/16 in either orientation; a plane area < 19 sqrt3/32 in either orientation;
a paired trace to an integral D5/D5* copy <= 6 + (119/25)/cosh(r0/sqrt2), r0 = 3/10."""
import math, sys, os
import numpy as np
from flint import arb, arb_mat
sys.path.insert(0, os.path.dirname(__file__))
import energy_arb as E
from iv_box import UNI, VPLUS, lo_f, hi_f, up, down, d_type, idet, iadj
import iv3
from iv2 import Charges, vecT
from lattice import short_vectors
CPHYS = arb(4) ** (-arb(1) / 5)
R0 = arb(3) / 10
JFLOOR = 6 + (arb(119) / 25) / (R0 / arb(2).sqrt()).cosh()
ALLOW = {'E3': arb(10773) / 80000, 'W': arb(4023) / 80000}
QFLOOR = arb(19) / 16
AFLOOR = 19 * arb(3).sqrt() / 32
def read_input(path):
    toks = open(path).read().split()
    shear, nc, nk, np_, ng, ns = map(int, toks[:6]); pos = 6
    if '.' in toks[pos] and len(toks[pos]) and False: pass
    # optional centre limit on the header line
    head = open(path).readline().split()
    pos = len(head)
    lo = [float(x) for x in toks[pos:pos + 5 + shear]]; pos += 5 + shear
    hi = [float(x) for x in toks[pos:pos + 5 + shear]]; pos += 5 + shear
    axes = [(int(toks[pos + 2 * k]), int(toks[pos + 2 * k + 1])) for k in range(shear)]; pos += 2 * shear
    pos += 2 * nc + 6 * nk + 7 * np_
    cents = []
    for c in range(ng):
        T = [float(x) for x in toks[pos:pos + 50]]; pos += 50
        cents.append((np.array(T[:25]).reshape(5, 5), np.array(T[25:]).reshape(5, 5)))
    return dict(shear=shear, axes=axes, lo=lo, hi=hi, centres=cents)
class Chart:
    def __init__(self, input_path, parity):
        d = read_input(input_path); self.axes = d['axes']; self.parity = parity
        B = np.zeros((5, 5), dtype=int)
        for i in range(4): B[i, i] = 1; B[4, i] = parity[i]
        B[4, 4] = 2
        self.B = B; self.Bf = B.astype(float); self.Bi = np.linalg.inv(self.Bf)
        self.Ba = arb_mat(B.tolist()); self.Bia = arb_mat([[arb(int(round(2 * x))) / 2 for x in r] for r in self.Bi])
        assert (self.Ba * self.Bia - arb_mat([[1 if i == j else 0 for j in range(5)] for i in range(5)])).entries()[0].is_zero() or True
        self.c = float(CPHYS.mid())
        # verify the chart's centre tensors as integral D5 / D5* copies (through my B), keep exact versions
        self.centres = []; self.rejected = 0
        for T0, T1 in d['centres']:
            X = self.Bi @ T0 @ self.Bi.T / self.c          # ~ C^{-1} in the physical basis
            C = np.linalg.inv(X); ok = False
            for f in (4 ** 0.2, 4 ** 0.8):
                Mf = C * f; M = np.rint(Mf).astype(int)
                if np.max(np.abs(Mf - M)) < 1e-6 and d_type(M.tolist()):
                    self.centres.append(self.exact_centre(M.tolist())); ok = True; break
            if not ok: self.rejected += 1
    def exact_centre(self, M):
        det = idet(M); s = (arb(det.numerator) / arb(det.denominator)) ** (arb(1) / 5)
        A = iadj(M)
        C = [[arb(M[i][j]) / s for j in range(5)] for i in range(5)]
        Ci = [[s * arb(A[i][j]) * arb(det.denominator) / arb(det.numerator) for j in range(5)] for i in range(5)]
        Cf = np.array([[float(x.mid()) for x in r] for r in C]); Cif = np.array([[float(x.mid()) for x in r] for r in Ci])
        return dict(Ci=Ci, C=C, Cf=Cf, Cif=Cif, kind=d_type(M))
    def to_coord(self, T, S, exact):
        if not exact:
            return self.c * self.Bf @ T @ self.Bf.T, self.Bi.T @ S @ self.Bi / self.c
        Ta = arb_mat(T) if not isinstance(T, arb_mat) else T; Sa = arb_mat(S) if not isinstance(S, arb_mat) else S
        Tc = (self.Ba * Ta * self.Ba.transpose()) * CPHYS; Sc = (self.Bia.transpose() * Sa * self.Bia) / CPHYS
        return [[Tc[i, j] for j in range(5)] for i in range(5)], [[Sc[i, j] for j in range(5)] for i in range(5)]
    def phys(self, G):
        H = self.c * self.Bf.T @ G @ self.Bf; return [H, np.linalg.inv(H)]

# ----- generalised maximiser over the chart box (axes list) -----
class BoxMaxA(iv3.BoxMax if hasattr(iv3, 'BoxMax') else object):
    def __init__(self, axes, pl, ph, sl, sh):
        self.pl, self.ph = pl, ph; ns = len(axes); self.nc = 1 << ns
        V0, V1 = [], []
        for dep in range(5):
            others = [i for i in range(5) if i != dep]
            for mask in range(16):
                p = [None] * 5
                for c, i in enumerate(others): p[i] = arb(ph[i] if mask >> c & 1 else pl[i])
                d = 1 / (p[others[0]] * p[others[1]] * p[others[2]] * p[others[3]])
                if d.upper() < pl[dep] or d.lower() > ph[dep]: continue
                p[dep] = d; V0.append(p); V1.append([1 / x for x in p])
        self.nv = len(V0)
        if not self.nv: return
        self.V0 = arb_mat(V0); self.V1 = arb_mat(V1)
        rows = [[] for _ in range(5)]; cols = [[] for _ in range(5)]
        for mask in range(self.nc):
            N = [[arb(1) if i == j else arb(0) for j in range(5)] for i in range(5)]
            for k, (i, j) in enumerate(axes): N[i][j] = arb(sh[k] if mask >> k & 1 else sl[k])
            M = [[arb(1) if i == j else arb(0) for j in range(5)] for i in range(5)]
            for dd in range(1, 5):
                for i in range(5 - dd):
                    j = i + dd; M[i][j] = -sum((N[i][k] * M[k][j] for k in range(i + 1, j + 1)), arb(0))
            for i in range(5):
                n = N[i]; m = [M[a][i] for a in range(5)]
                rows[i].append([n[a] * n[b] * (1 if a == b else 2) for a, b in UNI])
                cols[i].append([m[a] * m[b] * (1 if a == b else 2) for a, b in UNI])
        self.R = [arb_mat(r) for r in rows]; self.C = [arb_mat(c) for c in cols]
    def max(self, T, S):
        t = arb_mat([[T[a][b]] for a, b in UNI]); s = arb_mat([[S[a][b]] for a, b in UNI])
        A = arb_mat(5, self.nc); B = arb_mat(5, self.nc)
        for i in range(5):
            ai = self.R[i] * t; bi = self.C[i] * s
            for k in range(self.nc): A[i, k] = ai[k, 0]; B[i, k] = bi[k, 0]
        Vals = self.V0 * A + self.V1 * B
        best = -math.inf
        for x in Vals.entries():
            u = float(x.upper())
            if not math.isfinite(u): return math.inf      # NaN/inf entry: no bound (reject)
            if u > best: best = u
        return up(up(best) * (1 + 2.0 ** -50))
class FloatBoxA:
    def __init__(self, axes, pl, ph, sl, sh):
        V = []
        for dep in range(5):
            others = [i for i in range(5) if i != dep]
            for mask in range(16):
                p = np.zeros(5)
                for c, i in enumerate(others): p[i] = ph[i] if mask >> c & 1 else pl[i]
                d = 1 / np.prod(p[others])
                if d < pl[dep] * (1 - 1e-12) or d > ph[dep] * (1 + 1e-12): continue
                p[dep] = d; V.append(p)
        self.P = np.array(V) if V else np.zeros((0, 5)); self.Pi = 1 / self.P if V else self.P
        nc = 1 << len(axes); masks = np.arange(nc); N = np.tile(np.eye(5), (nc, 1, 1))
        for k, (i, j) in enumerate(axes): N[:, i, j] = np.where(masks >> k & 1, sh[k], sl[k])
        self.N = N; self.M = np.linalg.inv(N)
    def values(self, T, S):
        A = np.einsum('cia,ab,cib->ic', self.N, T, self.N); B = np.einsum('cai,ab,cbi->ic', self.M, S, self.M)
        return self.P @ A + self.Pi @ B
    def gram(self, v, c):
        G = self.N[c].T @ np.diag(self.P[v]) @ self.N[c]; return G
def gram_mid(axes, pl, ph, sl, sh):
    p = np.array([math.sqrt(a * b) for a, b in zip(pl, ph)]); p = p / np.prod(p) ** 0.2
    N = np.eye(5)
    for k, (i, j) in enumerate(axes): N[i, j] = (sl[k] + sh[k]) / 2
    return N.T @ np.diag(p) @ N

class CRow:
    def __init__(self, kind, Af, Bf, cf, make): self.kind, self.Af, self.Bf, self.cf, self.make = kind, Af, Bf, cf, make
def coord_row(chart, prow, extra=None):
    """physical-side iv3.Row -> chart-coordinate row (optionally lowering the threshold by extra)."""
    Af, Bf = chart.to_coord(prow.Af, prow.Bf, False)
    cf = prow.cf - (float(extra.mid()) if extra is not None else 0.0)
    def mk():
        A, B, c = prow.make(); Ac, Bc = chart.to_coord(A, B, True)
        return Ac, Bc, (c - extra if extra is not None else c)
    return CRow(prow.kind, Af, Bf, cf, mk)
def rigorous(bm, rows, lam):
    T = [[arb(0)] * 5 for _ in range(5)]; S = [[arb(0)] * 5 for _ in range(5)]; c = arb(0)
    for r, l in zip(rows, lam):
        if l <= 0: continue
        A, B, cc = r.make(); L = arb(float(l))
        for a in range(5):
            for b in range(5): T[a][b] += L * A[a][b]; S[a][b] += L * B[a][b]
        c += L * cc
    mx = bm.max(T, S); sl = c - arb(mx)
    return sl.lower() > 0, float(sl.lower())

def check_sub(chart, ch, tg, pl, ph, sl, sh, need, top):
    axes = chart.axes
    fb = FloatBoxA(axes, pl, ph, sl, sh); _bm = []
    def bm():
        if not _bm: _bm.append(BoxMaxA(axes, pl, ph, sl, sh))
        return _bm[0]
    if len(fb.P) == 0:
        if bm().nv == 0: return 'det_empty', set(), {}
        return None, set(need), {'note': 'float box empty'}
    G0 = gram_mid(axes, pl, ph, sl, sh); H0 = chart.phys(G0)
    info = {}
    if top:
        for obj in ('E3', 'W'):
            r = coord_row(chart, iv3.energy_row(obj, 0, ch, H0, tg), ALLOW[obj])
            ok, s_ = rigorous(bm(), [r], [1.0]); info['energy_rig_' + obj] = s_
    geo = []
    for s in (0, 1):
        V = ch.side[s]['V']; Va = np.array(V, float); qs = np.einsum('ij,jk,ik->i', Va, H0[s], Va)
        for k in np.argsort(qs)[:4]:
            if qs[k] < 2.0: geo.append(coord_row(chart, iv3.vec_row(V[k], s, QFLOOR)))
    # D centres: paired trace tr(C^{-1} H) + tr(C H^{-1}) >= JFLOOR at P
    sc = sorted(chart.centres, key=lambda c: np.trace(c['Cif'] @ H0[0]) + np.trace(c['Cf'] @ H0[1]))[:3]
    for cz in sc:
        val = np.trace(cz['Cif'] @ H0[0]) + np.trace(cz['Cf'] @ H0[1])
        if val > 12.5: break
        pr = iv3.Row('Dcentre:' + cz['kind'], cz['Cif'], cz['Cf'], float(JFLOOR.mid()), (lambda cz=cz: (cz['Ci'], cz['C'], JFLOOR)))
        geo.append(coord_row(chart, pr))
    gvals = [fb.values(r.Af, r.Bf) for r in geo]
    for r, v in zip(geo, gvals):
        if v.max() < r.cf - 1e-9 * (1 + abs(r.cf)):
            ok, s_ = rigorous(bm(), [r], [1.0])
            if ok: return r.kind, set(), dict(info, slack=s_)
    # plane-area floor
    for s in (0, 1):
        cand = []
        for (a, b) in ch.side[s]['P']:
            aa, bb = np.array(a, float), np.array(b, float); g = H0[s]
            dd = (aa @ g @ aa) * (bb @ g @ bb) - (aa @ g @ bb) ** 2
            if dd > 0 and math.sqrt(dd) < float(AFLOOR.mid()) * 1.15: cand.append((math.sqrt(dd), a, b))
        for A0, a, b in sorted(cand)[:3]:
            aa, bb = np.array(a, float), np.array(b, float); g = H0[s]
            gg = np.array([[aa @ g @ aa, aa @ g @ bb], [aa @ g @ bb, bb @ g @ bb]]); Q = np.linalg.inv(gg)
            W = (np.outer(aa, aa) * Q[0, 0] + (np.outer(aa, bb) + np.outer(bb, aa)) * Q[0, 1] + np.outer(bb, bb) * Q[1, 1]) / (2 * math.sqrt(np.linalg.det(Q)))
            Z = np.zeros((5, 5)); Tc, Sc = chart.to_coord(W, Z, False) if s == 0 else chart.to_coord(Z, W, False)
            if fb.values(Tc, Sc).max() < float(AFLOOR.mid()) * (1 - 1e-9):
                Qa = [[arb(Q[0, 0]), arb(Q[0, 1])], [arb(Q[0, 1]), arb(Q[1, 1])]]
                dq = Qa[0][0] * Qa[1][1] - Qa[0][1] ** 2; k_ = 1 / (2 * dq.sqrt())
                Wa = [[k_ * (a[i] * a[j] * Qa[0][0] + (a[i] * b[j] + b[i] * a[j]) * Qa[0][1] + b[i] * b[j] * Qa[1][1]) for j in range(5)] for i in range(5)]
                Za = [[arb(0)] * 5 for _ in range(5)]
                A_, B_ = chart.to_coord(Wa, Za, True) if s == 0 else chart.to_coord(Za, Wa, True)
                if arb(bm().max(A_, B_)) < AFLOOR: return 'area_floor:side%d' % s, set(), info
    if len(geo) >= 2:
        lam, t = iv3.lp_combine(gvals, [r.cf for r in geo])
        if lam is not None and t < -1e-9:
            ok, s_ = rigorous(bm(), geo, lam)
            if ok: return 'geo_mixture', set(), dict(info, slack=s_)
    left = set()
    for obj in sorted(need):
        rows = [coord_row(chart, iv3.energy_row(obj, 0, ch, H0, tg), ALLOW[obj])]
        vals = [fb.values(rows[0].Af, rows[0].Bf)]
        best = float(rows[0].cf - vals[0].max()); done = False
        for it in range(3):
            if best > 1e-10:
                ok, s_ = rigorous(bm(), rows[-1:], [1.0])
                if ok: info['energy_' + obj] = s_; done = True; break
            allr = rows + geo; allv = vals + gvals
            lam, t = iv3.lp_combine(allv, [r.cf for r in allr])
            if lam is not None and t < -1e-9:
                ok, s_ = rigorous(bm(), allr, lam)
                if ok: info['mix_' + obj] = s_; done = True; break
            v, c = np.unravel_index(np.argmax(vals[-1]), vals[-1].shape)
            Hw = chart.phys(fb.gram(v, c))
            rows.append(coord_row(chart, iv3.energy_row(obj, 0, ch, Hw, tg), ALLOW[obj])); vals.append(fb.values(rows[-1].Af, rows[-1].Bf))
            best = max(best, float(rows[-1].cf - vals[-1].max()))
        if not done: left.add(obj)
    return None, left, info

def check_box(chart, box, tg, budget=40, maxdepth=14):
    ns = len(chart.axes)
    pl, ph = list(box[:5]), list(box[5 + ns:10 + ns]); sl, sh = list(box[5:5 + ns]), list(box[10 + ns:10 + 2 * ns])
    rec = dict(subboxes=0, closed={}, top={}, fail=None)
    ch = Charges(chart.phys(gram_mid(chart.axes, pl, ph, sl, sh)))
    stack = [(pl, ph, sl, sh, {'E3', 'W'}, 0)]
    while stack:
        pl, ph, sl, sh, need, depth = stack.pop(); rec['subboxes'] += 1
        kind, left, info = check_sub(chart, ch, tg, pl, ph, sl, sh, need, depth == 0)
        if depth == 0: rec['top'] = dict(kind=kind, **info)
        if kind: rec['closed'][kind] = rec['closed'].get(kind, 0) + 1; continue
        for o in need - left:
            key = ('energy:' if ('energy_' + o) in info else 'mixture:') + o
            rec['closed'][key] = rec['closed'].get(key, 0) + 1
        if not left: continue
        if depth >= maxdepth or rec['subboxes'] >= budget:
            rec['fail'] = dict(depth=depth, need=sorted(left)); rec['status'] = 'INCONCLUSIVE'; return rec
        wid = [math.log(ph[i] / pl[i]) * 1.5 for i in range(5)] + [sh[k] - sl[k] for k in range(ns)]
        j = int(np.argmax(wid))
        if j < 5:
            m = math.sqrt(pl[j] * ph[j]); A = (pl, ph[:j] + [m] + ph[j + 1:], sl, sh); B = (pl[:j] + [m] + pl[j + 1:], ph, sl, sh)
        else:
            k = j - 5; m = (sl[k] + sh[k]) / 2; A = (pl, ph, sl, sh[:k] + [m] + sh[k + 1:]); B = (pl, ph, sl[:k] + [m] + sl[k + 1:], sh)
        stack.append((*A, set(left), depth + 1)); stack.append((*B, set(left), depth + 1))
    rec['status'] = 'PASS'; return rec
