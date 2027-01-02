"""tabu list of the search in the semi-ghost landscape (evo14.py, semi_deep.py).
semi_tabu.py init OUT.npz SEMI.npz[,SEMI.npz]        descriptors and values of all different converged minima (distance above 0.03, below -21)
semi_tabu.py round RUN DEEPDIR R                     after a round: start designs of DEEPDIR/pool.npz that fell into a known minimum or converged to a new one (any value), and the new minima, go on RUN/tabu_ghost.npz with the value of the minimum (a design near them that is better than this value is not refused); designs of the clans within
                                                     R of the list are taken out of RUN/ghost.npz.  Prints a summary"""
import os, sys, json, glob
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS'): os.environ.setdefault(_k, '2')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.environ['JAX_PLATFORMS'] = 'cpu'
import numpy as np, gen
if sys.argv[1] == 'init':
    X, P = [], []
    for f in sys.argv[3].split(','): z = np.load(f); ok = (z['phi'] < -21) & (z['viol'] < 3e-3) & (np.isin(z['why'], (2, 3)) if 'why' in z.files else True); X.append(z['x'][ok]); P.append(z['phi'][ok])
    X, P = np.concatenate(X), np.concatenate(P); D = gen.desc(X); keep = []
    for i in np.argsort(P):
        if not keep or gen.ddist(D[i], D[keep]).min() > 0.03: keep.append(i)
    np.savez(sys.argv[2], D=D[keep], F=P[keep], x=X[keep]); print(len(P), 'minima,', len(keep), 'different ones, below -22.8553:', int((P[keep] < -22.8553).sum()))
else:
    run, d, r = sys.argv[2], sys.argv[3], float(sys.argv[4]); P, S = np.load(d + '/pool.npz'), np.load(d + '/semi.npz'); w = S['why']; t = np.load(run + '/tabu_ghost.npz'); D, F = [t['D']], [t['F']]; idx = np.where(w > 0)[0]
    if len(idx): D.append(gen.desc(P['x'][idx])); F.append(S['phi'][idx])
    new = np.where(w >= 2)[0]
    for f in sorted(sum((glob.glob('/workspace/' + q) for q in os.environ.get('SEMI', 'runs/sm_*/semi.npz').split(',')), [])):              # minima of all rounds of all runs (SEMI=pattern,pattern: others)
        q = np.load(f); j = np.where((q['why'] >= 2) & (q['phi'] < -21.5))[0]
        if len(j): D.append(gen.desc(q['x'][j])); F.append(q['phi'][j])
    D, F = np.concatenate(D), np.concatenate(F); np.savez(run + '/tabu_ghost.npz', D=D, F=F); z = np.load(run + '/ghost.npz'); M = json.loads(str(z['meta'])); X = z['x']; ok = np.zeros(0, bool)
    if len(X):
        E = gen.desc(X); L = np.sort(D[:, :, 0], 1); ok = []
        for e, m in zip(E, M): k = np.where((np.abs(L - np.sort(e[:, 0])).max(1) < r) & (F < m['F'] + 0.02))[0]; ok.append(not (len(k) and gen.ddist(e, D[k]).min() < r))
        ok = np.array(ok); np.savez(run + '/tmp_g.npz', x=X[ok], meta=json.dumps([m for m, k in zip(M, ok) if k])); os.replace(run + '/tmp_g.npz', run + '/ghost.npz')
    g = sorted((float(S['phi'][S['fam'] == k].min()), int((S['fam'] == k).sum())) for k in range(S['fam'].max() + 1)); q = np.sort(S['phi'][w == 2])
    print('ROUND %s: %d descents (%d cut, %d known, %d above the limit: best %s, %d new); new minima (value, number of starts) %s; tabu list %d; %d of %d designs of the clans dropped' % (d, len(w), (w == 0).sum(), (w == 1).sum(), (w == 2).sum(), np.round(q[:5], 3).tolist(), (w == 3).sum(), [(round(a, 3), b) for a, b in g[:12]], len(F), int((~ok).sum()), len(ok)))
