"""Bin edges of the beam-spot tables:

    python make_layout.py --skim ... --task /task --manifest M --out layout.json [--seeds 1001,1002,...] [--rounds 12] [--jobs 4]

The edges are a stored setting of train.py, like the knots of the smooth function: made once, from the declared train_runs of the manifest M, and kept
for every later training (train.py refuses edges that were made from runs its own manifest does not declare). The script fits the smooth coefficient exactly
as train.py does and then searches the edges with which tables of the allowed size follow it best (bsc/layout.py). Each seed is an independent
search with its own random numbers; the edges with the smallest loss are written."""
import argparse
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import train  # noqa: E402
import numpy as np  # noqa: E402

from bsc import density, layout, tables  # noqa: E402

# table: features, bins at the start, slopes, |d| edges at the start (um)
N = (("pt", "relPtErr", "dxyErr"), (3, 3, 2), ("pt", "relPtErr", "dxyErr"), (12, 250))
A2 = (("abseta", "pt", "relPtErr"), (3, 2, 2), ("pt", "relPtErr", "abseta"), (12, 120))
A = (("abseta", "pt", "relPtErr"), (4, 2, 3), ("pt", "relPtErr", "abseta"), (12, 200))


def sample(a, cfg, runs):
    D, roch = train.load_task(a.task)
    mu, pt, m, z = train.prepare(D, roch, a.skim, runs, cfg)
    coef, first, shape = train.fit_model(D, z, cfg, roch)
    coef.h[:] = 0.0                                                                                                  # the edges are common to both signs of eta
    pt = train.data.apply_doc(D, dict(roch, tables=first), mu)
    x, ad, _, isz = train.muon_arrays(mu, pt, m, cfg["z_set"])
    t = cfg["tables"]
    f = tables.SumOfTables({"tables": [{"features": ["pt"], "slopes": [], "edges": {"pt": [0, 230, 1e4]}, "dxybs_edges_um": [12, 150]}]}, t, coef, shape.info)
    w = np.where(isz, 1.0, t["other_muon_weight"]) / (isz.sum() / 2e6)                                              # loss in 2 ln L per million Z pairs
    pulls = density.PullShape(x["dxyErr"], ad, t["density"]["dxyErr_classes_um"])
    X, d, _, wt = density.draw(x, w, pulls, f.importance, f.weight, layout.SAMPLE_D, a.points, t["density"], f.D)
    return layout.Sample(X, d, wt, f.target(X, d))


def one(job):
    seed, S, rounds, start, ridge = job
    if start:
        T = layout.from_doc(json.load(open(start)), ridge)
    else:
        r = np.random.default_rng(seed)
        T = [layout.Edges(f, s, {q: layout.quantile_edges(S, q, max(2, n + int(r.integers(-1, 3)))) for q, n in zip(f, nb)}, de, lam)
             for (f, nb, s, de), lam in zip((N, A2, A), ridge)]
    T, loss = layout.anneal(T, S, 20000 - 224, seed, rounds, log=lambda s: print(s, flush=True))
    return loss, seed, layout.to_doc(T), layout.total_bins(T)


def main():
    ap = argparse.ArgumentParser()
    for k in ("skim", "task", "manifest", "out"):
        ap.add_argument("--" + k, required=True)
    ap.add_argument("--settings", default=os.path.join(HERE, "settings.json"))
    ap.add_argument("--seeds", default="1001,1002,1003,1004")
    ap.add_argument("--rounds", type=int, default=12)
    ap.add_argument("--points", type=int, default=800000)
    ap.add_argument("--jobs", type=int, default=4, help="number of parallel searches")
    ap.add_argument("--start", default=None, help="layout file to start from (default: a few bins per table)")
    a = ap.parse_args()
    cfg = json.load(open(a.settings))
    runs = train.data.declared_runs(a.manifest, a.task)
    S = sample(a, cfg, runs)
    seeds = [int(s) for s in a.seeds.split(",")]
    r1 = cfg["tables"]["ridge_first_tables"]
    with ProcessPoolExecutor(min(a.jobs, len(seeds))) as ex:
        res = sorted(ex.map(one, [(s, S, a.rounds, a.start, (r1, r1, 1e-6)) for s in seeds]), key=lambda r: r[0])
    for loss, seed, _, n in res:
        print(f"seed {seed}: loss {loss:.1f} (2 ln L per million Z pairs), {n} bins")
    loss, seed, doc, n = res[0]
    doc.update(loss_2lnL_per_million_pairs=loss, seed=seed, bins=n, train_runs=runs)
    json.dump(doc, open(a.out, "w"), indent=1)


if __name__ == "__main__":
    main()
