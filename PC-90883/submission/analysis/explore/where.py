"""Where is the uncertainty? Share of events, eps (quadratic, calibrated) and the part of the total lost there, by completeness of the event and by content. Validation file, output of a trial."""
import sys, numpy as np, torch
sys.path.insert(0, '/workspace/code'); torch.set_num_threads(4)
from data import Store, cms, EBEAM
import metrics
name, n = sys.argv[1], int(sys.argv[2])
c = dict(pairs=True, vertex=True, no_id=False, comp=False, spot=True, sig=True, vfit=True, pid_log=True, zx=True)
S = Store.cached('/workspace/cache/val', 'cpu', c, n)
z = torch.from_numpy(np.load(f'/workspace/runs/trials/{name}/val_logit.npy')[:n]).double(); y = S.y.double(); k = metrics.temperature(z, y); r = torch.tanh(k * z / 2); t = 2 * y - 1
D2 = r ** 2; e = 1 - (t - r) ** 2
fe = S.fe.float(); M2 = None
Ev, Em, pm = fe[:, 7], fe[:, 8], fe[:, 9]; Q = fe[:, 0]; M = torch.sqrt((Ev ** 2 - pm ** 2).clamp(min=0))
tab = lambda nm, m: print(f'{nm:52s} share {float(m.double().mean()):.4f}  eps {float(e[m].mean()):.3f}  <r^2> {float(D2[m].mean()):.3f}  lost {float((m * (1 - e)).mean()):.4f}')
tab('all', torch.ones(n, dtype=torch.bool))
for a, b in ((0, 1.5), (1.5, 2.5), (2.5, 3.5), (3.5, 4.5), (4.5, 5.1), (5.1, 5.22), (5.22, 5.34), (5.34, 6), (6, 20)):
    tab(f'visible mass {a} to {b}', (M >= a) & (M < b))
tab('visible mass within 60 MeV of the B, charge 0', ((M - 5.279).abs() < .06) & (Q == 0))
for q in range(0, 5): tab(f'|total charge| = {q}', Q.abs() == q)
for a in range(0, 11): tab(f'{a} tracks', S.nt == a)
