"""Why does E/p of a track say something about the flavour? Physics would need the charge for it: positive and negative hadrons shower differently, so that E/p depends on the charge, and the charge on the flavour.
Then (1) E/p depends on the charge, and (2) at fixed charge almost nothing is left. An artefact would show the flavour also at fixed charge.   python eop_check.py"""
import sys
import numpy as np, pyarrow.parquet as pq
from scipy.stats import rankdata
name = lambda x, k: f'getVariableByRank(pi+:tflat, p, {x}, {k})'  # noqa: E731
cols = ['clusterEoP', 'pidPairProbabilityExpert(11, 211, ECL)']; ks = (1, 2, 3)
t = pq.read_table('/data/TFlaT_validation_samples.parquet', columns=[name(x, k) for x in [*cols, 'charge', 'electronID', 'kaonID', 'protonID'] for k in ks] + ['qrCombined']); y = t['qrCombined'].to_numpy() == 1
def auc(x, s):
    P, N = s.sum(), (~s).sum(); r = rankdata(np.nan_to_num(x)); return (r[s].sum() - P * (P + 1) / 2) / (P * N), np.sqrt((P + N + 1) / (12 * P * N))
for c in cols:
    for k in ks:
        x, q = t[name(c, k)].to_numpy(), t[name('charge', k)].to_numpy(); a, e = auc(x, y); b, f = auc(x[q != 0], q[q != 0] > 0); out = [f'{c} {k}: flavour {a:.4f} ({(a - .5) / e:+.1f}s); charge {b:.4f} ({(b - .5) / f:+.1f}s)']
        for s in (1, -1):
            m = q == s; a, e = auc(x[m], y[m]); out.append(f'flavour at charge {s:+d}: {a:.4f} ({(a - .5) / e:+.1f}s)')
        print('; '.join(out), flush=True)
# By particle type: matter absorbs K- and antiprotons more strongly than K+ and protons. Mean E/p of tracks with a clear identification, and the relation of E/p to the flavour inside one type and charge.
v = {k: {x: np.nan_to_num(t[name(x, k)].to_numpy()) for x in ('clusterEoP', 'charge', 'electronID', 'kaonID', 'protonID')} for k in ks}; C = lambda x: np.concatenate([v[k][x] for k in ks]); q, e_, K, p_, E, Y = (*(C(x) for x in ('charge', 'electronID', 'kaonID', 'protonID', 'clusterEoP')), np.concatenate([y] * 3))  # noqa: E731
for n, m in (('kaons', K > .95), ('protons', p_ > .95), ('pions, muons', (K < .05) & (e_ < .05) & (p_ < .05)), ('electrons', e_ > .95)):
    out = [f'three leading tracks, {n}:']
    for s in (1, -1):
        w = m & (q == s); a, e = auc(E[w], Y[w]); out.append(f'charge {s:+d}: {w.sum()} tracks, share from B0 {Y[w].mean():.3f}, mean E/p {E[w].mean():.4f} +- {E[w].std() / w.sum() ** .5:.4f}, flavour from E/p {a:.4f} ({(a - .5) / e:+.1f}s)')
    print('\n   '.join(out), flush=True)
