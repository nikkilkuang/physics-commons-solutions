"""Precision of data.triple_vertex in 32 bits: against the same function in 64 bits (training file)."""
import sys, torch
sys.path.insert(0, '/workspace/code'); torch.set_num_threads(6)
from data import Store, triple_vertex, SPOT
c = dict(pairs=True, vertex=True, no_id=False, comp=False, spot=True, sig=True, vfit=True, pid_log=True, zx=True)
S = Store.cached('/workspace/cache/train', 'cpu', c, 20000)
idx = torch.nonzero(S.nt >= 3)[:4000, 0]
x, k, m, g, _ = S.batch(idx, 11)
spot = torch.tensor([*SPOT, 0.0])
a, b = triple_vertex(g, k, spot), triple_vertex(g.double(), k, spot.double())
use = (b.abs().sum(-1) > 0)
d = (a - b).abs()[use]
print(len(d), 'triples; largest difference per feature', d.max(0)[0].tolist()); print('99.9 % quantile', [float(torch.sort(d[:, i])[0][int(.999 * len(d))]) for i in range(a.shape[-1])])
print('finite', bool(torch.isfinite(a).all()), 'range', a.amin((0, 1, 2, 3)).tolist(), a.amax((0, 1, 2, 3)).tolist())
s = a; print('symmetric in the tracks', float((s - s.transpose(1, 2)).abs().max()), float((s - s.transpose(2, 3)).abs().max()))
