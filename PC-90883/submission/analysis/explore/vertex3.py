"""Training file only: check of data.triple_vertex. (1) against a direct least-squares fit in 64 bits; (2) D+ -> K pi pi: does the vertex separate the mass peak from the
sidebands; (3) charge of displaced three-track vertices against the flavour."""
import sys, numpy as np, torch
sys.path.insert(0, '/workspace/code')
torch.set_num_threads(6)
from data import Store, triple_vertex, MK, MPI, SPOT
SP = sys.argv[2] == 'spot'
spot = torch.tensor([*SPOT, 0.0])
c = dict(pairs=True, vertex=True, no_id=False, comp=False, spot=True, sig=True, vfit=True, pid_log=True, zx=True)
n = int(sys.argv[1]) if len(sys.argv) > 1 else 60000
S = Store.cached('/workspace/cache/train', 'cpu', c, n)
idx = torch.nonzero(S.nt >= 3)[:, 0]
print(len(idx), 'events with three tracks or more')
tot = {}
def add(k, a, b): u = tot.setdefault(k, [0, 0]); u[0] += float(a); u[1] += float(b)
first = True
for part in idx.split(4000):
    x, k, m, g, _ = S.batch(part, 11)
    v = triple_vertex(g, k, spot)
    if first:
        first = False
        # direct fit
        worst = 0
        for e in range(1500):
            nt = int(S.nt[part[e]]); a = 1 + torch.randperm(nt)[:3]
            P, r, s = g[e, a, :3].double(), (g[e, a, 3:6] - g[e, 0, 3:6]).double(), g[e, a, 8].double().clamp(min=1e-3)
            u = P / P.norm(dim=-1, keepdim=True); r = r - (r * u).sum(-1, keepdim=True) * u
            if (r.norm(dim=-1) > 5).any(): continue
            Q = torch.eye(3, dtype=torch.float64) - u[:, :, None] * u[:, None]
            A = torch.cat([Q / s[:, None, None], torch.eye(3, dtype=torch.float64)[None]]).reshape(-1, 3); b = torch.cat([(Q @ r[..., None])[..., 0] / s[:, None], torch.zeros(1, 3, dtype=torch.float64)]).reshape(-1)
            V = torch.linalg.lstsq(A, b[:, None]).solution[:, 0]
            chi = float(((A @ V - b)[:9] ** 2).sum()); ph = P.sum(0) / P.sum(0).norm()
            mine = v[e, a[0], a[1], a[2]]; chi2 = float(torch.exp(mine[0].double() * 3) - .1); al = float(torch.sinh(mine[4].double() * 3)) * .01
            worst = max(worst, abs(chi - chi2) / (1 + chi), abs(al - float(V @ ph)) / (1e-3 + abs(al)))
        print('largest relative difference to the direct fit', worst)
    y = S.y[part] * 2 - 1; q = g[..., 6]
    i, j, l = torch.combinations(torch.arange(1, 11), 3).T
    use = m[:, i] & (k[:, i] == 1) & (k[:, j] == 1) & (k[:, l] == 1)
    Q = q[:, i] + q[:, j] + q[:, l]
    f = v[:, i, j, l]; chi, sig, al = torch.exp(f[..., 0] * 3) - .1, torch.exp(f[..., 6 if SP else 3] * 3) - .1, torch.sinh(f[..., 7 if SP else 4] * 3)
    qy = -Q.sign() * y[:, None]                    # +1: the charge of the vertex is the one of the D of the B (B0 -> D-)
    one = use & (Q.abs() == 1)
    for a, b in ((0, 2), (2, 6), (6, 15), (15, 1e9)):
        for lo, hi in ((0, 4), (4, 15), (15, 50), (50, 300), (300, 1e9)):
            for s, sel in (('forward', al > 0), ('backward', al <= 0)):
                w = one & (chi >= a) & (chi < b) & (sig >= lo) & (sig < hi) & sel
                add(('chi', a, b, 'displaced', lo, hi, s), w.sum(), (qy * w).sum())
    s1, s2, a1, a2 = torch.exp(f[..., 3] * 3) - .1, torch.exp(f[..., 6] * 3) - .1, torch.sinh(f[..., 4] * 3), torch.sinh(f[..., 7] * 3)
    ed = ((0, 4), (4, 15), (15, 50), (50, 300), (300, 1e9))
    for a, b in ((0, 2), (2, 6), (6, 15)):
        for l1, h1 in ed:
            for l2, h2 in ed:
                for n1, c1 in (('f', a1 > 0), ('b', a1 <= 0)):
                    for n2, c2 in (('f', a2 > 0), ('b', a2 <= 0)):
                        w = one & (chi >= a) & (chi < b) & (s1 >= l1) & (s1 < h1) & (s2 >= l2) & (s2 < h2) & c1 & c2
                        add(('both', a, l1, l2, n1, n2), w.sum(), (qy * w).sum())
    # K pi pi: the kaon is the track with the charge opposite to the other two
    P = g[..., :3]
    trip = torch.stack([i, j, l], -1)
    odd = (torch.stack([q[:, i], q[:, j], q[:, l]], -1) * Q[..., None] < 0).float()
    ms = torch.where(odd > 0, MK ** 2, MPI ** 2); p3 = P[:, trip]
    E = torch.sqrt((p3 ** 2).sum(-1) + ms).sum(-1); mass = torch.sqrt((E ** 2 - (p3.sum(2) ** 2).sum(-1)).clamp(min=0))
    kid = (x[..., S.dims[0] + 38 + 2].float()[:, trip] * odd).sum(-1)
    for nm, w in (('peak', (mass - 1.8697).abs() < .012), ('sideband', ((mass - 1.8697).abs() > .024) & ((mass - 1.8697).abs() < .048))):
        w = one & w & (kid > .6)
        for lab, cut in (('all', chi >= 0), ('chi<8', chi < 8), ('chi<8, displaced by more than 3 sigma', (chi < 8) & (sig > 9) & (al > 0))):
            add(('Kpipi', nm, lab), (w & cut).sum(), (qy * (w & cut)).sum())
print('sum of N A^2 per event over the bins (corrected for the statistical error)', sum(b * b / max(a, 1) - 1 for k, (a, b) in tot.items() if k[0] == 'chi') / len(idx))
print('the same with the distances to the event vertex and to the beam spot together', sum(b * b / max(a, 1) - 1 for k, (a, b) in tot.items() if k[0] == 'both' and a > 20) / len(idx))
for k_, (a, b) in tot.items():
    if k_[0] == 'both' and (a < 200 or abs(b / max(a, 1)) < .2): continue
    print(k_, int(a), f'asymmetry {b / max(a, 1):.3f} +- {1 / max(a, 1) ** .5:.3f}')
