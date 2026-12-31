"""How often would the check of a retrained reference seed (task.md section 12, point 2, with its second try) refuse an honest claim? Gaussian scatter of eps between the seeds, one network per seed.
The task pools the scatter of both groups. The seeds of this method scatter less than those of TFlaT, so the pooled value is too small for TFlaT, and more so with few reference seeds.

  python verification_sim.py [--submission 6] [--reference 3 7] [--scatter-submission 0.0005] [--scatter-reference 0.001 0.003] [--n 400000]"""
import argparse
import numpy as np
from scipy.stats import t as student

def refused(ns, nr, ss, sr, n=400000):
    """Shares of honest claims refused in the first try and in both tries: ns and nr seeds, relative scatter ss and sr."""
    rng = np.random.default_rng(1); S, R, new = 1 + ss * rng.normal(size=(n, ns)), 1 + sr * rng.normal(size=(n, nr)), 1 + sr * rng.normal(size=(n, 2)); e = R.mean(1); nu = nr + ns - 2
    s = np.sqrt((((R / e[:, None] - 1) ** 2).sum(1) + ((S / S.mean(1, keepdims=True) - 1) ** 2).sum(1)) / nu); q = student.ppf(.975, nu)
    first = abs(new[:, 0] - e) > e * np.minimum(.03, q * s * np.sqrt(1 + 1 / nr)); second = abs(new.mean(1) - e) > e * np.minimum(.03, q * s * np.sqrt(.5 + 1 / nr))
    return float(first.mean()), float((first & second).mean())

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--submission', type=int, default=6); ap.add_argument('--reference', type=int, nargs='+', default=[3, 7]); ap.add_argument('--scatter-submission', type=float, default=.0005)
    ap.add_argument('--scatter-reference', type=float, nargs='+', default=[.001, .003]); ap.add_argument('--n', type=int, default=400000); a = ap.parse_args()
    for sr in a.scatter_reference:
        for nr in a.reference:
            x, y = refused(a.submission, nr, a.scatter_submission, sr, a.n)
            print(f'scatter: submission {100 * a.scatter_submission:.2f}%, reference {100 * sr:.2f}%; {a.submission} + {nr} seeds: refused in the first try {100 * x:.1f}%, in both {100 * y:.1f}%')
