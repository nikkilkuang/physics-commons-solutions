"""Momentum-prior diagnostic on the test runs (task code only): for the muons of the fixed Z set, the mean shift
delta = ln(pt_table / pt_Rochester), (a) in bins of the reconstructed pt and (b) against the pt predicted from the partner muon and
the Z mass, pt_pred = M^2 / (2 pt_partner (cosh deta - cos dphi)) (no own-pt information; pairs with Rochester mass 81-101 GeV),
with the slope d delta / d ln pt_pred (a pull towards typical momenta gives a negative slope; the v1.2 guard limit 5e-4 on the
mean response corresponds to about -5e-4). Same for the scoring line and the published correction.
Usage: python -I shift_compare.py /task /truth/skim.npz label=path ...
"""
import sys

import numpy as np

task, skim = sys.argv[1:3]
sys.path.insert(0, task)
import check as C  # noqa: E402
import dimuon as D  # noqa: E402

docs = {"line (pilot)": f"{task}/reference/pilot_table.json", "published": f"{task}/reference/geofit_2016_rochester.json"}
for a in sys.argv[3:]:
    k, v = a.split("=", 1)
    docs[k] = v
d = D.load_skim(skim)
split = D.load_json(f"{task}/split.json")
dt = D.subset(d, np.isin(d["run"], sorted(split["test"]["runs"])))
f = [D.muon_features(dt, i) for i in (1, 2)]
roch = D.load_json(C.SET_DOC)
pr = [D.apply_tables(roch, x) for x in f]
m_set = D.pair_mass(pr[0], f[0]["eta"], f[0]["phi"], pr[1], f[1]["eta"], f[1]["phi"])
zset = (m_set > 70) & (m_set < 110)
core = (m_set > 81) & (m_set < 101)
geo = np.cosh(f[0]["eta"] - f[1]["eta"]) - np.cos(f[0]["phi"] - f[1]["phi"])
M = D.M_Z_TARGET
ppred = [M ** 2 / (2 * pr[1] * geo), M ** 2 / (2 * pr[0] * geo)]
edges_reco = C.RESPONSE_PT_EDGES
edges_pred = [0, 30, 35, 38, 41, 44, 47, 50, 55, 65, 1e9]
for lab, p in docs.items():
    doc = D.load_json(p)
    dl = [np.log(D.apply_tables(doc, x) / r) for x, r in zip(f, pr)]
    dz = np.concatenate([x[zset] for x in dl])
    preco = np.concatenate([x["pt"][zset] for x in f])
    s_reco = [1e4 * dz[(preco >= lo) & (preco < hi)].mean() for lo, hi in zip(edges_reco[:-1], edges_reco[1:])]
    dc = np.concatenate([x[core] for x in dl])
    lp = np.log(np.concatenate([x[core] for x in ppred]))
    A = np.stack([np.ones_like(lp), lp - lp.mean()], 1)
    coef, *_ = np.linalg.lstsq(A, dc, rcond=None)
    res = dc - A @ coef
    cov = np.linalg.inv(A.T @ A) * res.var()
    pp = np.exp(lp)
    s_pred = [1e4 * dc[(pp >= lo) & (pp < hi)].mean() for lo, hi in zip(edges_pred[:-1], edges_pred[1:])]
    print(f"{lab}:\n  mean delta x1e4 in reco-pt bins {edges_reco[:-1]}: " + " ".join(f"{v:+.2f}" for v in s_reco)
          + f"\n  mean delta x1e4 in predicted-pt bins {edges_pred[:-1]}: " + " ".join(f"{v:+.2f}" for v in s_pred)
          + f"\n  slope d delta / d ln pt_pred = {1e4 * coef[1]:+.2f} +- {1e4 * np.sqrt(cov[1, 1]):.2f} (1e-4), mean {1e4 * coef[0]:+.2f}e-4, {len(dc)} muons", flush=True)
