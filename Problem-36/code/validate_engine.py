"""Validate the JAX routines against check.py's own functions on random admissible designs (and on given files).
usage: validate_engine.py N [coils.json ...]     CPU part runs in a process pool."""
import os, sys, json, time, importlib.util
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np


def ref(args):
    """check.py functions called directly"""
    c, cur = args
    spec = importlib.util.spec_from_file_location('chk', '/task/check.py'); chk = importlib.util.module_from_spec(spec); spec.loader.exec_module(chk)
    modes = chk.load_target()
    try:
        geo = chk.geometry(c, modes)
    except Exception as e:
        return dict(ok=False, msg=str(e))
    try:
        a = chk.resolution(c, cur, modes, False); b = chk.resolution(c, cur, modes, True)
    except Exception as e:
        return dict(ok=False, geo=geo, msg='field: ' + str(e))
    return dict(ok=True, geo=geo, coarse=a, fine=b)


def main():
    os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false')
    import multiprocessing as mp
    import starts
    N = int(sys.argv[1]); rng = np.random.default_rng(12345)
    import jax, jax.numpy as jnp, geom_exact as ge, lm_engine as le, evo
    # random designs of many families, pushed into the admissible set by an LM on the constraint penalties only (no field objective)
    Ep = le.Engine(order=16, nq=96, nphi=4, nth=8, L0=23.6, M0=5.1, K0=4.95, dcc=0.103, dcs=0.255)
    rho = jnp.asarray([50., 10., 40., 5e4, 5e3, 1e-2]); lam = Ep.zero_lam()
    pen = lambda x: Ep.pen_model(x, rho, lam)[:3]
    def feas(x):
        def body(i, s):
            x, F, g, H, mu = s
            dx = -jnp.linalg.solve(H + mu * jnp.diag(Ep.D[:396]), g); dx = dx * jnp.minimum(1.0, 0.3 / (jnp.linalg.norm(dx) + 1e-30))
            xn = x.at[:396].add(dx); Fn, gn, Hn = pen(xn); ok = Fn < F
            return tuple(jnp.where(ok, p, q) for p, q in zip((xn, Fn, gn, Hn), (x, F, g, H))) + (jnp.where(ok, mu * 0.4, mu * 4),)
        return jax.lax.fori_loop(0, 80, body, (x,) + pen(x) + (jnp.asarray(1e-1),))[0]
    X = []
    for i in range(192):
        fam = ['MMMM', 'MMMS', 'MMSS', 'MMMR', 'MMDS', 'MMME'][i % 6]; p = starts.draw_params(rng); p['noise'] = max(p['noise'], 0.02)
        c, cur = evo.random_start(rng, fam, p)
        for k in range(7, 17): c[:, :, 2*k-1:2*k+1] += rng.normal(size=(4, 3, 2)) * 0.02 / k ** 2
        X.append(Ep.pack(c, cur))
    X = np.asarray(jax.jit(jax.vmap(feas))(jnp.asarray(np.array(X))))
    gj = jax.jit(ge.geometry); des = []
    for x in X:
        c, cur = Ep.to_full(x); m = ge.margins(gj(jnp.asarray(c)))
        if min(float(v) for v in m.values()) > 0: des.append((c, cur))
    print('admissible by the JAX replica:', len(des), 'of', len(X)); des = des[:N + 14]
    import coilbase as cb
    files = sys.argv[2:]
    fd = [cb.load_coils(f) for f in files]
    with ProcessPoolExecutor(14, mp_context=mp.get_context('spawn')) as ex:
        R = list(ex.map(ref, des + fd))
    keep = [(d, r) for d, r in zip(des, R[:len(des)]) if r['ok']][:N] + [(d, r) for d, r in zip(fd, R[len(des):]) if r['ok']]
    print('admissible designs', len(keep), 'of', len(des) + len(fd))
    from collections import Counter; print(Counter(r['msg'] for r in R if not r['ok']))
    Rc, Rf = cb.Resolution(False), cb.Resolution(True)
    fc, ff, fg = jax.jit(Rc.full), jax.jit(Rf.full), jax.jit(ge.geometry)
    Ec = le.Engine(order=16, nq=256, nphi=32, nth=64); rj = jax.jit(Ec.resid_jac)
    worst = {}
    def rec(k, a, b):
        e = abs(float(a) - float(b)) / max(abs(float(b)), 1e-300); worst[k] = max(worst.get(k, 0), e)
    gerr = 0
    for (c, cur), r in keep:
        cj, uj = jnp.asarray(c), jnp.asarray(cur)
        for nm, f in (('coarse', fc), ('fine', ff)):
            o = f(cj, uj)
            rec(nm + ' J', o['J'], r[nm]['J']); rec(nm + ' flux', o['raw_flux'], r[nm]['raw_flux'])
            rec(nm + ' minB', o['min_field'], r[nm]['min_field']); rec(nm + ' maxB', o['max_field'], r[nm]['max_field'])
        g = fg(cj)
        for i in range(4):
            q = r['geo']['coils'][i]
            rec('L', g['L'][i], q['length_upper']); rec('kmax', g['kmax'][i], q['curvature_upper']); rec('msc', g['msc'][i], q['msc_upper'])
            rec('vmin', g['vmin'][i], q['speed_lower']); rec('d4', g['d4'][i], q['fourth_derivative_bound'])
        rec('Ltot', g['Ltot'], r['geo']['total_length_upper']); rec('cc', jnp.min(g['cc']), r['geo']['intercoil_lower']); rec('cs', jnp.min(g['cs']), r['geo']['coil_surface_lower'])
        # engine residual J and gradient vs finite differences of check.py's coarse J replica
        x = jnp.asarray(Ec.pack(c, cur)); RR, A = rj(x); rec('engine J', RR @ RR, r['coarse']['J'])
        gr = 2 * RR @ A; d = np.random.default_rng(1).normal(size=Ec.n) / np.asarray(Ec.D); h = 1e-6
        jp = fc(*[jnp.asarray(v) for v in Ec.to_full(np.asarray(x) + h * d)])['J']; jm = fc(*[jnp.asarray(v) for v in Ec.to_full(np.asarray(x) - h * d)])['J']
        fdv = float(jp - jm) / (2 * h); gerr = max(gerr, abs(fdv - float(gr @ d)) / (abs(fdv) + 1e-3 * float(jnp.linalg.norm(gr)) * np.linalg.norm(d)))
    print('max relative deviations from check.py:'); print(json.dumps(worst, indent=1)); print('gradient vs central differences (rel):', gerr)
    json.dump(dict(n=len(keep), worst=worst, grad_fd=gerr), open('/workspace/analysis/validation.json', 'w'), indent=1)


if __name__ == '__main__':
    main()
