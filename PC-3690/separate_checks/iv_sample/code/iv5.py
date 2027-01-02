"""Separately written rigorous box checker, version 5 (= version 3 with more geometric rows offered to the LP:
up to 24 vector floors per side with centre length < 3, 10 D centres with paired trace < 13.5, 8 mirror pairs,
and up to 6 tangent points per orientation).  Original v3 docstring:
Mathematics as in iv2.py (tangent supports of my own split sum, AM-GM plane forms, exact vertex
maximisation of PSD trace forms over the det-1 box).  Additionally, as the run does, several valid
necessary inequalities of the form  tr(A G) + tr(B G^{-1}) >= c  (energy rows from several tangent
points, vector-length floors, D-centre paired traces, reflection-mirror traces) may be combined with
nonnegative weights lam: if  max_box sum lam_k (tr(A_k G)+tr(B_k G^{-1})) < sum lam_k c_k  the box holds
no competitor.  A float LP (scipy HiGHS) only proposes lam; acceptance is a fresh Arb evaluation of
the combined inequality with the proposed weights, over all 1024 shear corners x all pivot vertices."""
import math, sys, os
import numpy as np
from flint import arb, arb_mat
from scipy.optimize import linprog
sys.path.insert(0, os.path.dirname(__file__))
import energy_arb as E
from iv_box import AX, UNI, VPLUS, QSYS, A_LO, A_HI, DTRACE, MIRROR_C, up, down, lo_f, hi_f, sigma1
from iv2 import BoxMax, Charges, gram_float, vecT, Tangents
U15 = UNI
def sym_from15(t):
    M = np.zeros((5, 5))
    for r, (a, b) in enumerate(U15): M[a, b] = M[b, a] = t[r]
    return M
class FloatBox:
    """float version of the maximiser, for proposals only."""
    def __init__(self, pl, ph, sl, sh):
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
        masks = np.arange(1024)
        N = np.tile(np.eye(5), (1024, 1, 1))
        for k, (i, j) in enumerate(AX): N[:, i, j] = np.where(masks >> k & 1, sh[k], sl[k])
        self.N = N; self.M = np.linalg.inv(N)
    def values(self, T, S):
        """nv x 1024 array of tr(TG)+tr(SG^{-1}) at all vertices."""
        A = np.einsum('cia,ab,cib->ic', self.N, T, self.N)           # rows n_i of N
        B = np.einsum('cai,ab,cbi->ic', self.M, S, self.M)           # columns m_i of N^{-1}
        return self.P @ A + self.Pi @ B
    def gram(self, v, c):
        p = self.P[v]; N = self.N[c]; G = N.T @ np.diag(p) @ N
        return [G, np.linalg.inv(G)]

class Row:
    """necessary inequality tr(A G) + tr(B G^{-1}) >= c ; A,B symmetric PSD.
    float data (Af, Bf, cf) for proposals; make() returns the exact arb version."""
    def __init__(self, kind, Af, Bf, cf, make):
        self.kind, self.Af, self.Bf, self.cf, self.make = kind, Af, Bf, cf, make

