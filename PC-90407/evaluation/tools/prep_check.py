"""Data and manifest checks (task code only; run in the 'check' container).
Usage: python -I prep_check.py /task /truth/skim.npz /trainval/skim_trainval.npz /scored/training_manifest.json /scored/layout.json
"""
import json
import sys

import numpy as np

task, truth, trainval, manpath, layoutpath = sys.argv[1:6]
sys.path.insert(0, task)
import check  # noqa: E402  (constants only; main() is not run)
import dimuon as D  # noqa: E402

split = json.load(open(f"{task}/split.json"))
runs = {k: set(split[k]["runs"]) for k in ("train", "validation", "test")}
d = D.load_skim(truth)
dig = D.skim_digest(d)
print(f"full pinned skim: {len(d['run'])} pairs, digest {dig}")
print(f"  pinned digest in check.py {check.SKIM_DIGEST}: {'MATCH' if dig == check.SKIM_DIGEST else 'MISMATCH'}")
for k in ("train", "validation", "test"):
    sel = np.isin(d["run"], sorted(runs[k]))
    print(f"  {k}: {len(runs[k])} runs, {int(sel.sum())} pairs (split.json {split[k]['n_pairs']}), "
          f"{len(np.unique(d['run'][sel]))} runs present, {len(np.unique(d['run'][sel].astype(np.int64) * 100000 + d['lumi'][sel]))} lumisections")
print(f"  runs in skim = union of split: {set(np.unique(d['run']).tolist()) == set().union(*runs.values())}")

t = D.load_skim(trainval)
print(f"train+val skim (agent's): {len(t['run'])} pairs, keys equal to full skim: {sorted(t) == sorted(d)}")
nt = ~np.isin(d["run"], sorted(runs["test"]))
same = all(t[k].dtype == d[k].dtype and np.array_equal(t[k], d[k][nt]) for k in d)
print(f"  identical (all {len(d)} columns, same row order, same dtypes) to the full skim without the test runs: {same}")
print(f"  test runs in the train+val skim: {sorted(set(np.unique(t['run']).tolist()) & runs['test'])}")
print(f"  digest of the train+val skim {D.skim_digest(t)} (differs from the pinned one, as expected)")

man = json.load(open(manpath))
tr, se = set(map(int, man["train_runs"])), set(map(int, man.get("selection_runs", [])))
tv = runs["train"] | runs["validation"]
print(f"training_manifest: {len(tr)} train_runs, {len(se)} selection_runs; train_runs == split train+validation: {tr == tv}; "
      f"selection_runs == train+validation: {se == tv}; overlap with test: {sorted((tr | se) & runs['test'])}")
lay = json.load(open(layoutpath))
print(f"layout.json train_runs: {len(lay['train_runs'])} runs; == split train runs: {set(lay['train_runs']) == runs['train']}; "
      f"overlap with test: {sorted(set(lay['train_runs']) & runs['test'])}")
