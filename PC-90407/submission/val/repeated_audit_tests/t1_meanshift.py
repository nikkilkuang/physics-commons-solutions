"""Is the applied correction a pull toward the usual momenta? Mean relative change of pt by the table against (a) the measured pt, (b) the pt predicted by the partner and the
Z mass (does not contain the muon's own error). A measurement: (a) may vary, (b) must be flat apart from the constants b(eta). A momentum prior: (b) falls with pt.
No S and no likelihood is computed. Table fitted on the 35 train runs -> validation muons; table fitted on 29 early runs -> 6 later runs; pilot, published, c4 for comparison."""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[v] = "2"
import sys, json; sys.path.insert(0, "/task"); import numpy as np, dimuon as D
J = lambda p: json.load(open(p)); split = J("/task/split.json"); R = J("/task/reference/rochester_2016bUL.json")
early = J("/workspace/runs/c6_T/training_manifest.json")["train_runs"]; late = [r for r in split["train"]["runs"] if r not in early]
f = np.load("/data/public/skim_trainval.npz"); run = f["run"]; C = [k for k in f.files if k.startswith("mu")]; A = {k: f[k] for k in C}
E = np.array([20, 28, 32, 35, 38, 41, 44, 47, 50, 54, 58, 65, 80, 200.])
def one(name, doc, runs):
    s = np.isin(run, runs); d = {k: v[s] for k, v in A.items()}; F = [D.muon_features(d, i) for i in (1, 2)]; p0 = [D.apply_tables(R, q) for q in F]
    m0 = D.pair_mass(p0[0], F[0]["eta"], F[0]["phi"], p0[1], F[1]["eta"], F[1]["phi"]); z = (m0 > 80) & (m0 < 100)
    p1 = [D.apply_tables(doc, q) for q in F]
    # subtract what acts without dxybs: same table with dxybs = 0
    pz = [D.apply_tables(doc, dict(q, dxybs=np.zeros_like(q["dxybs"]))) for q in F]
    y = np.concatenate([np.log(a / b)[z] for a, b in zip(p1, pz)]); yt = np.concatenate([np.log(a / b)[z] for a, b in zip(p1, p0)]); meas = np.concatenate([p[z] for p in p0]); pred = np.concatenate([(p * (91.19 / m0) ** 2)[z] for p in p0])
    # pull of dxybs: ordinary muons only, to keep heavy tails out
    dx = np.concatenate([np.abs(q["dxybs"])[z] / np.sqrt(.5 * q["dxyErr"][z] ** 2 + 1e-6) for q in F]); ok = dx < 5
    print(f"{name}: {ok.sum()} muons;  mean ln(pt'/pt[d=0]) in 1e-4 (error)")
    for lab, x in (("measured pt ", meas), ("predicted pt", pred)):
        r = [(1e4 * y[ok & (x >= a) & (x < b)].mean(), 1e4 * y[ok & (x >= a) & (x < b)].std() / max(1, (ok & (x >= a) & (x < b)).sum()) ** .5) for a, b in zip(E[:-1], E[1:])]
        print("   vs " + lab + " " + " ".join(f"{a:+6.1f}({e:.1f})" for a, e in r))
        g = ok & (x > 25) & (x < 70); lx = np.log(x[g]); lx -= lx.mean(); sl = (lx * y[g]).sum() / (lx ** 2).sum(); es = np.sqrt((lx ** 2 * (y[g] - y[g].mean() - sl * lx) ** 2).sum()) / (lx ** 2).sum()
        print(f"        slope d ln(pt'/pt) / d ln(x), 25-70 GeV: {sl * 1e4:+.2f} +- {es * 1e4:.2f} (1e-4)")
print("edges      " + " ".join(f"{e:9g}" for e in E[:-1]))
val, tr = split["validation"]["runs"], split["train"]["runs"]
one("c6 (35 runs) on validation", J("/workspace/runs/c6_V/corrections.json"), val)
one("c5 (35 runs) on validation", J("/workspace/runs/c5_V/corrections.json"), val)
one("c4 (35 runs) on validation", J("/workspace/runs/c4_V/corrections.json"), val)
one("pilot (35 runs) on validation", J("/workspace/runs/pilot_retrained/corrections.json"), val)
one("published on validation", J("/task/reference/geofit_2016_rochester.json"), val)
one("c6 (29 runs) on 6 later train runs", J("/workspace/runs/c6_T/corrections.json"), late)
one("final table (in sample), all 46 runs", J("/workspace/runs/final_c6_seed1/corrections.json"), val + tr)
