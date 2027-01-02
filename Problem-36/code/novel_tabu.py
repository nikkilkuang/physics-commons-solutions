"""after a round of deep descents of the novelty search: novel_tabu.py RUN DEEPDIR R
Every start design that fell into a known ghost minimum, or whose own new minimum is now known, goes on the tabu list of RUN (RUN/tabu_ghost.npz), together with the new minima; designs of the clans within R of the list are taken out of
RUN/ghost.npz (clans without designs are given up when the run is resumed).  Prints a summary of the round."""
import os, sys, json, collections
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS'): os.environ.setdefault(_k, '2')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.environ['JAX_PLATFORMS'] = 'cpu'
import numpy as np, gen
run, d, r = sys.argv[1], sys.argv[2], float(sys.argv[3]); P = np.load(d + '/pool.npz'); L = [json.loads(l) for l in open(d + '/log_0.jsonl')] if os.path.exists(d + '/log_0.jsonl') else []; G = [l for l in L if l['ph'] == 'g']; C = [l for l in L if l['ph'] == 'r']; idx = [int(l['job'][1:]) for l in G if l['why'] in ('known', 'new')]
t = np.load(run + '/tabu_ghost.npz'); D, F = [t['D']], [t['F']]
if idx: D.append(gen.desc(P['x'][idx])); F.append(np.full(len(idx), -99.0))
new = np.load(d + '/gmin_0.npz') if os.path.exists(d + '/gmin_0.npz') else None
if new is not None and len(new['x']): D.append(gen.desc(new['x'])); F.append(np.full(len(new['x']), -99.0))
D, F = np.concatenate(D), np.concatenate(F); np.savez(run + '/tabu_ghost.npz', D=D, F=F); z = np.load(run + '/ghost.npz'); M = json.loads(str(z['meta'])); X = z['x']
if len(X):
    E = gen.desc(X); S = np.sort(D[:, :, 0], 1); ok = []
    for e, m in zip(E, M): k = np.where((np.abs(S - np.sort(e[:, 0])).max(1) < r) & (F < m['F'] + 0.02))[0]; ok.append(not (len(k) and gen.ddist(e, D[k]).min() < r))
    ok = np.array(ok); np.savez(run + '/tmp_g.npz', x=X[ok], meta=json.dumps([m for m, k in zip(M, ok) if k])); os.replace(run + '/tmp_g.npz', run + '/ghost.npz')
else: ok = np.zeros(0, bool)
w = collections.Counter(l['why'] for l in G); wr = collections.Counter(l['why'] for l in C); cl = sorted([l['phi'] for l in C if l['why'] in ('new', 'known')])
print('ROUND %s: %d descents (%s), new ghost minima: %s; closings %s, best closed values %s; tabu list %d; %d of %d designs of the clans dropped' % (d, len(G), dict(w), np.round(np.sort(new['phi'])[:12], 3).tolist() if new is not None else [], dict(wr), np.round(cl[:6], 3).tolist(), len(F), int((~ok).sum()), len(ok)))
