"""Does a trained network use the three-track vertices already? For every class of vertices: true asymmetry of (-charge of the vertex) x flavour, and the one the network predicts.
What the network misses, as a gain in D^2: sum over the classes of N (true - predicted)^2 / events. Validation file, predictions of a trial."""
import sys, numpy as np, torch
sys.path.insert(0, '/workspace/code'); torch.set_num_threads(8)
from data import Store, triple_vertex, SPOT
name, n = sys.argv[1], int(sys.argv[2])
c = dict(pairs=True, vertex=True, no_id=False, comp=False, spot=True, sig=True, vfit=True, pid_log=True, zx=True)
S = Store.cached('/workspace/cache/val', 'cpu', c, n)
z = torch.from_numpy(np.load(f'/workspace/runs/trials/{name}/val_logit.npy')[:n]).double()
y = S.y.double() * 2 - 1
ks = torch.linspace(.8, 1.0, 21); k = ks[torch.stack([torch.nn.functional.softplus(-y * z * k).mean() for k in ks]).argmin()]
r = torch.tanh(k * z / 2)
print('events', n, 'k', float(k), 'eps (quadratic)', float(1 - ((y - r) ** 2).mean()))
spot = torch.tensor([*SPOT, 0.0])
ed = torch.tensor([4., 15, 50, 300]); ce = torch.tensor([2., 6, 15])
T = torch.zeros(4 * 5 * 2 * 5 * 2, 4, dtype=torch.float64)
idx = torch.nonzero(S.nt >= 3)[:, 0]
i, j, l = torch.combinations(torch.arange(1, 11), 3).T
for part in idx.split(8000):
    x, kd, m, g, _ = S.batch(part, 11)
    f = triple_vertex(g, kd, spot)[:, i, j, l]
    q = g[..., 6]; Q = q[:, i] + q[:, j] + q[:, l]
    one = (kd[:, i] == 1) & (kd[:, j] == 1) & (kd[:, l] == 1) & (Q.abs() == 1)
    un = lambda t: torch.exp(t * 3) - .1
    b = torch.bucketize(un(f[..., 0]), ce) * 100 + torch.bucketize(un(f[..., 3]), ed) * 20 + (f[..., 4] <= 0) * 10 + torch.bucketize(un(f[..., 6]), ed) * 2 + (f[..., 7] <= 0)
    s = -Q.sign().double()
    b, a1, a2 = b[one], (s * y[part][:, None])[one], (s * r[part][:, None])[one]
    v = ((1 - r[part] ** 2)[:, None].expand(-1, len(i)))[one]
    for h, w in enumerate((torch.ones_like(a1), a1, a2, v)):
        T[:, h].index_add_(0, b, w)
N, A, R, V = T.T
ok = N > 50
print('information in the vertices alone', float((A[ok] ** 2 / N[ok] - 1).sum() / n), ' missed by the network', float((((A - R) ** 2 / N - V / N)[ok]).sum() / n), '+-', float((2 * ((V / N) ** 2)[ok]).sum() ** .5 / n))
show = [b for b in range(400) if ok[b] and abs((A[b] - R[b]) / V[b] ** .5) > 3 or (N[b] > 1500 and abs(A[b] / N[b]) > .15)]
for b in show:
    print(f'chi class {b // 100}  distance to the event vertex {b // 20 % 5}{"fb"[b // 10 % 2]}  to the spot {b // 2 % 5}{"fb"[b % 2]}  N {int(N[b]):7d}  true {A[b] / N[b]:+.3f}  network {R[b] / N[b]:+.3f}  difference {(A[b] - R[b]) / N[b]:+.3f} +- {V[b] ** .5 / N[b]:.3f}')