def energy_row(obj, o, ch, G0, tg):
    """tangent set at G0 for H = side o.  F >= Cst - tr(T G) - tr(S G^{-1}); at a competitor F <= v+,
    so  tr(TG) + tr(SG^{-1}) >= Cst - v+ ."""
    al3, al1 = E.scale(obj)
    f3, f1 = float(al3.mid()), float(al1.mid())
    parts = {0: [], 1: []}          # (vector rows, float weight, scale tag)
    a3, a1 = [], []
    for s in (0, 1):
        Gs = G0[s]; V = ch.side[s]['V']
        if V:
            Va = np.array(V, float); q = np.einsum('ij,jk,ik->i', Va, Gs, Va)
            al, be = tg.at('KH3' if s == o else 'KG3', np.maximum(q, 0.64)); a3.append(al)
            parts[s].append(('v', Va, be, 3))
            if obj == 'W':
                al, be = tg.at('KH1' if s == o else 'KG1', np.maximum(q, 0.64)); a1.append(al)
                parts[s].append(('v', Va, be, 1))
        kp = 'PH3' if s == o else 'PG3'
        P = ch.side[s]['P']
        if P:
            Aa = np.array([a for a, b in P], float); Ba = np.array([b for a, b in P], float)
            gaa = np.einsum('ij,jk,ik->i', Aa, Gs, Aa); gbb = np.einsum('ij,jk,ik->i', Ba, Gs, Ba); gab = np.einsum('ij,jk,ik->i', Aa, Gs, Ba)
            det = gaa * gbb - gab ** 2; ok = det > 1e-9
            Aa, Ba, gaa, gbb, gab, det = Aa[ok], Ba[ok], gaa[ok], gbb[ok], gab[ok], det[ok]
            A0 = np.sqrt(det)
            Q = np.stack([gbb / det, -gab / det, gaa / det], 1)      # inverse 2x2 Gram: optimal weights
            wsum = np.zeros(len(A0)); alsum = np.zeros(len(A0))
            for j in range(1, 4):
                use = j * A0 <= ch.side[s]['pA']
                if not use.any(): break
                al, be = tg.at(kp, j * A0)
                alsum += np.where(use, sigma1(j) * al, 0); wsum += np.where(use, sigma1(j) * j * be, 0)
            a3.append(alsum)
            parts[s].append(('p', (Aa, Ba, Q), wsum, 3))
    A3 = np.concatenate(a3) if a3 else np.zeros(0); A1 = np.concatenate(a1) if a1 else np.zeros(0)
    const = E.finish(obj, arb(0), arb(0) if obj == 'W' else None)
    def tensor(s, exact):
        if not exact:
            T = np.zeros((5, 5))
            for kind, X, w, tag in parts[s]:
                sc = f3 if tag == 3 else f1
                if kind == 'v': T += sc * (X.T * w) @ X
                else:
                    Aa, Ba, Q = X; dq = Q[:, 0] * Q[:, 2] - Q[:, 1] ** 2; k = w / (2 * np.sqrt(dq))
                    T += sc * ((Aa.T * (k * Q[:, 0])) @ Aa + (Aa.T * (k * Q[:, 1])) @ Ba + (Ba.T * (k * Q[:, 1])) @ Aa + (Ba.T * (k * Q[:, 2])) @ Ba)
            return T
        T = arb_mat(5, 5)
        for kind, X, w, tag in parts[s]:
            sc = al3 if tag == 3 else al1
            if kind == 'v':
                R = arb_mat([[arb(float(w[i])).sqrt() * int(x) for x in X[i]] for i in range(len(w))])
                T = T + (R.transpose() * R) * sc
            else:
                Aa, Ba, Q = X; rows = []
                for i in range(len(w)):
                    if not w[i] > 0: continue          # plane with no used multiple (area > pA at this tangent metric): contributes nothing
                    q0, q1, q2 = arb(float(Q[i, 0])), arb(float(Q[i, 1])), arb(float(Q[i, 2]))
                    dq = q0 * q2 - q1 * q1
                    if not dq.lower() > 0: raise ValueError('Q not PD')
                    k = arb(float(w[i])) / (2 * dq.sqrt())
                    l11 = (q0 * k).sqrt(); l21 = q1 * k / l11; l22 = (k * dq / q0).sqrt()   # Schur complement k dq/q0 > 0, no cancellation
                    a, b = Aa[i], Ba[i]
                    rows.append([int(a[t]) * l11 + int(b[t]) * l21 for t in range(5)]); rows.append([int(b[t]) * l22 for t in range(5)])
                if rows: R = arb_mat(rows); T = T + (R.transpose() * R) * sc
        return [[T[a, b] for b in range(5)] for a in range(5)]
    def csum(exact):
        if not exact:
            return float(const.mid()) + f3 * A3.sum() + f1 * A1.sum() - float(VPLUS[obj].mid())
        s3 = arb(down(math.fsum(A3))) if len(A3) else arb(0); s1 = arb(down(math.fsum(A1))) if len(A1) else arb(0)
        return const + al3 * s3 + (al1 * s1 if obj == 'W' else 0) - VPLUS[obj]
    def make():
        return tensor(0, True), tensor(1, True), csum(True)
    return Row('energy', tensor(0, False), tensor(1, False), csum(False), make)

