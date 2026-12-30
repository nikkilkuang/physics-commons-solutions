#!/bin/bash
# the complete training (committed code) on data in which the sign of every dxybs is thrown with a coin: whatever gain is left does not come from the impact parameter
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 MKL_NUM_THREADS=4
cd /tmp; P=/workspace/work/audit2/placebo_training
taskset -c 4-7 /opt/venv/bin/python - <<'PY'
import numpy as np
z = np.load("/data/public/skim_trainval.npz"); g = np.random.default_rng(99); o = {"run": z["run"]}
for i in (1, 2):
    for k in ("pt", "eta", "phi", "charge", "ptErr", "dxyErr", "dxybs"): o[f"mu{i}_{k}"] = z[f"mu{i}_{k}"]
    x = o[f"mu{i}_dxybs"]; o[f"mu{i}_dxybs"] = (x * np.where(g.random(len(x)) < .5, -1, 1)).astype(x.dtype)
np.savez("/workspace/work/audit2/placebo_training/skim_random_sign.npz", **o)
PY
taskset -c 4-7 /opt/venv/bin/python /workspace/work/audit2/clean/code/train.py --skim $P/skim_random_sign.npz --task /task --manifest /workspace/submission/training_manifest.json --out $P/out > $P/log.txt 2>&1
taskset -c 4-7 /opt/venv/bin/python - <<'PY'
"""S on the 35 train runs only (in sample; no validation run)"""
import sys, json; sys.path.insert(0, "/task")
import numpy as np, dimuon as D
P = "/workspace/work/audit2/placebo_training/"; d = D.load_skim("/data/public/skim_trainval.npz"); t = np.isin(d["run"], json.load(open("/task/split.json"))["train"]["runs"]); q = np.load(P + "skim_random_sign.npz"); e = dict(d)
for i in (1, 2): e[f"mu{i}_dxybs"] = q[f"mu{i}_dxybs"]
d, e = D.subset(d, t), D.subset(e, t); roch = D.load_json("/task/reference/rochester_2016bUL.json"); doc = D.load_json(P + "out/corrections.json"); sub = D.load_json("/workspace/submission/corrections.json"); first = dict(doc, tables=doc["tables"][:1])
m0 = D.corrected_mass(d, roch)[0]; z = (m0 > D.Z_SET_WINDOW[0]) & (m0 < D.Z_SET_WINDOW[1]); em = np.maximum(np.abs(d["mu1_eta"]), np.abs(d["mu2_eta"])); C = [z & (em >= a) & (em < b) for a, b in ((0, .9), (.9, 1.6), (1.6, 2.4))]; w = np.array([c.sum() for c in C], float); w /= w.sum()
S = lambda m: float(np.dot(w, [D.fit_z(m[c], tails=u).values["sigma"] for c, u in zip(C, D.Z_TAILS)]))
res = {"Rochester": S(m0), "placebo-trained table on the placebo data": S(D.corrected_mass(e, doc)[0]), "only its first table (Rochester with b(eta))": S(D.corrected_mass(e, first)[0]), "placebo-trained table on the real data": S(D.corrected_mass(d, doc)[0]), "submitted table on the real data": S(D.corrected_mass(d, sub)[0])}
for k, v in res.items(): print(f"{k:48s} S {v:.5f}  Rochester - S {res['Rochester'] - v:+.5f}")
r = np.concatenate([D.corrected_mass(e, doc)[i] / D.corrected_mass(e, first)[i] - 1 for i in (1, 2)]); s = np.concatenate([D.corrected_mass(d, sub)[i] / D.corrected_mass(d, dict(sub, tables=sub["tables"][:1]))[i] - 1 for i in (1, 2)]); print(f"rms of the dxybs correction: placebo-trained {r.std():.2e}, submitted {s.std():.2e}")
PY
