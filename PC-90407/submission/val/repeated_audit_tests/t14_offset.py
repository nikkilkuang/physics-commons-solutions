"""Where does the small mean shift by dxybs at a given partner-predicted pt come from? The final table is applied to the muons of all 46 runs (a) with dxybs as measured, (b) with charge * dxybs centred per |eta| bin,
(c) centred per |eta| bin and class of the predicted pt. Mean ln(pt' / pt[dxybs = 0]) in 1e-4. No S, no likelihood."""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[v] = "2"
import sys, json; sys.path.insert(0, "/task"); import numpy as np, dimuon as D
J = lambda p: json.load(open(p)); R = J("/task/reference/rochester_2016bUL.json"); doc = J("/workspace/runs/final_c6_seed1/corrections.json")
f = np.load("/data/public/skim_trainval.npz"); d = {k: f[k] for k in f.files if k.startswith("mu")}; F = [D.muon_features(d, i) for i in (1, 2)]; p0 = [D.apply_tables(R, q) for q in F]
m0 = D.pair_mass(p0[0], F[0]["eta"], F[0]["phi"], p0[1], F[1]["eta"], F[1]["phi"]); z = (m0 > 80) & (m0 < 100); F = [{k: v[z] for k, v in q.items()} for q in F]; pred = np.concatenate([p[z] * (91.19 / m0[z]) ** 2 for p in p0]); charge = np.concatenate([d[f"mu{i}_charge"][z] for i in (1, 2)])
A = {k: np.concatenate([q[k] for q in F]) for k in F[0]}; s = np.sqrt(.5 * A["dxyErr"] ** 2 + 1e-6); ok = np.abs(A["dxybs"]) / s < 5
E = np.array([20, 28, 32, 35, 38, 41, 44, 47, 50, 54, 58, 65, 80, 200.]); EA = np.array([0, .3, .6, .9, 1.1, 1.3, 1.5, 1.7, 1.9, 2.1, 2.2, 2.3, 2.41]); ie, ip = np.searchsorted(EA, np.abs(A["eta"]), side="right") - 1, np.clip(np.searchsorted(E, pred, side="right") - 1, 0, 12)
def centred(cell, n):
    qd = charge * A["dxybs"] / s; mean = np.bincount(cell[ok], qd[ok], minlength=n) / np.bincount(cell[ok], minlength=n); return A["dxybs"] - charge * s * mean[cell], mean
pz = D.apply_tables(doc, dict(A, dxybs=0 * A["dxybs"])); print("classes of the predicted pt from", E[:-1].astype(int).tolist())
for lab, x in (("as measured", A["dxybs"]), ("centred per |eta| bin", centred(ie, 12)[0]), ("centred per |eta| bin and pt class", centred(ie * 13 + ip, 156)[0])):
    y = np.log(D.apply_tables(doc, dict(A, dxybs=x.astype(A["dxybs"].dtype))) / pz) * 1e4; r = [(y[ok & (ip == j)].mean(), y[ok & (ip == j)].std() / (ok & (ip == j)).sum() ** .5) for j in range(13)]; g = ok & (pred > 25) & (pred < 70); lx = np.log(pred[g]); lx -= lx.mean(); sl = (lx * y[g]).sum() / (lx ** 2).sum()
    print(f"{lab:36s}" + " ".join(f"{a:+5.1f}({e:.1f})" for a, e in r) + f" | slope d/d ln pt, 25-70 GeV: {sl:+.2f}")
print("mean of charge * dxybs / expected width per |eta| bin (%):", np.round(100 * centred(ie, 12)[1], 1).tolist())
