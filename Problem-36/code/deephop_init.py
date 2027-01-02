"""start files of deephop.py: deephop_init.py OUT MINIMA.npz:n ... -- DONORS.npz|deepsearch-dir ...     (MINIMA: x, phi or J, src; designs are brought into the frame of the first one; duplicates are dropped)"""
import os, sys
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS'): os.environ.setdefault(_k, '2')
os.environ['JAX_PLATFORMS'] = 'cpu'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, gen, deepgen as dg, deepstat
def read(a):
    f, n = (a.rsplit(':', 1) + ['0'])[:2] if ':' in a else (a, '0')
    if os.path.isdir(f): R, X = deepstat.load(f); p = np.array([r['phi'] for r in R]); s = np.array(['%s:%d' % (f, r['id']) for r in R]); g = np.array([r['group'] for r in R])
    else: z = np.load(f, allow_pickle=True); X = z['x']; p = z['phi'] if 'phi' in z.files else np.log(z['J']); s = z['src'] if 'src' in z.files else np.array(['%s:%d' % (f, k) for k in range(len(X))]); g = z['group'] if 'group' in z.files else np.array([''] * len(X))
    o = np.argsort(p); o = o[:int(n)] if int(n) else o; return X[o], p[o], s[o], g[o]
if __name__ == '__main__':
    out = sys.argv[1]; k = sys.argv.index('--'); os.makedirs(out, exist_ok=True); A = [read(a) for a in sys.argv[2:k]]; X, P, S = (np.concatenate([a[q] for a in A]) for q in range(3)); o = np.argsort(P); X, P, S = X[o], P[o], S[o]; c0, u0 = dg.split(X[0]); fr = lambda x: dg.join(*gen.align(c0, u0, *dg.split(x))[:2]); Y, Q, T = [], [], []
    for x, p, s in zip(X, P, S):
        y = fr(x)
        if any(abs(p - q) < 8e-4 and np.sqrt((dg.dist(y, z)[:, 0] ** 2).mean()) < 1.2e-3 for z, q in zip(Y, Q)): continue
        Y.append(y); Q.append(p); T.append(str(s))
    E = [read(a) for a in sys.argv[k + 1:]]; DX, DP, DS, _ = (np.concatenate([e[q] for e in E]) for q in range(4)); m = np.isfinite(DX).all(1) & (DP < float(os.environ.get('DMAX', '-21.8'))); DX = np.array([fr(x) for x in DX[m]]); np.savez(out + '/ref.npz', x=np.array(Y), phi=np.array(Q), src=np.array(T), dx=DX, dphi=DP[m], dsrc=DS[m]); print(len(Y), 'minima', np.round(Q[:10], 5), T[:6], '|', len(DX), 'donors')
