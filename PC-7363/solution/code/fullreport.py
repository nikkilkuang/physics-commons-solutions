"""Lower branch and area rule (A): summary of fullcurve.jsonl, compared with Sigma_d and alpha_d from the fold runs of table 5.1. usage: fullreport.py [runs directory]"""
import sys, os, json, collections, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qfit import load, result
R = os.path.join(sys.argv[1] if len(sys.argv) > 1 else '../runs', ''); T = {k[0]: result(v, 3)[0] for k, v in load(R+'final200b.jsonl').items()}; G = collections.defaultdict(list)
for l in open(R+'fullcurve.jsonl'): r = json.loads(l); G[r['name']].append(r)
print("weight seeds | alpha_min (staircase) alpha_d (table) | area int (alpha-alpha_d) de | Sigma_d (table) | Sigma at the minimum | last point q, alpha ; alpha_KS | single minimum")
for n in ('flat', 'fopt', 'f1', 'f2', 'fa4', 'fS4', 'fS'):
    V = G.get(n, []);
    if not V: continue
    C = [np.array(r['curve']) for r in V]; i = [int(np.argmin(c[:, 0])) for c in C]; f = lambda x: "/".join("%.3f" % v for v in x)
    print("%-5s %d | %s  %.3f | %s | %.4f | %s | %s | %s" % (n, len(V), f([c[j, 0] for c, j in zip(C, i)]), T[n][0], f([r['area'] for r in V]), T[n][2], f([c[j, 3] for c, j in zip(C, i)]), "; ".join("%.3f, %.2f" % (c[-1, 1], c[-1, 0]) for c in C)+" ; %.1f" % V[0]['KS'], [r['single_min'] for r in V]))
