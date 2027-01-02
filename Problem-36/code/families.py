"""group all exactly polished designs into families (rms distance after alignment) and list the best of each.   families.py JMAX DIST_MM OUT.json"""
import os, sys, json, glob
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS'): os.environ.setdefault(_k, '4')
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'; sys.path.insert(0, W + 'code')
import numpy as np, gen, coilbase as cb
B = cb.basis(128)[0]; jmax, dist, out = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3]; R = []
def admissible(x):                                                   # 2 MA rule of check.py (early polishing runs did not know it)
    c = x[:396].reshape(4, 3, 33); lk = np.round(gen.linking(np.swapaxes(c @ gen.F0[::2].T, 1, 2), gen.AXC)); cur = np.r_[1.0, x[396:]]; return cur.max() <= 1.4958 * abs(lk @ cur)


for f in sorted(glob.glob(W + 'runs/pol_*/results.jsonl')) + sorted(glob.glob(W + 'runs/hop_*/results_*.jsonl')):
    for l in open(f):
        r = json.loads(l)
        if r.get('ok') and r['J'] < jmax and r.get('x') and admissible(np.array(r['x'])): R.append(dict(J=r['J'], x=np.array(r['x']), key=r['key'], file=os.path.relpath(f, W)))
R.sort(key=lambda r: r['J']); F = []; print(len(R), 'designs')
curve = lambda c: np.einsum('iak,qk->iqa', c, B)
def d2(p, q):                                                        # symmetric rms distance of two closed point sets (independent of the parametrisation)
    D = ((p[:, None] - q[None]) ** 2).sum(-1); return 0.5 * (D.min(1).mean() + D.min(0).mean())
for r in R:
    c, cur = r['x'][:396].reshape(4, 3, 33), np.r_[1.0, r['x'][396:]]; best = 9e9
    for k in F:
        d, cd, e = gen.align(k['c'], k['cur'], c, cur); P, Q = curve(k['c']), curve(d); v = 1e3 * np.sqrt(np.mean([d2(P[i], Q[i]) for i in range(4)]))
        if v < best: best, kb = v, k
        if v < dist: break
    if best < dist: kb['n'] += 1; kb['Js'].append(r['J']); continue
    F.append(dict(c=c, cur=cur, J=r['J'], key=r['key'], file=r['file'], n=1, Js=[r['J']], near=best))
for i, k in enumerate(F): print('%3d J %.5e  n %3d  distance to the nearest better family %.0f mm  lengths %s currents %s  %s %s' % (i, k['J'], k['n'], min(k['near'], 9999), np.round(gen.lengths(np.r_[k['c'].ravel(), k['cur'][1:]][None])[0], 2), np.round(k['cur'], 3), k['file'], k['key']))
json.dump([dict(J=k['J'], x=np.r_[k['c'].ravel(), k['cur'][1:]].tolist(), key=k['key'], file=k['file'], n=k['n']) for k in F], open(out, 'w'))
