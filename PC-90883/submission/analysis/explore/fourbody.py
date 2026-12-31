"""Does a trained network miss the masses of D decays to four and more particles? For candidates near the D mass and in the sidebands: true asymmetry of (kaon charge) x flavour, and the one the network predicts.
If the network does not see the peak, truth and prediction differ there with opposite signs in peak and sidebands. Validation file, output of a trial."""
import sys, itertools, numpy as np, torch
sys.path.insert(0, '/workspace/code'); torch.set_num_threads(6)
from data import TI, MK, MPI, composites
import metrics
name, n = sys.argv[1], int(sys.argv[2])
val = {k: np.load(f'/workspace/cache/val/{k}.npy', mmap_mode='r') for k in ('trk', 'clu', 'nt', 'nc', 'y')}
nt, nc = np.array(val['nt'][:n]).astype(int), np.array(val['nc'][:n]).astype(int); y = torch.from_numpy(np.array(val['y'][:n]).astype(np.float64))
z = torch.from_numpy(np.load(f'/workspace/runs/trials/{name}/val_logit.npy')[:n]).double(); k = metrics.temperature(z, y); r = torch.tanh(k * z / 2); t = 2 * y - 1
T, C = np.array(val['trk'][:nt.sum()]), np.array(val['clu'][:nc.sum()]); t0, c0 = np.cumsum(nt) - nt, np.cumsum(nc) - nc
MD0, MDp = 1.8648, 1.8697
tot = {}
def add(key, w, s, e):
    u = tot.setdefault(key, torch.zeros(4, dtype=torch.float64)); u += torch.stack([w.sum(), (w * s * t[e][:, None]).sum(), (w * s * r[e][:, None]).sum(), (w * (1 - r[e] ** 2)[:, None]).sum()])
step = 20000
for a in range(0, n, step):
    b = min(a + step, n); m = b - a
    trk, clu = torch.zeros(m, 10, T.shape[1]), torch.zeros(m, 20, C.shape[1]); mt, mc = torch.arange(10) < torch.from_numpy(nt[a:b])[:, None], torch.arange(20) < torch.from_numpy(nc[a:b])[:, None]
    trk[mt] = torch.from_numpy(T[t0[a]:t0[b - 1] + nt[b - 1]]); clu[mc] = torch.from_numpy(C[c0[a]:c0[b - 1] + nc[b - 1]])
    F, G, kind, ok, bits = composites(trk, mt, clu, mc)
    P, q = trk[..., 1:4].double(), trk[..., 0].double(); Kid = trk[..., TI['K_id']] ; p2 = (P ** 2).sum(-1); Epi, EK = torch.sqrt(p2 + MPI ** 2), torch.sqrt(p2 + MK ** 2)
    N = torch.cat([torch.zeros(m, 1, 4, dtype=torch.float64), torch.cat([G[:, :6, :3].double(), torch.sqrt((G[:, :6, :3].double() ** 2).sum(-1, keepdim=True) + .1349768 ** 2)], -1)], 1); okN = torch.cat([torch.ones(m, 1, dtype=torch.bool), ok[:, :6]], 1)
    e = torch.arange(a, b)
    for size in (2, 3, 4, 5):
        c = torch.tensor(list(itertools.combinations(range(10), size)))
        use = mt[:, c].all(-1); Q = q[:, c].sum(-1); kk = Kid[:, c]; best = kk.max(-1); qK = q[:, c].gather(-1, best[1][..., None])[..., 0]
        use = use & (best[0] > .6) & (kk.sort(-1)[0][..., -2] < .5)
        S = P[:, c].sum(2); E = Epi[:, c].sum(-1) + (EK[:, c] - Epi[:, c]).gather(-1, best[1][..., None])[..., 0]
        for np0 in (0, 1):
            j = torch.arange(1, 7) if np0 else torch.zeros(1, dtype=torch.int64)
            SS, EE = S[:, :, None] + N[:, None, j, :3], E[:, :, None] + N[:, None, j, 3]; mass = torch.sqrt((EE ** 2 - (SS ** 2).sum(-1)).clamp(min=0))
            for D, m0, charge in (('D0', MD0, 0), ('D+', MDp, 1)):
                g = use & ((Q == 0) if charge == 0 else ((Q.abs() == 1) & (Q * qK < 0)))
                if size == 2 and charge: continue
                w0 = .010 if not np0 else .018
                d = (mass - m0).abs(); g = g[:, :, None] & okN[:, None, j]
                for nm, sel in (('peak', d < w0), ('sidebands', (d > 2 * w0) & (d < 4 * w0))):
                    ww = (g & sel).double().flatten(1); add((D, size, np0, nm), ww, qK[:, :, None].expand_as(mass).flatten(1), e)
print('eps', metrics.fast(z * k, y)['eps'])
miss = 0
for D, size, np0 in sorted({k_[:3] for k_ in tot}):
    pk, sb = tot[(D, size, np0, 'peak')], tot[(D, size, np0, 'sidebands')]
    if pk[0] < 200: continue
    f = lambda u: f'{int(u[0]):7d} true {u[1] / u[0]:+.3f} network {u[2] / u[0]:+.3f} (+-{u[3] ** .5 / u[0]:.3f})'
    print(f'{D} -> K + {size - 1} pi{" + pi0" if np0 else "":6s} peak {f(pk)} | sidebands {f(sb)}')
    for u in (pk, sb): miss += float((u[1] - u[2]) ** 2 / u[0] - u[3] / u[0]) / n
print('missed, as eps, summed over these classes (upper estimate: combinations overlap)', round(miss, 5))
