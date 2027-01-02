"""which true designs belong to which ghost funnel?  Every design of the given archives (true limits) is relaxed without the coil-coil limit and assigned to the clusters of ghost designs.
usage: ghostmap.py OUT.npz NTRUE TRUE.npz[,TRUE2.npz...] GHOSTRUN[,GHOSTRUN2...]"""
import os, sys, json, glob, time
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, evo5, gen
from evo5 import Pool, make_step, le
out, nt = sys.argv[1], int(sys.argv[2]); X, F = [], []
for f in sys.argv[3].split(','):
    z = np.load(f); X.append(z['x']); F += [m['F'] for m in json.loads(str(z['meta']))]
X, F = np.concatenate(X), np.array(F); D = gen.desc(X); keep = []
for i in np.argsort(F):
    if not np.isfinite(X[i]).all(): continue
    if not keep or gen.ddist(D[i], D[keep]).min() > 0.12: keep.append(i)
    if len(keep) >= nt: break
X, F, D = X[keep], F[keep], D[keep]; XG, FG = [], []
for r in sys.argv[4].split(','):
    for f in sorted(glob.glob(r + '/export_*.npz')): z = np.load(f); XG.append(z['x']); FG += [m['F'] for m in json.loads(str(z['meta']))]
XG, FG = np.concatenate(XG), np.array(FG); DG = gen.desc(XG); left = np.argsort(FG).tolist(); C = []
while left and FG[left[0]] < -21.8: i = left[0]; d = gen.ddist(DG[i], DG[left]); left = [j for j, v in zip(left, d) if v >= 0.2]; C.append(i)
E = le.Engine(ngk=512, nq=128, nphi=20, nth=48, ng=192, M0=5.345, K0=5.24, dcc=0.0); step = make_step(E); B = 192; P = Pool(E, B); R, FR = X.copy(), np.zeros(len(X))
for a in range(0, len(X), B):
    m = min(B, len(X) - a); P.clear(); P.load(range(m), [(X[a + i], dict(tr=[]), 0) for i in range(m)])
    for _ in range(30): P.dispatch(step); f = P.collect()
    FR[a:a + m] = f[:m]; R[a:a + m] = np.asarray(P.s['x'])[:m]; print(a + m, 'relaxed, best', np.round(np.sort(FR[:a + m])[:5], 2), flush=True)
DR = gen.desc(R); own = np.full(len(X), -1); dist = np.zeros(len(X))
for i in range(len(X)): d = gen.ddist(DR[i], DG[C]); k = int(d.argmin()); own[i], dist[i] = (k if d[k] < 0.3 else -1), d[k]
np.savez(out, x=X, F=F, xg=R, Fg=FR, own=own, dist=dist, xc=XG[C], Fc=FG[C])
for k in range(len(C)):
    s = np.where(own == k)[0]
    if FG[C[k]] < -22.3 or len(s): print('ghost %3d F_g %.2f lengths %s: true designs %3d best %s  their relaxed F_g %s' % (k, FG[C[k]], np.round(np.sort(DG[C[k]][:, 0])[::-1], 2), len(s), np.round(F[s][:5], 2), np.round(FR[s][:5], 2)))
s = np.where(own < 0)[0]; print('not assigned: %d, best true %s relaxed %s distances %s' % (len(s), np.round(F[s][:12], 2), np.round(FR[s][:12], 2), np.round(dist[s][:12], 2)))
