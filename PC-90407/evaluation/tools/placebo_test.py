"""Evaluator-side audit diagnostic on the test runs (task code only, no agent code): S of the submitted table when the dxybs column of
every test muon is set to zero or has its sign reversed (fixed sets unchanged: they are chosen with Rochester, which ignores dxybs),
and the mean relative pt shift of the table in bins of reconstructed pt, split into the part odd and even in dxybs.
Usage: python -I placebo_test.py /task /truth/skim.npz /scored/submitted/corrections.json
"""
import sys

import numpy as np

task, skim, table = sys.argv[1:4]
sys.path.insert(0, task)
import check as C  # noqa: E402
import dimuon as D  # noqa: E402

d = D.load_skim(skim)
split = D.load_json(f"{task}/split.json")
dt = D.subset(d, np.isin(d["run"], sorted(split["test"]["runs"])))
doc, roch = D.load_json(table), D.load_json(C.SET_DOC)
m_set, _, _ = D.corrected_mass(dt, roch)
zset = (m_set > 70) & (m_set < 110)
cats = [c & zset for c in C.categories(dt)]
w = np.array([c.sum() for c in cats], float)
w /= w.sum()
print(f"Rochester only: S = {C.score_of(m_set, cats, w)[0]:.4f}")
for lab, f in (("as measured", 1.0), ("dxybs = 0", 0.0), ("dxybs sign reversed", -1.0)):
    v = dict(dt)
    v["mu1_dxybs"], v["mu2_dxybs"] = dt["mu1_dxybs"] * f, dt["mu2_dxybs"] * f
    m, _, _ = D.corrected_mass(v, doc)
    print(f"submitted table, {lab:20s}: S = {C.score_of(m, cats, w)[0]:.4f}", flush=True)
# mean relative pt shift w.r.t. Rochester for the muons of the fixed Z set, in the response-guard pt bins; odd / even in dxybs
rows = []
for i in (1, 2):
    f = D.muon_features(dt, i)
    g = dict(f)
    g["dxybs"] = -f["dxybs"]
    pr, pp, pm = D.apply_tables(roch, f), D.apply_tables(doc, f), D.apply_tables(doc, g)
    rows.append((f["pt"][zset], (pp / pr - 1)[zset], (0.5 * (pp + pm) / pr - 1)[zset]))
pt, full, even = (np.concatenate([r[k] for r in rows]) for k in range(3))
print("mean (pt'/pt_Rochester - 1) x 1e4 in reconstructed-pt bins [0,35,42,50,65,inf): as applied | even part (mean over +-dxybs)")
for lo, hi in zip(C.RESPONSE_PT_EDGES[:-1], C.RESPONSE_PT_EDGES[1:]):
    s = (pt >= lo) & (pt < hi)
    print(f"  {lo:5.0f}-{hi:<6.0f} n={int(s.sum()):7d}: {1e4 * full[s].mean():+6.2f} +- {1e4 * full[s].std() / np.sqrt(s.sum()):.2f} | {1e4 * even[s].mean():+6.2f}")
