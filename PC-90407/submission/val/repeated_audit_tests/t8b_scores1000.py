"""Independent recomputation of the headline numbers S and line - S for V, T and W with the task's own fit (dimuon.py), own code for the pair sets, own bootstrap seed.
Validation runs are used for V and W: to be declared (tables c6_V, c6 W folds, pilots of the same folds; nothing new is scored)."""
import os, sys, json
sys.dont_write_bytecode = True
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[v] = "1"
sys.path.insert(0, "/task")
import numpy as np, dimuon as D
from concurrent.futures import ProcessPoolExecutor
d = D.load_skim("/data/public/skim_trainval.npz"); split = json.load(open("/task/split.json")); R = "/workspace/runs/"
m0 = D.corrected_mass(d, D.load_json("/task/reference/rochester_2016bUL.json"))[0]; z = (m0 > D.Z_SET_WINDOW[0]) & (m0 < D.Z_SET_WINDOW[1])
em = np.maximum(np.abs(d["mu1_eta"]), np.abs(d["mu2_eta"])); C = [z & (em >= a) & (em < b) for a, b in ((0, .9), (.9, 1.6), (1.6, 2.4))]
_, inv = np.unique(d["run"].astype(np.int64) * 100000 + d["lumi"].astype(np.int64), return_inverse=True); NU = inv.max() + 1
val = sorted(split["validation"]["runs"]); tr = sorted(split["train"]["runs"]); T = tr[-6:]; W = json.load(open(R + "W_c6/crossval.json"))["blocks"]
def mass(path, runs, out):
    t = np.isin(d["run"], runs); man = json.load(open(os.path.dirname(path) + "/training_manifest.json")) if os.path.exists(os.path.dirname(path) + "/training_manifest.json") else None
    if man: assert not set(man["train_runs"]) & set(runs), path
    out[t] = D.corrected_mass(D.subset(d, t), D.load_json(path))[0]; return out
def make(kind):
    if kind == "V": runs, pairs = val, [(R + "c6_V/corrections.json", R + "pilot_retrained/corrections.json", val)]
    if kind == "T": runs, pairs = T, [(R + "c6_T/corrections.json", R + "pilot_early/corrections.json", T)]
    if kind == "W": runs, pairs = val + tr, [(f"{R}W_c6/fold{k}/corrections.json", f"{R}W_c6/fold{k}/pilot/corrections.json", b) for k, b in enumerate(W)]
    x, y = np.full(len(m0), np.nan), np.full(len(m0), np.nan)
    for a, b, r in pairs: mass(a, r, x); mass(b, r, y)
    t = np.isin(d["run"], runs); assert np.isfinite(x[t]).all() and np.isfinite(y[t]).all(); return x, y, [c & t for c in C]
def one(kind):
    x, y, c = make(kind); w = np.array([q.sum() for q in c], float); w /= w.sum()
    s = [float(np.dot(w, [D.fit_z(v[q], tails=t).values["sigma"] for q, t in zip(c, D.Z_TAILS)])) for v in (x, y)]
    H = [[D.z_hist_by_unit(v[q], inv[q], NU) for q in c] for v in (x, y)]; g = np.random.default_rng(815); B = []
    for _ in range(1000):
        u = g.poisson(1.0, NU).astype(float); B.append([float(np.dot(w, [D.fit_z(None, counts=u @ h, tails=t).values["sigma"] for h, t in zip(G, D.Z_TAILS)])) for G in H])
    B = np.array(B); return kind, int(sum(q.sum() for q in c)), s[0], s[1], B[:, 0].std(ddof=1), (B[:, 1] - B[:, 0]).std(ddof=1)
if __name__ == "__main__":
    with ProcessPoolExecutor(3) as ex:
        for k, n, s, l, e, de in ex.map(one, ("V", "T", "W")): print(f"{k}: {n} Z pairs  S {s:.6f} +- {e:.4f}   line {l:.6f}   line - S {l - s:+.6f} +- {de:.5f}  ({(l - s) / de:.2f} sigma)", flush=True)
