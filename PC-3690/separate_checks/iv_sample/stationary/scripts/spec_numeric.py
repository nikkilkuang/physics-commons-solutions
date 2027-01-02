"""Numeric (non-rigorous) minimum of h - d on each band, to size the rigorous check."""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import OUT, load, records, spectral_terms  # noqa: E402
from fractions import Fraction as Q


def h_eval(terms, x):
    """x: (N,5) eigenlogs with zero sum."""
    z = np.exp(x)
    tr = []
    for side in (z - 1, 1 / z - 1):
        for k in range(1, 5):
            tr.append((side ** k).sum(axis=1))
    out = np.zeros(len(x))
    for keys, c in terms:
        v = np.full(len(x), float(c))
        for i in keys:
            v = v * tr[i]
        out += v
    return out


def shape(x):
    return (2 * (np.cosh(x) - 1)).sum(axis=1)


def band_points(u, s):
    """Scale trace-zero unit directions u so that shape equals s (bisection)."""
    lo = np.zeros(len(u)); hi = np.full(len(u), 3.0)
    for _ in range(60):
        mid = (lo + hi) / 2
        big = shape(mid[:, None] * u) > s
        hi = np.where(big, mid, hi); lo = np.where(big, lo, mid)
    return ((lo + hi) / 2)[:, None] * u


def main():
    rng = np.random.default_rng(7)
    B = np.eye(5) - 1 / 5
    res = []
    for obj, rev, lo, hi, k in records():
        z, C, M, R, S = load(k)
        terms = spectral_terms(z)
        d = float(Q(C['spectral_lower']))
        best = (np.inf, None)
        for rep in range(4):
            u = rng.normal(size=(50000, 5)) @ B
            u /= np.linalg.norm(u, axis=1)[:, None]
            for s in np.linspace(float(lo), float(hi), 17):
                x = band_points(u, s)
                v = h_eval(terms, x) - d
                i = int(np.argmin(v))
                if v[i] < best[0]:
                    best = (float(v[i]), x[i].copy(), float(s))
        # local refinement: random perturbations projected back to the band
        val, x, s = best
        step = 0.02
        for it in range(3000):
            cand = x[None, :] + step * (rng.normal(size=(64, 5)) @ B)
            sh = shape(cand)
            ok = (sh >= float(lo)) & (sh <= float(hi))
            if ok.any():
                v = h_eval(terms, cand[ok]) - d
                i = int(np.argmin(v))
                if v[i] < val:
                    val, x = float(v[i]), cand[ok][i]
                    continue
            step *= 0.97
            if step < 1e-7:
                break
        sx = float(shape(x[None])[0])
        res.append(dict(key=k, objective=obj, orientation=rev, band=[lo, hi], d=str(Q(C['spectral_lower'])),
                        min_h_minus_d=val, at_shape=sx, at_x=sorted(x.tolist())))
        print(f'{obj:6s} {rev} [{lo},{hi}] min(h-d)~{val:.6e} at s={sx:.5f} x={np.round(np.sort(x),4)}', flush=True)
    (OUT / 'spec_numeric.json').write_text(json.dumps(res, indent=1) + '\n')


if __name__ == '__main__':
    main()
