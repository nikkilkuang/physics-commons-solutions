"""Z peak position per |eta| category, this work minus pilot, in the five blocks of W (tables of the folds). With the pilot's values on the test runs (task.md, section 13/15) this tells how close the guard of 0.07 GeV will be. No S."""
import os, sys, json; sys.dont_write_bytecode = True; sys.path.insert(0, "/task")
import numpy as np, dimuon as D
d = D.load_skim("/data/public/skim_trainval.npz"); m0 = D.corrected_mass(d, D.load_json("/task/reference/rochester_2016bUL.json"))[0]; z = (m0 > D.Z_SET_WINDOW[0]) & (m0 < D.Z_SET_WINDOW[1]); em = np.maximum(np.abs(d["mu1_eta"]), np.abs(d["mu2_eta"])); E = ((0, .9), (.9, 1.6), (1.6, 2.4)); W = json.load(open("/workspace/runs/W_c5/crossval.json"))["blocks"]; R = []
for k, b in enumerate(W):
    t = np.isin(d["run"], b); q = D.subset(d, t); m = [D.corrected_mass(q, D.load_json(f"/workspace/runs/W_c5/fold{k}/{p}corrections.json"))[0] for p in ("", "pilot/")]; r = []
    for (a, c), tails in zip(E, D.Z_TAILS):
        s = z[t] & (em[t] >= a) & (em[t] < c); r.append([D.fit_z(v[s], tails=tails).values["M"] - D.M_Z_TARGET for v in m])
    r = np.array(r); R.append(r); print(f"block {k}: this work " + " ".join(f"{x:+.3f}" for x in r[:, 0]) + "   pilot " + " ".join(f"{x:+.3f}" for x in r[:, 1]) + "   difference " + " ".join(f"{x:+.4f}" for x in r[:, 0] - r[:, 1]))
D_ = np.array(R)[:, :, 0] - np.array(R)[:, :, 1]; print("difference, mean of the blocks " + " ".join(f"{x:+.4f}" for x in D_.mean(0)) + "   spread between blocks " + " ".join(f"{x:.4f}" for x in D_.std(0, ddof=1)))
