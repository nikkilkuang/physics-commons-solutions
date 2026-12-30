"""Reading of the declared runs. Only the per-muon quantities that the correction uses are read from the skim file.

Not read at all: dxy, dz (relative to the primary vertex), isolation, lumi, event, tunepRelPt, nTrackerLayers, nStations, dzErr.
`run` is used only to select the declared runs and is dropped afterwards.
"""
import json
import os

import numpy as np

COLUMNS = ("pt", "eta", "phi", "charge", "ptErr", "dxyErr", "dxybs")


def declared_runs(manifest, task, layout=None):
    """the train_runs of the manifest, after two checks: no test run is declared for any purpose, and the bin edges (`layout`) were made from declared runs only"""
    man, split = json.load(open(manifest)), json.load(open(os.path.join(task, "split.json")))
    runs = sorted({int(r) for r in man["train_runs"]})
    declared = set(runs) | {int(r) for r in man.get("selection_runs", [])}
    if declared & set(split["test"]["runs"]):
        raise SystemExit("the manifest lists test runs")
    if layout is not None and set(layout["train_runs"]) - declared:
        raise SystemExit("the bin edges were made from runs that the manifest does not declare")
    return runs


def load_declared(skim, runs):
    """Pairs of the declared runs: [mu1, mu2], each a dict of float64 arrays (lengths in cm, momenta in GeV)."""
    with np.load(skim) as f:
        s = np.isin(f["run"], np.asarray(sorted(runs)))
        mu = []
        for i in (1, 2):
            c = {k: f[f"mu{i}_{k}"][s] for k in COLUMNS}
            c["relPtErr"] = c["ptErr"] / c["pt"]                # same definition (and float32 arithmetic) as dimuon.muon_features
            del c["ptErr"]
            mu.append({k: v.astype(np.float64) for k, v in c.items()})
        missing = sorted(set(runs) - set(np.unique(f["run"][s]).tolist()))
    if missing:
        raise SystemExit(f"declared runs without data in the skim: {missing}")
    return mu


def apply_doc(D, doc, mu):
    """corrected pt of both muons with the task's own apply_tables (it only looks at the columns the tables name)"""
    return [D.apply_tables(doc, m) for m in mu]


def mass(D, mu, pt):
    return D.pair_mass(pt[0], mu[0]["eta"], mu[0]["phi"], pt[1], mu[1]["eta"], mu[1]["phi"])


def stack(mu, sel, pt):
    """arrays [2, n] of the selected pairs; `rpt` is the Rochester-corrected pt"""
    z = {k: np.stack([m[k][sel] for m in mu]) for k in mu[0]}
    z["rpt"] = np.stack([p[sel] for p in pt])
    return z
