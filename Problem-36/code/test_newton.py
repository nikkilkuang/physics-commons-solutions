"""How fast does an exact-Hessian Newton converge compared with GN-LM on the exploration merit function?"""
import os, sys, time, json, glob
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false')
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np, jax, jax.numpy as jnp
import coilbase as cb, lm_engine as le
E = le.Engine(order=16, nq=96, nphi=20, nth=48)
rho = jnp.asarray([50., 10., 40., 5e4, 5e3, 1e-3])
lam = E.zero_lam()
rows = []
for f in glob.glob('runs/asha_b/shard_*.npz'):
    z = np.load(f); rr = json.loads(str(z['rows']))
    rows += [(r['F'], r, x) for r, x in zip(rr, z['x'])]
rows.sort(key=lambda t: t[0])
X = [r[2] for r in rows[:40] if 1][:6]
# (1) continue the GN-LM for 1000 iterations
xb = jnp.asarray(np.array(X))
init = jax.jit(jax.vmap(lambda x: E.init_state(x, rho, lam)))
run = jax.jit(jax.vmap(lambda s: E.run(s, rho, lam, 50)))
s = init(xb); h = [np.asarray(s['F'])]
for i in range(16):
    s = run(s); h.append(np.asarray(s['F']))
print('GN-LM F every 50 its'); print(np.round(np.array(h).T, 4)); print('mu', np.asarray(s['mu']))

def merit(x):
    P, info = E.penalties(x, rho, lam)
    I = x[12 * E.K:]
    P = P + 0.5e3 * jnp.sum(jnp.maximum(I - 1.499, 0.0) ** 2 + jnp.maximum(0.501 - I, 0.0) ** 2)
    return jnp.log(E.J_only(x)) + P
gradf = jax.grad(merit)
eye = jnp.eye(E.n)
def hess(x):
    f = lambda v: jax.jvp(gradf, (x,), (v,))[1]
    return jax.lax.map(f, eye, batch_size=32)
hj = jax.jit(hess); vg = jax.jit(jax.value_and_grad(merit))
for k in range(3):
    x = xb[k]; F, g = vg(x); mu = 1e-2; tr = [float(F)]
    for it in range(25):
        H = hj(x)
        H = 0.5 * (H + H.T)
        w = np.linalg.eigvalsh(np.asarray(H))
        while True:
            Dm = mu * np.asarray(E.D)
            Hm = np.asarray(H) + np.diag(Dm)
            try:
                np.linalg.cholesky(Hm)
                dx = -np.linalg.solve(Hm, np.asarray(g))
                Fn, gn = vg(x + dx)
                if float(Fn) < float(F): break
            except np.linalg.LinAlgError:
                pass
            mu *= 4
            if mu > 1e8: break
        if mu > 1e8: break
        x = x + dx; F, g = Fn, gn; tr.append(float(F)); mu = max(mu / 6, 1e-7)
    print('Newton', k, np.round(tr, 4), 'mu %.1e' % mu, 'eig', w[:4], w[-1], '|g|', float(jnp.linalg.norm(g)), flush=True)
