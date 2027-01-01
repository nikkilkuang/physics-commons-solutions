"""Full derivative of the bound B_l with respect to all bins of the weight.
Explicit part: fixed messages (blib.bounds).  Implicit part (dependence of P_l on f), from the tree: an edge at depth k+1 below the root, k = 1..l, enters B_l only through
    log sum_a U(a) H(a-b) ,   U = posterior at the k-th vertex v_k below the root given everything except the branch at b ,  H from P_{l-k} ,
once with the message at the root drawn from P_l and once, with the opposite sign, from P_{l+1} (all other terms cancel; the terms from the dependence of the posteriors on f vanish by Bayes symmetry). Hence
    p dB_l/df(b) = alpha { G[P_l,P_l](b) - 2 G[P_{l+1},P_l](b) + 2 sum_k (2 alpha)^k E[log sum_a U_k(a) H(a-b) - log sum_a U'_k(a) H(a-b)] } + const .
(2 alpha)^k E[...] is the k-th linear response of the population to the change P_{l+1} -> P_l. It is computed with two coupled populations X, X' (same trees, leaves one generation deeper in X'): v_k receives Poisson(2 alpha) messages from P_{l-k}, each
replaced with probability eps by one from X_{k-1} or X'_{k-1}; the difference is divided by eps^k. Exact for eps -> 0. The responses are computed for eps and eps/2 and extrapolated to eps = 0 (function combine).
usage (test against finite differences): fullgrad.py p alpha l U nseeds nproc eps rough3.jsonl in.jsonl [in.jsonl ...]"""
import os, sys, json, time, ctypes, numpy as np
from blib import *
from pdlib import aligned, _lib, _fp, _dp, Pop, poisson_cdf
_x = ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)), "libblx.so"))
_x.blx_step.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_double, ctypes.c_void_p, ctypes.c_long, ctypes.c_int, ctypes.c_int, ctypes.c_int, _fp, _dp, _dp, ctypes.c_int, ctypes.c_uint64, ctypes.c_uint64, ctypes.c_int, _dp, _dp]; _x.blx_step.restype = ctypes.c_long
def fullgrad(f, alpha, l, U, seed, eps=.5, ngp=1, W=None):
    """returns dict(B, err, ex, im1, im2): B_l, its error, explicit part and lists of the implicit parts for k = 1..l at eps and at eps/2; all p dB/df, up to a constant"""
    if W is None: W = 256 if alpha > 45 or U >= 65536 else 128
    f = f/f.mean(); p = len(f); b = bounds(f, alpha, l, U, seed, W=W)[l]; P = Pop(f, U=2*W, seed=1, W=W); W = P.W; U = U//W*W; Ls = P.Ls; dc = poisson_cdf(2*alpha); assert 1-dc[min(W-3, 400)] < 1e-3; new = lambda: aligned(U*Ls); qs = []
    def step(H, X, e, out, sd, t, ng=0):
        G = np.zeros(p); st = np.zeros(24); n = _x.blx_step(H.ctypes.data, None if X is None else X.ctypes.data, e, None if out is None else out.ctypes.data, U, W, p, Ls, P.ff, P.fcdf, dc, len(dc)-1, sd, t, ng, G, st); assert n >= 0 and st[7] == 0, (n, st[7]); qs.append(st[3]/st[4]); return sym(G/n) if n else None
    s1, s2, s3 = seed*3+1000003, seed*3+2000003, seed*3+3000003; H0 = new(); _lib.pd_fill(H0.ctypes.data, U, p, Ls, P.ff); base = [H0]
    for m in range(l-1): base.append(new()); step(base[m], None, 0., base[m+1], s1, m)            # P_0 ... P_{l-1}
    X, Y, T1 = new(), new(), new(); step(H0, None, 0., Y, s2, 0); A = H0
    for m in range(1, l+1):                                                                       # X = P_l, Y = P_{l+1} on the same trees
        if A is H0: step(H0, None, 0., X, s2, m); A = X
        else: step(X, None, 0., T1, s2, m); X, T1 = T1, X; A = X
        step(Y, None, 0., T1, s2, m); Y, T1 = T1, Y
    def spine(X, Y, eps, T1, T2):          # the l linear responses; X and Y are not changed (T1, T2, T3, T4: work space)
        im = []; T3 = T4 = None
        for k in range(1, l+1):
            o = k < l; G1 = step(base[l-k], X, eps, T1 if o else None, s3, k, ngp); G2 = step(base[l-k], Y, eps, T2 if o else None, s3, k, ngp); im.append(2*alpha*(G1-G2)/eps**k)
            if o:
                if T3 is None: T3, T4 = new(), new()
                X, Y, T1, T2, T3, T4 = T1, T2, T3, T4, T1, T2
        return im
    T2 = new(); im1 = spine(X, Y, eps, T1, T2); im2 = spine(X, Y, eps/2, T1, T2)
    return dict(B=b['B'], err=b['err'], ex=b['g'], im1=im1, im2=im2, q=qs)
