"""audit every admission rule of check.py for the best designs of the archives (exact functions of check.py, no polishing):
prints which rule, if any, rejects a design apart from the small constraint violations that exact polishing removes.
usage: audit.py archive.json|npz [n]"""
import os, sys, json, importlib.util
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS'): os.environ.setdefault(_k, '1')
import numpy as np
spec = importlib.util.spec_from_file_location('chk', '/task/check.py'); chk = importlib.util.module_from_spec(spec); spec.loader.exec_module(chk); modes = chk.load_target()


def audit(c, cur):
    o = {}
    o['max|coef|<=3'] = np.abs(c).max(); o['currents'] = (cur.min(), cur.max())
    h = np.pi / chk.GEOM_N; step = 2 * np.pi / chk.POLYGON_N; polys = []; sag = []
    for i, ci in enumerate(c):
        k = np.arange(1, 17); amp = np.linalg.norm(ci[:, 1::2], axis=0) + np.linalg.norm(ci[:, 2::2], axis=0); d4 = amp @ k ** 4; v, a, w = (chk.curve(ci, chk.GEOM_N, d) for d in (1, 2, 3))
        sp = np.linalg.norm(v, axis=1); jerk = np.linalg.norm(w, axis=1).max() + d4 * h; acc = np.linalg.norm(a, axis=1).max() + jerk * h; p = chk.curve(ci, chk.POLYGON_N); polys.append(p); sag.append(acc * step ** 2 / 8)
        for n, val, f in (('D4<=5000', d4, max), ('speed<=4', sp.max(), max), ('speed>=0.1', sp.min(), min), ('monotone speed-acc*step>0', (sp - acc * h).min() - acc * step, min), ('self distance - 2 sag > 0', chk.polygon_distance(p, p, True) - 2 * sag[-1], min)):
            o[n] = val if n not in o else f(o[n], val)
    A, B = chk.resolution(c, cur, modes, False), chk.resolution(c, cur, modes, True)
    o['normalised current<=2 MA'] = cur.max() * 0.1 * A['normalization']; o['min field>=0.2'] = A['min_field']; o['max field<=5'] = A['max_field']; o['J coarse/fine rel. diff<=0.005'] = abs(A['J'] / B['J'] - 1); o['flux rel. diff<=1e-6'] = abs(A['raw_flux'] / B['raw_flux'] - 1); o['J'] = A['J']
    return o


if __name__ == '__main__':
    f = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    if f.endswith('.npz'): z = np.load(f); M = json.loads(str(z['meta'])); L = [dict(m, x=x) for m, x in zip(M, z['x'])]
    else: L = json.load(open(f))
    seen = {}
    for e in L:
        k = e.get('fid', e.get('niche'))
        if k in seen or len(seen) >= n: continue
        seen[k] = 1; x = np.array(e['x'])
        try: print(e.get('niche'), 'F %.3f' % e['F'], {k: (np.round(v, 4).tolist() if isinstance(v, tuple) else float('%.4g' % v)) for k, v in audit(x[:396].reshape(4, 3, 33), np.r_[1, x[396:]]).items()}, flush=True)
        except Exception as ex: print(e.get('niche'), 'F %.3f' % e['F'], 'check.py raises:', ex, flush=True)
