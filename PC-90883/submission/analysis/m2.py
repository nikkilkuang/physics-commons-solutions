"""Milestone M2 on the validation file, usable before all three own reference seeds are finished: every seed of the method against the mean of the finished reference seeds, gain in eps and all quantities of the
section-9 conditions with their soft tolerances (the full statistical test needs three reference files: valcheck.py).   python m2.py logits1.npy logits2.npy ... [--reference R1.parquet ...] [--log]"""
import argparse, glob, json, time
import numpy as np, torch, pyarrow.parquet as pq
import metrics
ap = argparse.ArgumentParser(); ap.add_argument('files', nargs='+'); ap.add_argument('--reference', nargs='*', default=sorted(glob.glob('/workspace/runs/reference_out/predictions_seed*.parquet'))); ap.add_argument('--log', action='store_true'); a = ap.parse_args()
st = np.load('/workspace/cache/val/strata.npz'); Y = torch.from_numpy(st['y']).double()
def logits(p): z = torch.from_numpy(np.load(p)).double(); return np.tanh((z * metrics.temperature(z, Y)).numpy() / 2)
def table(p): t = pq.read_table(p); q = np.empty(t.num_rows); q[t['row'].to_numpy()] = t['qr'].to_numpy(); return q
full = lambda q: metrics.full(q, st['y'], st['content'], st['tracks'])  # noqa: E731
R = [full(table(p)) for p in a.reference]; mean = {k: float(np.mean([r[k] for r in R])) for k in R[0] if np.isscalar(R[0][k])}
print(f"reference: {len(R)} finished seed(s), eps {[round(r['eps'], 5) for r in R]} (published 0.43218, 0.43173, 0.43178), log loss {mean['loss']:.5f}, AUC {mean['auc']:.5f}, C {mean['C']:.4f}")
for p in a.files:
    m = full(logits(p)); bad = []
    if m['loss'] > mean['loss']: bad.append('log loss')
    if m['auc'] < mean['auc'] - 0.001: bad.append('AUC')
    if m['C'] > 0.01 and m['C'] > mean['C']: bad.append('C')
    bad += [f'{k}{i}' for k in ('adw', 'amu') for i in range(7) if m[f'{k}{i}'] - mean[f'{k}{i}'] > 0.01]
    bad += [k for k in mean if k.startswith('eps_') and m[k] < 0.99 * mean[k]]
    print(f"{p.split('/')[-2]:28s} eps {m['eps']:.5f} = {100 * (m['eps'] / mean['eps'] - 1):+.2f}% (against the published mean {100 * (m['eps'] / 0.4319 - 1):+.2f}%), log loss {m['loss']:.5f}, AUC {m['auc']:.5f}, C {m['C']:.4f}; outside a tolerance: {bad or 'nothing'}")
    if a.log: open('/workspace/trials.jsonl', 'a').write(json.dumps({"time": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "name": 'evaluation_' + p.split('/')[-2], "note": "all section-7 metrics of a finished network on the validation file", "validation": m}) + "\n")
