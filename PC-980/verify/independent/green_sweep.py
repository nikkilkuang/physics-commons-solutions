# Copied from the review agent's scratch (a separate Claude review agent, not the solver); only change: the absolute path of green_test.py on line 8 is replaced by a path relative to this file.
# Sweep of the compact-observer real Green kernel over the hard regimes of (R3).
import importlib.util, json, sys
import numpy as np
from multiprocessing import Pool
from scipy.optimize import brentq

spec = importlib.util.spec_from_file_location('gt', str(__import__('pathlib').Path(__file__).resolve().parent / 'green_test.py'))
gt = importlib.util.module_from_spec(spec); spec.loader.exec_module(gt)


def min_gap(m, alpha, lam):
    d = 2*alpha - m
    ys = np.linspace(-12, 12, 20001)
    k = alpha*np.exp(ys) + 2*alpha + d*np.exp(-ys)
    return np.min(k*k) - lam


def trapping_alpha(s, m, lev):
    # alpha > m/2 where min k^2 = lambda(alpha) (double turning point, ordinary trapping)
    f = lambda a: min_gap(m, a, gt.shifted_lambdas(s, m, a, lev + 1)[lev])
    a_lo, a_hi = m/2 + 1e-9, m/2 + 2.0*max(m, 2)
    if f(a_lo)*f(a_hi) > 0:
        return None
    return brentq(f, a_lo, a_hi, xtol=1e-12)


def run(case):
    s, m, alpha, lev, tag = case
    lam = gt.shifted_lambdas(s, m, alpha, lev + 1)[lev]
    B = max(abs(m), abs(alpha), np.sqrt(abs(lam)), 1.0)
    try:
        Kmax, ws = gt.green_max(s, m, alpha, lam)
    except Exception as e:
        return dict(tag=tag, s=s, m=m, alpha=alpha, lev=lev, err=str(e)[:80])
    return dict(tag=tag, s=s, m=m, alpha=alpha, d=2*alpha - m, lev=lev, lam=round(float(lam), 4), B=round(float(B), 3),
                KB=float('%.5g' % (Kmax*B)), K_over_B=float('%.4g' % (Kmax/B)), Wspread=float('%.1g' % ws))


if __name__ == '__main__':
    ms = json.loads(sys.argv[1])
    cases = []
    for m in ms:
        thr_l = gt.shifted_lambdas(1, m, m/2.0, 30)
        lev0 = int(np.argmin(abs(thr_l - m*m)))   # level with mu^2 closest to zero at synchrony
        levs = sorted(set([0, lev0, lev0 + 2]))
        for s in (1, -1):
            for lev in levs:
                for eps in (1e-2, 1e-5, 1e-9, 1e-13):
                    cases.append((s, m, m/2.0 - eps*m, lev, 'thr-super'))
                    cases.append((s, m, m/2.0 + eps*m, lev, 'thr-nonsuper'))
                for frac in (0.02, 0.25):
                    cases.append((s, m, frac*m, lev, 'mid-super'))
                at = trapping_alpha(s, m, lev)
                if at is not None:
                    cases.append((s, m, at, lev, 'trapping'))
    with Pool(4) as p:
        for res in p.imap(run, cases):
            print(json.dumps(res), flush=True)
