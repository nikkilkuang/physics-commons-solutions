"""Diagnosis only, not used by the method (one network per seed): eps of the average logit of M networks, for this method and for TFlaT, and the limit for very many networks from eps(M) = A - B / M.
python averages.py --submission predictions_seed1.parquet ... --reference ... --report averages.json"""
import argparse, itertools, json, sys
sys.path.insert(0, '/workspace/code')
import numpy as np, torch, pyarrow.parquet as pq, metrics
ap = argparse.ArgumentParser(); ap.add_argument('--submission', nargs='+', required=True); ap.add_argument('--reference', nargs='+', default=[]); ap.add_argument('--report', default=''); a = ap.parse_args()
y = torch.from_numpy(np.load('/workspace/cache/val/y.npy').astype(np.float64)); torch.set_num_threads(6)
def logit(p):
    if p.endswith('.npy'): return torch.from_numpy(np.load(p)).double()
    t = pq.read_table(p); o = np.empty(t.num_rows); o[t['row'].to_numpy()] = t['qr'].to_numpy(); return torch.from_numpy(2 * np.arctanh(np.clip(o, -1 + 1e-12, 1 - 1e-12)))
def eps(z): return metrics.fast(z * metrics.temperature(z, y), y)['eps']
rep = {}
for name, files in (('method', a.submission), ('tflat', a.reference)):
    Z = [logit(p) for p in files]; n = len(Z); e = {}
    for M in range(1, n + 1):
        c = list(itertools.combinations(range(n), M)); c = [c[i] for i in np.linspace(0, len(c) - 1, min(len(c), 7)).astype(int)]; e[M] = float(np.mean([eps(sum(Z[i] for i in s) / M) for s in c]))
    out = {'eps': e}
    if n > 1: M = np.array(list(e)); A = np.linalg.lstsq(np.stack([np.ones(n), -1 / M], 1), np.array(list(e.values())), rcond=None)[0]; out['limit'] = float(A[0])
    if n: rep[name] = out; print(name, {k: round(v, 5) for k, v in e.items()}, 'limit', round(out.get('limit', float('nan')), 5))
if a.report: json.dump(rep, open(a.report, 'w'))
