"""random closings of one ghost family: the coils of a ghost minimum get smooth random displacements (so the sides of crossings and the relative position of the two small coils change at random), then the
coil-coil limit is closed slowly.   usage: closings_test.py SEED OUT.npz GHOSTS.npz [NTOT]      amplitudes 0.01-0.08 m rms"""
import os, sys, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import numpy as np, jax, jax.numpy as jnp, deep, gen, ghostramp as gr
seed, out, gf = int(sys.argv[1]), sys.argv[2], sys.argv[3]; rng = np.random.default_rng(seed); z = np.load(gf); G = z['x']; N = np.asarray; B = 128; X, tag = [], []; AM = (0.01, 0.02, 0.04, 0.08)
while len(X) < B:
    q = int(rng.integers(len(G))); a = AM[len(X) % 4]; x = G[q]; c = x[:396].reshape(4, 3, 33).copy(); e = np.zeros((4, 3, 33)); m = int(rng.integers(3, 9)); e[:, :, :1 + 2 * m] = rng.normal(size=(4, 3, 1 + 2 * m)); g = np.einsum('iak,qk->iqa', e, gen.F0); e *= a / np.sqrt((g ** 2).sum(-1).mean(-1))[:, None, None]; c = c + e
    ks, pa = gr.crossings(c); L = (ks + pa)[:16]; r = 0.0
    if L: c, r = gr.place(c, L, [max(k['d'], 0.024) for k in L])
    X.append(np.r_[c.ravel(), x[396:]]); tag.append((q, a, m, len(ks), len(pa), round(r, 4)))
X = np.array(X); D = deep.Deep(); S = D.init(X, 0.02, 0.075 / 200); t0 = time.time()
for k in range(20):
    S, H = D.run(S, 50); p = N(H['phi'][-1]); v = N(H['viol'][-1]); o = np.argsort(p); print(50 * (k + 1), 'cc %.4f' % float(H['cc'][-1].max()), ' '.join('%.4f(%g)' % (p[b], tag[b][1]) for b in o[:10]), '%.0f s' % (time.time() - t0), flush=True)
    np.savez(out, x=N(S['x']), x0=X, J=N(H['J'][-1]), phi=p, v=v, tag=np.array([json.dumps(t) for t in tag]))
for a in AM: w = [p[b] for b in range(B) if tag[b][1] == a]; print('amplitude %g: best %.4f, below -22.84: %d, below -22.80: %d of %d' % (a, min(w), sum(u < -22.84 for u in w), sum(u < -22.80 for u in w), len(w)))
