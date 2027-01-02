"""The batched engine (deep.py), the exact polisher (polish7.py) and the exploration engine on the grids of the search (lm_engine3.py) against the functions of /task/check.py itself: no replica in between.
Designs: N random admissible ones (validate_all.random_admissible, accepted by check.geometry and check.resolution) and every registered design (candidates/*/coils.json).
  values:     J at both resolutions; length, curvature, mean-square curvature, separation, clearance, speed, fourth derivative from check.geometry
  gradient:   dJ/dx along a random direction against central differences of check.resolution at both resolutions (steps 1e-6 and 1e-7, Richardson), relative to |grad J| in the scaled variables
The Jacobians of the constraints are compared with differences of these same constraint values in validate_deep.py and validate_polish3.py.
usage: CUDA_VISIBLE_DEVICES=g python validate_direct.py N OUT.json [NPROC]       (values of check.py are kept in analysis/check_reference.npz, key = sha256 of the numbers)
environment: FILES=a.json,b.json  other designs instead of the registered ones (side results: analysis/validation_side.json)"""
import os, sys, json, time, glob, hashlib
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '1')
W = '/workspace/'; sys.path.insert(0, W + 'code')
import numpy as np
from concurrent.futures import ProcessPoolExecutor
HS = (1e-6, 1e-7); REF = W + 'analysis/check_reference.json'
key = lambda c, u: hashlib.sha256(np.r_[np.asarray(c, float).ravel(), np.asarray(u, float)].tobytes()).hexdigest()


def direction(k): return np.random.default_rng([31, int(k[:12], 16)]).normal(size=399) / np.r_[np.tile(np.r_[1.0, np.repeat(np.arange(1, 17), 2) ** 2.0], 12), np.ones(3)]


def ref(a):
    """everything from check.py; a = (key, coils, currents)"""
    import validate_all as va; k, c, u = a; c, u = np.array(c), np.array(u); ck = va.load_chk(); m = ck.load_target()
    try: g = ck.geometry(c, m); r = [ck.resolution(c, u, m, f) for f in (False, True)]; ck.convergence(*r)
    except Exception as e: return k, dict(ok=False, msg=str(e))
    d = direction(k); dc, du = d[:396].reshape(4, 3, 33), np.r_[0.0, d[396:]]; fd = [[(ck.resolution(c + h * dc, u + h * du, m, f)['J'] - ck.resolution(c - h * dc, u - h * du, m, f)['J']) / (2 * h) for h in HS] for f in (False, True)]
    return k, dict(ok=True, geometry=g, J=[q['J'] for q in r], raw_flux=[q['raw_flux'] for q in r], fd=fd)


