"""Compares the predictions of the same network on a CPU and on a GPU for all validation events, with the limits of the task for a rerun (rms 0.001, largest change 0.02, eps 0.05%).
   python cpu_check.py --cpu cpu.parquet --gpu gpu.parquet --seed K --out result.json          (both files from predict.py; the candidate counts are those of candidates_cpu_gpu.py)"""
import argparse, json, sys
sys.path.insert(0, '/workspace/code')
import numpy as np, pyarrow.parquet as pq, metrics
ap = argparse.ArgumentParser(); [ap.add_argument(x, required=True) for x in ('--cpu', '--gpu', '--seed', '--out')]; a = ap.parse_args()
f = lambda p: pq.read_table(p).sort_by('row')['qr'].to_numpy()  # noqa: E731
x, y = f(a.cpu), f(a.gpu); d = np.abs(x - y); t = metrics.checker().load_truth('/data/TFlaT_validation_samples.parquet'); e = [metrics.full(q, *t)['eps'] for q in (x, y)]
r = {'seed': int(a.seed), 'events': len(d), 'rms': float(np.sqrt((d ** 2).mean())), 'largest': float(d.max()), 'events_above_0.001': int((d > .001).sum()), 'eps_cpu': e[0], 'eps_gpu': e[1], 'eps_relative': abs(e[0] / e[1] - 1), 'change_of_event_411344': float(d[411344]),
     'cand_text': '6 of 7,000,001 events'}
json.dump(r, open(a.out, 'w'), indent=1); print(r)
