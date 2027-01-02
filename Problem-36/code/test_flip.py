import os, sys, json, time
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, jax, jax.numpy as jnp
import coilbase as cb, lm_engine2 as le, flip
c, cur = cb.load_coils(sys.argv[1]); ks = flip.contacts(c)
for n, k in enumerate(ks): print(n, '%d-%d.%d' % (k['i'], k['j'], k['G']), 'd %.4f ang %.0f R %.2f phi %.0f z %.2f p %d q %d' % (k['d'], k['ang'], k['R'], k['phi'], k['z'], k['p'], k['q']))
X, tag = [], []
for n, k in enumerate(ks):
    if k['ang'] < 20 and n not in (0, 36): continue
    for w in (0.08, 0.12, 0.2, 0.35, 0.6):
        for sh in (0.5,) if k['i'] == k['j'] else (0.0, 0.5, 1.0):
            c2 = flip.flip(c, k, w, share=sh); X.append(np.concatenate([c2.reshape(-1), cur[1:]])); tag.append((n, w, sh))
X.append(np.concatenate([c.reshape(-1), cur[1:]])); tag.append('ref')
E = le.Engine(ngk=512, newton=False, M0=5.345, K0=5.24); lam = E.zero_lam()
RHO = jnp.asarray([50., 20., 80., 1e5, 5e3, 1e-3, 1e3, 1e2])
def go(x):
    s = E.init_state(x, RHO, lam, mu0=1.0); s = E.run(s, RHO, lam, 150)
    s = E.init_state(s['x'], RHO * 3, lam, mu0=10.0); s = E.run(s, RHO * 3, lam, 250)
    return s['x'], s['F'], s['J'], s['info']['parts']
x, F, J, parts = jax.jit(lambda X: jax.lax.map(go, X, batch_size=64))(jnp.asarray(np.array(X)))
F = np.asarray(F); o = np.argsort(F)
for i in o[:3]: print('%.3f' % F[i], 'J %.3e' % J[i], tag[i], np.round(np.asarray(parts[i]), 4))
print('ref', F[-1], J[-1])
for n, k in enumerate(ks):
    if k['ang'] > 20 or n in (0, 36): print('contact', n, '%d-%d.%d' % (k['i'], k['j'], k['G']), {str(tag[i][1:]): (round(float(F[i]), 3), '%.2e' % float(J[i])) for i in range(len(tag) - 1) if tag[i][0] == n})
json.dump([dict(F=float(F[i]), J=float(J[i]), x=np.asarray(x[i]).tolist(), src='flip', counter=int(i), fam=str(tag[i])) for i in o[:40]], open('/tmp/snap/flip.json', 'w'))
