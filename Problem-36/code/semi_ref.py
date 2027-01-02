"""other reference coils: the limits 0.5 ... 1.5 of the relative currents refer to the first coil of the file, and no continuous descent can change which coil that is.  Every different semi-ghost minimum below PHIMAX is started again with each of the
other three coils in the first place (currents cut to the allowed range).      CUDA_VISIBLE_DEVICES=g python semi_ref.py OUTDIR PHIMAX   -> OUTDIR/pool.npz (x, F, src) for semi_deep.py"""
import os, sys, glob
os.environ['JAX_PLATFORMS'] = 'cpu'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, gen
d, pmax = sys.argv[1], float(sys.argv[2]); X, P = [], []
for f in ['/workspace/runs/th_calib/semi1.npz'] + sorted(glob.glob('/workspace/runs/sm_*/semi.npz')):
    z = np.load(f); ok = (z['phi'] < pmax) & (z['viol'] < 3e-3) & (np.isin(z['why'], (2, 3)) if 'why' in z.files else True); X.append(z['x'][ok]); P.append(z['phi'][ok])
X, P = np.concatenate(X), np.concatenate(P); D = gen.desc(X); R = []
for i in np.argsort(P):
    if all(gen.ddist(D[i], D[r][None]).min() > 0.05 or abs(P[i] - P[r]) > 0.03 for r in R): R.append(i)
Y, F, S = [], [], []
for r in R:
    c = X[r][:396].reshape(4, 3, 33); I = np.r_[1.0, X[r][396:]]
    for j in range(1, 4):
        o = [j] + [k for k in range(4) if k != j]; q = np.clip(I[o] / I[j], 0.5, 1.5); Y.append(np.r_[c[o].ravel(), q[1:]]); F.append(P[r]); S.append('ref %.3f coil %d, currents %s' % (P[r], j, '/'.join('%.2f' % v for v in q)))
os.makedirs(d, exist_ok=True); np.savez(d + '/pool.npz', x=np.array(Y), F=np.array(F), src=np.array(S)); print(len(R), 'minima,', len(Y), 'starts')
