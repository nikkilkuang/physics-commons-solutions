"""Second step of the search over the whole box of (F) (solution.md 6.1): designs drawn from the part of the box where a fit predicts a large alpha_d or a large Sigma_d.
usage: boxtop.py out alpha|sigma level N U seed box.jsonl csurf_a.jsonl csurf_s.jsonl [p200]     (p200: family of 5.3 with surf3_a.jsonl, surf_s_all.jsonl)
A point is accepted if the joint surface of degree 3 or 4, or the older surface inside its own region, predicts at least the level (and alpha_KS >= alpha_d). Predictions with alpha_d outside 25 to 40 would be discarded as artefacts of the extrapolation; in the runs of the text there were none. Output as csurf.py."""
import os; os.environ['OPENBLAS_NUM_THREADS'] = '1'
import sys, json, time, multiprocessing as mp, numpy as np
import boxfit as bf
from boxfit import Surf, load, ks
if __name__ == '__main__':
    p200 = sys.argv[-1] == 'p200'
    if p200: bf.setup('p200'); sys.argv.pop(); from surf import job
    else: from csurf import job
    LO, HI = bf.LO, bf.HI
    out, which, level, N, U, seed = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]); new, A, S = (load(f) for f in sys.argv[7:10]); arr = lambda Q: (np.array([r['psi'] for r in Q]), np.array([r['rows'] for r in Q]))
    X, Y = arr(A+S+new); fits = [(Surf(X, Y, d, LO, HI), LO, HI) for d in (3, 4)]; XO, YO = arr(A if which == 'alpha' else S); fits.append((Surf(XO, YO, 3, XO.min(0), XO.max(0)), XO.min(0), XO.max(0)))
    rng = np.random.default_rng(seed); Z = LO+(HI-LO)*rng.random((200000, 4)); ok = np.zeros(len(Z), bool); a0 = np.zeros(len(Z))
    for s, lo, hi in fits:
        a, SS, q = (np.concatenate(v) for v in zip(*[s(z) for z in np.array_split(Z, 40)])); m = np.all((Z >= lo) & (Z <= hi), 1) & ((a if which == 'alpha' else SS) >= level) & (a > 25) & (a < 40); ok |= m; a0 = np.where(m, a, a0); print("share of the box with a predicted value above the level: %.4f" % m.mean())
    print("union %.4f" % ok.mean()); D = []
    for i in np.flatnonzero(ok):
        if ks(Z[i]) >= a0[i]: D.append((Z[i], U, seed*10000+len(D), 200, a0[i]+.5) if p200 else (Z[i], U, seed*10000+len(D), 800, .05, a0[i]+.5, 20))
        if len(D) == N: break
    print("designs", len(D), "range", np.min([d[0] for d in D], 0).round(2), np.max([d[0] for d in D], 0).round(2), flush=True); t0 = time.time()
    with mp.Pool(15) as pool, open(out, 'a') as fh:
        for r in pool.imap_unordered(job, D): fh.write(json.dumps(r)+"\n"); fh.flush()
    print("done", len(D), "in", round(time.time()-t0), "s")
