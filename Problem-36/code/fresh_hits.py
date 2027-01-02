"""which ghost families do fresh random designs reach, and how often?  The run runs/fo_a only noted "known" for them; here these designs are made again from their seeds (founders.py), descend again (the same coarse
schedule as in stream.py, then 300 iterations of deep.py without the coil-coil limit) and are assigned to the families of family_table.py.      fresh_hits.py RUN OUT.npz
Writes OUT.npz (x, phi, family, nearest known minimum, distance) and analysis/fresh_hits.json: hits per family, number of families hit once or twice, estimates of the number of families that were missed."""
import os, sys, json, glob, collections
os.environ.setdefault('FOUND', '1'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, jax.numpy as jnp, jax, ghosthop, founders, prelm, deep, gen, family_table
run, out = sys.argv[1:3]; L = [json.loads(l) for f in sorted(glob.glob(run + '/log_*.jsonl')) for l in open(f)]; L = [r for r in L if r['why'] == 'known' and ' found of ' in r['src']]; idx = [int(r['src'].split()[1].split(':')[1]) for r in L]; seed = int(L[0]['src'].split()[1].split(':')[0]); n = len(idx); print(n, 'designs, seed', seed)
X0 = [founders.make(seed, i) for i in idx]; print('same descriptions', sum(r['src'].split(' of ')[1].split(' F ')[0] == ' '.join(s.split()[2:]) for r, (x, s) in zip(L, X0)), flush=True); X = np.zeros((256, 399)); X[:n] = [x for x, _ in X0]; X[n:] = X[0]
P = prelm.PreLM(256); go = jax.jit(jax.vmap(P.one, (0, 0, 0, 0, None)), static_argnums=(4,)); mu = np.full(256, 0.5); con = np.zeros(256)
for a in range(0, 600, 20): x, F, mu = go(jnp.asarray(X), jnp.asarray(con), jnp.asarray(mu), jnp.full(256, 0.5 if a < 40 else 1.0), 20); X = np.array(x); mu = np.array(mu)
F = np.asarray(F)[:n]; rec = np.array([float(r['src'].split(' F ')[1]) for r in L]); print('coarse values: largest difference to the record %.3f, median %.4f' % (np.abs(F - rec).max(), np.median(np.abs(F - rec))), flush=True)
D = deep.Deep(); Y = np.repeat(X[:1], 128, 0); Y[:n] = X[:n]; S = D.init(Y, -1.0, 0.0); hist = []
for k in range(15): S, H = D.run(S, 20); hist.append(np.asarray(H['phi'][-1])[:n])
Y, phi, vi = np.asarray(S['x'])[:n], hist[-1], np.asarray(H['viol'][-1])[:n]; p60 = hist[2]; print('values at 60 iterations: median difference to the record %.5f' % np.median(np.abs(p60 - np.array([r['phi'] for r in L]))), flush=True)
K, KP, I = ghosthop.load(family_table.SRC); H = ghosthop.Hop(1, 0, family_table.SRC, 'runs/gr_a/pool.npz', nlib=100); fam = np.zeros(len(K), int)
for k, f in enumerate(H.F): fam[list(f)] = k
DK = gen.desc(np.array(K)); DY = gen.desc(Y); near = []; dist = []; assigned = []
for d, p in zip(DY, phi): q = gen.ddist(d, DK); m = int(q.argmin()); near.append(m); dist.append(float(q[m])); assigned.append(int(fam[m]) if q[m] < ghosthop.DFAM else -1)
np.savez(out, x=Y, phi=phi, viol=vi, near=near, dist=dist, family=assigned, child=idx); good = phi < -22.95; c = collections.Counter(a for a, g in zip(assigned, good) if g); f1 = sum(v == 1 for k, v in c.items() if k >= 0); f2 = sum(v == 2 for k, v in c.items() if k >= 0); N = sum(c.values()); print('below -22.95: %d, hits per family (number of the family: hits) %s' % (N, dict(sorted(c.items()))))
r = dict(run=run, designs=n, good=int(good.sum()), hits={str(k): v for k, v in sorted(c.items())}, families_known=len(H.F), families_hit=sum(k >= 0 for k in c), unassigned=c.get(-1, 0), once=f1, twice=f2, good_turing_missing_share=f1 / max(N, 1)); json.dump(r, open('analysis/fresh_hits.json', 'w'), indent=1); print(r)
