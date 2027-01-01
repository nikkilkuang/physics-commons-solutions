"""Test of the gradient formulas (G2) in the contact family (p = 200, contact bins multiplied by A): d alpha_d/dA and d Sigma_d/dA from (G2) (t_grad.py, two seeds, stored in grad_test.jsonl)
against derivatives of local cubic fits through the six nearest rows of table 5.2 (contact_fine.jsonl). usage: gradtest.py [runs directory]"""
import json, sys, os, collections, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qfit import load, result
R = os.path.join(sys.argv[1] if len(sys.argv) > 1 else '../runs', ''); G = collections.defaultdict(list); rng = np.random.default_rng(0); T = []
for l in open(R+'grad_test.jsonl'): r = json.loads(l); G[r['A']].append(r)
for k, v in load(R+'contact_fine.jsonl').items(): m, er, ok, ns, n = result(v, 3); T.append((float(k[1][2:]), m[0], m[2], er[0], er[2]))
T = np.array(sorted(T))
def der(a, c, npt=6):
    x = T[np.argsort(abs(T[:, 0]-a))[:npt]]; f = lambda y: np.polyfit(x[:, 0]-a, y, 3, w=1/x[:, c+2])[-2]
    return f(x[:, c]), np.std([f(x[:, c]+x[:, c+2]*rng.normal(size=npt)) for _ in range(400)])
def mean(v, k): x = [r[k] for r in v]; return np.mean(x), np.std(x, ddof=1)/len(x)**.5
print("  A   d alpha_d/dA: (G2)   fit of table 5.2    d Sigma_d/dA: (G2)   fit of table 5.2")
for A in sorted(G): print("%.1f   %7.3f(%.3f)     %7.3f(%.3f)        %.4f(%.4f)       %.4f(%.4f)" % (A, *mean(G[A], 'dalpha_dA'), *der(A, 1), *mean(G[A], 'dSigma_dA'), *der(A, 2)))
