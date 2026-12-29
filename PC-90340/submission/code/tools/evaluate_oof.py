"""Validation proxy of the task metric from out-of-fold scores (output of cv.py), with the task's own functions (metric.py).

Usage: python evaluate_oof.py --data /data/public --task /task --scores oof.csv [--reference other_oof.csv]

Prints a JSON object: leakage (as the task reports it: 5 decimals, rounded up), bootstrap error (1000 resamples, stratified by
class), leakage per fold, leaks per S1 bin and, with --reference, the paired difference (same resamples). This is a proxy on
train + validation, not the test metric."""
import argparse
import csv
import json
import math
import os
import sys
import numpy as np


def read(path):
    with open(path) as f:
        return {r["event_id"]: (float(r["score"]), int(r["fold"])) for r in csv.DictReader(f)}


def up(v):
    return round(math.ceil(v * 1e5 - 1e-9) / 1e5, 5)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--data", required=True)
    p.add_argument("--task", required=True)
    p.add_argument("--scores", required=True)
    p.add_argument("--reference")
    a = p.parse_args()
    sys.path.insert(0, a.task)
    from metric import bin_index, bootstrap, leakage
    with open(os.path.join(a.task, "task_config.json")) as f:
        edges = np.array(json.load(f)["s1_bin_edges"])
    s1, dt, label = {}, {}, {}
    for name, c in (("ER.npz", 0), ("NR500.npz", 1)):
        with np.load(os.path.join(a.data, name)) as d:
            for e, p1, p2 in zip(d["event_id"].astype(str), d["ppeakS1"], d["ppeakS2"]):
                s1[e], dt[e], label[e] = p1[1], p2[0] - p1[0], c
    table = read(a.scores)
    other_table = read(a.reference) if a.reference else None
    with open(os.path.join(a.data, "split.json")) as f:
        split = json.load(f)
    ids = split["train"] + split["validation"]
    for name, t in ((a.scores, table), (a.reference, other_table)):
        missing = [e for e in ids if t is not None and e not in t]
        if missing:
            sys.exit(f"{name}: {len(missing)} of {len(ids)} train + validation events have no score")
    ids = [e for e in ids if dt[e] > 0]
    b = bin_index(np.array([s1[e] for e in ids]), edges)
    ids, b = [e for e, k in zip(ids, b) if k >= 0], b[b >= 0]
    nr = np.array([label[e] == 1 for e in ids])
    score, fold = (np.array(v) for v in zip(*[table[e] for e in ids]))
    n = len(edges) - 1
    other = np.array([other_table[e][0] for e in ids]) if other_table else None
    sigma, sigma_delta = bootstrap(score, nr, b, n, other=other)
    leak = leakage(score, nr, b, n)
    out = {"scored_ER": int((~nr).sum()), "scored_NR": int(nr.sum()), "leakage": up(leak), "sigma": round(sigma, 5),
           "leaking_ER": round(leak * float((~nr).sum()), 1),
           "per_fold": [round(leakage(score[fold == k], nr[fold == k], b[fold == k], n), 5) for k in range(fold.max() + 1)],
           "leaks_per_S1_bin": [round(leakage(score[b == k], nr[b == k], b[b == k] - k, 1) * float(np.sum((b == k) & ~nr)), 1)
                                for k in range(n)]}
    if other is not None:
        delta = leakage(other, nr, b, n) - leak
        out.update(reference_leakage=up(leak + delta), ratio=round(leak / (leak + delta), 3), delta=round(delta, 5),
                   sigma_delta=round(sigma_delta, 5), n_sigma=round(delta / sigma_delta, 2))
    print(json.dumps(out))


if __name__ == "__main__":
    main()
