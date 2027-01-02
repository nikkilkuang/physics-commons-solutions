"""closings that were dropped early (semi_close.py keeps the best ones only), continued at the full limits without any threshold: close_more.py CLOSINGS.npz OUT.npz PHIMIN STEPS
the 128 lowest ones above PHIMIN; OUT: x, phi, viol, semi, flips, tr (phi every 50 iterations)"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, semi
f, out, pmin, steps = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4]); z = np.load(f); k = [i for i in np.argsort(z['phi']) if z['phi'][i] > pmin][:128]; r = np.r_[k, np.repeat(k[:1], 128 - len(k))].astype(int); D = semi.Semi(); O = 0.0 * semi.masks(z['x'][r]); S = D.init(z['x'][r], O, doff=0.0); tr = []; t = time.time()
for it in range(0, steps, 50):
    S, H = D.run(S, 50); tr.append(np.asarray(H['phi'][-1]))
    if (it + 50) % 250 == 0: p = tr[-1][:len(k)]; print('%d its %.0f s  quantiles of log J %s' % (it + 50, time.time() - t, np.round(np.quantile(p, [0, .1, .5, .9]), 3)), flush=True); np.savez(out, x=np.asarray(S['x'])[:len(k)], phi=p, viol=np.asarray(H['viol'][-1])[:len(k)], semi=z['semi'][k], flips=z['flips'][k], fam=z['fam'][k], its=z['its'][k] + it + 50, tr=np.array(tr)[:, :len(k)])
