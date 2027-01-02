"""Part B: separate rigorous check of the spectral inequality  h(X) >= d  on a band.

Claim checked, for every positive definite det-one X with eigenvalues z_1..z_5 and
s0 <= s(X) = sum (z_i-1)^2/z_i <= s1:
      h(z) - d >= 0,
where h = sum_c c * prod tr(T^a) tr(U^b),  T = X - I, U = X^{-1} - I  (record 'spectral',
coefficients taken as Fraction(str(float)) exactly as the run's verifier does) and d is the
record's spectral lower bound.

Method (reviewer implementation):
  * h and s are symmetric, so it suffices to treat sorted z_1<=...<=z_5 with z_5 = 1/(z_1 z_2 z_3 z_4).
  * G = (z1 z2 z3 z4)^4 * (h - d + beta (s-s0)(s-s1)), beta >= 0, is an exact rational polynomial
    of degree <= 8 per variable in (z1..z4).  On band points the barrier term is <= 0, so G >= 0
    there implies h >= d.
  * Enclosing box for sorted logs: from sum x_i^2 <= s <= s1, sum x_i = 0 and the ordering,
    -sqrt(s1 (5-i)/(5i)) <= x_i <= sqrt(s1 (i-1)/(5 (6-i))); rounded outward to 2^-12.
  * Exact rational tensor Bernstein coefficients on the box, rounded DOWN to float64.
  * Branch and bound: de Casteljau halving with every average rounded DOWN (nextafter),
    so the stored numbers stay lower bounds of the true Bernstein coefficients of every sub-box.
    A box closes if min coefficient >= 0, or if it provably contains no sorted band point
    (ordering infeasible, or a rigorous outward s-enclosure misses [s0,s1]).
"""
import json
import sys
import time
from fractions import Fraction as Q
from math import comb
from pathlib import Path

import numpy as np
from flint import arb, ctx

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import OUT, load, records, spectral_terms  # noqa: E402

ctx.prec = 200
DN = -np.inf
UP = np.inf


def A(q):
    q = Q(q)
    return arb(q.numerator) / arb(q.denominator)


# ---------------- exact polynomial construction ----------------
def lmul(P, R):
    out = {}
    for a, c in P.items():
        for b, d in R.items():
            k = (a[0] + b[0], a[1] + b[1], a[2] + b[2], a[3] + b[3])
            out[k] = out.get(k, 0) + c * d
    return {k: v for k, v in out.items() if v}


def ladd(P, R, c=1):
    out = dict(P)
    for k, v in R.items():
        out[k] = out.get(k, 0) + c * v
    return {k: v for k, v in out.items() if v}


ONE = {(0, 0, 0, 0): Q(1)}


def zvar(i, sign):
    """z_i^sign for i<4 ;  z_5^sign = (z1 z2 z3 z4)^(-sign)."""
    if i < 4:
        e = [0, 0, 0, 0]; e[i] = sign
    else:
        e = [-sign] * 4
    return {tuple(e): Q(1)}


def lpow(P, k):
    out = ONE
    for _ in range(k):
        out = lmul(out, P)
    return out


def power_traces():
    tr = []
    for sign in (1, -1):              # T = X - I uses z ; U = X^-1 - I uses 1/z
        for k in range(1, 5):
            t = {}
            for i in range(5):
                t = ladd(t, lpow(ladd(zvar(i, sign), ONE, -1), k))
            tr.append(t)
    return tr


TR = power_traces()


def polynomial(terms, d, beta, s0, s1):
    total = {(0, 0, 0, 0): -d}
    cache = {}
    for keys, c in terms:
        keys = tuple(sorted(keys))
        if keys not in cache:
            P = ONE
            for i in keys:
                P = lmul(P, TR[i])
            cache[keys] = P
        total = ladd(total, cache[keys], c)
    s = ladd(TR[0], TR[4])
    bar = lmul(ladd(s, ONE, -s0), ladd(s, ONE, -s1))
    total = ladd(total, bar, beta)
    # multiply by (z1 z2 z3 z4)^4 -> ordinary polynomial of degree <= 8 per variable
    arr = np.empty((9, 9, 9, 9), dtype=object); arr.fill(Q(0))
    for k, v in total.items():
        e = tuple(x + 4 for x in k)
        assert all(0 <= x <= 8 for x in e), k
        arr[e] = Q(v)
    return arr


def to_bernstein(arr, lo, hi):
    """Exact tensor Bernstein coefficients of sum arr[e] prod z_i^e_i on prod [lo_i, hi_i]."""
    n = 8
    for ax in range(4):
        l, w = lo[ax], hi[ax] - lo[ax]
        # z = l + w t :  z^j = sum_k C(j,k) l^(j-k) w^k t^k ; then t^k -> Bernstein: C(a,k)/C(n,k)
        M = [[Q(0)] * (n + 1) for _ in range(n + 1)]   # M[a][j] : Bernstein index a from power j
        for j in range(n + 1):
            for k in range(j + 1):
                ck = comb(j, k) * l ** (j - k) * w ** k
                for a in range(k, n + 1):
                    M[a][j] += ck * Q(comb(a, k), comb(n, k))
        M = np.array(M, dtype=object)
        arr = np.moveaxis(np.tensordot(M, np.moveaxis(arr, ax, 0), axes=(1, 0)), 0, ax)
    return arr


def down_float(q):
    f = float(q)
    if Q(f) > q:
        f = float(np.nextafter(f, DN))
    assert Q(f) <= q
    return f


