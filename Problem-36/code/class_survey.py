"""classes of the survey pool (runs/gr_a/pool.npz) that the survey itself reached with fewer than NMIN descents: deep descents without the coil-coil limit of their NMAX best designs, NIT iterations, no cut.
CUDA_VISIBLE_DEVICES=g python class_survey.py OUT.npz NMIN NMAX NIT     -> OUT.npz (x, phi, viol, group, src), analysis/class_survey.json (per class: designs in the pool, descents of the survey, descents here, lowest value)"""
import os, sys, json, glob, time, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, deep
B = 128; W = '/workspace/'; out, nmin, nmax, nit = sys.argv[1], *(int(v) for v in sys.argv[2:5]); z = np.load(W + 'runs/gr_a/pool.npz', allow_pickle=True); G = z['group'].astype(str); F = z['F']
done = {int(r['job'][1:]): r for f in glob.glob(W + 'runs/gr_a/log_*.jsonl') for r in map(json.loads, open(f)) if r['ph'] == 'g'}; nd = collections.Counter(G[i] for i in done); best = collections.defaultdict(float)
for i, r in done.items(): best[G[i]] = min(best[G[i]], min([r['phi']] + [v for v in r.get('at', [])]))
cl = sorted(set(G), key=lambda k: F[G == k].min()); few = [k for k in cl if nd[k] < nmin]; idx = np.array([i for k in few for i in [j for j in np.where(G == k)[0] if j not in done][:nmax]]); print(len(cl), 'classes,', len(few), 'with fewer than', nmin, 'descents;', len(idx), 'descents now', flush=True)
D = deep.Deep(); t = time.time(); n = len(idx); X = np.zeros((n, 399)); P = np.full(n, 99.0); V = np.full(n, 9.0); A = np.full((n, nit // 50), 99.0)
for b in range(0, n, B):
    q = np.arange(b, min(b + B, n)); x = z['x'][idx[q]]; x = np.concatenate([x, np.repeat(x[:1], B - len(q), 0)]); S = D.init(x, np.full(B, -1.0), np.zeros(B))
    for it in range(0, nit, 50): S, H = D.run(S, 50); A[q, it // 50] = np.nan_to_num(np.asarray(H['phi'][-1])[:len(q)], nan=99.0)
    X[q] = np.asarray(S['x'])[:len(q)]; P[q] = A[q, -1]; V[q] = np.nan_to_num(np.asarray(H['viol'][-1])[:len(q)], nan=9.0); np.savez(out, x=X, phi=P, viol=V, at=A, group=G[idx], src=z['src'][idx]); print('%d/%d  %.0f s' % (b + len(q), n, time.time() - t), flush=True)
T = {}
for k in cl:
    m = (G[idx] == k) & (V < 3e-3); T[k] = dict(pool=int((G == k).sum()), survey=int(nd[k]), survey_best=round(float(best[k]), 3), here=int((G[idx] == k).sum()), here_best=round(float(P[m].min()), 3) if m.any() else None, here_gain_last_100=round(float(np.median(A[m, -3] - A[m, -1])), 4) if m.any() else None, coarse_best=round(float(F[G == k].min()), 3))
    print('%-28s pool %5d  survey %5d (best %7.3f)  here %3d  best %s  median gain of the last 100 iterations %s   coarse %.2f' % (k, T[k]['pool'], T[k]['survey'], T[k]['survey_best'], T[k]['here'], T[k]['here_best'], T[k]['here_gain_last_100'], T[k]['coarse_best']))
json.dump(dict(time=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), nmin=nmin, nmax=nmax, nit=nit, classes=T), open(W + 'analysis/class_survey.json', 'w'), indent=1)
