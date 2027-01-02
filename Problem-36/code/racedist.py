"""distances between the best designs of a race7 run (rms over the curves after relabelling and symmetry, mm) and their coil data: racedist.py OUT [N]"""
import os, sys, json
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS'): os.environ.setdefault(_k, '2')
os.environ['JAX_PLATFORMS'] = 'cpu'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, gen, coilbase as cb
out, n = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 12; R = [json.loads(l) for l in open(out + '/rows.jsonl')]; best = {}
for r in R:
    if np.isfinite(r['score']) and (r['id'] not in best or r['rung'] > best[r['id']]['rung']): best[r['id']] = r
S = sorted(best.values(), key=lambda r: r['J'])[:n]; B = cb.basis(128)[0]; D = []
for r in S:
    x = np.load('%s/d_%d.npz' % (out, r['id']))['x']; D.append((x[:396].reshape(4, 3, 33), np.r_[1.0, x[396:]]))
def d2(p, q): E = ((p[:, None] - q[None]) ** 2).sum(-1); return 0.5 * (E.min(1).mean() + E.min(0).mean())
cv = lambda c: np.einsum('iak,qk->iqa', c, B); M = np.zeros((len(S), len(S)))
for i in range(len(S)):
    for j in range(i):
        d, cd, e = gen.align(*D[i], *D[j]); P, Q = cv(D[i][0]), cv(d); M[i, j] = 1e3 * np.sqrt(np.mean([d2(P[k], Q[k]) for k in range(4)]))
for i, r in enumerate(S): L = gen.lengths(np.r_[D[i][0].ravel(), D[i][1][1:]][None])[0]; o = np.argsort(L); print('#%-4d F %.3f J %.5e%s its %5d gain %.4f  lengths %s currents %s | %s' % (r['id'], r['F'], r['J'], ' exact %.5e' % r['Je'] if 'Je' in r else '                  ', r['its'], r['gain'], np.round(L[o], 3), np.round(D[i][1][o], 3), ' '.join('%4.0f' % v for v in M[i, :i])))
