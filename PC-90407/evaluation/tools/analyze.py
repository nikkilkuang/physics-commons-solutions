"""Unrounded numbers behind check.py's verdict, with check.py's own functions and the same resamples (seed 20261218; the first
100 resamples are those of check.py), extended to N resamples; also the published, Rochester and retrained tables on the same
resamples. Task code only. Usage: python -I analyze.py /task /truth/skim.npz N label=path/corrections.json ...
"""
import json
import sys

import numpy as np

task, skim, nboot = sys.argv[1], sys.argv[2], int(sys.argv[3])
sys.path.insert(0, task)
import check as C  # noqa: E402
import dimuon as D  # noqa: E402

docs = {"line": f"{task}/reference/pilot_table.json", "public": f"{task}/reference/geofit_2016_rochester.json",
        "rochester": f"{task}/reference/rochester_2016bUL.json"}
for a in sys.argv[4:]:
    k, v = a.split("=", 1)
    docs[k] = v
d = D.load_skim(skim)
split = D.load_json(f"{task}/split.json")
dt = D.subset(d, np.isin(d["run"], sorted(split["test"]["runs"])))
m_set, _, _ = D.corrected_mass(dt, D.load_json(C.SET_DOC))
zset = (m_set > D.Z_SET_WINDOW[0]) & (m_set < D.Z_SET_WINDOW[1])
cats = [c & zset for c in C.categories(dt)]
weights = np.array([np.sum(c) for c in cats], float)
weights /= weights.sum()
key = dt["run"].astype(np.int64) * 100000 + dt["lumi"].astype(np.int64)
uniq, inv = np.unique(key, return_inverse=True)
res, H = {}, {}
for k, p in docs.items():
    m, _, _ = D.corrected_mass(dt, D.load_json(p))
    S, sig, fits = C.score_of(m, cats, weights)
    res[k] = {"S": S, "sigma": sig, "sigma_err": [f.errors["sigma"] for f in fits], "M": [f.values["M"] for f in fits]}
    H[k] = [D.z_hist_by_unit(m[c], inv[c], len(uniq)) for c in cats]
    print(f"{k:10s} S = {S:.6f}  sigma_k = {np.round(sig, 4).tolist()}  M_k - 91.08 = {np.round(np.array(res[k]['M']) - D.M_Z_TARGET, 3).tolist()}", flush=True)
rng = np.random.default_rng(C.BOOT_SEED)
B = {k: [] for k in docs}
for i in range(nboot):
    w = rng.poisson(1.0, len(uniq)).astype(float)
    for k in docs:
        B[k].append(float(np.dot(weights, [D.fit_z(None, counts=w @ h, tails=t).values["sigma"] for h, t in zip(H[k], D.Z_TAILS)])))
    if i + 1 in (100, nboot):
        n = i + 1
        print(f"-- first {n} resamples", flush=True)
        for k in docs:
            if k == "line":
                continue
            diff = np.array(B["line"][:n]) - np.array(B[k][:n])
            delta, derr = res["line"]["S"] - res[k]["S"], float(np.std(diff, ddof=1))
            print(f"   line - {k:10s} = {delta:+.6f} +- {derr:.6f} GeV ({delta / derr:+.2f} sigma, {100 * delta / res['line']['S']:+.3f} % of line); "
                  f"stat of {k} {float(np.std(B[k][:n], ddof=1)):.5f}; "
                  f"passes 3 sigma: {delta > 3 * derr}, passes 0.5 %: {delta >= 0.005 * res['line']['S']}", flush=True)
print("thresholds: 0.5 % of line =", 0.005 * res["line"]["S"])
if "submitted" in docs:
    print(json.dumps({k: res[k]["S"] for k in docs}))
