"""Is there room in (almost) complete events? Plain exclusive reconstruction without any learning: choose a subset of the tracks and pi0 candidates with the mass of a D meson so that the whole event has the
mass of the B; read the flavour from the D. Its accuracy is compared with the network's output for the same events. Validation file, output of a trial."""
import sys, itertools, numpy as np, torch
sys.path.insert(0, '/workspace/code'); torch.set_num_threads(4)
from data import Store, TI, MK, MPI, ME, MMU, MP, composites, cms
import metrics
name, n = sys.argv[1], int(sys.argv[2])
val = {k: np.load(f'/workspace/cache/val/{k}.npy', mmap_mode='r') for k in ('trk', 'clu', 'evt', 'nt', 'nc', 'y')}
nt, nc = np.array(val['nt'][:n]).astype(int), np.array(val['nc'][:n]).astype(int); y = np.array(val['y'][:n]).astype(int)
z = torch.from_numpy(np.load(f'/workspace/runs/trials/{name}/val_logit.npy')[:n]).double(); k = metrics.temperature(z, torch.from_numpy(y).double()); r = torch.tanh(k * z / 2).numpy()
T, C = np.array(val['trk'][:nt.sum()]).astype(float), np.array(val['clu'][:nc.sum()]).astype(float)
trk = np.zeros((n, 10, T.shape[1])); clu = np.zeros((n, 20, C.shape[1])); mt, mc = np.arange(10) < nt[:, None], np.arange(20) < nc[:, None]; trk[mt], clu[mc] = T, C
F, G, kind, ok, bits = (x.numpy() for x in composites(torch.from_numpy(trk).float(), torch.from_numpy(mt), torch.from_numpy(clu).float(), torch.from_numpy(mc)))
ids = trk[..., [TI[a] for a in ('e_id', 'mu_id', 'pi_id', 'K_id', 'p_id')]]; hyp = ids.argmax(-1); mass = np.array([ME, MMU, MPI, MK, MP])[hyp]
P, q = trk[..., 1:4], trk[..., 0]; E = np.sqrt((P ** 2).sum(-1) + mass ** 2)
res = []
MD0, MDp, MDs, MB = 1.8648, 1.8697, 1.9683, 5.2797
for i in np.nonzero((nt >= 2) & (nt <= 8))[0]:
    m = nt[i]; Q = q[i, :m]
    if Q.sum() != 0: continue
    # neutral particles: disjoint pi0 candidates (largest momentum first), all other photons are ignored
    used, N = 0, []
    for j in range(6):
        if ok[i, j] and not (used & bits[i, j]): used |= bits[i, j]; N.append(np.append(G[i, j, :3], np.sqrt((G[i, j, :3] ** 2).sum() + .1349768 ** 2)))
    N = N[:3]
    p4 = np.concatenate([np.concatenate([P[i, :m], E[i, :m, None]], 1)] + [np.array(N).reshape(-1, 4)])
    best = []
    for s in range(2 ** len(N)):                      # which of the pi0 belong to the B
        use = [a for a in range(len(N)) if s >> a & 1]
        tot = p4[:m].sum(0) + p4[[m + a for a in use]].sum(0); mB = np.sqrt(max(tot[3] ** 2 - (tot[:3] ** 2).sum(), 0))
        if abs(mB - MB) > .05: continue
        for size in range(1, m):
            for sub in itertools.combinations(range(m), size):
                sub = list(sub); qs = Q[sub].sum(); K = [a for a in sub if hyp[i, a] == 3]
                if abs(qs) > 1 or len(K) > 1 or (size == 1 and not use): continue
                for s2 in range(2 ** len(use)):
                    u2 = [use[a] for a in range(len(use)) if s2 >> a & 1]
                    if size + len(u2) < 2: continue
                    v = p4[sub].sum(0) + p4[[m + a for a in u2]].sum(0); mm = np.sqrt(max(v[3] ** 2 - (v[:3] ** 2).sum(), 0)); w = .012 if not u2 else .025
                    if qs == 0 and len(K) == 1 and abs(mm - MD0) < w: best.append((abs(mm - MD0) / w + abs(mB - MB) / .05, 1 if Q[K[0]] > 0 else 0))
                    if abs(qs) == 1 and len(K) == 1 and Q[K[0]] * qs < 0 and abs(mm - MDp) < w: best.append((abs(mm - MDp) / w + abs(mB - MB) / .05, 1 if qs < 0 else 0))
    if best:
        best.sort(); f = {b[1] for b in best}; res.append((i, best[0][1], len(f) == 1, len(best), nc[i], len(N)))
R = np.array(res, dtype=float); i = R[:, 0].astype(int); right = R[:, 1] == y[i]; one = R[:, 2] == 1; t = 2 * y[i] - 1
print('events', n, 'with a reconstructed B -> D X', len(R), f'({len(R) / n:.4f})')
for nm, m in (('all', one | ~one), ('only one flavour among the combinations', one), ('one flavour, no photon left over', one & (R[:, 4] == 2 * R[:, 5])), ('one flavour, one combination', one & (R[:, 3] == 1)), ('both flavours possible', ~one)):
    if m.sum(): print(f'{nm:42s} events {m.sum():6d}  reconstruction right {right[m].mean():.4f} (D^2 {(2 * right[m].mean() - 1) ** 2:.3f})  network: eps {1 - np.mean((t[m] - r[i[m]]) ** 2):.3f}, <r^2> {np.mean(r[i[m]] ** 2):.3f}, right {np.mean((r[i[m]] > 0) == (y[i[m]] == 1)):.4f}')
g = one
for lo, hi in ((0, .3), (.3, .6), (.6, .8), (.8, .9), (.9, .97), (.97, 1.01)):
    s = (2 * R[:, 1] - 1) * r[i]; m = g & (np.abs(r[i]) >= lo) & (np.abs(r[i]) < hi)
    for nm, a in (('agree', s > 0), ('disagree', s < 0)):
        if (m & a).sum() > 10: print(f'   network |r| {lo}-{hi}, {nm:9s}: {(m & a).sum():5d} events, D of the reconstruction {2 * right[m & a].mean() - 1:+.3f}, network says {np.mean(s[m & a]):+.3f}')
