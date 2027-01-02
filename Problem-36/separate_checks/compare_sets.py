"""Evaluator: compare the submitted coil set with earlier coil sets by geometry.
usage: python -I compare_sets.py SUBMISSION_JSON OTHER_JSON [OTHER_JSON ...]
For every generating coil of the submission: smallest symmetric Hausdorff distance (m) to any of the 16 coils of the other set,
plus per-coil lengths and currents."""
import sys, json
import numpy as np

DIAG = np.array([[1, 1, 1], [-1, -1, 1], [1, -1, -1], [-1, 1, -1]], dtype=float)
M = 1024
t = np.arange(M) * 2 * np.pi / M
k = np.arange(1, 17)


def pts(c):
    return c[:, 0][None] + np.sin(np.outer(t, k)) @ c[:, 1::2].T + np.cos(np.outer(t, k)) @ c[:, 2::2].T


def length(c):
    d = np.cos(np.outer(t, k)) * k @ c[:, 1::2].T - np.sin(np.outer(t, k)) * k @ c[:, 2::2].T
    return float(2 * np.pi * np.mean(np.linalg.norm(d, axis=1)))


def load(p):
    a = json.load(open(p)); return np.array(a['coils'], float), np.array(a['currents'], float)


def haus(A, B):
    D = np.sqrt(((A[:, None] - B[None]) ** 2).sum(-1)); return float(max(D.min(1).max(), D.min(0).max()))


S, Is = load(sys.argv[1])
SP = [pts(c) for c in S]
print('submission lengths', [round(length(c), 3) for c in S], 'currents', Is.tolist())
for p in sys.argv[2:]:
    O, Io = load(p)
    OP = [pts(c) * DIAG[g] for g in range(4) for c in O]
    row = [min(haus(a, b) for b in OP) for a in SP]
    print(p.split('/')[-2], 'lengths', [round(length(c), 3) for c in O], 'currents', np.round(Io, 4).tolist(), '| min Hausdorff per submitted coil (m):', [round(x, 4) for x in row])
