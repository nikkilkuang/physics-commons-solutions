"""S of the submitted table and of the table retrained with the rows in random order, on the 35 train runs only (in sample for both: only the difference matters; no validation run)"""
import os, sys, json; sys.dont_write_bytecode = True; sys.path.insert(0, "/task")
import numpy as np, dimuon as D
d = D.load_skim("/data/public/skim_trainval.npz"); d = D.subset(d, np.isin(d["run"], json.load(open("/task/split.json"))["train"]["runs"]))
m0 = D.corrected_mass(d, D.load_json("/task/reference/rochester_2016bUL.json"))[0]; z = (m0 > D.Z_SET_WINDOW[0]) & (m0 < D.Z_SET_WINDOW[1]); em = np.maximum(np.abs(d["mu1_eta"]), np.abs(d["mu2_eta"])); C = [z & (em >= a) & (em < b) for a, b in ((0, .9), (.9, 1.6), (1.6, 2.4))]; w = np.array([c.sum() for c in C], float); w /= w.sum()
S = {}
for n, p in (("submitted", "/workspace/runs/final_c6_seed1/corrections.json"), ("rows in random order", "/workspace/work/c6/audit/shuffled/corrections.json"), ("other CPU kernels", "/workspace/work/c6/audit/othercpu/out/corrections.json")):
    m = D.corrected_mass(d, D.load_json(p))[0]; S[n] = float(np.dot(w, [D.fit_z(m[c], tails=t).values["sigma"] for c, t in zip(C, D.Z_TAILS)])); print(f"{n:22s} S on the 35 train runs {S[n]:.6f}   change {S[n] - S['submitted']:+.6f}")
