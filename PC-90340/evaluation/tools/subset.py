"""10 % subset of test_inputs.npz in a new random row order with new opaque ids (inside the container).
Selection seed: first 8 bytes of SHA-256 of the code commit (a stand-in for the level-1 HMAC, whose secret we do not hold).
Usage: python -I subset.py test_inputs.npz COMMIT out.npz out_map.csv"""
import csv
import hashlib
import sys

import numpy as np

src, commit, out, out_map = sys.argv[1:5]
WAVE = {"s1_raw": "s1_off", "s2_raw": "s2_off", "s1_hits": "s1_hits_off", "s2_hits": "s2_hits_off"}
ROW = ["event_id", "hits_bot", "hits_top", "ppeakS1", "ppeakS2", "pbot", "ptop"]
d = dict(np.load(src))
assert set(d) == set(ROW) | set(WAVE) | set(WAVE.values()), sorted(d)
n = len(d["event_id"])
rng = np.random.default_rng(int.from_bytes(hashlib.sha256(commit.encode()).digest()[:8], "big"))
idx = rng.permutation(n)[: int(round(0.1 * n))]          # random rows in random order
o = {k: d[k][idx] for k in ROW}
for w, off in WAVE.items():
    a, b = d[off][idx], d[off][idx + 1]
    o[w] = np.concatenate([d[w][x:y] for x, y in zip(a, b)])
    o[off] = np.concatenate([[0], np.cumsum(b - a)]).astype(d[off].dtype)
new = np.array([f"z{v:07d}" for v in rng.choice(10 ** 7, len(idx), replace=False)])
old = o["event_id"].astype(str)
o["event_id"] = new
np.savez(out, **o)
with open(out_map, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["new_id", "opaque_id"])
    w.writerows(zip(new, old))
print(len(idx), "of", n, "events ->", out)
