"""the random openings of runs/th_d that gave the best value of each family were stopped as "known" after 30 iterations and their coils were not stored.  Here the best PER openings of every family are made again from their
seeds (ghosthop.py, seed 63), go through the same coarse filter (stream.py: 12 x 20 iterations at the full limits) and are followed with deep.py to convergence, without any threshold.
usage: CUDA_VISIBLE_DEVICES=g python reopen.py OUT.npz PER NIT      OUT.npz: x, phi, viol, fam (number of family_table.py), name, F (coarse value), Frec (recorded one), dist (descriptor distance to the submitted design), cls"""
import os, sys, json, glob, collections, time
for k, v in dict(TRUE='1', KINDSET='close:1', TEMP='1.0', POOLP='0').items(): os.environ[k] = v
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, jax, jax.numpy as jnp, ghosthop, prelm, deep, gen, gather, family_table as ft
out, per, nit = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); DIRS = 'runs/gr_a,runs/gh_a,runs/rc_a,runs/rc_b,runs/gh_test2,runs/gh_t3'.split(',')          # order of code/thd.sh
X, P, I = ghosthop.load(ft.SRC); H = ghosthop.Hop(1, 0, ft.SRC, 'runs/gr_a/pool.npz', nlib=100); fam = {i: k for k, f in enumerate(H.F) for i in f}; name = {n: i for i, n in enumerate(I)}; R = collections.defaultdict(list)
for r in map(json.loads, open('runs/th_d/log_1.jsonl')): R[fam[name[r['src'].split(' of ')[1].split()[0]]]].append((r['phi'], int(r['job'][1:]), r['src']))
G = ghosthop.Hop(63, 1, DIRS, 'runs/deep_e/pool.npz', lib='runs/th_d/lib_1.npz'); J = []; same = 0
for k in sorted(R):
    for p, i, s in sorted(R[k])[:per]:
        x, t = G.make(i); ok = s.startswith(t + ' F'); same += ok
        if ok: J.append((k, i, p, float(s.split(' F ')[1]), x))
print('%d openings of %d families made again, %d with another parent than recorded (left out)' % (len(J), len(R), sum(min(per, len(v)) for v in R.values()) - same), flush=True); n = len(J); X0 = np.array([a[4] for a in J])
PL = prelm.PreLM(256); go = jax.jit(jax.vmap(PL.one, (0, 0, 0, 0, None)), static_argnums=(4,)); Z = np.repeat(X0[:1], 256, 0); Z[:n] = X0; mu = np.full(256, 0.5)
for a in range(0, 240, 20): x, F, mu = go(jnp.asarray(Z), jnp.ones(256), jnp.asarray(mu), jnp.ones(256), 20); Z, mu = np.array(x), np.array(mu)
F = np.asarray(F)[:n]; Fr = np.array([a[3] for a in J]); print('coarse value against the record: median difference %.4f, largest %.3f' % (np.median(np.abs(F - Fr)), np.abs(F - Fr).max()), flush=True)
D = deep.Deep(); B = 128; s = json.load(open('submission/coils.json')); ds = gen.desc(np.r_[np.array(s['coils']).ravel(), np.array(s['currents'])[1:]][None]); res = []; t0 = time.time()
for b in range(0, n, B):
    L = list(range(b, min(b + B, n))); S = D.init(np.array([Z[i] for i in L] + [Z[L[0]]] * (B - len(L)))); h = []
    for it in range(0, nit, 50): S, Q = D.run(S, 50); h.append(np.asarray(Q['phi'][-1])[:len(L)])
    res.append((np.asarray(S['x'])[:len(L)], h[-1], np.asarray(Q['viol'][-1])[:len(L)], np.array(h).T)); print('batch %d  %.0f s' % (b // B, time.time() - t0), np.round(np.sort(h[-1])[:5], 4), flush=True)
x, phi, vi, h = (np.concatenate([r[k] for r in res]) for k in range(4)); fm = np.array([a[0] for a in J]); d = np.array([float(gen.ddist(q, ds).min()) for q in gen.desc(x)]); cl = np.array(gather.label(x))
np.savez(out, x=x, phi=phi, viol=vi, fam=fm, h=h, name=np.array(['th_d:s%d' % a[1] for a in J]), p30=np.array([a[2] for a in J]), F=F, Frec=Fr, dist=d, cls=cl)
for k in sorted(set(fm)):
    i = np.where(fm == k)[0]; i = i[np.argsort(phi[i])][:3]; print('family %2d: ' % (k + 1) + '   '.join('%.4f (J %.3e, viol %.0e, at 30 iterations %.4f, %s, distance %.2f, last change %.1e)' % (phi[j], np.exp(phi[j]), vi[j], J[j][2], cl[j], d[j], h[j][-1] - h[j][-3]) for j in i), flush=True)
