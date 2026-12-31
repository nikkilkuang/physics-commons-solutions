"""Do the networks see charm decays? Validation events with a kaon candidate and one (D0 -> K- pi+) or two (D+ -> K- pi+ pi+) pion candidates of the opposite charge: the mean of (charge of the kaon) x (flavour), in bins of the
mass of the combination: truth, this method, TFlaT. In b -> c -> s a K- goes with an anti-B0, so the product is positive on the peak.
python mass_peaks.py --submission A(.parquet or .npy logits) [B ...] --reference R [...] [--out figure.png] [--report numbers.json]"""
import argparse, json, sys
sys.path.insert(0, '/workspace/code')
import numpy as np, torch, pyarrow.parquet as pq, metrics
ap = argparse.ArgumentParser(); ap.add_argument('--submission', nargs='+', required=True); ap.add_argument('--reference', nargs='+', required=True); ap.add_argument('--out', default=''); ap.add_argument('--report', default=''); a = ap.parse_args()
d = '/workspace/cache/val/'; nt = np.load(d + 'nt.npy').astype(np.int64); trk = np.load(d + 'trk.npy', mmap_mode='r'); y = np.load(d + 'y.npy').astype(np.float64)
first = np.concatenate([[0], np.cumsum(nt)[:-1]]); g = lambda i: np.asarray(trk[:, i], dtype=np.float64)  # noqa: E731
q, px, py, pz, pi, K = (g(i) for i in (0, 1, 2, 3, 30, 31)); p2 = px ** 2 + py ** 2 + pz ** 2; EK, Epi = np.sqrt(p2 + .493677 ** 2), np.sqrt(p2 + .13957 ** 2)
def read(p):
    if p.endswith('.npy'): z = torch.from_numpy(np.load(p)).double(); return np.tanh((z * metrics.temperature(z, torch.from_numpy(y))).numpy() / 2)
    t = pq.read_table(p); o = np.empty(t.num_rows); o[t['row'].to_numpy()] = t['qr'].to_numpy(); return o
V = [2 * y - 1] + [np.mean([read(p) for p in f], 0) for f in (a.submission, a.reference)]        # truth, this method (mean over the networks of the output, only for this picture), TFlaT
ev = np.repeat(np.arange(len(nt)), nt); kaon = np.flatnonzero(K > 0.6); e = ev[kaon]; sq = q[kaon]
def other(j):                                                   # the j-th track of the kaon's event as pion of the opposite charge: index, ok
    i = first[e] + j; ok = (j < nt[e]) & (i != kaon); i = np.where(ok, i, 0); return i, ok & (q[i] * sq < 0) & (pi[i] > 0.4)
def fill(edges, H, i, ok):
    i, k, s, w = [x[ok] for x in i], kaon[ok], sq[ok], e[ok]
    E, X, Y, Z = EK[k] + sum(Epi[x] for x in i), px[k] + sum(px[x] for x in i), py[k] + sum(py[x] for x in i), pz[k] + sum(pz[x] for x in i)
    b = np.digitize(np.sqrt(np.maximum(E ** 2 - X ** 2 - Y ** 2 - Z ** 2, 0)), edges) - 1; m = (b >= 0) & (b < H.shape[1]); H[0] += np.bincount(b[m], minlength=H.shape[1])
    for l, v in enumerate(V): H[l + 1] += np.bincount(b[m], (s * v[w])[m], H.shape[1])
two, three = np.arange(1.775, 1.9551, 0.01), np.arange(1.7797, 1.9601, 0.01); A, B = np.zeros((4, len(two) - 1)), np.zeros((4, len(three) - 1)); P = [other(j) for j in range(10)]
for j in range(10):
    fill(two, A, [P[j][0]], P[j][1])
    for k in range(j + 1, 10): fill(three, B, [P[j][0], P[k][0]], P[j][1] & P[k][1])
rep = {}
for name, edges, H in (('D0', two, A), ('D+', three, B)):
    n = H[0]; t, f, r = H[1:] / n; c = (edges[1:] + edges[:-1]) / 2; s = np.sqrt((1 - t ** 2) / n); rms = [float(np.sqrt(np.mean(((v - t) / s) ** 2))) for v in (f, r)]
    rep[name] = dict(mass=c.tolist(), n=n.tolist(), truth=t.tolist(), error=s.tolist(), method=f.tolist(), tflat=r.tolist(), rms_method=rms[0], rms_tflat=rms[1])
    print(name); [print('   %.4f  n %6d  truth %.3f +- %.3f  this method %.3f  TFlaT %.3f' % x) for x in zip(c, n, t, s, f, r)]; print('   rms distance to the truth in units of its error: this method %.2f, TFlaT %.2f' % tuple(rms))
if a.report: json.dump(rep, open(a.report, 'w'), indent=0)
if a.out:
    import figures as F; import matplotlib.pyplot as plt
    fig, axs = plt.subplots(1, 2, figsize=(9.2, 3.7), sharey=True, constrained_layout=True)
    for ax, (name, x, title) in zip(axs, (('D0', 'mass of K$^\\mp$π$^\\pm$ (GeV)', 'One kaon, one pion: D$^0$ → K$^-$π$^+$'), ('D+', 'mass of K$^\\mp$π$^\\pm$π$^\\pm$ (GeV)', 'One kaon, two pions: D$^+$ → K$^-$π$^+$π$^+$'))):
        z = rep[name]; ax.plot(z['mass'], z['tflat'], color=F.ORANGE, lw=2, zorder=2, label='TFlaT'); ax.plot(z['mass'], z['method'], color=F.BLUE, lw=2, zorder=3, label='this method')
        ax.errorbar(z['mass'], z['truth'], z['error'], fmt='o', ms=6, color=F.INK, mec='white', mew=1, elinewidth=1.4, zorder=4, label='truth'); ax.set_xlabel(x); ax.set_title(title, loc='left', fontsize=10.5)
    axs[0].set_ylabel('mean of (kaon charge × flavour)'); h, l = axs[0].get_legend_handles_labels(); axs[0].legend(h[::-1], l[::-1], frameon=False, loc='upper left'); fig.savefig(a.out, dpi=170, facecolor='white')
