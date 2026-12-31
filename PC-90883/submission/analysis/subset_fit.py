"""Learning curve of the final method: runs the final program with only the first row groups of the training file (each about 102,000 events in random order), everything else unchanged.
   python subset_fit.py GROUPS CODE_FOLDER fit_seed-arguments...          (96 groups are the whole file)"""
import os, runpy, sys
from concurrent.futures import ProcessPoolExecutor
groups, code = int(sys.argv[1]), sys.argv[2]
sys.path.insert(0, code)
import numpy as np
import features
whole = features.load

def load(path, label=True, no_id=False, workers=12, verbose=True):
    if 'training' not in os.path.basename(path): return whole(path, label, no_id, workers, verbose)
    with ProcessPoolExecutor(min(workers, groups)) as pool: parts = list(pool.map(features.one_group, [(path, g, label, no_id) for g in range(groups)]))
    out = {k: np.concatenate([p[i] for p in parts]) for i, k in enumerate(['trk', 'clu', 'evt', 'nt', 'nc', 'y'])}
    print(f'first {groups} row groups of {os.path.basename(path)}: {len(out["nt"])} events', flush=True); return out

def temperature(logit, y):
    """The k of metrics.temperature. Its Newton steps start at 1 and fail for networks that have memorised a small sample and are far too sure (k below about 0.4); then the zero of the derivative is found by bisection."""
    try:
        k = newton(logit, y)
        if .05 < k < 5: return k
    except ZeroDivisionError: pass
    z, t = logit.double(), y.double(); lo, hi = 0., 5.
    for _ in range(60):
        k = (lo + hi) / 2
        if float(((torch.sigmoid(k * z) - t) * z).mean()) > 0: hi = k
        else: lo = k
    return k

import torch, metrics
newton = metrics.temperature; metrics.temperature = temperature
features.load = load; sys.argv = ['fit_seed.py', *sys.argv[3:]]
runpy.run_path(os.path.join(code, 'fit_seed.py'), run_name='__main__')
