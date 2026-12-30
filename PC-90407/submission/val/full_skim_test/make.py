"""Imitation of the full pinned skim, to test the retraining with it: the 1,135,055 train+validation rows in their order, and between them, at random places, 357,016 false rows with the run numbers of the test runs (copies of other rows with all momenta 10 % too high and dxybs doubled, so that any leak would change the table). No real test data: there are none on this machine."""
import json, numpy as np
f = np.load("/data/public/skim_trainval.npz"); A = {k: f[k] for k in f.files}; n, m = len(A["run"]), 357016; r = np.random.default_rng(1601); T = json.load(open("/task/split.json"))["test"]["runs"]
src = r.integers(0, n, m); pos = np.sort(r.choice(n + m, m, replace=False)); real = np.ones(n + m, bool); real[pos] = False; out = {}
for k, v in A.items():
    if len(v) != n: raise SystemExit(k)
    x = np.empty(n + m, v.dtype); w = v[src].copy()
    if k == "run": w = r.choice(T, m).astype(v.dtype)
    elif k.endswith("_pt") or k.endswith("_ptErr"): w = (w * 1.1).astype(v.dtype)
    elif k.endswith("_dxybs"): w = (w * 2).astype(v.dtype)
    x[real], x[pos] = v, w; out[k] = x
np.savez("/workspace/work/fullskim/imitation.npz", **out); print(n + m, "rows,", m, "false ones; test runs:", len(T))
