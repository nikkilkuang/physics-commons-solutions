"""Largest upper bound B_l(alpha;f) over the whole parameter box of the bounded continuum family (F) (cfam.py) at one density: Sobol design in the box -> cubic surface -> second design around its maximum -> precise evaluation
of the best points. Every evaluation is appended to `out`; the result for a density is the largest value found, including its noise.
usage: famb.py p alpha l U N1 N2 seed workers out        report over all densities, with the bound (6') for every member with alpha_d >= lo: famb.py report out [lo]"""
import sys, os, json, time, itertools, numpy as np, multiprocessing as mp
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
LO, HI = np.array([3.2, -.3, -.6, -.1]), np.array([13., 1.6, .3, .1])
T = [t for k in range(4) for t in itertools.combinations_with_replacement(range(4), k)]          # 35 monomials up to degree 3
F = lambda X: np.stack([np.prod((2*np.atleast_2d(X)-LO-HI)[:, list(t)]/(HI-LO)[list(t)], axis=1) if t else np.ones(len(np.atleast_2d(X))) for t in T], 1)
def job(t):
    from blib import bounds; from cfam import cfam
    psi, p, al, l, U, seed, ns, stage = t; R = np.array([[r['B'] for r in bounds(cfam(psi, p), al, l, U, seed+1000003*s, gs=4)] for s in range(ns)]); e = [r['err'] for r in bounds(cfam(psi, p), al, l, U, seed, gs=4)]
    return dict(p=p, alpha=al, l=l, U=U*ns, seed=seed, stage=stage, psi=[float(v) for v in psi], B=[float(v) for v in R.mean(0)], err=[float(v)/ns**.5 for v in e])
def peak(X, y, w=None):          # maximum of the fitted cubic over the box: dense Sobol set, then a local random search
    from scipy.stats import qmc
    c = np.linalg.lstsq(F(X)*(1 if w is None else w[:, None]), y*(1 if w is None else w), rcond=None)[0]; Z = qmc.scale(qmc.Sobol(4, seed=7).random(16384), LO, HI); v = F(Z)@c; i = np.argsort(-v)[:40]; best = []
    rng = np.random.default_rng(0)
    for z in Z[i[::4]]:
        s = .1; b = F(z)@c
        for _ in range(60): Y = np.clip(z+s*(HI-LO)*rng.normal(size=(64, 4)), LO, HI); u = F(Y)@c; j = int(np.argmax(u)); s, z, b = (s, Y[j], u[j]) if u[j] > b else (s*.8, z, b)
        best.append((float(np.squeeze(b)), z))
    return c, sorted(best, key=lambda t: -t[0])
def report(fn, lo):
    from interval import bound; G = {}; R = [json.loads(l) for l in open(fn)]
    for p in sorted({r['p'] for r in R}):
        g = {}
        for a in sorted({r['alpha'] for r in R if r['p'] == p}):
            S = [r for r in R if r['p'] == p and r['alpha'] == a]; b = max(S, key=lambda r: r['B'][-1] if r['stage'] == 3 else -9); m = max(S, key=lambda r: r['B'][-1]); g[a] = {S[0]['l']: (b['B'][-1], b['err'][-1])}
            print("p=%d alpha=%g: largest B_%d = %.4f(%.4f) at (B,B1,B2,C) = %s; largest single design value %.4f(%.4f); %d weights" % (p, a, b['l'], b['B'][-1], b['err'][-1], np.round(b['psi'], 3).tolist(), m['B'][-1], m['err'][-1], len(S)))
        out, end = bound(g, p, lo, tuple(range(8)))          # with the same allowance as for all weights (.05 for p >= 400)
        if end: print("   p=%d: every member of (F) with alpha_d >= %g has Sigma_d <= %.4f; none has alpha_d >= %g.  chain %s" % (p, lo, max(o[2] for o in out), end, [(o[0], o[1], round(float(o[2]), 3)) for o in out]))
        else: print("   p=%d: range of densities incomplete" % p)
    D = {}; P = sorted({r['p'] for r in R})          # change of B_l from grid to grid, design by design (the first designs are the same at every p and alpha)
    for r in R:
        if r['stage'] == 1: D.setdefault((r['alpha'], tuple(np.round(r['psi'], 6))), {})[r['p']] = r['B'][-1]
    for p, q in zip(P, P[1:]):
        d = [v[q]-v[p] for v in D.values() if p in v and q in v]
        if d: print("B_l of the same design at the same density, p=%d minus p=%d: %.4f to %.4f (%d pairs)" % (q, p, min(d), max(d), len(d)))
if __name__ == "__main__":
    if sys.argv[1] == 'report': report(sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 37.5); sys.exit()
    from scipy.stats import qmc
    p, al, l, U, N1, N2, seed, nw, out = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), int(sys.argv[8]), sys.argv[9]; t0 = time.time()
    def run(L):
        with mp.Pool(nw) as pool, open(out, 'a') as fh:
            R = []
            for r in pool.imap_unordered(job, L): R.append(r); fh.write(json.dumps(r)+"\n"); fh.flush()
        return R
    X = qmc.scale(qmc.Sobol(4, seed=seed).random(N1), LO, HI); R = run([(x, p, al, l, U, seed*100000+i, 1, 1) for i, x in enumerate(X)]); A = np.array([r['psi'] for r in R]); y = np.array([r['B'][l] for r in R]); c, b = peak(A, y); res = y-F(A)@c; H = F(A)@np.linalg.pinv(F(A))
    print("p=%d alpha=%g l=%d stage 1: %d designs, leave-one-out rms %.4f, noise %.4f, fitted maximum %.4f at %s, largest value %.4f t %.0f" % (p, al, l, N1, np.sqrt(np.mean((res/(1-np.diag(H)))**2)), R[0]['err'][l], b[0][0], np.round(b[0][1], 3), y.max(), time.time()-t0), flush=True)
    rng = np.random.default_rng(seed); Y = np.clip(b[0][1]+.18*(HI-LO)*rng.normal(size=(N2, 4)), LO, HI); R += run([(x, p, al, l, U, seed*100000+50000+i, 1, 2) for i, x in enumerate(Y)])
    A = np.array([r['psi'] for r in R]); y = np.array([r['B'][l] for r in R]); w = np.exp(-.5*(((A-b[0][1])/(HI-LO)/.3)**2).sum(1))+.02; c, b = peak(A, y, w)
    print("   stage 2: %d designs, fitted maximum %.4f at %s, largest value %.4f t %.0f" % (len(R), b[0][0], np.round(b[0][1], 3), y.max(), time.time()-t0), flush=True)
    P3 = [b[0][1], b[1][1], b[2][1]]+[A[i] for i in np.argsort(-y)[:3]]; Z = run([(x, p, al, l, U, seed*100000+90000+i, 6, 3) for i, x in enumerate(P3)]); z = max(Z, key=lambda r: r['B'][l])
    print("   stage 3: best of %d precise evaluations %.4f(%.4f) at %s t %.0f" % (len(Z), z['B'][l], z['err'][l], np.round(z['psi'], 3), time.time()-t0), flush=True)
