"""How does each track vote? The logit of the network is by construction the sum over the tracks of charge x weight. This program takes the weights of a trained network for validation events and shows them for well identified
electrons, muons, kaons, pions and protons as a function of the momentum in the CMS (times the scale k, so in units of the final logit). Positive: the track votes for the flavour of its charge (+ for B0).
python votes.py --network net.pt [--events 200000] [--out figure.png] [--report votes.json]"""
import argparse, json, sys, types
sys.path.insert(0, '/workspace/code'); sys.path.insert(0, '/workspace/final')
import numpy as np, torch, torch.nn.functional as F
from data import Store, width
from features import TRK
from train import build, evaluate
ap = argparse.ArgumentParser(); ap.add_argument('--network', required=True); ap.add_argument('--events', type=int, default=200000); ap.add_argument('--out', default=''); ap.add_argument('--report', default=''); a = ap.parse_args()
f = torch.load(a.network, map_location='cpu', weights_only=True); c = f['config']; d = '/workspace/cache/val/'; N = a.events
nt, nc = np.load(d + 'nt.npy')[:N].astype(np.int64), np.load(d + 'nc.npy')[:N].astype(np.int64); trk = np.array(np.load(d + 'trk.npy', mmap_mode='r')[:nt.sum()]); clu = np.array(np.load(d + 'clu.npy', mmap_mode='r')[:nc.sum()])
S = Store(dict(trk=trk, clu=clu, evt=np.load(d + 'evt.npy')[:N], nt=nt, nc=nc), 'cuda', c); net = build(c, S); net.load_state_dict(f['state']); net.eval(); last = {}
def readout(self, x, m, q):
    mean = x[:, 1:].sum(1) / m[:, 1:].sum(1).clamp(min=1); x = torch.cat([x, torch.cat([x[:, 0], mean], -1)[:, None].expand(-1, x.shape[1], -1)], -1)
    last['w'] = self.h2(F.silu(self.h1(x)))[..., 0].float(); return (last['w'] * q).sum(1)
net.readout = types.MethodType(readout, net); W = np.zeros(len(trk), np.float32); z = np.zeros(N); t0 = S.t0.cpu().numpy(); order = torch.argsort(S.length, stable=True); torch.backends.cuda.matmul.allow_tf32 = True
with torch.no_grad(), torch.compiler.set_stance('force_eager'):
    i = 0
    while i < N:
        n = width(int(S.length[order[min(i + 999, N - 1)]]) + 1); idx = order[i:i + max(64, min(1000, 250000 // max(n * n, n ** 3 // 16)))]; n = width(int(S.length[idx].max()) + 1)
        z[idx.cpu().numpy()] = evaluate(net, S, idx, n, None, c).cpu().numpy(); w = last['w'][:, 1:11].cpu().numpy(); j = idx.cpu().numpy(); m = np.arange(w.shape[1]) < nt[j][:, None]; W[(t0[j][:, None] + np.arange(w.shape[1]))[m]] = w[m]; i += len(idx)
q = trk[:, 0]; ev = np.repeat(np.arange(N), nt); print('sum of charge x weight = logit of the network, largest difference', np.abs(np.bincount(ev, q * W, N) - z).max()); W *= f['k']
p = S.ft[:, 1].float().cpu().numpy(); ID = {k: trk[:, TRK.index(k)] for k in ('e_id', 'mu_id', 'K_id', 'pi_id', 'p_id')}; edges = np.array([0.05, .1, .15, .2, .3, .4, .5, .65, .8, 1, 1.2, 1.4, 1.6, 1.8, 2, 2.2, 2.4]); rep = {}
for k, name in (('e_id', 'electrons'), ('mu_id', 'muons'), ('K_id', 'kaons'), ('pi_id', 'pions'), ('p_id', 'protons')):
    m = ID[k] > 0.9; rows = []
    for lo, hi in zip(edges[:-1], edges[1:]):
        s = m & (p >= lo) & (p < hi)
        if s.sum() >= 100: rows.append([float(np.median(p[s])), int(s.sum()), *map(float, np.quantile(W[s], (.16, .5, .84)))])
    rep[name] = rows; print(f'{name:10s} {m.sum():7d} tracks  median vote:', ' '.join(f'{r[0]:.2f}:{r[3]:+.2f}' for r in rows))
if a.report: json.dump(rep, open(a.report, 'w'), indent=0)
if a.out:
    import figures as G; import matplotlib.pyplot as plt
    fig, ax = plt.subplots(1, 5, figsize=(11.4, 2.9), sharey=True, constrained_layout=True)
    for x, (n, rows) in zip(ax, rep.items()):
        r = np.array(rows); x.axhline(0, color=G.SOFT, lw=1, zorder=2); x.fill_between(r[:, 0], r[:, 2], r[:, 4], color=G.BLUE, alpha=.18, lw=0, zorder=1); x.plot(r[:, 0], r[:, 3], color=G.BLUE, lw=2, zorder=3); x.set_title(n.capitalize(), loc='left', fontsize=10.5); x.set_xlabel('CMS momentum (GeV)'); x.set_xlim(0, 2.4)
    ax[0].set_ylabel('vote (weight in the logit)'); fig.savefig(a.out, dpi=170, facecolor='white')
