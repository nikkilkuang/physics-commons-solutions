"""Checker version 7 = version 6 with a better (float-only) routing heuristic: a sub-box goes to the cheap
rigorous path (pivot contraction + interval systole test, then split) when every sampled det-1 point in it
violates a pivot/least-area-range condition or has a vector of length < 0.97 Qs; otherwise to the full
iv5 test (energy, mixtures, geometry).  Routing never affects rigour: every closure is an Arb test.
Version 6 docstring: Checker version 6 = iv5 (iv3 with more geometric rows) + a cheap rigorous systole exclusion and geometry-first splitting.
Systole test (rigorous, Arb): for an integer vector v,
  side 0: G[v] = sum_i p_i ((N v)_i)^2,       (N v)_i = v_i + sum_{j>i} N_ij v_j   (affine in shears)
  side 1: G^{-1}[w] = sum_i p_i^{-1} ((M^T w)_i)^2,  M = N^{-1} by interval back-substitution,
evaluated with p_i, N_ij as Arb intervals over the sub-box (det constraint ignored: only enlarges the
range).  If the upper end is < Qs (79/64 or 159/128) on either side, no point of the sub-box has
systole > Qs, so it holds no competitor.  Floats only choose the candidate vectors and the split."""
import math, sys, os
import numpy as np
from flint import arb
sys.path.insert(0, os.path.dirname(__file__))
import iv5 as iv3
from iv_box import AX, QSYS, iv
from lattice import short_vectors
def interval_box(pl, ph, sl, sh):
    P = [iv(a, b) for a, b in zip(pl, ph)]
    N = [[arb(1) if i == j else arb(0) for j in range(5)] for i in range(5)]
    for k, (i, j) in enumerate(AX): N[i][j] = iv(sl[k], sh[k])
    M = [[arb(1) if i == j else arb(0) for j in range(5)] for i in range(5)]
    for j in range(5):
        for i in range(j - 1, -1, -1):
            M[i][j] = -sum((N[i][k] * M[k][j] for k in range(i + 1, j + 1)), arb(0))
    return P, N, M
def q_upper(ib, v, side):
    P, N, M = ib
    if side == 0:
        x = [sum((N[i][j] * v[j] for j in range(i, 5)), arb(0)) for i in range(5)]
        s = sum((P[i] * x[i] * x[i] for i in range(5)), arb(0))
    else:
        x = [sum((M[j][i] * v[j] for j in range(0, i + 1)), arb(0)) for i in range(5)]
        s = sum((x[i] * x[i] / P[i] for i in range(5)), arb(0))
    return s.upper()
def rand_points(rng, pl, ph, sl, sh, n):
    lpl, lph = np.log(pl), np.log(ph); out = []
    for _ in range(50 * n):
        t = rng.uniform(lpl, lph); t -= t.mean()
        if np.all(t >= lpl - 1e-15) and np.all(t <= lph + 1e-15):
            N = np.eye(5); s = rng.uniform(sl, sh)
            for k, (i, j) in enumerate(AX): N[i, j] = s[k]
            out.append(N.T @ np.diag(np.exp(t)) @ N)
            if len(out) >= n: break
    return out
def systole_test(forest, pl, ph, sl, sh):
    """rigorous: returns 'systole_iv:sideS' if some vector is short on the whole sub-box, else None."""
    G0 = iv3.gram_float(pl, ph, sl, sh)
    Qs = QSYS[forest]; ib = None
    for s in (0, 1):
        try: V = short_vectors(G0[s], 1.8)
        except np.linalg.LinAlgError: continue
        V = sorted(V, key=lambda v: float(np.array(v) @ G0[s] @ np.array(v)))[:12]
        for v in V:
            if ib is None: ib = interval_box(pl, ph, sl, sh)
            if arb(q_upper(ib, v, s)) < Qs: return 'systole_iv:side%d' % s
    return None
