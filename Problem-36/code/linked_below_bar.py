"""claim of the report: every set of this search with Q below the best known value has linked coils.  A coil with a net turn around the machine axis is always linked with its own image (docs/unlinked.md), so only the sets in which no coil has
such a turn have to be examined: link numbers of all pairs of the sixteen coils.   Sets: the end designs of all deep runs (list of semi_pool.py, values at the full limits in runs/semi_s/closed_raw.npz) and all later closings.
-> analysis/linked_below_bar.json      usage: linked_below_bar.py"""
import os, sys, glob, json, math
os.environ['JAX_PLATFORMS'] = 'cpu'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.chdir('/workspace')
import numpy as np, coilbase as cb, fineclass, gather
W = '/workspace/'; src = open('code/semi_pool.py').read(); pat = src[src.index("for f in sorted("):src.index(":\n    try: x = np.load(f")]; FILES = eval(pat[len("for f in "):], dict(glob=glob, W=W)); X = []
for f in FILES:
    try: x = np.atleast_2d(np.load(f, allow_pickle=True)['x']).astype(float)
    except Exception: continue
    if x.shape[1] == 399: X.append(x)
X = np.concatenate(X); X = X[np.isfinite(X).all(1) & (np.abs(X[:, 396:]).max(1) < 4)]; q = np.load('runs/semi_s/closed_raw.npz'); P, V = q['P'], q['V']; print(len(X), 'designs in the files,', len(P), 'values'); assert len(X) == len(P); n0 = len(X)
E = [np.load(f) for f in sorted(glob.glob('runs/th_calib/semi_close*.npz') + ['runs/th_calib/close_more.npz', 'runs/th_calib/patient_reopen.npz', 'runs/th_calib/class_survey.npz']) if os.path.basename(f) != 'semi_close1.npz']; E = [(z['x'].reshape(-1, 399), z['phi'].reshape(-1), z['viol'].reshape(-1)) for z in E if 'viol' in z.files and 'x' in z.files]
X, P, V = np.concatenate([X] + [e[0] for e in E]), np.concatenate([P] + [e[1] for e in E]), np.concatenate([V] + [e[2] for e in E]); lim = math.log(4.85282e-10 / 1.01); k = np.where((P < lim) & (V < 3e-3))[0]; w = np.concatenate([np.asarray(fineclass.windings_fast(X[k[i:i + 2000]])) for i in range(0, len(k), 2000)]); q0 = np.abs(w[:, :, 1]).max(1) == 0
print('%d closed designs (%d of them in later files), %d below J = %.3e, %d of these without any coil with a net turn around the axis' % (len(X), len(X) - n0, len(k), math.exp(lim), q0.sum())); b = cb.basis(512)[0]; S = np.diag([1.0, -1.0, -1.0]); im = [np.diag([(-1.0) ** j, (-1.0) ** j, 1.0]) @ (S if s else np.eye(3)) for j in range(2) for s in (0, 1)]
def link(a, b):
    da, db = np.roll(a, -1, 0) - a, np.roll(b, -1, 0) - b; r = (a + da / 2)[:, None] - (b + db / 2)[None]; return ((r * np.cross(da[:, None], db[None])).sum(-1) / (r * r).sum(-1) ** 1.5).sum() / (4 * np.pi)
R = []
for i in k[q0][np.argsort(P[k[q0]])]:
    g = np.einsum('nk,ijk->inj', b, X[i][:396].reshape(4, 3, 33)); A = [g[a] @ M.T for a in range(4) for M in im]; L = np.array([link(A[p], A[t]) for p in range(16) for t in range(p + 1, 16)]); R.append(dict(J=math.exp(P[i]), cls=str(gather.label(X[i][None])[0]), linked_pairs=int((np.rint(L) != 0).sum()), deviation=float(np.abs(L - np.rint(L)).max())))
json.dump(dict(closed=len(X), below=int(len(k)), without_turns=int(q0.sum()), rows=R), open('analysis/linked_below_bar.json', 'w'), indent=1)
import collections; print('linked pairs: designs', sorted(collections.Counter(r['linked_pairs'] for r in R).items())); [print(r) for r in R[:5]]; print('designs with no linked pair:', [r for r in R if r['linked_pairs'] == 0])