def combine(f, R):
    """explicit part and implicit parts at eps = 0 for a list R of results of fullgrad (one per seed): array (seeds, l+1, p), f-average over the support removed.
    The k-th response grows with eps nearly like exp(c_k eps), because a replaced message carries less information, so that the vertex is less well determined (full_eps_1600.log: c_k = .2, .8, 2.1 for k = 1, 2, 3; p = 1600, alpha = 40). So its amplitude is
    extrapolated geometrically, and the rest linearly: with x, y the responses at eps, eps/2 and r = <x,y>/<x,x> (from the means over the seeds) the value is 2 y - x + (1-r)^2 x. (2 y - x alone gives for k = 3 only half of the value.)"""
    f = f/f.mean(); s = f > 0; c = lambda g: np.where(s, g-np.sum(f*np.where(s, g, 0), -1, keepdims=True)/np.sum(f), 0); E = c(np.array([r['ex'] for r in R])); x, y = c(np.array([r['im1'] for r in R])), c(np.array([r['im2'] for r in R]))
    mx, my = x.mean(0), y.mean(0); q = np.sum(f*mx*my, -1)/np.sum(f*mx*mx, -1); return np.concatenate([E[:, None], 2*y-x+((1-q)**2)[None, :, None]*x], 1)
def logparts(f, G):
    """derivatives with respect to log f of the pair of bins +-a (a = 0..p/2), at fixed mean of f, from an array G (..., p) of p dB/df"""
    p = len(f); h = p//2; m = np.r_[1., 2*np.ones(h-1), 1.]; f = f/f.mean(); return m*f[:h+1]*G[..., :h+1]/p
def job(a): return fullgrad(*a)
if __name__ == "__main__":
    from multiprocessing import Pool
    p, alpha, l, U, ns, nproc, eps, tst = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), float(sys.argv[7]), sys.argv[8]; t0 = time.time()
    T = [r for r in [json.loads(x) for x in open(tst)] if r['p'] == p and r['alpha'] == alpha and 'odd' in r and r['start'].startswith(os.environ.get('LABEL', 'localmax'))]          # measured derivatives (rough3.py) at the weight before the ascent with the full derivative
    R = [json.loads(x) for fn in sys.argv[9:] for x in open(fn)]; R = [r for r in R if r["p"] == p and r.get("qd", 20) == 20 and abs(r["alpha"]-alpha) < 1e-6 and len(r["B"]) > l and (not T or r["start"] == T[0]["start"])]          # the weight at which they were measured
    r0 = max(R, key=lambda r: r["B"][l]); h0 = np.array(r0["f"]); f = np.r_[h0, h0[1:-1][::-1]]
    with Pool(nproc) as pool: V = pool.map(job, [(f, alpha, l, U, 100+s, eps) for s in range(ns)], chunksize=1)
    g = logparts(f, combine(f, V)); m = g.mean(0); e = g.std(0, ddof=1)/ns**.5; tot = g.sum(1); free = np.flatnonzero(h0 > 0); free = free[free > p//20+3]; n = len(free); A, B = tot[::2].mean(0), tot[1::2].mean(0)
    print("p=%d alpha=%g l=%d start %s U=%d x %d eps=%g: B %.4f, t %.0f" % (p, alpha, l, r0["start"], U, ns, eps, np.mean([v['B'] for v in V]), time.time()-t0))
    print("   sum g^2 over the %d free pairs (noise removed): explicit %.2e, " % (n, np.mean(g[::2, 0], 0)[free]@np.mean(g[1::2, 0], 0)[free])+", ".join("implicit k=%d %.2e" % (k, np.mean(g[::2, k], 0)[free]@np.mean(g[1::2, k], 0)[free]) for k in range(1, l+1))+", total %.2e, noise of the mean %.2e" % (A[free]@B[free], np.sum(tot.std(0, ddof=1)[free]**2)/ns), flush=True)
    for a in T:          # two steps s < s2, same directions: remove the term of third order, odd(s) = g.x + s^2 c(x)
        for b in T:
            if a['s'] < b['s'] and a['ndir'] == b['ndir']: w = (b['s']/a['s'])**2; vn = lambda r: np.mean(np.array(r['odd'])**2)-r['g2']; o = (w*np.array(a['odd'])-np.array(b['odd']))/(w-1); T = T+[dict(s=0, ndir=a['ndir'], odd=o, g2=np.mean(o**2)-(w**2*vn(a)+vn(b))/(w-1)**2)]
    for r in T:
        X = np.array([np.random.default_rng(500+i).choice([-1., 1.], n) for i in range(r['ndir'])]); o = np.array(r['odd']); mod = [("explicit", m[0])]+[("explicit + k<=%d" % k, m[:k+1].sum(0)) for k in range(1, l+1)]
        nv = np.mean(o**2)-r['g2']; print("   finite differences s=%g: mean square of the odd part %.2e, noise of it %.2e" % (r['s'], np.mean(o**2), nv))
        for nm, v in mod: q = X@v[free]; print("      %-18s correlation %.3f, slope of measured on predicted %.2f, mean square residual %.2e" % (nm, np.corrcoef(q, o)[0, 1], q@o/(q@q), np.mean((o-q)**2)))