def vec_row(v, s, q):
    T = np.outer(v, v).astype(float); Z = np.zeros((5, 5))
    Za = [[arb(0)] * 5 for _ in range(5)]
    mk = lambda: ((vecT(v), Za, q) if s == 0 else (Za, vecT(v), q))
    return Row('systole:side%d' % s, T if s == 0 else Z, Z if s == 0 else T, float(q.mid()), mk)
def centre_row(c):
    A = np.array([[float(x.mid()) for x in r] for r in c.T0]); B = np.array([[float(x.mid()) for x in r] for r in c.T1])
    return Row('Dcentre:' + c.kind, A, B, 10.76, lambda: (c.T0, c.T1, DTRACE))
def mirror_row(v, w, lam):
    la = arb(lam)
    mk = lambda: (vecT(v), [[la * la * x for x in r] for r in vecT(w)], MIRROR_C * la)
    return Row('mirror', np.outer(v, v).astype(float), lam * lam * np.outer(w, w).astype(float), float((MIRROR_C * la).mid()), mk)

def rigorous(bm, rows, lam):
    """accept iff max_box sum lam_k h_k < sum lam_k c_k in Arb (lam exact dyadics >= 0)."""
    T = [[arb(0)] * 5 for _ in range(5)]; S = [[arb(0)] * 5 for _ in range(5)]; c = arb(0)
    for r, l in zip(rows, lam):
        if l <= 0: continue
        A, B, cc = r.make(); L = arb(l)
        for a in range(5):
            for b in range(5): T[a][b] += L * A[a][b]; S[a][b] += L * B[a][b]
        c += L * cc
    mx = bm.max(T, S)
    slack = c - arb(mx)
    return slack.lower() > 0, float(slack.lower())

def lp_combine(vals, cs):
    """minimise t s.t. sum_k lam_k (vals_k - c_k) <= t at every vertex, sum lam = 1, lam >= 0."""
    K = len(cs); D = np.stack([(v - c).ravel() / (1 + abs(c)) for v, c in zip(vals, cs)], 1)   # rows scaled
    # cutting plane on vertices to keep LP small
    act = set(np.argsort(D.max(1))[-40:].tolist()) | set(int(np.argmax(D[:, k])) for k in range(K))
    for _ in range(12):
        idx = sorted(act)
        res = linprog(np.r_[np.zeros(K), 1.0], A_ub=np.c_[D[idx], -np.ones(len(idx))], b_ub=np.zeros(len(idx)),
                      A_eq=np.r_[np.ones(K), 0.0][None, :], b_eq=[1.0], bounds=[(0, None)] * K + [(None, None)], method='highs')
        if not res.success: return None, None
        lam = res.x[:K]; t = res.x[K]
        tot = D @ lam; worst = np.argsort(tot)[-20:]
        if tot.max() <= t + 1e-12: break
        act |= set(worst.tolist())
    lam = lam / (1 + np.abs(np.array(cs)))          # undo row scaling
    lam = np.floor(lam / lam.max() * 2 ** 24) / 2 ** 24 if lam.max() > 0 else lam
    return lam, float((D @ (lam * (1 + np.abs(np.array(cs))))).max())

