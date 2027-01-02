"""Finite-difference tests of engine v3: merit gradient term by term, with FP64 and FP32 nearest-node searches, and with frozen node indices."""
import os, sys, time
os.environ.setdefault('CUDA_VISIBLE_DEVICES', '0')
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false')
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np, jax, jax.numpy as jnp
import coilbase as cb, lm_engine3 as le
c = np.zeros((4, 3, 33))
for i in range(4):
    phi = (i + .5) * np.pi / 8
    c[i, 0, 0], c[i, 1, 0] = np.cos(phi), np.sin(phi)
    c[i, 0, 2], c[i, 1, 2], c[i, 2, 1] = .7 * np.cos(phi), .7 * np.sin(phi), .7
rng = np.random.default_rng(0)
c[:, :, 1:9] += rng.normal(size=(4, 3, 8)) * 0.02
rho = np.array([50., 10., 40., 5e4, 5e3, 1e-3, 1e3, 1e2])
names = ['L', 'M', 'K', 'cc', 'cs', 'sp', 'vmin', 'd4']
d = None
for ft in (jnp.float64, jnp.float32):
    E = le.Engine(ft=ft); E.lim.update(L0=16.0, M0=1.0, K0=1.2, dcc=0.3, dcs=0.7, vmin=0.75, d4=0.05); E.kcc = 3000
    x = jnp.asarray(E.pack(c, np.array([1, 1.05, .95, 1.1])))
    if d is None: d = jnp.asarray(rng.normal(size=E.n)) * E.D ** -1
    lam = E.zero_lam(); M = jax.jit(lambda x, r: E.model(x, r, lam)[:2])
    ncc = int(jnp.sum(E.model(x, jnp.asarray(rho), lam)[4]['cc'] > 0)); print('nearest-node search in', ft.__name__, '- active coil-coil nodes', ncc, 'of kcc', E.kcc)
    for m in range(-1, 8):
        r = np.zeros(8)
        if m >= 0: r[m] = float(rho[m]) if m != 5 else 1.0
        r = jnp.asarray(r); g = float(M(x, r)[1] @ d); o = []
        for h in (1e-5, 1e-6, 1e-7): o.append(float((M(x + h * d, r)[0] - M(x - h * d, r)[0]) / (2 * h)))
        print('  %-5s analytic %.8g  FD %s  best rel.dev %.1e' % (names[m] if m >= 0 else 'J', g, ['%.8g' % v for v in o], min(abs(v - g) for v in o) / (abs(g) + 1e-30)))
