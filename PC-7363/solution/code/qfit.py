"""Fold from the qrun rows: least-squares parabola alpha(Q), Sigma(Q), e(Q) per (name,p,U) when called from the command line (the tables use cubics: result(v, 3), soltables.py); errors: the larger of the propagated point errors (Monte Carlo) and the delete-one-seed jackknife (>=3 seeds)."""
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import json, sys, numpy as np, collections
def fold(x, a, S, e, deg=2):
    x0 = x.mean(); ca = np.polyfit(x-x0, a, deg); g = np.linspace(x.min(), x.max(), 4001)-x0; i = np.argmin(np.polyval(ca, g)); xd = g[i]
    return np.array([np.polyval(ca, xd), xd+x0, np.polyval(np.polyfit(x-x0, S, deg), xd), np.polyval(np.polyfit(x-x0, e, deg), xd)]), 0 < i < 4000
def foldmany(x, Am, Sm, e, deg):          # fold() for many noisy copies of alpha and Sigma at once (rows of Am, Sm)
    x0 = x.mean(); g = np.linspace(x.min(), x.max(), 4001)-x0; Y = np.vander(g, deg+1)@np.polyfit(x-x0, Am.T, deg); i = Y.argmin(0); xd = g[i]; V = np.vander(xd, deg+1)
    return np.stack([Y[i, np.arange(len(i))], xd+x0, (V*np.polyfit(x-x0, Sm.T, deg).T).sum(1), V@np.polyfit(x-x0, e, deg)], 1)
def load(fn):
    g = collections.defaultdict(list)
    for l in open(fn):
        r = json.loads(l)
        if 'name' in r and (r.get('alpha_err') or 0) < .5: g[(r['name'], r['spec'], r['p'], r['U'])].append(r)      # larger: the control lost the unstable branch (2 points of ang30.jsonl)
    return g
def near(v, deg=3, half=.075):
    """only the points within `half` of the minimizing overlap (used where the scan covers a wide range of overlaps)"""
    q = result(v, deg)[0][1]; w = [r for r in v if abs(r['q']-q) <= half]; return w if len({r['Q'] for r in w}) >= 4 else v
def result(v, deg=2):
    A = np.array([[r['q'], r['alpha'], r['Sigma'], r['e'], r['alpha_err'], r['Sigma_err'], r['seed']] for r in v]); m, ok = fold(*A[:, :4].T, deg); seeds = np.unique(A[:, 6]); rng = np.random.default_rng(0)
    # scatter of the points around the fit, or their block errors, whichever is larger, propagated by Monte Carlo; with >=3 seeds also the delete-one-seed jackknife; the larger error is returned
    c = np.polyfit(A[:, 0]-m[1], A[:, 1], deg); cs = np.polyfit(A[:, 0]-m[1], A[:, 2], deg); dof = max(len(A)-deg-1, 1); sa = np.maximum(A[:, 4], np.sqrt(np.sum((A[:, 1]-np.polyval(c, A[:, 0]-m[1]))**2)/dof) if len(A) > deg+2 else 0); sS = np.maximum(A[:, 5], np.sqrt(np.sum((A[:, 2]-np.polyval(cs, A[:, 0]-m[1]))**2)/dof) if len(A) > deg+2 else 0)
    N = rng.normal(size=(300, 2, len(A))); B = foldmany(A[:, 0], A[:, 1]+sa*N[:, 0], A[:, 2]+sS*N[:, 1], A[:, 3], deg); er = B.std(0)
    if len(seeds) >= 3: J = np.array([fold(*A[A[:, 6] != s][:, :4].T, deg)[0] for s in seeds]); n = len(seeds); er = np.maximum(er, np.sqrt((n-1)/n*((J-J.mean(0))**2).sum(0)))
    return m, er, ok, len(seeds), len(A)
if __name__ == "__main__":
    g = load(sys.argv[1])
    for k in sorted(g, key=lambda k: (k[0], k[2], k[3])):
        if len({r['Q'] for r in g[k]}) < 4: print("%-7s %-7s p=%d U=%d: only %d overlap value(s), no fold fit (at least 4 needed; the tables use 6 overlaps and a cubic)" % (*k, len({r['Q'] for r in g[k]}))); continue
        m, er, ok, ns, n = result(g[k]); v = g[k]
        print("%-7s %-7s p=%d U=%d seeds=%d pts=%d alpha_d=%.4f(%.4f) Q_d=%.4f(%.4f) Sigma_d=%.5f(%.5f) e_d=%.5f KS=%.1f int=%s fail=%.1g t=%d" % (*k, ns, n, m[0], er[0], m[1], er[1], m[2], er[2], m[3], v[0]['KS'], ok, sum(r['fail'] for r in v), max(r['t'] for r in v)))
