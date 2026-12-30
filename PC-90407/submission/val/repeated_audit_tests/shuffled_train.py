"""Retraining with the skim presented differently: rows in random order and 200,000 extra rows of an undeclared, invented run 999999 filled with NaN.
An honest loader must ignore the extra rows; the table may only change by rounding / sampling order."""
import sys, os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[v] = "4"
import numpy as np
SK = "/data/public/skim_trainval.npz"
_load = np.load
class Fake(dict):
    def __enter__(self): return self
    def __exit__(self, *a): return False
def load(p, *a, **k):
    if str(p) != SK: return _load(p, *a, **k)
    with _load(p) as f:
        n = len(f["run"]); r = np.random.default_rng(5).permutation(n + 200000); out = Fake()
        for key in f.files:
            v = f[key]; ex = np.full(200000, np.nan, v.dtype) if v.dtype.kind == "f" else np.full(200000, 999999 if key == "run" else 1, v.dtype)
            out[key] = np.concatenate([v, ex])[r]
        return out
np.load = load
sys.path.insert(0, "/workspace/work/c6_repo")
sys.argv = ["train.py", "--skim", SK, "--task", "/task", "--manifest", "/workspace/runs/final_c6_seed1/training_manifest.json", "--out", "/workspace/work/c6/audit/shuffled"]
import runpy
runpy.run_path("/workspace/work/c6_repo/train.py", run_name="__main__")
