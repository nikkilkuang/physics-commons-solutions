"""deep descents in the semi-ghost landscape (semi.py) of the designs of a pool; new minima are collected and grouped.
CUDA_VISIBLE_DEVICES=g python semi_deep.py POOL.npz OUT.npz PMAX KNOWN.npz[,KNOWN.npz]
Ages 100, 200, 300, 400, 600, 800: a design that is above the largest value allowed at this age, or that has arrived in a known minimum (descriptor distance below 0.04 and value within 0.01; until 11:30 UTC on 1 Jan: distance 0.1, value not more than 0.01 lower), or that gains less than 5e-4 in 100 iterations, leaves
the batch.  OUT.npz: x, phi, viol, src of all; why (0 cut, 1 known, 2 converged above PMAX, 3 new minimum below PMAX); fam: group number of the new minima (distance below 0.05), -1 for the others; tr: phi every 50 iterations.  TOP=a,b,...: other cuts at the six ages.  KNOWN: x, phi (viol)"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, semi, gen
B = 128; AGES = [100, 200, 300, 400, 600, 800]; TOP = [float(v) for v in os.environ.get('TOP', '-19.5,-20.7,-21.2,-21.5,-21.8,-22.0').split(',')]

if __name__ == '__main__':
    pool, out, pmax = sys.argv[1], sys.argv[2], float(sys.argv[3]); z = np.load(pool); X0, src = z['x'], z['src']; n = len(X0); KX, KP = [], []
    for f in sys.argv[4].split(','):
        q = np.load(f); ok = (q['phi'] < -21.0) & (q['viol'] < 3e-3) & (np.isin(q['why'], (2, 3)) if 'why' in q.files else True); KX.append(q['x'][ok]); KP.append(q['phi'][ok])
    KP = np.concatenate(KP); KD = gen.desc(np.concatenate(KX)); D = semi.Semi(); jnp, jax = semi.jnp, semi.jax; CC = D.lim['cc']; O = semi.masks(X0); X = X0.copy(); phi = np.full(n, 99.0); vio = np.full(n, 9.0); why = np.full(n, 0); its = np.zeros(n, int); TR = np.full((n, 16), 99.0, np.float32); t = time.time(); slot = np.full(B, -1); nx = 0; S = None; last = {}
    put = jax.jit(lambda S, m, N: jax.tree.map(lambda a, b: jnp.where(m.reshape((-1,) + (1,) * (a.ndim - 1)), b, a), S, N)); tp = ts = time.time()
    while nx < n or (slot >= 0).any():
        fr = np.where(slot < 0)[0][:n - nx]
        if len(fr):
            r = np.zeros(B, int); m = np.zeros(B, bool); r[fr] = np.arange(nx, nx + len(fr)); m[fr] = True; slot[fr] = r[fr]; nx += len(fr); N = D.init(X0[r], O[r], np.full(B, CC), np.zeros(B)); S = N if S is None else put(S, jnp.asarray(m), N)
        S, H = D.run(S, 50); p, v, x = np.asarray(H['phi'][-1]), np.asarray(H['viol'][-1]), np.asarray(S['x'])
        for b in np.where(slot >= 0)[0]:
            i = slot[b]; its[i] += 50; X[i], phi[i], vio[i] = x[b], p[b] if np.isfinite(p[b]) else 99.0, v[b]; TR[i, its[i] // 50 - 1] = phi[i]
            if its[i] % 100: continue
            g = last.get(i, 99.0) - phi[i]; last[i] = phi[i]; end = its[i] >= 800 or (its[i] >= 200 and 0 <= g < 5e-4 and vio[i] < 3e-3); w = None
            if its[i] in AGES and phi[i] > TOP[AGES.index(its[i])]: w = 0
            elif phi[i] < -21.0 and vio[i] < 1e-2 and len(KP):
                e = gen.ddist(gen.desc(x[b][None])[0], KD); k = np.where((e < 0.04) & (np.abs(KP - phi[i]) < 0.01))[0]
                if len(k): w = 1
            if w is None and end: w = 3 if phi[i] < pmax and vio[i] < 3e-3 else 2
            if w is not None: why[i] = w; slot[b] = -1
        if time.time() - ts > 120: ts = time.time(); np.savez(out + '.part.npz', x=X, phi=phi, viol=vio, why=np.where((its > 0) & ~np.isin(np.arange(n), slot), why, -1), its=its, src=src, tr=TR)          # state so far (why -1: not finished)
        if time.time() - tp > 30: tp = time.time(); print('%.0f s: %d of %d started, %d cut, %d known, %d above, %d new, best new %s' % (time.time() - t, nx, n, *[((why == w) & (its > 0) & ~np.isin(np.arange(n), slot)).sum() for w in range(4)], np.round(np.sort(phi[why == 3])[:3], 3)), flush=True)
    fam = np.full(n, -1); k = [i for i in np.argsort(phi) if why[i] == 3]; R = []
    for i in k:
        d = gen.desc(X[i][None])[0]; m = [j for j, a in enumerate(R) if gen.ddist(d, a[None]).min() < 0.05]; fam[i] = m[0] if m else len(R)
        if not m: R.append(d)
    np.savez(out, x=X, phi=phi, viol=vio, why=why, its=its, fam=fam, src=src, tr=TR); print('SEMI %s: %d descents: %d cut, %d known, %d converged above %.3f (best %.3f), %d new minima in %d groups %s; %.2f Mit, %.0f s' % (out, n, (why == 0).sum(), (why == 1).sum(), (why == 2).sum(), pmax, phi[why == 2].min() if (why == 2).any() else 0, len(k), len(R), [round(float(phi[fam == j].min()), 3) for j in range(len(R))], its.sum() / 1e6, time.time() - t), flush=True)
