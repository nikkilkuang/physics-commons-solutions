import os, sys, time
os.environ.setdefault('CUDA_VISIBLE_DEVICES', '0')
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false')
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np, jax, jax.numpy as jnp
import coilbase as cb, lm_engine2 as le
E = le.Engine()
c = np.zeros((4, 3, 33))
for i in range(4):
    phi = (i + .5) * np.pi / 8
    c[i, 0, 0], c[i, 1, 0] = np.cos(phi), np.sin(phi)
    c[i, 0, 2], c[i, 1, 2], c[i, 2, 1] = .7 * np.cos(phi), .7 * np.sin(phi), .7
rng = np.random.default_rng(0)
c[:, :, 1:9] += rng.normal(size=(4, 3, 8)) * 0.02
x = jnp.asarray(E.pack(c, np.array([1, 1.05, .95, 1.1])))
rho = jnp.asarray([50., 10., 40., 5e4, 5e3, 1e-3, 1e3, 1e2])
lam = E.zero_lam()
# check vs reference J at the same grid & coarse
Rc = cb.Resolution(False)
print('J expl', float(E.J_only(x)), 'coarse', float(Rc.J(*[jnp.asarray(v) for v in E.to_full(x)])))
# gradient check of the merit
E.lim.update(L0=16.0, M0=1.0, K0=1.2, dcc=0.3, dcs=0.7, vmin=0.75, d4=0.05)

d = jnp.asarray(rng.normal(size=E.n)) * E.D ** -1
E.kcc = 1500
F, g, H, info, cons = E.model(x, rho, lam)
print({k: np.asarray(v) for k, v in info.items()})
names = ['L', 'M', 'K', 'cc', 'cs', 'sp', 'vmin', 'd4']
for m in range(-1, 8):
    r = np.zeros(8)
    if m >= 0: r[m] = float(rho[m]) if m != 5 else 1.0
    r = jnp.asarray(r)
    g = E.model(x, r, lam)[1]
    for h in (1e-5, 1e-6):
        f1 = E.model(x + h * d, r, lam)[0]; f2 = E.model(x - h * d, r, lam)[0]
        print(names[m] if m >= 0 else 'J', h, float((f1 - f2) / (2 * h)), float(g @ d))
R0, A = E.resid_jac(x)
Rp, _ = E.resid_jac(x + 1e-5 * d); Rm, _ = E.resid_jac(x - 1e-5 * d)
print('jac err', float(jnp.max(jnp.abs((Rp - Rm) / 2e-5 - A @ d))), float(jnp.max(jnp.abs(A @ d))))
