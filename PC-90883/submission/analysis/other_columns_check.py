"""The two columns besides E/p and electron identification that deviate by more than five errors in single_column.py: strip hits of the fourth track and cluster shape of the leading track. Does the relation go through the charge?
An artefact of the file would show the flavour also at fixed charge, with the same sign for both charges; physics that is symmetric under charge conjugation gives opposite signs.   python other_columns_check.py"""
import numpy as np, pyarrow.parquet as pq
from scipy.stats import rankdata
name = lambda x, k: f'getVariableByRank(pi+:tflat, p, {x}, {k})'  # noqa: E731
def auc(x, s): P, N = int(s.sum()), int((~s).sum()); r = rankdata(np.nan_to_num(x)); return (r[s].sum() - P * (P + 1) / 2) / (P * N), np.sqrt((P + N + 1) / (12 * P * N))
for f in ('validation', 'training'):
    g = pq.ParquetFile(f'/data/TFlaT_{f}_samples.parquet'); t = g.read_row_groups(list(range(min(g.num_row_groups, 30))), columns=[name(x, k) for x, k in (('nSVDHits/8', 4), ('clusterLAT', 1), ('charge', 4), ('charge', 1))] + ['qrCombined']); y = t['qrCombined'].to_numpy() == 1
    for x, k in (('nSVDHits/8', 4), ('clusterLAT', 1)):
        v, q = np.nan_to_num(t[name(x, k)].to_numpy()), np.nan_to_num(t[name('charge', k)].to_numpy()); a, e = auc(v, y); m = q != 0; b, h = auc(v[m], q[m] > 0); out = [f'{f}, {len(y)} events, {x} of track {k}: flavour {a:.4f} ({(a - .5) / e:+.1f} errors); charge {b:.4f} ({(b - .5) / h:+.1f}); mean {v[q > 0].mean():.4f} at charge +1, {v[q < 0].mean():.4f} at -1']
        s = []
        for c in (1, -1): w = q == c; a, e = auc(v[w], y[w]); s.append((a - .5, e)); out.append(f'flavour at charge {c:+d}: {a:.4f} ({(a - .5) / e:+.1f})')
        d = (s[0][0] + s[1][0]) / 2; out.append(f'part with the same sign for both charges: {d:+.4f} ({d / (np.hypot(s[0][1], s[1][1]) / 2):+.1f} errors)'); print('\n   '.join(out), flush=True)
