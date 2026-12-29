"""Out-of-fold scores for the validation proxy: the complete training chain is run on four fifths of the manifest events and
applied to the remaining fifth.

Folds: StratifiedKFold(5, shuffle=True, random_state=FOLD_SEED) over train + validation in the order of split.json; FOLD_SEED 1
gives the folds of the task authors' pilot (reference/pilot.py).

Usage: python cv.py --data /data/public --manifest training_manifest.txt --seed K --out oof.csv
                    [--fold-seed 1] [--jobs 4] [--threads 4] [--save-models DIR]"""
import argparse
import csv
import json
import os
import sys


def run_fold(data, manifest, fold_of, k, seed, threads, save):
    import numpy as np
    import torch
    torch.set_num_threads(threads)
    from erllr.io import read_training, select
    from erllr.model import Model
    ids, ev, y = read_training(data, manifest)
    fold = np.array([fold_of[e] for e in ids])
    model = Model().fit(select(ev, fold != k), y[fold != k], seed, verbose=False)
    if save:
        model.save(os.path.join(save, f"fold_{k}"))
    ratio, prior, logp, _ = model.components(select(ev, fold == k))
    return list(ids[fold == k]), ratio, prior, logp


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--data", required=True)
    p.add_argument("--manifest", required=True)
    p.add_argument("--seed", type=int, required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--fold-seed", type=int, default=1)
    p.add_argument("--jobs", type=int, default=4)
    p.add_argument("--threads", type=int, default=4)
    p.add_argument("--save-models")
    a = p.parse_args()
    for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ[v] = str(a.threads)
    here = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, here)
    os.environ["PYTHONPATH"] = here
    import numpy as np
    from joblib import Parallel, delayed
    from sklearn.model_selection import StratifiedKFold

    with open(os.path.join(a.data, "split.json")) as f:
        split = json.load(f)
    with open(a.manifest) as f:
        wanted = {line.strip() for line in f if line.strip()}
    order = [e for e in split["train"] + split["validation"] if e in wanted]
    label = np.array([0 if e.startswith("ER/") else 1 for e in order])            # for the stratification of the folds only
    fold_of = {}
    for k, (_, held_out) in enumerate(StratifiedKFold(5, shuffle=True, random_state=a.fold_seed).split(np.zeros(len(label)), label)):
        fold_of.update({order[i]: k for i in held_out})

    results = Parallel(a.jobs)(delayed(run_fold)(a.data, a.manifest, fold_of, k, a.seed, a.threads, a.save_models) for k in range(5))
    row = {}
    for k, (ids, ratio, prior, logp) in enumerate(results):
        for i, e in enumerate(ids):
            row[e] = [e, k] + [repr(float(v)) for v in (ratio[i] + prior[i], ratio[i], prior[i], logp[0][i], logp[1][i])]
    with open(a.out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["event_id", "fold", "score", "llr", "prior", "lnp_ER", "lnp_NR"])
        w.writerows(row[e] for e in order)
    print("written", a.out)


if __name__ == "__main__":
    main()
