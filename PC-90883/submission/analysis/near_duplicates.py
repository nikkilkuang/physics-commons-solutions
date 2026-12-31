"""Was the same generated event simulated more than once? Then a validation event would have a training event with nearly the same momenta. Nearest neighbour in the momenta of the two leading tracks, against a control sample:
the same validation events rotated by a random angle about the beam axis (same density, no partner). Half of the training events, 30,000 validation events."""
import numpy as np, time
from scipy.spatial import cKDTree
t0 = time.time(); rng = np.random.default_rng(1)
def two(part):
    d = f'/workspace/cache/{part}/'; nt = np.load(d + 'nt.npy').astype(np.int64); a = np.asarray(np.load(d + 'trk.npy', mmap_mode='r')[:, 1:4], dtype=np.float32); s = np.cumsum(nt) - nt; m = nt >= 2
    return np.concatenate([a[s[m]], a[s[m] + 1]], 1)
T, V = two('train'), two('val'); T = T[rng.random(len(T)) < 0.5]; V = V[rng.choice(len(V), 30000, replace=False)]
f = lambda x: x                                                                     # GeV
tree = cKDTree(T, balanced_tree=False, compact_nodes=False); print(len(T), f'tree {time.time() - t0:.0f} s', flush=True)
phi = rng.uniform(0.5, 2 * np.pi - 0.5, len(V)); c, s = np.cos(phi), np.sin(phi); W = V.copy()
for i in (0, 3): W[:, i], W[:, i + 1] = c * V[:, i] - s * V[:, i + 1], s * V[:, i] + c * V[:, i + 1]
a, b = (tree.query(x, workers=6)[0] for x in (V, W))
for q in (0.001, 0.003, 0.01, 0.02, 0.03, 0.05, 0.1): print(f'nearest training event closer than {q:5.3f} GeV (two momenta): validation {int((a < q).sum())}, rotated control {int((b < q).sum())}')
print('median distance', np.median(a), np.median(b), f'{time.time() - t0:.0f} s')
