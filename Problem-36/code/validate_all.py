"""Validate every GPU objective / gradient / constraint routine in use against check.py's own functions.
Designs: N random admissible designs of many families (made admissible by a penalty-only LM, no field objective) + given coils.json files.
 * J of the engines v2 (resid_jac, hess_J) and v3 (resid_jac_fast, normal) on the checker's coarse and fine grids  vs check.resolution()
 * dJ/dx of all of them, both grids, vs central differences of check.resolution() itself (steps h = 1e-6 and 1e-7 and their Richardson
   extrapolation (100 D(h/10) - D(h))/99, which removes the h^2 truncation term; this matters at polished designs, where |grad J| ~ 1e-8)
 * geom_exact.geometry (used by the polisher): every guarded bound vs check.geometry()
 * exploration-engine constraint values (v3: length, msc, curvature, distances) vs the guarded bounds: absolute offsets
usage: validate_all.py N OUT.json [coils.json ...]"""
import os, sys, json, importlib.util, time
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '1')      # 16 cores only: never let BLAS take all visible cores
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
HS = (1e-6, 1e-7)


def load_chk():
    spec = importlib.util.spec_from_file_location('chk', '/task/check.py'); chk = importlib.util.module_from_spec(spec); spec.loader.exec_module(chk); return chk


def ref(args):
    """check.py functions called directly; returns values and central differences along the given directions"""
    c, cur, dirs = args; chk = load_chk(); modes = chk.load_target()
    try: geo = chk.geometry(c, modes)
    except Exception as e: return dict(ok=False, msg='geometry: ' + str(e))
    try:
        a, b = chk.resolution(c, cur, modes, False), chk.resolution(c, cur, modes, True)
        fd = [[[(chk.resolution(c + h * dc, cur + h * du, modes, f)['J'] - chk.resolution(c - h * dc, cur - h * du, modes, f)['J']) / (2 * h) for h in HS] for f in (False, True)] for dc, du in dirs]
    except Exception as e: return dict(ok=False, msg='field: ' + str(e))
    return dict(ok=True, geo=geo, coarse=a, fine=b, fd=fd)


def random_admissible(rng):
    """random start designs of six families, made admissible by a penalty-only descent (no field objective); returns (list of (coils, currents), engine used)"""
    import jax, jax.numpy as jnp, geom_exact as ge, lm_engine as l1, gen, starts
    Ep = l1.Engine(order=16, nq=96, nphi=4, nth=8, L0=23.6, M0=5.1, K0=4.95, dcc=0.103, dcs=0.255); rho = jnp.asarray([50., 10., 40., 5e4, 5e3, 1e-2]); lam = Ep.zero_lam()
    pen = lambda x: Ep.pen_model(x, rho, lam)[:3]
    def feas(x):
        def body(i, s):
            x, F, g, H_, mu = s; dx = -jnp.linalg.solve(H_ + mu * jnp.diag(Ep.D[:396]), g); dx = dx * jnp.minimum(1.0, 0.3 / (jnp.linalg.norm(dx) + 1e-30))
            xn = x.at[:396].add(dx); Fn, gn, Hn = pen(xn); ok = Fn < F
            return tuple(jnp.where(ok, p, q) for p, q in zip((xn, Fn, gn, Hn), (x, F, g, H_))) + (jnp.where(ok, mu * 0.4, mu * 4),)
        return jax.lax.fori_loop(0, 80, body, (x,) + pen(x) + (jnp.asarray(1e-1),))[0]
    X = []
    for i in range(192):
        fam = ['MMMM', 'MMMS', 'MMSS', 'MMMR', 'MMDS', 'MMME'][i % 6]; p = starts.draw_params(rng); p['noise'] = max(p['noise'], 0.02); c, cur = gen.random_start(rng, fam, p)
        for k in range(7, 17): c[:, :, 2 * k - 1:2 * k + 1] += rng.normal(size=(4, 3, 2)) * 0.02 / k ** 2
        X.append(Ep.pack(c, cur))
    X = np.asarray(jax.jit(lambda X: jax.lax.map(feas, X, batch_size=32))(jnp.asarray(np.array(X)))); gj = jax.jit(ge.geometry); des = []
    for x in X:
        c, cur = Ep.to_full(x); m = ge.margins(gj(jnp.asarray(c)))
        if min(float(v) for v in m.values()) > 0: des.append((c, cur))
    return des, Ep


