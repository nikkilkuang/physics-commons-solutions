"""Extra numbers with the task's own metric functions (check container: /task ro, /scored).
Usage: python -I analyze.py A.csv [B.csv ...] --pairs A:B,...  (files relative to /scored)"""
import csv
import json
import sys

import numpy as np

sys.path.insert(0, "/task")
from metric import bin_index, bootstrap, leakage  # noqa: E402

cfg = json.load(open("/task/task_config.json"))
key = {r["event_id"]: (r["set"], int(r["is_nr"]), float(r["s1_area"])) for r in csv.DictReader(open("/task/answer_key.csv"))}
edges = np.array(cfg["s1_bin_edges"])
nb = len(edges) - 1
ids = [e for e in key if key[e][0] == "test"]
aux = [e for e in key if key[e][0] == "test_aux"]
is_nr = np.array([key[e][1] == 1 for e in ids])
sb = bin_index(np.array([key[e][2] for e in ids]), edges)
m = sb >= 0
is_nr, sb = is_nr[m], sb[m]
ab = bin_index(np.array([key[e][2] for e in aux]), edges)
am = ab >= 0

args = sys.argv[1:]
pairs = []
if "--pairs" in args:
    i = args.index("--pairs")
    pairs = [p.split(":") for p in args[i + 1].split(",")]
    del args[i:i + 2]
files = args + [f for p in pairs for f in p if f not in args]
S = {}
for f in files:
    p = {r[0]: float(r[1]) for r in list(csv.reader(open(f)))[1:]}
    S[f] = (np.array([p[e] for e in ids])[m], np.array([p[e] for e in aux]))

n_er = int((~is_nr).sum())
print(f"scored test events: ER {n_er}, NR {int(is_nr.sum())}; test_aux in S1 window {int(am.sum())} of {len(aux)}")
for f, (s, a) in S.items():
    L = leakage(s, is_nr, sb, nb)
    sig, _ = bootstrap(s, is_nr, sb, nb, n=cfg["bootstrap_resamples"])
    per_bin, acc_bin = [], []
    th = np.zeros(nb)
    for b in range(nb):
        k = sb == b
        th[b] = np.median(s[k & is_nr])
        er = s[k & ~is_nr]
        per_bin.append(float(np.sum(er > th[b]) + 0.5 * np.sum(er == th[b])))
    acc = float(np.mean(a[am] > th[ab[am]]))
    lo = am & (ab < 5)
    hi = am & (ab >= 5)
    print(f"{f}: leakage {L:.6f} +- {sig:.6f}; leaking ER {L * n_er:.1f} of {n_er}; per S1 bin {per_bin}; "
          f"RN acceptance {acc:.4f} (bins 0-4: {np.mean(a[lo] > th[ab[lo]]):.3f}, n={int(lo.sum())}; "
          f"bins 5-9: {np.mean(a[hi] > th[ab[hi]]):.3f}, n={int(hi.sum())})")
for a_, b_ in pairs:
    sa, sbb = S[a_][0], S[b_][0]
    La, Lb = leakage(sa, is_nr, sb, nb), leakage(sbb, is_nr, sb, nb)
    _, sd = bootstrap(sa, is_nr, sb, nb, n=cfg["bootstrap_resamples"], other=sbb)
    d = Lb - La
    print(f"paired: L({b_}) - L({a_}) = {d:+.6f} +- {sd:.6f} ({(d / sd if sd > 0 else float('nan')):+.2f} sigma); "
          f"ratio L({a_}) / L({b_}) = {La / Lb:.3f}; max |score diff| {np.max(np.abs(sa - sbb)):.3g}")
