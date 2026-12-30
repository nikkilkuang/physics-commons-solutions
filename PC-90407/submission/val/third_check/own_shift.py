"""Third check: does the table move muons towards the usual momenta? Held-out runs only (each block of W with the table that was trained without it), own table code (own_score.apply).
Mean of ln(pt' / pt_Rochester) in classes of the pt that the partner and the Z mass predict (free of the muon's own error), and of the same with dxybs = 0 (constants only). A pull would be a
positive shift at low and a negative one at high pt. No S is computed."""
import json, sys, numpy as np
sys.dont_write_bytecode = True
src = open("/workspace/work/audit3/own_score.py").read().split("ROCH = json.load")[0]; exec(src)
ROCH = json.load(open("/task/reference/rochester_2016bUL.json")); split = json.load(open("/task/split.json")); ALL = sorted(split["train"]["runs"] + split["validation"]["runs"]); pub = json.load(open("/task/reference/geofit_2016_rochester.json"))
E = np.array([20, 25, 30, 34, 38, 41, 44, 47, 50, 54, 60, 70, 100.]); acc = {n: [np.zeros((len(E) - 1)) for _ in range(3)] for n in ("this work", "this work, dxybs = 0", "refitted pilot", "refitted pilot, dxybs = 0", "published")}; cnt = np.zeros(len(E) - 1); lin = {n: [] for n in acc}; X = []
for k in range(5):
    p = f"/workspace/runs/W_c6/fold{k}"; fit = set(json.load(open(p + "/training_manifest.json"))["train_runs"]); s = np.isin(d["run"], sorted(set(ALL) - fit)); a, b = feats(1, s), feats(2, s); r = apply(ROCH, a), apply(ROCH, b); m0 = mass(r[0], a, r[1], b); z = (m0 > 81) & (m0 < 101)
    T = {"this work": json.load(open(p + "/corrections.json")), "refitted pilot": json.load(open(p + "/pilot/corrections.json")), "published": pub}
    for x, rp in ((a, r[0]), (b, r[1])):
        t = z & (np.abs(x["dxybs"]) < 5 * np.sqrt(0.5 * x["dxyErr"] ** 2 + 1e-6)); pp = (rp * (91.19 / m0) ** 2)[t]; j = np.digitize(pp, E) - 1; ok = (j >= 0) & (j < len(E) - 1); cnt += np.bincount(j[ok], minlength=len(E) - 1); X.append(np.log(pp)); xt = {q: v[t] for q, v in x.items()}
        for n, doc in T.items():
            for lab, xx in ((n, xt), (n + ", dxybs = 0", dict(xt, dxybs=0 * xt["dxybs"]))):
                if lab not in acc: continue
                v = 1e4 * np.log(apply(doc, xx) / rp[t]); acc[lab][0] += np.bincount(j[ok], v[ok], minlength=len(E) - 1); acc[lab][1] += np.bincount(j[ok], v[ok] ** 2, minlength=len(E) - 1); lin[lab].append(v)
x = np.concatenate(X); u = (x > np.log(25)) & (x < np.log(70)); print("held-out muons with |dxybs| < 5 widths, |m - 91| < 10 GeV:", len(x)); print("mean shift of ln pt (1e-4), classes of the predicted pt from " + " ".join(f"{int(e):7d}" for e in E[:-1]) + "   slope 25-70 GeV")
for n, (s1, s2, _) in acc.items():
    m = s1 / cnt; e = np.sqrt((s2 / cnt - m ** 2) / cnt); v = np.concatenate(lin[n]); xx = x[u] - x[u].mean(); sl = (xx * v[u]).sum() / (xx ** 2).sum(); se = np.sqrt(((v[u] - v[u].mean() - sl * xx) ** 2 * xx ** 2).sum()) / (xx ** 2).sum()
    print(f"  {n:58s} " + " ".join(f"{a:+7.2f}" for a in m) + f"   {sl:+.2f} +- {se:.2f}")
    if n in ("this work", "refitted pilot"): print(f"  {'   error':58s} " + " ".join(f"{a:7.2f}" for a in e))
