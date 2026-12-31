"""Strip hits of the fourth track: is the part of the relation to the flavour that has the same sign at both charges explained by kinematics and kind of particle?
Rank sum test inside cells of momentum, polar angle and identification (stratified Wilcoxon test with ties), separately for each charge, for every track.   python strip_hits_check.py [column] [tracks]"""
import sys, numpy as np, pyarrow.parquet as pq
from concurrent.futures import ProcessPoolExecutor
from scipy.stats import rankdata
name = lambda x, k: f'getVariableByRank(pi+:tflat, p, {x}, {k})'  # noqa: E731
ID = ['electronID', 'muonID', 'kaonID', 'protonID', 'pionID']; col = sys.argv[1] if len(sys.argv) > 1 else 'nSVDHits/8'
def strat(v, y, cell):
    """Mean over the cells of AUC - 1/2 (weights: inverse variance) and its error if there is no relation inside a cell."""
    o = np.argsort(cell, kind='stable'); v, y, cell = v[o], y[o], cell[o]; cut = np.flatnonzero(np.diff(cell)) + 1; num = den = 0.0
    for a, b in zip(np.r_[0, cut], np.r_[cut, len(v)]):
        s = y[a:b]; P = int(s.sum()); n = b - a; N = n - P
        if P < 5 or N < 5: continue
        r = rankdata(v[a:b]); _, t = np.unique(v[a:b], return_counts=True); t = t.astype(float); tie = 1 - (t ** 3 - t).sum() / (float(n) ** 3 - n)
        if tie <= 0: continue
        w = 12.0 * P * N / ((n + 1) * tie); num += w * ((r[s].sum() - P * (P + 1) / 2) / (P * N) - .5); den += w
    return num / den, den ** -.5
def one(job):
    f, k = job; p = pq.ParquetFile(f'/data/TFlaT_{f}_samples.parquet')
    want = ['charge', col, 'useCMSFrame(p)', 'useCMSFrame(cosTheta)', 'useCMSFrame(phi)'] + ID; t = p.read_row_groups(list(range(min(p.num_row_groups, 30))), columns=[name(c, k) for c in want] + ['qrCombined'])
    y = t['qrCombined'].to_numpy() == 1; d = {c: np.nan_to_num(t[name(c, k)].to_numpy()) for c in want}; m = d['charge'] != 0
    y = y[m]; d = {c: x[m] for c, x in d.items()}; q = d['charge']; v = d[col]
    b = lambda x, n: np.searchsorted(np.quantile(x, np.arange(1, n) / n), x)  # noqa: E731
    kin = b(d['useCMSFrame(p)'], 25) * 20 + b(d['useCMSFrame(cosTheta)'], 20); pid = np.argmax(np.stack([d[c] for c in ID], 1), 1); fine = pid * 1000 + kin
    out = [f'{f}, track {k}, {len(y)} tracks; mean of {col} at charge +1 {v[q > 0].mean():.4f}, at -1 {v[q < 0].mean():.4f}']
    for lab, cell in (('fixed charge', 0 * kin), ('and momentum, polar angle (500 cells)', kin), ('and kind of particle (2500 cells)', fine)):
        s = [strat(v[q == c], y[q == c], cell[q == c]) for c in (1, -1)]; w = [x[1] ** -2 for x in s]
        same, e = (s[0][0] + s[1][0]) / 2, np.hypot(s[0][1], s[1][1]) / 2; out.append(f'   {lab:42s} charge +1 {s[0][0]:+.4f} ({s[0][0] / s[0][1]:+.1f})  charge -1 {s[1][0]:+.4f} ({s[1][0] / s[1][1]:+.1f})  same sign {same:+.4f} +- {e:.4f} ({same / e:+.1f} errors)')
    return '\n'.join(out)
if __name__ == '__main__':
    tracks = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else [4]
    with ProcessPoolExecutor(5) as p:
        for r in p.map(one, [(f, k) for k in tracks for f in ('validation', 'training')]): print(r, flush=True)