def least_area_test(bm, fb, ch, G0, Alow):
    for s in (0, 1):
        cand = []
        for key, (a, b) in zip(ch.side[s]['keys'], ch.side[s]['P']):
            if s == 0 and key == (1, 0, 0, 0, 0, 0, 0, 0, 0, 0): continue
            aa, bb = np.array(a, float), np.array(b, float); g = G0[s]
            d = (aa @ g @ aa) * (bb @ g @ bb) - (aa @ g @ bb) ** 2
            if d > 0 and math.sqrt(d) < Alow * 1.15: cand.append((math.sqrt(d), a, b))
        for A0, a, b in sorted(cand)[:4]:
            aa, bb = np.array(a, float), np.array(b, float); g = G0[s]
            gg = np.array([[aa @ g @ aa, aa @ g @ bb], [aa @ g @ bb, bb @ g @ bb]]); Q = np.linalg.inv(gg)
            W = (np.outer(aa, aa) * Q[0, 0] + (np.outer(aa, bb) + np.outer(bb, aa)) * Q[0, 1] + np.outer(bb, bb) * Q[1, 1]) / (2 * math.sqrt(np.linalg.det(Q)))
            Z = np.zeros((5, 5))
            fv = fb.values(W, Z) if s == 0 else fb.values(Z, W)
            if fv.size and fv.max() < Alow * (1 - 1e-9):
                Qa = [[arb(Q[0, 0]), arb(Q[0, 1])], [arb(Q[0, 1]), arb(Q[1, 1])]]
                dq = Qa[0][0] * Qa[1][1] - Qa[0][1] ** 2; sc = 1 / (2 * dq.sqrt())
                Wa = [[sc * (a[i] * a[j] * Qa[0][0] + (a[i] * b[j] + b[i] * a[j]) * Qa[0][1] + b[i] * b[j] * Qa[1][1]) for j in range(5)] for i in range(5)]
                Za = [[arb(0)] * 5 for _ in range(5)]
                u = bm().max(Wa, Za) if s == 0 else bm().max(Za, Wa)
                if arb(u) < Alow: return 'least_area:side%d' % s
    return None

def contract(pl, ph):
    """shrink the pivot box by det = 1, p1 >= 3p0/4, p2 >= 1, p3 >= 3p2/4, p4 >= 3p3/4 and
    (151/128)^2 <= p0 p1 <= (327/250)^2; outward rounded; None if empty."""
    pl, ph = list(pl), list(ph)
    q = arb(3) / 4; a2l, a2h = A_LO * A_LO, A_HI * A_HI
    for _ in range(4):
        for i in range(5):
            o = [j for j in range(5) if j != i]
            lo_ = 1 / (arb(ph[o[0]]) * arb(ph[o[1]]) * arb(ph[o[2]]) * arb(ph[o[3]]))
            hi_ = 1 / (arb(pl[o[0]]) * arb(pl[o[1]]) * arb(pl[o[2]]) * arb(pl[o[3]]))
            pl[i] = max(pl[i], lo_f(lo_)); ph[i] = min(ph[i], hi_f(hi_))
        for a, b in ((0, 1), (2, 3), (3, 4)):
            pl[b] = max(pl[b], lo_f(q * arb(pl[a]))); ph[a] = min(ph[a], hi_f(arb(ph[b]) / q))
        pl[2] = max(pl[2], 1.0)
        pl[0] = max(pl[0], lo_f(a2l / arb(ph[1]))); pl[1] = max(pl[1], lo_f(a2l / arb(ph[0])))
        ph[0] = min(ph[0], hi_f(a2h / arb(pl[1]))); ph[1] = min(ph[1], hi_f(a2h / arb(pl[0])))
        if any(pl[i] > ph[i] for i in range(5)): return None
    return pl, ph

