"""pool for race7.py with a fixed number of start designs per class of coil types, mutually different by more than RHO in the descriptor of gen.desc
usage: balanced_pool.py OUT.npz RHO "LABEL=N" ...      (labels as in analysis/known_true_classes.npz)"""
import os, sys
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS'): os.environ.setdefault(_k, '2')
os.environ['JAX_PLATFORMS'] = 'cpu'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, gen
z = np.load('analysis/known_true.npz'); q = np.load('analysis/known_true_classes.npz'); o = q['order']; F, X, D, lab = z['F'][o], z['x'][o], z['D'][o], q['label']; rho = float(sys.argv[2]); I, C = [], []
for a in sys.argv[3:]:
    l, n = a.split('='); w = np.where(lab == l)[0]; w = w[np.argsort(F[w])]; keep = []
    for i in w:
        if len(keep) >= int(n): break
        if not keep or gen.ddist(D[i], D[np.array(keep)]).min() > rho: keep.append(i)
    print('%-20s %4d designs, F %.2f ... %.2f' % (l, len(keep), F[keep[0]], F[keep[-1]])); I += keep; C += [l] * len(keep)
np.savez(sys.argv[1], x=X[I], F=F[I], cls=np.array(C), src=np.array(['analysis/known_true.npz:%d' % o[i] for i in I]))
