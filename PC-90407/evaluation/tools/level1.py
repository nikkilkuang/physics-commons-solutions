"""Level 1 (task.md section 12: all 13 test runs, fraction 1): apply the submitted table to the test runs with an independent
implementation of the table format (task.md section 4; written here, not dimuon.apply_tables), run by run, with the rows of
every run in reversed order; compare the corrected pt with dimuon.apply_tables, and S with the level-0 value (criterion 1e-4 GeV).
Task code (dimuon.fit_z) is used only for the scoring fit itself. No agent code.
Usage: python -I level1.py /task /truth/skim.npz /scored/submitted/corrections.json S_level0
"""
import json
import sys

import numpy as np

task, skim, table, s0 = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
sys.path.insert(0, task)
import dimuon as D  # noqa: E402

MMU = 0.1056583755
MUF = ("eta", "phi", "charge", "pt", "nTrackerLayers", "nStations", "dxyErr", "dxybs", "dzErr", "tunepRelPt")


def feats(d, i):
    f = {k: d[f"mu{i}_{k}"].astype(np.float64) for k in MUF}
    f["relPtErr"] = (d[f"mu{i}_ptErr"] / d[f"mu{i}_pt"]).astype(np.float64)   # definition of task.md section 4 (ptErr / pt)
    return f


def apply_mine(doc, f):
    pt, q = f["pt"].copy(), f["charge"]
    for t in doc["tables"]:
        flat = np.zeros(len(pt), dtype=np.int64)
        for spec in t["features"]:
            e = np.asarray(spec["edges"], float)
            x = pt if spec["name"] == "pt" else f[spec["name"]]
            j = np.digitize(x, e) - 1                          # bin j: e[j] <= x < e[j+1]
            j = np.minimum(np.maximum(j, 0), len(e) - 2)       # outside the edges: first or last bin
            flat = flat * (len(e) - 1) + j                     # C order
        k = np.take(np.asarray(t["a"], float), flat) * (q / pt) + np.take(np.asarray(t["b"], float), flat)
        for name, c in t.get("linear", {}).items():
            k += np.take(np.asarray(c, float), flat) * (pt if name == "pt" else f[name])
        assert np.all(k * q > 0), "curvature sign flip"
        pt = q / k
    return pt


def mass(p1, f1, p2, f2):
    v = [np.stack([p * np.cos(f["phi"]), p * np.sin(f["phi"]), p * np.sinh(f["eta"])]) for p, f in ((p1, f1), (p2, f2))]
    e = [np.sqrt((x ** 2).sum(0) + MMU ** 2) for x in v]
    return np.sqrt(np.maximum((e[0] + e[1]) ** 2 - ((v[0] + v[1]) ** 2).sum(0), 0))


d = D.load_skim(skim)
split = json.load(open(f"{task}/split.json"))
doc = json.load(open(table))
roch = json.load(open(f"{task}/reference/rochester_2016bUL.json"))
order = []
for r in split["test"]["runs"]:                                # unit by unit (runs), reversed row order inside each run
    order.append(np.flatnonzero(d["run"] == r)[::-1])
order = np.concatenate(order)
dt = {k: v[order] for k, v in d.items()}
print(f"level-1 units: {len(split['test']['runs'])} of 13 test runs (fraction 1), {len(order)} pairs, rows reordered")
f1, f2 = feats(dt, 1), feats(dt, 2)
p1, p2 = apply_mine(doc, f1), apply_mine(doc, f2)
t1, t2 = D.apply_tables(doc, D.muon_features(dt, 1)), D.apply_tables(doc, D.muon_features(dt, 2))
dev = max(np.max(np.abs(p1 / t1 - 1)), np.max(np.abs(p2 / t2 - 1)))
print(f"corrected pt, independent implementation vs dimuon.apply_tables: max |relative difference| = {dev:.2e} over {2 * len(order)} muons")
m = mass(p1, f1, p2, f2)
m_task = D.pair_mass(t1, f1["eta"], f1["phi"], t2, f2["eta"], f2["phi"])
print(f"pair mass, independent vs dimuon.pair_mass: max |difference| = {np.max(np.abs(m - m_task)):.2e} GeV")
r1, r2 = apply_mine(roch, f1), apply_mine(roch, f2)
m_set = mass(r1, f1, r2, f2)
zset = (m_set > 70) & (m_set < 110)
emax = np.maximum(np.abs(f1["eta"]), np.abs(f2["eta"]))
cats = [zset & (emax >= lo) & (emax < hi) for lo, hi in ((0.0, 0.9), (0.9, 1.6), (1.6, 2.4))]
w = np.array([c.sum() for c in cats], float)
w /= w.sum()
sig = [D.fit_z(m[c], tails=t).values["sigma"] for c, t in zip(cats, D.Z_TAILS)]
S = float(np.dot(w, sig))
print(f"fixed Z set (independent Rochester application): {int(zset.sum())} pairs; weights {np.round(w, 4).tolist()}")
print(f"S (level 1) = {S:.6f} GeV, sigma_k = {[round(s, 4) for s in sig]}; level 0 printed {s0:.4f}; "
      f"|S1 - S0| = {abs(S - s0):.2e} GeV (rounding of S0 to 4 decimals included); criterion 1e-4: {'PASS' if abs(S - s0) <= 1e-4 else 'FAIL'}")
print(json.dumps({"S_level1": S, "sigma": sig, "max_rel_pt_diff": float(dev), "n_pairs": int(len(order)), "n_zset": int(zset.sum())}))
