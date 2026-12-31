"""Builds the fixed background-only evaluation suite from HELD-OUT background (plan.md sections 3 and 8). Not used by train.py.

  python build_suite.py --data /data/public/train_background.npy --out <dir>     (about 2 GB)
"""
import argparse
import os
import sys

import numpy as np
import torch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import data  # noqa: E402
import synth  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--data", required=True)
ap.add_argument("--out", required=True)
ap.add_argument("--n", type=int, default=500_000)
ap.add_argument("--threads", type=int, default=4)
a = ap.parse_args()
torch.set_num_threads(a.threads)
os.makedirs(a.out, exist_ok=True)
x = np.load(a.data, mmap_mode="r")
ho, va, fit = data.parts(data.split_hash(x))
xh = torch.from_numpy(np.ascontiguousarray(x[ho]))
np.save(f"{a.out}/ho_bkg.npy", xh.numpy())
S = synth.Synth(xh, 20261230)
for f in synth.FAMILIES + synth.STRESS:
    e = torch.cat([S.make(f, 50_000) for _ in range(a.n // 50_000)])
    np.save(f"{a.out}/suite_{f}.npy", e.numpy())
    print(f, tuple(e.shape), "median MET %.1f" % e[:, 0].median(), flush=True)