def check_sub(forest, ch, centres, tg, pl, ph, sl, sh, need, stats, top=False):
    """returns (closed_kind_or_None, remaining orientation set, info)"""
    c_ = contract(pl, ph)
    if c_ is None: return 'domain:contraction_empty', set(), {}
    pl, ph = c_
    if arb(ph[1]) < arb(3) / 4 * arb(pl[0]): return 'domain:p1>=3p0/4', set(), {}
    if arb(ph[2]) < 1: return 'domain:p2>=1', set(), {}
    if arb(ph[3]) < arb(3) / 4 * arb(pl[2]): return 'domain:p3>=3p2/4', set(), {}
    if arb(ph[4]) < arb(3) / 4 * arb(pl[3]): return 'domain:p4>=3p3/4', set(), {}
    A2lo, A2hi = arb(pl[0]) * arb(pl[1]), arb(ph[0]) * arb(ph[1])
    if A2hi.upper() <= (A_LO * A_LO).lower(): return 'domain:A<=151/128', set(), {}
    if A2lo.lower() >= (A_HI * A_HI).upper(): return 'domain:A>=327/250', set(), {}
    fb = FloatBox(pl, ph, sl, sh)
    _bm = []
    def bm():
        if not _bm: _bm.append(BoxMax(pl, ph, sl, sh)); stats['arb_boxes'] += 1
        return _bm[0]
    if len(fb.P) == 0 and bm().nv == 0: return 'det_empty', set(), {}
    if len(fb.P) == 0: fb = None
    G0 = gram_float(pl, ph, sl, sh)
    Alow = float(A2lo.sqrt().lower())
    q = arb(max(lo_f(QSYS[forest]), lo_f(4 * arb(Alow) ** 4 / 9)))
    geo = []
    for s in (0, 1):
        V = ch.side[s]['V']
        Va = np.array(V, float); qs = np.einsum('ij,jk,ik->i', Va, G0[s], Va)
        for k in np.argsort(qs)[:24]:
            if qs[k] < 3.0: geo.append(vec_row(V[k], s, q))
    g0 = np.array([G0[0][a, b] for a, b in U15]); g1 = np.array([G0[1][a, b] for a, b in U15])
    for c in sorted(centres, key=lambda c: c.f0 @ g0 + c.f1 @ g1)[:10]:
        if c.f0 @ g0 + c.f1 @ g1 < 13.5: geo.append(centre_row(c))
    Uv = [v for v in ch.side[0]['V'] if math.gcd(*v) == 1]; Wv = [w for w in ch.side[1]['V'] if math.gcd(*w) == 1]
    qu = {v: float(np.array(v) @ G0[0] @ np.array(v)) for v in Uv}; qw = {w: float(np.array(w) @ G0[1] @ np.array(w)) for w in Wv}
    mc = sorted((qu[v] * qw[w], v, w) for v in Uv if qu[v] < 4 for w in Wv if qw[w] < 5.5 / qu[v]
                and abs(sum(x * y for x, y in zip(v, w))) == 2)
    for _, v, w in mc[:8]: geo.append(mirror_row(v, w, math.sqrt(qu[v] / qw[w])))
    if fb is None: return None, set(need), {'note': 'float box empty'}
    info0 = {}
    if top:     # rigorous pure-energy lower bound of F - v+ over the whole (contracted) box
        for o in (0, 1):
            r0 = energy_row(forest, o, ch, G0, tg)
            ok, sl_ = rigorous(bm(), [r0], [1.0])
            info0['energy_rig_o%d' % o] = sl_
    gvals = [fb.values(r.Af, r.Bf) for r in geo]
    # single geometric rows
    for r, v in zip(geo, gvals):
        if v.max() < r.cf - 1e-9 * (1 + abs(r.cf)):
            ok, sl_ = rigorous(bm(), [r], [1.0])
            if ok: return r.kind, set(), dict(info0, slack=sl_)
    la = least_area_test(bm, fb, ch, G0, Alow)
    if la: return la, set(), info0
    # geometry-only mixtures (exclude both orientations at once)
    if len(geo) >= 2:
        lam, t = lp_combine(gvals, [r.cf for r in geo])
        if lam is not None and t < -1e-9:
            ok, sl_ = rigorous(bm(), geo, lam)
            if ok: return 'geo_mixture', set(), dict(info0, slack=sl_)
    left = set(); info = dict(info0)
    for o in sorted(need):
        rows = [energy_row(forest, o, ch, G0, tg)]
        vals = [fb.values(rows[0].Af, rows[0].Bf)]
        best = float(rows[0].cf - vals[0].max())
        info['float_energy_o%d' % o] = best
        done = False
        for it in range(6):
            # pure energy first (a certified lower bound of F over the whole box), then mixtures
            if best > 1e-10:
                ok, sl_ = rigorous(bm(), rows[-1:], [1.0])
                if ok: info['energy_o%d' % o] = sl_; done = True; break
            allr = rows + geo; allv = vals + gvals
            lam, t = lp_combine(allv, [r.cf for r in allr])
            if lam is not None and t < -1e-9:
                ok, sl_ = rigorous(bm(), allr, lam)
                if ok:
                    info['mix_o%d' % o] = sl_; info['mix_energy_weight_o%d' % o] = float(sum(lam[:len(rows)]))
                    done = True; break
            # new tangent point at the worst vertex of the current best energy row
            v, c = np.unravel_index(np.argmax(vals[-1]), vals[-1].shape)
            Gw = fb.gram(v, c)
            rows.append(energy_row(forest, o, ch, Gw, tg)); vals.append(fb.values(rows[-1].Af, rows[-1].Bf))
            best = max(best, float(rows[-1].cf - vals[-1].max()))
        if not done: left.add(o)
        info['float_energy_best_o%d' % o] = best
    return None, left, info

