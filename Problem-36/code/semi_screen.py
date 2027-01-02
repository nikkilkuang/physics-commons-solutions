"""all archived designs in the semi-ghost landscape (limit on between small coils only), exploration engine (evo14.py): 100 iterations on the coarse grid, then the best part 100 more on the fine one.
CUDA_VISIBLE_DEVICES=g python semi_screen.py OUT.npz RHO SHARE POOL.npz[,POOL.npz]
Designs nearer than RHO (descriptor) to a better one of the same pool list are dropped first; SHARE: part that goes on after 100 iterations.  OUT.npz: x, F, its, src, group, x0.  Restart: finished batches are skipped."""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, evo5, evo14, gen, gather, lm_engine3 as le
out, rho, share = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]); X, S, G, O = [], [], [], []
for a, f in enumerate(sys.argv[4].split(',')):
    z = np.load(f, allow_pickle=True); q = np.isfinite(z['x']).all(1); q &= np.abs(z['x'][:, 396:]).max(1) < 4; X.append(z['x'][q]); S.append(z['src'].astype(str)[q]); G.append(z['group'].astype(str)[q]); O.append(np.argsort(np.argsort(z['F'][q])) + 0.1 * a)
X, S, G, O = (np.concatenate(v) for v in (X, S, G, O)); o = np.argsort(O); X, S, G = X[o], S[o], G[o]; t = time.time(); D = np.concatenate([gen.desc(X[i:i + 4000]) for i in range(0, len(X), 4000)]); k = gather.unique(D, rho, gather.PM); print(len(X), 'designs,', len(k), 'different ones (%.0f s)' % (time.time() - t), flush=True); X, S, G = X[k], S[k], G[k]; n = len(X)
F = np.full(n, 99.0); its = np.zeros(n, int); Y = X.copy()
if os.path.exists(out):
    q = np.load(out)
    if len(q['F']) == n: F, its, Y = q['F'].copy(), q['its'].copy(), q['x'].copy()
def save(): np.savez(out + '.tmp.npz', x=Y, F=F, its=its, src=S, group=G); os.replace(out + '.tmp.npz', out)
t = time.time(); ts = time.time()
for stage, (kw, B) in enumerate([(dict(ngk=256, nq=96, nphi=16, nth=36, ng=128), 384), (dict(ngk=512, nq=128, nphi=20, nth=48, ng=192), 256)]):
    E = le.Engine(M0=5.345, K0=5.24, **kw); st = evo14.make_step(E); P = evo5.Pool(E, B); idx = np.arange(n) if stage == 0 else np.argsort(F)[:int(share * n)]; todo = idx[its[idx] < 100 * (stage + 1)]
    for b in range(0, len(todo), B):
        q = todo[b:b + B]; P.clear(); P.load(list(range(len(q))), [(Y[i], dict(gh=1, tr=[]), 100 * stage) for i in q])
        for a in range(10): P.dispatch(st)
        f = np.asarray(P.Fm); x = np.asarray(P.s['x']); F[q] = np.where(np.isfinite(f), f, 1e3)[:len(q)]; Y[q] = np.where(np.isfinite(x), x, 0)[:len(q)]; its[q] = 100 * (stage + 1)
        if time.time() - ts > 120: ts = time.time(); save()
        if (b // B) % 10 == 0: print('stage %d: %d/%d  %.0f s  best %s  quantiles %s' % (stage, b + len(q), len(todo), time.time() - t, np.round(np.sort(F)[:5], 3), np.round(np.quantile(F[its > 0], [0.01, 0.05, 0.2]), 2)), flush=True)
    save()
for g in sorted(set(G), key=lambda g: F[G == g].min()): m = G == g; print('%-24s %6d designs  best %s' % (g, m.sum(), np.round(np.sort(F[m])[:5], 3)))
