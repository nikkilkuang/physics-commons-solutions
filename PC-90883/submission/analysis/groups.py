"""Is the gain spread evenly? eps of both methods in groups of validation events that the task does not test: pixel detector on or off, number of K_S candidates, of clusters, total charge of the tracks. Mean over the seeds.
python groups.py --submission A [B ...] --reference R [...] --report groups.json       (files with row and qr, or .npy logits)"""
import argparse, json, sys
sys.path.insert(0, '/task'); sys.path.insert(0, '/workspace/code')
import numpy as np, torch, pyarrow.parquet as pq, check, metrics
from robust import psi
ap = argparse.ArgumentParser(); ap.add_argument('--submission', nargs='+', required=True); ap.add_argument('--reference', nargs='+', required=True); ap.add_argument('--report', default=''); a = ap.parse_args()
d = '/workspace/cache/val/'; y = np.load(d + 'y.npy').astype(np.uint8); evt = np.load(d + 'evt.npy'); nt, nc = np.load(d + 'nt.npy').astype(np.int64), np.load(d + 'nc.npy').astype(np.int64)
Q = np.abs(np.bincount(np.repeat(np.arange(len(nt)), nt), np.load(d + 'trk.npy', mmap_mode='r')[:, 0], len(nt))); K = np.rint(evt[:, 2])
def read(p):
    if p.endswith('.npy'): z = torch.from_numpy(np.load(p)).double(); return np.tanh((z * metrics.temperature(z, torch.from_numpy(y.astype(np.float64)))).numpy() / 2)
    t = pq.read_table(p); o = np.empty(t.num_rows); o[t['row'].to_numpy()] = t['qr'].to_numpy(); return o
S, R = [read(p) for p in a.submission], [read(p) for p in a.reference]; rows = []
for name, m in (('all events', K >= 0), ('pixel detector on', evt[:, 3] > 0.5), ('pixel detector off', evt[:, 3] < 0.5), ('no K_S candidate in the file', K == 0), ('one', K == 1), ('two or more', K > 1), ('total charge of the tracks 0', Q == 0), ('±1', Q == 1), ('±2 or more', Q > 1), ('up to 3 clusters', nc <= 3), ('4 to 6', (nc > 3) & (nc < 7)), ('7 or more', nc > 6)):
    s, r = (float(np.mean([check.eps_public(q[m], y[m])[0] for q in g])) for g in (S, R)); e = float(np.mean([check.eps_public(q[m], y[m])[1] for q in S])); ps, pr = (np.mean([psi(q[m], y[m])[1] for q in g], 0) for g in (S, R)); ge = 100 * float(np.std(ps / r - s * pr / r ** 2)) / m.sum() ** .5          # error of the gain from the finite number of events; both methods see the same ones
    rows.append([name, float(m.mean()), s, e, r, 100 * (s / r - 1), ge]); print(f'{name:32s} {m.mean():6.3f}  {s:.4f} +- {e:.4f}  {r:.4f}  {rows[-1][5]:+.2f} +- {ge:.2f}%')
if a.report: json.dump(rows, open(a.report, 'w'))
