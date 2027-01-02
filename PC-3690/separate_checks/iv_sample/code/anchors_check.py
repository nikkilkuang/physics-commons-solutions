"""Sanity: my own implementation of (A)-(C) reproduces the published anchors (numerical)."""
import sys, json, math
sys.path.insert(0, __import__('os').path.dirname(__file__))
import numpy as np
from flint import arb
from lattice import short_vectors, saturated_planes, H_D5, H_D5s
import energy_arb as E
def sigma1(j): return sum(d for d in range(1, j + 1) if j % d == 0)
def value(H, obj, R=14.0, Amax=5.0):
    G = np.linalg.inv(H)
    S3 = arb(0); S1 = arb(0)
    for M, kv3, kv1 in ((H, 'KH3', 'KH1'), (G, 'KG3', 'KG1')):
        for v in short_vectors(M, R):
            q = arb(float(np.array(v) @ M @ np.array(v)))
            S3 += E.kern(kv3, q); S1 += E.kern(kv1, q)
    for M, kp in ((G, 'PG3'), (H, 'PH3')):
        for p, (a, b, A) in saturated_planes(M, Amax).items():
            j = 1
            while j * A <= Amax * 1.5:
                S3 += sigma1(j) * E.kern(kp, arb(j * A)); j += 1
    return E.finish(obj, S3, S1)
def main():
  out = {}
  for name, H in (('D5', H_D5()), ('D5*', H_D5s())):
    for obj in ('E3', 'W'):
        v = value(H, obj); out[name + ' ' + obj] = str(v); print(name, obj, v, flush=True)
  json.dump(out, open(sys.argv[1], 'w'), indent=1)
if __name__ == "__main__": main()