# ---------------- rigorous helpers in float with outward rounding ----------------
def f_range(a, b):
    """Outward enclosure of (z-1)^2/z = z + 1/z - 2 over [a,b], 0 < a <= b."""
    def val(z, up):
        if up:
            return np.nextafter(np.nextafter(z + np.nextafter(1.0 / z, UP), UP) - 2.0, UP)
        return np.nextafter(np.nextafter(z + np.nextafter(1.0 / z, DN), DN) - 2.0, DN)
    hi = max(val(a, True), val(b, True))
    if a <= 1.0 <= b:
        lo = 0.0
    elif b < 1.0:
        lo = max(0.0, val(b, False))
    else:
        lo = max(0.0, val(a, False))
    return lo, hi


def shape_bounds(a, b):
    """Enclosure of s over sorted points of the box (None if no sorted point)."""
    pl = 1.0; ph = 1.0
    for i in range(4):
        pl = np.nextafter(pl * a[i], DN); ph = np.nextafter(ph * b[i], UP)
    lb = list(a) + [np.nextafter(1.0 / ph, DN)]
    ub = list(b) + [np.nextafter(1.0 / pl, UP)]
    for i in range(1, 5):
        lb[i] = max(lb[i], lb[i - 1])
    for i in range(3, -1, -1):
        ub[i] = min(ub[i], ub[i + 1])
    if any(lb[i] > ub[i] for i in range(5)):
        return None
    lo = 0.0; hi = 0.0
    for i in range(5):
        l, h = f_range(lb[i], ub[i])
        lo = np.nextafter(lo + l, DN); hi = np.nextafter(hi + h, UP)
    return lo, hi


def halve(V, ax):
    """Lower-rounded de Casteljau split at t=1/2 along axis ax."""
    W = np.moveaxis(V, ax, -1).copy()
    L = np.empty_like(W); R = np.empty_like(W)
    for k in range(9):
        L[..., k] = W[..., 0]
        R[..., 8 - k] = W[..., 8 - k]
        if k < 8:
            s = np.nextafter(W[..., :8 - k] + W[..., 1:9 - k], DN)
            W[..., :8 - k] = np.nextafter(0.5 * s, DN)
    return np.moveaxis(L, -1, ax), np.moveaxis(R, -1, ax)


def cover(V0, lo, hi, s0f, s1f, cap):
    stack = [(V0, np.array(lo, float), np.array(hi, float), 0)]
    nodes = pos = ext = bad = 0; depth = 0; mins = np.inf
    while stack:
        V, a, b, k = stack.pop()
        nodes += 1; depth = max(depth, k)
        sb = shape_bounds(a, b)
        if sb is None or sb[0] > s1f or sb[1] < s0f:
            ext += 1; continue
        m = float(V.min())
        if m >= 0:
            pos += 1; mins = min(mins, m); continue
        if nodes >= cap or k >= 60:
            bad += 1; continue
        j = int(np.argmax((b - a) / (b + a)))
        mid = (a[j] + b[j]) * 0.5
        assert Q(float(a[j])) + Q(float(b[j])) == 2 * Q(float(mid)) and a[j] < mid < b[j]
        Lv, Rv = halve(V, j)
        b2 = b.copy(); b2[j] = mid
        a2 = a.copy(); a2[j] = mid
        stack.append((Rv, a2, b, k + 1))
        stack.append((Lv, a, b2, k + 1))
    return dict(nodes=nodes, positive=pos, exterior=ext, open=bad, depth=depth, min_closed_coeff=mins)


def root_box(s1, den=4096):
    lo, hi = [], []
    S = A(s1)
    for i in range(1, 5):
        l = (-(S * (5 - i) / (5 * i)).sqrt()).exp()
        h = ((S * (i - 1) / (5 * (6 - i))).sqrt()).exp()
        lo.append(Q(int((l * den).lower().floor().unique_fmpz()), den))
        hi.append(Q(int((h * den).upper().ceil().unique_fmpz()), den))
    return lo, hi


def check(k, beta=None, cap=3_000_000, d_override=None):
    z, C, M, R, S = load(k)
    terms = spectral_terms(z)
    s0, s1 = (Q(str(v)) for v in z['shape'])
    spec = [t for t in S if not t['open'] and Q(t['lower']) == Q(C['spectral_lower'])][0]
    d = Q(spec['lower']) if d_override is None else d_override
    if beta is None:
        beta = Q(spec['barrier'])
    assert beta >= 0
    t0 = time.perf_counter()
    P = polynomial(terms, d, beta, s0, s1)
    lo, hi = root_box(s1)
    B = to_bernstein(P, lo, hi)
    V = np.vectorize(down_float, otypes=[float])(B)
    t1 = time.perf_counter()
    r = cover(V, [float(x) for x in lo], [float(x) for x in hi],
              float(np.nextafter(float(s0), DN)), float(np.nextafter(float(s1), UP)), cap)
    r.update(key=k, d=str(d), beta=str(beta), root=[[str(x) for x in lo], [str(x) for x in hi]],
             setup_seconds=t1 - t0, seconds=time.perf_counter() - t1, record_nodes=spec['nodes'])
    return r


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('--keys', nargs='*')
    ap.add_argument('--index', type=int, nargs='*')
    ap.add_argument('--cap', type=int, default=3_000_000)
    ap.add_argument('--tag', default='spec')
    a = ap.parse_args()
    allrec = list(records())
    sel = [r[4] for r in allrec]
    if a.index:
        sel = [sel[i] for i in a.index]
    if a.keys:
        sel = a.keys
    out = []
    for k in sel:
        r = check(k, cap=a.cap)
        out.append(r)
        print(json.dumps(r), flush=True)
        (OUT / f'{a.tag}.json').write_text(json.dumps(out, indent=1) + '\n')
