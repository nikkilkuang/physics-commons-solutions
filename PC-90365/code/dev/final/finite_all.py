"""Runs an exported model with check.py's own runner over ALL 6,723,495 train-background events (as large as the test background) and the synthetic
suite; reports non-finite values, ties at the threshold and the fraction above it. Training/held-out events only, no test event."""
import sys, json, time; sys.path.insert(0, '/task'); sys.path.insert(0, '/workspace/code')
import numpy as np, check
x = np.load('/data/public/train_background.npy', mmap_mode='r'); h = np.load('/workspace/scratch/h.npy'); out = {}
tag = sys.argv[1]                                # finite_all.py <tag> <models...>  ->  final/eval/finite_<tag>.json
for p in sys.argv[2:]:
    t = time.time(); y = check.run_model(p, {'b': x})['b']; s = np.sort(y[h < 30])[::-1]; thr = s[int(1e-5 * len(s))]
    r = {'events': len(y), 'non_finite': int((~np.isfinite(y)).sum()), 'min': float(y.min()), 'max': float(y.max()), 'distinct_top1000': int(len(np.unique(np.sort(y)[-1000:]))),
         'threshold_heldout_1e-5': float(thr), 'fraction_above_fit_events': float((y[h >= 35] > thr).mean()), 'fraction_above_va_events': float((y[(h >= 30) & (h < 35)] > thr).mean()), 'wall_s': round(time.time() - t)}
    out[p] = r; print(p, json.dumps(r), flush=True)
json.dump(out, open(f'/workspace/final/eval/finite_{tag}.json', 'w'), indent=1)
