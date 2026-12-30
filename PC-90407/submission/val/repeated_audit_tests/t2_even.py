"""Splits the mean curvature change of the final table into its even and odd part in dxybs, against the pt predicted by the partner. Relative change x = 1 - k'/k'(d=0) = -(correction)/k. No S, no likelihood."""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[v] = "2"
import sys, json; sys.path.insert(0, "/task"); import numpy as np, dimuon as D
J = lambda p: json.load(open(p)); R = J("/task/reference/rochester_2016bUL.json"); split = J("/task/split.json")
f = np.load("/data/public/skim_trainval.npz"); d = {k: f[k] for k in f.files if k.startswith("mu")}; F = [D.muon_features(d, i) for i in (1, 2)]; p0 = [D.apply_tables(R, q) for q in F]
m0 = D.pair_mass(p0[0], F[0]["eta"], F[0]["phi"], p0[1], F[1]["eta"], F[1]["phi"]); z = (m0 > 80) & (m0 < 100); F = [{k: v[z] for k, v in q.items()} for q in F]; p0 = [p[z] for p in p0]; m0 = m0[z]
meas = np.concatenate(p0); pred = np.concatenate([p * (91.19 / m0) ** 2 for p in p0]); ae = np.abs(np.concatenate([q["eta"] for q in F])); rel = np.concatenate([q["relPtErr"] for q in F])
pull = np.concatenate([np.abs(q["dxybs"]) / np.sqrt(.5 * q["dxyErr"] ** 2 + 1e-6) for q in F]); ok = pull < 5
E = np.array([20, 28, 32, 35, 38, 41, 44, 47, 50, 54, 58, 65, 80, 200.])
def table(doc, s): return np.concatenate([1 / D.apply_tables(doc, dict(q, dxybs=s * q["dxybs"])) for q in F])
def line(lab, y, x, sel):
    r = [(1e4 * y[sel & (x >= a) & (x < b)].mean(), 1e4 * y[sel & (x >= a) & (x < b)].std() / (sel & (x >= a) & (x < b)).sum() ** .5) for a, b in zip(E[:-1], E[1:])]
    g = sel & (x > 25) & (x < 70); lx = np.log(x[g]); lx -= lx.mean(); sl = (lx * y[g]).sum() / (lx ** 2).sum(); es = np.sqrt((lx ** 2 * (y[g] - y[g].mean() - sl * lx) ** 2).sum()) / (lx ** 2).sum()
    print(f"  {lab:26s}" + " ".join(f"{a:+5.1f}({e:.1f})" for a, e in r) + f" | slope 25-70: {1e4 * sl:+.2f} +- {1e4 * es:.2f}")
print("edges of pt                 " + " ".join(f"{e:9g}" for e in E[:-1]))
for name, p in (("final c6", "/workspace/runs/final_c6_seed1/corrections.json"), ("pilot shipped", "/task/reference/pilot_table.json"), ("published", "/task/reference/geofit_2016_rochester.json")):
    doc = J(p); kz, kp, kn = table(doc, 0.0), table(doc, 1.0), table(doc, -1.0); xp, xn = 1 - kp / kz, 1 - kn / kz; ev, od = .5 * (xp + xn), .5 * (xp - xn)
    print(name, " relative change of 1/pt, sign so that + means pt goes up, 1e-4")
    for lab, x in (("measured", meas), ("predicted", pred)): line("total vs " + lab, xp, x, ok); line("even vs " + lab, ev, x, ok); line("odd vs " + lab, od, x, ok)
    for a, b in ((0, .9), (.9, 1.6), (1.6, 2.4)): line(f"even vs predicted {a}-{b}", ev, pred, ok & (ae >= a) & (ae < b)); line(f"odd  vs predicted {a}-{b}", od, pred, ok & (ae >= a) & (ae < b))
    if name == "final c6":
        for a, b in ((0, .015), (.015, .025), (.025, .04), (.04, 1)): line(f"even vs pred, rel {a}-{b}", ev, pred, ok & (rel >= a) & (rel < b)); line(f"odd  vs pred, rel {a}-{b}", od, pred, ok & (rel >= a) & (rel < b))