def geometry_promising(forest, pl, ph, sl, sh, rng, n=24):
    """float heuristic: every sampled det-1 point violates a pivot condition or the least-area range by 0.5%,
    or has a vector shorter than Qs on some side (no margins: routing only)."""
    Qs = float(QSYS[forest].mid())
    pts = rand_points(rng, np.array(pl), np.array(ph), np.array(sl), np.array(sh), n)
    if not pts: return True
    for G in pts:
        p = np.array([1.0] * 5)
        # recover pivots from the LDL of G = N^T diag(p) N (N unit upper triangular): p_i = d_i
        p = np.diag(np.linalg.cholesky(G)) ** 2                # G = (N^T D^1/2)(D^1/2 N): Cholesky diagonal^2 = p
        A = math.sqrt(p[0] * p[1]); e = 1.0
        if p[1] < e * .75 * p[0] or p[2] < e or p[3] < e * .75 * p[2] or p[4] < e * .75 * p[3] or A < e * 151 / 128 or A * e > 327 / 250:
            continue
        ok = False
        for M in (G, np.linalg.inv(G)):
            try:
                if short_vectors(M, Qs): ok = True; break
            except np.linalg.LinAlgError: ok = True; break
        if not ok: return False
    return True
def split(pl, ph, sl, sh):
    wid = [math.log(ph[i] / pl[i]) * 1.5 for i in range(5)] + [sh[k] - sl[k] for k in range(10)]
    j = int(np.argmax(wid))
    if j < 5:
        m = math.sqrt(pl[j] * ph[j]); return (pl, ph[:j] + [m] + ph[j + 1:], sl, sh), (pl[:j] + [m] + pl[j + 1:], ph, sl, sh)
    k = j - 5; m = (sl[k] + sh[k]) / 2
    return (pl, ph, sl, sh[:k] + [m] + sh[k + 1:]), (pl, ph, sl[:k] + [m] + sl[k + 1:], sh)
def check_box(lo, hi, forest, centres, tg, budget=60, cheap_budget=20000, maxdepth=50, seed=0):
    forest = 'W' if forest == 'Wilson' else forest
    rec = dict(subboxes=0, expensive=0, closed={}, top={}, fail=None, energy_slack_min=None)
    stats = dict(arb_boxes=0)
    rng = np.random.default_rng(seed)
    pl, ph, sl, sh = list(lo[:5]), list(hi[:5]), list(lo[5:]), list(hi[5:])
    ch = iv3.Charges(iv3.gram_float(pl, ph, sl, sh))
    stack = [(pl, ph, sl, sh, {0, 1}, 0)]
    def bump(k): rec['closed'][k] = rec['closed'].get(k, 0) + 1
    while stack:
        pl, ph, sl, sh, need, depth = stack.pop()
        rec['subboxes'] += 1
        c_ = iv3.contract(pl, ph)
        if c_ is None: bump('domain:contraction_empty'); continue
        pl, ph = c_
        k = systole_test(forest, pl, ph, sl, sh)
        if k: bump(k); continue
        left = need
        if depth == 0 or depth >= 45 or not geometry_promising(forest, pl, ph, sl, sh, rng):
            rec['expensive'] += 1
            kind, left, info = iv3.check_sub(forest, ch, centres, tg, pl, ph, sl, sh, need, stats, top=(depth == 0))
            if depth == 0: rec['top'] = dict(kind=kind, **info)
            if kind: bump(kind); continue
            for o in need - left:
                key = 'energy' if ('energy_o%d' % o) in info else 'mixture'
                bump(key + ':o%d' % o)
                if key == 'energy':
                    x = info['energy_o%d' % o]
                    rec['energy_slack_min'] = x if rec['energy_slack_min'] is None else min(rec['energy_slack_min'], x)
            if not left: continue
        else:
            info = {'note': 'geometry-first split'}
        if depth >= maxdepth or rec['expensive'] >= budget or rec['subboxes'] >= cheap_budget:
            rec['fail'] = dict(depth=depth, pl=pl, ph=ph, sl=sl, sh=sh, need=sorted(left), info=info)
            rec['status'] = 'INCONCLUSIVE'; rec.update(stats); return rec
        A, B = split(pl, ph, sl, sh)
        stack.append((*A, set(left), depth + 1)); stack.append((*B, set(left), depth + 1))
    rec['status'] = 'PASS'; rec.update(stats); return rec
