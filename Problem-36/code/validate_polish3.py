"""checks of polish3.py: (1) exact(): bounds against geom_exact.py (validated against check.py) and against check.py itself, (2) largest selected constraint of every group = exact bound, (3) constraint Jacobian and gradient of J against finite differences.
usage: validate_polish3.py FILE.json...   (plus 20 randomly disturbed copies)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib; p3 = importlib.import_module(os.environ.get('POL', 'polish3'))
import numpy as np, jax.numpy as jnp, geom_exact as ge, gen, importlib.util, json
sp = importlib.util.spec_from_file_location('check', '/task/check.py'); ck = importlib.util.module_from_spec(sp); sp.loader.exec_module(ck)
P = p3.Polisher(); rng = np.random.default_rng(3); X = [p3.load(f) for f in sys.argv[1:]]; dev = {}
def note(k, v): dev[k] = max(dev.get(k, 0.0), float(v))
for n in range(20): x = X[n % len(X)].copy(); c = x[:396].reshape(4, 3, 33); x[:396] = np.stack([gen.noise(rng, c[i], [1e-4, 1e-3, 5e-3][n % 3], 9, 1.0) for i in range(4)]).ravel(); x[396:] = np.clip(x[396:] + 0.02 * rng.normal(size=3), 0.5, 1.5); X.append(x)
for n, x in enumerate(X):
    P.setup(x); xj = jnp.asarray(x); J, lag, ex = P.f_eval(xj); ex = dict(P.full(xj), **ex) if hasattr(P, 'full') else ex; g = ge.geometry(xj[:396].reshape(4, 3, 33))
    for k in ('L', 'msc', 'kmax', 'cc', 'cs', 'd4', 'vmin', 'vmax', 'selfm', 'acc', 'jerk'): note('exact() - geom_exact ' + k, np.abs(np.asarray(ex[k]) - np.asarray(g[k])).max())
    y0 = jnp.r_[xj, jnp.zeros(8)]; c = np.asarray(P.cons(y0, lag, lag['sel'])); lim = P.lim; mx = lambda i: c[p3.GID == i].max()
    for k, a, b in (('L', mx(0) + lim['L'], float(jnp.sum(ex['L']))), ('M', mx(1) + lim['M'], float(jnp.max(ex['msc']))), ('K', mx(2) + lim['K'], float(jnp.max(ex['kmax']))), ('cc', lim['cc'] - mx(3), float(jnp.min(ex['cc']))), ('cs', lim['cs'] - mx(4), float(jnp.min(ex['cs']))), ('W', mx(8), 0.0), ('A', mx(9), 0.0)): note('largest selected - exact bound ' + k, abs(a - b))
    if n < len(sys.argv) - 1:
        q = ck.geometry(x[:396].reshape(4, 3, 33), ck.load_target()); note('check.py length', abs(q['total_length_upper'] - float(ex['Ltot']))); note('check.py cc', abs(q['intercoil_lower'] - float(jnp.min(ex['cc'])))); note('check.py cs', abs(q['coil_surface_lower'] - float(jnp.min(ex['cs'])))); note('check.py curvature', max(abs(a['curvature_upper'] - float(b)) for a, b in zip(q['coils'], ex['kmax']))); note('check.py msc', max(abs(a['msc_upper'] - float(b)) for a, b in zip(q['coils'], ex['msc'])))
        note('check.py J coarse (relative)', abs(ck.resolution(x[:396].reshape(4, 3, 33), np.r_[1.0, x[396:]], ck.load_target(), False)['J'] / float(J) - 1))
    if n % 4 == 0:
        Jr, gJ, H, sel, c0, C = P.lin(xj, lag, 1.0); d = rng.normal(size=407) * np.r_[np.repeat(1.0, 396) / np.tile(np.r_[1.0, np.repeat(np.arange(1, 17), 2) ** 2.0], 12), np.ones(3), np.ones(8)] * 1e-6
        a = (np.asarray(P.cons(y0 + d, lag, sel)) - np.asarray(P.cons(y0 - d, lag, sel))) / 2; b = np.asarray(C) @ d
        for i, nm in enumerate(['L', 'M', 'K', 'cc', 'cs', 'v', 'd4', 'cur', 'W', 'A']): note('Jacobian (relative) ' + nm, np.abs(a - b)[p3.GID == i].max() / np.abs(b)[p3.GID == i].max())
        jd = d[:399]; cd = lambda h: (float(P.E.J_only(xj + h * jd)) - float(P.E.J_only(xj - h * jd))) / 2; fd = (8 * cd(0.5) - cd(1.0)) / 3; note('gradient of J (relative)', abs(fd / float(gJ @ jd) - 1))          # two step sizes: at a converged design the cubic term of a single difference is not small against the tiny gradient
for k, v in dev.items(): print('%-45s %.2e' % (k, v))
json.dump(dict(designs=len(X), files=sys.argv[1:], max_deviation=dev), open('/workspace/analysis/validation_%s.json' % os.environ.get('POL', 'polish3') + '', 'w'), indent=1)
