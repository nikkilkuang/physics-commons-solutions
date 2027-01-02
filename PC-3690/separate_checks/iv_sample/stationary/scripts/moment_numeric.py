"""Numeric sanity of the orbit-moment size bounds (lemma used for the moment loss),
plus Arb arithmetic for the inner ball and the distance consequence."""
import json
import sys
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from flint import arb, ctx

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import BANDS, OUT  # noqa: E402
from chain import COORD, KEYS, PERMS, moment_bounds  # noqa: E402

ctx.prec = 200


def entries(X):
    T = X - np.eye(5); U = np.linalg.inv(X) - np.eye(5)
    return np.array([T[a, b] for a, b in COORD] + [U[a, b] for a, b in COORD])


def orbit_means(c):
    P = np.array(PERMS)             # (120,30)
    cp = c[P]                       # (120,30) permuted coordinates
    out = []
    for key in KEYS:
        if not key:
            out.append(1.0); continue
        out.append(float(np.prod(cp[:, list(key)], axis=1).mean()))
    return np.array(out)


def sample_X(rng, s):
    while True:
        Qm, _ = np.linalg.qr(rng.normal(size=(5, 5)))
        x = rng.normal(size=5) * rng.uniform(0.2, 3, size=5); x -= x.mean()
        if rng.random() < 0.3:   # extreme two-value directions
            k = rng.integers(1, 5); x = np.array([-(5 - k)] * k + [k] * (5 - k), float); x -= x.mean()
        x /= np.linalg.norm(x)
        lo, hi = 0.0, 3.0
        for _ in range(80):
            t = (lo + hi) / 2
            if (2 * (np.cosh(t * x) - 1)).sum() > s: hi = t
            else: lo = t
        x = lo * x
        return Qm @ np.diag(np.exp(x)) @ Qm.T


def main():
    rng = np.random.default_rng(11)
    res = {}
    worst = []
    for lo, hi in BANDS:
        b = np.array([float(v.upper()) for v in moment_bounds(Q(hi))])
        ratio = 0.0; lin_ok = True
        for it in range(400):
            s = rng.uniform(float(lo), float(hi)) if it % 4 else float(hi)
            X = sample_X(rng, s)
            m = orbit_means(entries(X))
            ratio = max(ratio, float(np.max(np.abs(m[1:]) / b[1:])))
            lin = [i for i, k in enumerate(KEYS) if len(k) == 1]
            lin_ok &= bool(all(-1e-14 <= m[i] <= float(hi) / 5 + 1e-14 for i in lin))
        res[f'{lo}-{hi}'] = dict(max_ratio_moment_over_bound=ratio, linear_in_0_s1_over_5=lin_ok)
        print(lo, hi, res[f'{lo}-{hi}'], flush=True)
    # inner ball and distance consequence
    s_in = arb(39) / 1000
    res['inner_ball'] = dict(sqrt_039=str(s_in.sqrt()), r51=str(arb(51) / 256),
                             ok=bool(s_in.sqrt() < arb(51) / 256),
                             exact=str(Q(39, 1000) < Q(51, 256) ** 2))
    s = arb(19) / 25
    r = arb(5).sqrt() / 2 * (1 + 2 * s / 5).acosh()
    res['distance'] = dict(r=str(r), claim_gt_0_8510813677153=bool(r > arb('0.8510813677153')),
                           one_plus_2s_over_5=str(1 + 2 * s / 5))
    # termwise check of s <= (5/2)(cosh(2r/sqrt5)-1): 2*sum x^(2k) <= (5/2)(4/5)^k r^(2k)
    worst_ratio = 0.0
    for _ in range(20000):
        x = rng.normal(size=5); x -= x.mean(); x /= np.linalg.norm(x)
        r0 = rng.uniform(0, 2)
        lhs = (2 * (np.cosh(r0 * x) - 1)).sum()
        rhs = 2.5 * (np.cosh(2 * r0 / np.sqrt(5)) - 1)
        worst_ratio = max(worst_ratio, lhs / rhs)
    res['shape_vs_distance_max_ratio_sampled'] = worst_ratio
    print(res['inner_ball'], res['distance'], worst_ratio, flush=True)
    (OUT / 'moment_numeric.json').write_text(json.dumps(res, indent=1) + '\n')


if __name__ == '__main__':
    main()
