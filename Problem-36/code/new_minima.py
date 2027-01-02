"""lowest designs of a deep phase (semi_deep.py) that were not recognised as known: new_minima.py RUN N.  Each is compared with the complete list of minima of both relaxed landscapes (runs/th_calib/semi1.npz, runs/sm_*, runs/sp_*, without RUN itself):
'variant' = descriptor distance below 0.05 and value within 0.05 of a known one, 'NEW' = anything else.  (Until 20:50 UTC on 1 Jan this program compared with the 90 minima of runs/tabu_semi.npz only.)"""
import os, sys, glob, json; os.environ['JAX_PLATFORMS'] = 'cpu'; os.environ['OPENBLAS_NUM_THREADS'] = '2'; sys.path.insert(0, '/workspace/code')
import numpy as np, gen, gather, ghostramp as gr
d = os.path.abspath(sys.argv[1]); z, p = np.load(d + '/semi.npz'), np.load(d + '/pool.npz'); w, phi = z['why'], z['phi']; KX, KP = [], []
for f in ['/workspace/runs/th_calib/semi1.npz'] + sorted(glob.glob('/workspace/runs/sm_*/semi.npz')) + sorted(glob.glob('/workspace/runs/sp_*/semi.npz')):
    if os.path.dirname(f) == d: continue
    q = np.load(f); ok = (q['phi'] < -21.0) & (q['viol'] < 3e-3) & (np.isin(q['why'], (2, 3)) if 'why' in q.files else True); KX.append(q['x'][ok]); KP.append(q['phi'][ok])
KP = np.concatenate(KP); K = gen.desc(np.concatenate(KX)); s = json.load(open('/workspace/submission/coils.json')); ds = gen.desc(np.r_[np.array(s['coils']).ravel(), np.array(s['currents'])[1:]][None])[0]
for i in [i for i in np.argsort(phi) if w[i] >= 2][:int(sys.argv[2])]:
    D = gen.desc(z['x'][i][None])[0]; e = gen.ddist(D, K); j = int(e.argmin()); v = (e < 0.05) & (np.abs(KP - phi[i]) < 0.05); j = int(np.where(v)[0][np.argmin(e[v])]) if v.any() else j; ks = gr.crossings(z['x'][i][:396].reshape(4, 3, 33))[0]
    print('%s %.4f viol %.1e its %d why %d  d(sub) %.3f  nearest known %.3f at %.3f  %s L %s I %s src %s F0 %.2f crossings %s' % ('variant' if v.any() else 'NEW    ', phi[i], z['viol'][i], z['its'][i], w[i], gen.ddist(D, ds[None]).min(), KP[j], e[j], gather.label(z['x'][i][None])[0], np.round(gen.lengths(z['x'][i][None])[0], 2), np.round(z['x'][i][396:], 2), p['src'][i], p['F'][i], [(a['i'], a['j'], a['G'], round(a['d'], 3)) for a in ks]))
