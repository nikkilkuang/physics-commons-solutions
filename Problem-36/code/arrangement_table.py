"""for every family of ghost minima: best design at the full limits in the arrangement of the submission and best one in any other arrangement, from the closings whose end designs are stored (code/patient.py, code/patient_new.py, code/twin_closings.py)
and the closings of the survey and the basin-hopping between ghost minima (min_*.npz).  Arrangement of the submission: distance of the coil descriptors below DNEAR.   -> analysis/arrangements.json"""
import os, sys, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.environ['JAX_PLATFORMS'] = 'cpu'; os.chdir('/workspace')
import numpy as np, gen, gather, family_table as ft, ghosthop
DNEAR = 0.07; a = json.load(open('submission/coils.json')); s = np.r_[np.array(a['coils']).ravel(), np.array(a['currents'])[1:]]; ds = gen.desc(s[None]); T = {}; n = {}
def add(k, x, p, v, src):
    if not (v < 3e-3 and np.isfinite(p) and p > -22.9): return
    d = float(gen.ddist(gen.desc(np.asarray(x)[None])[0], ds).min()); t = T.setdefault(int(k), {}); w = 'same' if d < DNEAR else 'other'
    if w not in t or p < t[w]['phi']: t[w] = dict(phi=round(float(p), 4), d=round(d, 3), cls=str(gather.label(np.asarray(x)[None])[0]), L=np.round(gen.lengths(np.asarray(x)[None])[0], 2).tolist(), src=src)
for f in sorted(glob.glob('runs/th_calib/patient*.npz')) + sorted(glob.glob('runs/th_calib/twin*.npz')):
    z = np.load(f, allow_pickle=True)
    if 'x' not in z.files or 'fam' not in z.files: print('no designs in', f); continue
    o = np.argsort(z['phi']); n[os.path.basename(f)] = len(o); [add(z['fam'][i], z['x'][i], z['phi'][i], z['viol'][i], '%s:%d' % (os.path.basename(f), i)) for i in o if z['phi'][i] < -20]
X, P, I = ghosthop.load(ft.SRC); H = ghosthop.Hop(1, 0, ft.SRC, 'runs/gr_a/pool.npz', nlib=100); fam = {i: k for k, f in enumerate(H.F) for i in f}; name = {m: i for i, m in enumerate(I)}
for d in ft.SRC:
    for f in glob.glob(d + '/min_*.jsonl'):
        z = np.load(f[:-5] + 'npz')
        for k, l in enumerate(open(f)):
            r = json.loads(l); g = '%s:%s' % (d, r['a']); q = r['a'][1:] if r['a'][0] == 'g' else r['a']
            m = '%s:g%s' % (d, q)
            if m in name and name[m] in fam: add(fam[name[m]], z['x'][k], r['phi'], r.get('viol', 0), '%s:%s:%d' % (d, f.split('min_')[-1][:-6], k))
K = sorted(T); json.dump(dict(dnear=DNEAR, families={k: T[k] for k in K}, files=n), open('analysis/arrangements.json', 'w'), indent=1)
for k in K: print('%2d  %s' % (k, '   '.join('%s: %.4f (J %.2e, distance %.2f, %s, %s, %s)' % (w, t['phi'], np.exp(t['phi']), t['d'], t['cls'], t['L'], t['src']) for w, t in T[k].items())))