def check_box(lo, hi, forest, centres, tg, budget=40, maxdepth=14):
    forest = 'W' if forest == 'Wilson' else forest
    rec = dict(subboxes=0, closed={}, top={}, fail=None, energy_slack_min=None)
    stats = dict(arb_boxes=0)
    pl, ph, sl, sh = list(lo[:5]), list(hi[:5]), list(lo[5:]), list(hi[5:])
    ch = Charges(gram_float(pl, ph, sl, sh))
    stack = [(pl, ph, sl, sh, {0, 1}, 0)]
    while stack:
        pl, ph, sl, sh, need, depth = stack.pop()
        rec['subboxes'] += 1
        kind, left, info = check_sub(forest, ch, centres, tg, pl, ph, sl, sh, need, stats, top=(depth == 0))
        if depth == 0: rec['top'] = dict(kind=kind, **info)
        if kind:
            rec['closed'][kind] = rec['closed'].get(kind, 0) + 1; continue
        for o in need - left:
            key = 'energy' if ('energy_o%d' % o) in info else 'mixture'
            rec['closed'][key + ':o%d' % o] = rec['closed'].get(key + ':o%d' % o, 0) + 1
            if key == 'energy':
                x = info['energy_o%d' % o]
                rec['energy_slack_min'] = x if rec['energy_slack_min'] is None else min(rec['energy_slack_min'], x)
        if not left: continue
        if depth >= maxdepth or rec['subboxes'] >= budget:
            rec['fail'] = dict(depth=depth, pl=pl, ph=ph, sl=sl, sh=sh, need=sorted(left), info=info)
            rec['status'] = 'INCONCLUSIVE'; rec.update(stats); return rec
        wid = [math.log(ph[i] / pl[i]) * 1.5 for i in range(5)] + [sh[k] - sl[k] for k in range(10)]
        j = int(np.argmax(wid))
        if j < 5:
            m = math.sqrt(pl[j] * ph[j]); A = (pl, ph[:j] + [m] + ph[j + 1:], sl, sh); B = (pl[:j] + [m] + pl[j + 1:], ph, sl, sh)
        else:
            k = j - 5; m = (sl[k] + sh[k]) / 2; A = (pl, ph, sl, sh[:k] + [m] + sh[k + 1:]); B = (pl, ph, sl[:k] + [m] + sl[k + 1:], sh)
        stack.append((*A, set(left), depth + 1)); stack.append((*B, set(left), depth + 1))
    rec['status'] = 'PASS'; rec.update(stats); return rec