def main():
    import multiprocessing as mp, jax, jax.numpy as jnp, validate_all as va, coilbase as cb, deep, polish7 as p7, lm_engine3 as l3
    N, out, np_ = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 4; files = os.environ['FILES'].split(',') if os.environ.get('FILES') else sorted(glob.glob(W + 'candidates/*/coils.json')); C = json.load(open(REF)) if os.path.exists(REF) else {}
    des = [('random %d' % i, c, u) for i, (c, u) in enumerate(va.random_admissible(np.random.default_rng(777))[0][:N + 10])] + [(f.split('/')[-2], *cb.load_coils(f)) for f in files]; todo = [(key(c, u), np.asarray(c).tolist(), np.asarray(u).tolist()) for _, c, u in des if key(c, u) not in C]; t = time.time()
    if todo:
        with ProcessPoolExecutor(np_, mp_context=mp.get_context('spawn')) as ex:
            for k, r in ex.map(ref, todo): C[k] = r; json.dump(C, open(REF, 'w'))
        print('check.py evaluated on %d designs, %.0f s' % (len(todo), time.time() - t), flush=True)
    ra = [d for d in des if d[0].startswith('random') and C[key(d[1], d[2])]['ok']][:N]; fi = [d for d in des if not d[0].startswith('random')]; bad = [d[0] for d in fi if not C[key(d[1], d[2])]['ok']]; assert not bad, bad
    D = deep.Deep(); nod = jax.jit(D.nodes); con = jax.jit(D.contacts); fld = jax.jit(D.field); rj = jax.jit(D.F.resid_jac_fast); P = p7.Polisher(); dv = {}; w_ = np.r_[np.tile(np.r_[1.0, np.repeat(np.arange(1, 17), 2) ** 2.0], 12), np.ones(3)]
    EX = {'grid of the search (128 nodes, 20 x 48)': l3.Engine(ngk=512, nq=128, nphi=20, nth=48, ng=192), 'coarse grid of the search (96 nodes, 16 x 36)': l3.Engine(ngk=256, nq=96, nphi=16, nth=36, ng=128)}; ex_ = {k: (jax.jit(E.normal), jax.jit(lambda x, E=E: E.pen_model(x, jnp.ones(8), E.zero_lam())[3])) for k, E in EX.items()}; rows = []
    def note(g, k, kind, v): a = dv.setdefault(g, {}).setdefault(k, {}); a.setdefault(kind, []).append(float(v))
    for name, c, u in ra + fi:
        k = key(c, u); r = C[k]; x = jnp.asarray(np.r_[np.asarray(c).ravel(), np.asarray(u)[1:]]); q = r['geometry']; qc = q['coils']; kind = 'random' if name.startswith('random') else 'registered'; d = direction(k); fd = [(100 * f[1] - f[0]) / 99 for f in r['fd']]
        def grad(g, gr):
            gr = np.asarray(gr); gn = np.linalg.norm(gr / w_)
            for n, v in zip(('coarse', 'fine'), fd): note(g, 'gradient of J against differences of check.py, %s grid, relative to |grad J|' % n, kind, abs(float(gr @ d) - v) / gn)
        # exact polisher
        P.setup(np.asarray(x)); J, lag, e = P.f_eval(x); e = dict(P.full(x), **e); G = 'exact polisher polish7.py'
        for n, v in zip(('coarse', 'fine'), r['J']): note(G, 'J, %s grid of check.py, relative' % n, kind, abs(float(J) / v - 1))
        for n, v, z in (('total length (m)', float(e['Ltot']), q['total_length_upper']), ('coil-coil separation (m)', float(jnp.min(e['cc'])), q['intercoil_lower']), ('coil-plasma clearance (m)', float(jnp.min(e['cs'])), q['coil_surface_lower'])): note(G, n, kind, abs(v - z))
        for n, a, b in (('curvature (/m)', 'kmax', 'curvature_upper'), ('mean-square curvature (/m2)', 'msc', 'msc_upper'), ('smallest speed (m/rad)', 'vmin', 'speed_lower'), ('fourth-derivative bound', 'd4', 'fourth_derivative_bound')): note(G, n, kind, max(abs(float(e[a][i]) - qc[i][b]) for i in range(4)))
        grad(G, lag['gJ'])
        # batched engine
        G = 'batched engine deep.py'; cj = x[:396].reshape(4, 3, 33); n_ = nod(cj); cm, sc = con(cj, n_); R, lk = fld(x); R2, A, AI, _ = rj(x); J = float(jnp.sum(R * R))
        for n, v in zip(('coarse', 'fine'), r['J']): note(G, 'J, %s grid of check.py, relative' % n, kind, abs(J / v - 1))
        for n, v, z in (('total length (m)', float(jnp.sum(n_['L'] + n_['err'])), q['total_length_upper']), ('coil-coil separation (m)', float(jnp.min(cm)) if np.ndim(cm) else float(cm), q['intercoil_lower'])): note(G, n, kind, abs(v - z))
        for n, a, b in (('curvature (/m)', 'kmax', 'curvature_upper'), ('mean-square curvature (/m2)', 'M', 'msc_upper'), ('fourth-derivative bound', 'd4', 'fourth_derivative_bound')): note(G, n, kind, max(abs(float(jnp.max(n_[a][i])) - qc[i][b]) for i in range(4)))
        note(G, 'smallest speed (m/rad)', kind, max(abs(float(jnp.min(n_['vlo'][i])) - qc[i]['speed_lower']) for i in range(4))); grad(G, 2 * (R2 @ jnp.concatenate([A.reshape(len(R2), 396), AI], 1)))
        # exploration engine on its own grids
        for g, (f, h) in ex_.items():
            G = 'exploration engine lm_engine3.py, ' + g; J, gr = f(x)[:2]; i3 = h(x)
            for n, v in zip(('coarse', 'fine'), r['J']): note(G, 'J, %s grid of check.py, relative' % n, kind, abs(float(J) / v - 1))
            note(G, 'total length (m)', kind, abs(float(jnp.sum(i3['L'])) - q['total_length_upper'])); note(G, 'mean-square curvature (/m2)', kind, max(abs(float(i3['M'][i]) - qc[i]['msc_upper']) for i in range(4))); note(G, 'curvature (/m)', kind, max(abs(float(i3['kmax'][i]) - qc[i]['curvature_upper']) for i in range(4))); note(G, 'coil-coil separation (m)', kind, abs(float(i3['dcc']) - q['intercoil_lower'])); grad(G, gr)
        rows.append(name); print('%-36s done, %.0f s' % (name, time.time() - t), flush=True)
    S = {g: {k: {kind: dict(largest=max(v), median=float(np.median(v)), n=len(v)) for kind, v in a.items()} for k, a in A.items()} for g, A in dv.items()}; json.dump(dict(time=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), random=len(ra), registered=len(fi), engines=S), open(out, 'w'), indent=1)
    for g, A in S.items():
        print(g)
        for k, a in A.items(): print('   %-95s %s' % (k, '   '.join('%s: %.1e (median %.1e)' % (kind, v['largest'], v['median']) for kind, v in a.items())))


if __name__ == '__main__': main()