def main():
    os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false')
    import multiprocessing as mp, jax, jax.numpy as jnp
    import coilbase as cb, geom_exact as ge, lm_engine as l1, lm_engine2 as l2, lm_engine3 as l3, gen, starts
    N, out, files = int(sys.argv[1]), sys.argv[2], sys.argv[3:]; rng = np.random.default_rng(777)
    des, Ep = random_admissible(rng); X = range(192); gj = jax.jit(ge.geometry)
    print('admissible by the JAX replica:', len(des), 'of', len(X), flush=True); des = des[:N + 10] + [cb.load_coils(f) for f in files]; nr = len(des) - len(files)
    D = np.asarray(Ep.D); dirs = [[(lambda v: (v[:396].reshape(4, 3, 33), np.r_[0.0, v[396:]]))(rng.normal(size=399) / D) for _ in range(1 if k < nr else 2)] for k in range(len(des))]
    # keep perturbed currents inside the box is not needed: check.resolution() has no box test
    with ProcessPoolExecutor(9, mp_context=mp.get_context('spawn')) as ex: R = list(ex.map(ref, [(c, u, d) for (c, u), d in zip(des, dirs)]))
    ok = [k for k in range(nr) if R[k]['ok']][:N] + [k for k in range(nr, len(des)) if R[k]['ok']]; print('admissible for check.py:', len(ok), '(', sum(k < nr for k in ok), 'random +', sum(k >= nr for k in ok), 'files ); rejected:', [R[k]['msg'] for k in range(len(des)) if not R[k]['ok']], flush=True)
    grids = {'coarse': dict(nq=256, nphi=32, nth=64, qshift=0.0, tshift=0.0), 'fine': dict(nq=512, nphi=64, nth=128, qshift=0.5, tshift=0.5)}; fn = {}
    for g, kw in grids.items():
        E2, E3 = l2.Engine(**kw), l3.Engine(**kw); fn[g] = {'v2.resid_jac': jax.jit(lambda x, E=E2: (lambda r: (r[0] @ r[0], 2 * r[0] @ r[1]))(E.resid_jac(x))), 'v2.hess_J': jax.jit(lambda x, E=E2: E.hess_J(x)[:2]), 'v3.normal(fast)': jax.jit(lambda x, E=E3: E.normal(x)[:2])}
    res = {}; off = {}; geod = {}; steps = {}
    Ex = l3.Engine(ngk=512, nq=128, nphi=20, nth=48, ng=192); lz = Ex.zero_lam(); info = jax.jit(lambda x: Ex.pen_model(x, jnp.ones(8), lz)[3])
    Rr = {g: jax.jit(cb.Resolution(g == 'fine').full) for g in grids}
    def rec(d, k, v): d[k] = max(d.get(k, 0.0), float(v))
    for k in ok:
        c, cur = des[k]; r = R[k]; x = jnp.asarray(np.r_[c.reshape(-1), cur[1:]])
        for gi, g in enumerate(grids):
            fl = Rr[g](jnp.asarray(c), jnp.asarray(cur))
            for a, b in (('J', 'J'), ('raw_flux', 'raw_flux'), ('min_field', 'min_field'), ('max_field', 'max_field')): rec(res, 'reference replica %s %s rel' % (a, g), abs(float(fl[a]) / r[g][b] - 1))
            for nme, f in fn[g].items():
                J, gr = f(x); rec(res, '%s J %s rel' % (nme, g), abs(float(J) / r[g]['J'] - 1)); gr = np.asarray(gr); gn = np.linalg.norm(gr * 1 / D)
                for (dc, du), fd in zip(dirs[k], r['fd']):
                    an = gr @ np.r_[dc.reshape(-1), du[1:]]; v_ = fd[gi]; e = [abs(an - v) / gn for v in (*v_, (100 * v_[1] - v_[0]) / 99)]; kind = 'random' if k < nr else 'files'
                    rec(res, '%s dJ %s vs check.py differences (%s), rel to |grad|, Richardson' % (nme, g, kind), e[2])
                    for h, v in zip(HS, e[:2]): rec(steps, '%s %s %s h=%g' % (nme, g, kind, h), v)
                if nme.startswith('v3'): print('design %s J %.3e |grad| %.2e  %s: deviation by step %s' % (files[k - nr].split('/')[-2] if k >= nr else 'random %d' % k, r[g]['J'], gn, g, ['%.1e' % v for v in e]), flush=True)
        ge_ = gj(jnp.asarray(c)); q = r['geo']['coils']
        for a, b in (('L', 'length_upper'), ('kmax', 'curvature_upper'), ('msc', 'msc_upper'), ('vmin', 'speed_lower'), ('d4', 'fourth_derivative_bound')):
            for i in range(4): rec(geod, 'geom_exact %s rel' % a, abs(float(ge_[a][i]) / q[i][b] - 1))
        rec(geod, 'geom_exact total length rel', abs(float(ge_['Ltot']) / r['geo']['total_length_upper'] - 1)); rec(geod, 'geom_exact intercoil rel', abs(float(jnp.min(ge_['cc'])) / r['geo']['intercoil_lower'] - 1)); rec(geod, 'geom_exact clearance rel', abs(float(jnp.min(ge_['cs'])) / r['geo']['coil_surface_lower'] - 1))
        i3 = info(x); rec(off, 'length', abs(float(jnp.sum(i3['L'])) - r['geo']['total_length_upper'])); rec(off, 'msc', max(abs(float(i3['M'][i]) - q[i]['msc_upper']) for i in range(4))); rec(off, 'curvature', max(abs(float(i3['kmax'][i]) - q[i]['curvature_upper']) for i in range(4)))
        rec(off, 'intercoil', abs(float(i3['dcc']) - r['geo']['intercoil_lower'])); vm = max(float(v) for v in ge_['vmax']); rec(off, 'clearance (engine value - 0.0393 - 0.00307 vmax)', abs(float(i3['dcs']) - ge.SCOV - np.pi / 1024 * vm - r['geo']['coil_surface_lower']))
    lim = {'J': 1e-10, 'dJ': 3e-6, 'geom': 1e-9}
    fail = [k for k, v in {**res, **geod}.items() if v > (lim['dJ'] if 'dJ' in k else lim['geom'] if 'geom' in k else lim['J'])]
    rep = dict(time=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), n_random=sum(k < nr for k in ok), files=files, max_deviation=res, gradient_deviation_by_step=steps, geometry=geod, exploration_engine_offsets=off, fail=fail)
    print(json.dumps(rep, indent=1)); json.dump(rep, open(out, 'w'), indent=1); print('FAILED' if fail else 'PASS')


if __name__ == '__main__': main()
