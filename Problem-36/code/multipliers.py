"""price of every single limit at a converged design: multipliers of the SQP (d log J per unit of the limit), for the coil-coil limit split into the contact points
usage: multipliers.py DESIGN.npz|coils.json [OUT.json]       (npz: field x)"""
import os, sys, json
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS'): os.environ.setdefault(_k, '2')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, jax.numpy as jnp, polish7 as p7, gen, ghostramp as gr
f = sys.argv[1]; x = np.load(f)['x'] if f.endswith('.npz') else (lambda a: np.r_[np.array(a['coils']).ravel(), np.array(a['currents'])[1:] / a['currents'][0]])(json.load(open(f))); P = p7.Polisher(poly=False)
P.setup(x); x = jnp.asarray(x); J, lag, ex = P.f_eval(x); J = float(J); _, g, H0, sel, c0, C = P.lin(x, lag, J); H0, g, D = p7.pad(H0, g, P.met(x), lag); H, _ = P.absval(H0, D, P.floor)
for _ in range(3): d, z, k, err = P.qp(H, g, C, c0 - jnp.maximum(c0, 0.0), D, 1e-3); H, _ = P.absval(H0 + P.hc(x, lag, sel, z), D, P.floor)
z = np.asarray(z); x = np.asarray(x); mult = dict(zip(p7.GROUPS, np.bincount(p7.GID, z, 8)[:8])); print('predicted gain of the next step %.1e' % -float(g @ d))
s = {k: np.asarray(v) for k, v in lag['sel'].items() if k in ('ip', 's', 't')}; G = p7.GID; c = x[:396].reshape(4, 3, 33)
print('J %.6e' % J, {k: round(float(v), 3) for k, v in mult.items()}); cc = z[G == 3]; PR = list(zip(np.asarray(p7.PI), np.asarray(p7.PJ), np.asarray(p7.PG))); L = []
ks, pa = gr.crossings(c, 0.12, 0)
for k in ks + pa: L.append(dict(pair=(int(k['i']), int(k['j']), int(k['G'])), d=round(k['d'], 5), ang=round(k['ang']), at=np.round(c[k['i']] @ gr._ph(2 * np.pi * k['p'] / gen.N), 3).tolist(), p=k['p'], q=k['q'], lam=0.0))
rest = 0.0
for ip, a, b, l in zip(s['ip'], s['s'], s['t'], cc):
    if l < 1e-4: continue
    i, j, g = PR[ip]; best = None
    for m in L:
        if m['pair'] != (i, j, g): continue
        for u, v in ((a, b), (b, a)) if i == j else ((a, b),):
            w = max(abs((u * gen.N / (2 * np.pi) - m['p'] + 64) % 128 - 64), abs((v * gen.N / (2 * np.pi) - m['q'] + 64) % 128 - 64))
            if best is None or w < best[0]: best = (w, m)
    if best is None: rest += l
    else: best[1]['lam'] += float(l)
L.sort(key=lambda m: -m['lam']); print('coil-coil limit, sum of multipliers %.2f per m (not assigned %.3f)' % (cc.sum(), rest))
for m in L: print('  pair %s  distance %.5f m  angle %3d deg  at (%.2f, %.2f, %.2f)  R %.2f  multiplier %.3f /m' % (m['pair'], m['d'], m['ang'], *m['at'], np.hypot(*m['at'][:2]), m['lam']))
if len(sys.argv) > 2: json.dump(dict(J=J, mult={k: float(v) for k, v in mult.items()}, contacts=L), open(sys.argv[2], 'w'), default=float)
