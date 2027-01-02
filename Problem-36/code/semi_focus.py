"""parents file for semi_hop.py with the weight on chosen minima:  semi_focus.py OUT.npz SHARE RUN[,RUN...] PHIMAX [RADIUS]
all different minima below -21.0 of both relaxed landscapes; the new minima (why 3) below PHIMAX of the given deep runs (runs/sp_k41 ...), and every other minimum within RADIUS (descriptor distance, default 0) of them, get SHARE of the weight together (value scale 0.15 and even, half each), all others the rest (scale 0.35 and even)"""
import os, sys, glob
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS'): os.environ.setdefault(_k, '2')
os.environ['JAX_PLATFORMS'] = 'cpu'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, gen, gather
out, share, runs, pmax = sys.argv[1], float(sys.argv[2]), [os.path.abspath(r) for r in sys.argv[3].split(',')], float(sys.argv[4]); rad = float(sys.argv[5]) if len(sys.argv) > 5 else 0.0; X, P, N = [], [], []
for f in ['/workspace/runs/th_calib/semi1.npz'] + sorted(glob.glob('/workspace/runs/sm_*/semi.npz')) + sorted(glob.glob('/workspace/runs/sp_*/semi.npz')):
    z = np.load(f); ok = (z['phi'] < -21.0) & (z['viol'] < 3e-3) & (np.isin(z['why'], (2, 3)) if 'why' in z.files else True); X.append(z['x'][ok]); P.append(z['phi'][ok]); N.append((z['why'][ok] == 3) & (z['phi'][ok] < pmax) if os.path.dirname(f) in runs else np.zeros(int(ok.sum()), bool))
X, P, N = np.concatenate(X), np.concatenate(P), np.concatenate(N); D = gen.desc(X); R = []
for i in np.argsort(P):
    if all(gen.ddist(D[i], D[r][None]).min() > 0.05 or abs(P[i] - P[r]) > 0.03 for r in R): R.append(i)
R = np.array(R); n = N[R].copy(); n |= np.array([rad > 0 and n.any() and gen.ddist(D[r], D[R[n]]).min() < rad for r in R]); p = P[R]; w = np.zeros(len(R))
for m, s, t in ((n, share, 0.15), (~n, 1 - share, 0.35)): v = np.exp((p[m].min() - p[m]) / t); w[m] = s * (0.5 * v / v.sum() + 0.5 / m.sum())
e = {k.lower(): 1 for k in ('MORE', 'WOB') if os.environ.get(k)}; np.savez(out, x=X[R], phi=p, w=w, **e); print(len(R), 'minima,', int(n.sum()), 'in focus')
for i in np.where(n)[0]: print('%.3f weight %.3f %s L %s I %s' % (p[i], w[i], gather.label(X[R[i]][None])[0], np.round(gen.lengths(X[R[i]][None])[0], 2), np.round(X[R[i]][396:], 2)))
