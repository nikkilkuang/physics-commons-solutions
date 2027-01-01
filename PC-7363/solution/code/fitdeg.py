"""How much do thresholds and complexities depend on the fit? For every fold behind the tables of Secs. 5 to 7 (at least six overlaps and 18 runs) the cubic used in the tables is compared with a parabola, a quartic and a cubic without the two outer overlaps (Sec. 4);
then the two small differences between leading weights of the family (F) in Sec. 6.1 with each of these fits. Stored data only, a few seconds. usage: python3 fitdeg.py [../runs]"""
import json, os, sys, collections, numpy as np
from qfit import fold
R = (sys.argv[1] if len(sys.argv) > 1 else '../runs').rstrip('/')+'/'
SMOOTH = ['final200b', 'box/boxfold200', 'box/boxextra200', 'contfinal', 'contcell', 'contU', 'box/boxfold', 'box/boxextra', 'box/boxfold1600', 'box/boxpred', 'box/boxfold3200', 'ang16', 'ang30']
DILUTED = ['rough/final_h', 'rough/final_hfine', 'rough/final_eps', 'rough/final_step', 'rough/final_mix', 'rough/final_ang', 'rough/final_epsang']
FITS = (('parabola', 2, False), ('quartic', 4, False), ('cubic without the outer overlaps', 3, True))
def load(f):
    g = collections.defaultdict(list)
    for l in open(R+f+'.jsonl'):
        r = json.loads(l)
        if 'name' in r: g[(r['name'], r['p'], r['U'])].append(r)
    return {k: v for k, v in g.items() if len({r['Q'] for r in v}) >= 6 and len(v) >= 18}
def fit(v, deg=3, inner=False):
    """(alpha_d, Sigma_d) from a polynomial of degree deg; inner: without the smallest and the largest overlap"""
    Q = [r['Q'] for r in v]; w = [r for r in v if min(Q) < r['Q'] < max(Q)] if inner else v
    m, ok = fold(*(np.array([r[k] for r in w]) for k in ('q', 'alpha', 'Sigma', 'e')), deg); return np.array([m[0], m[2]])
D = {f: load(f) for f in SMOOTH+DILUTED}; C = {(f, k): [fit(v, d, i)-fit(v) for n, d, i in FITS] for f in D for k, v in D[f].items()}
print(len(C), "weights and grids:", sum(f in SMOOTH for f, k in C), "without and", sum(f in DILUTED for f, k in C), "with many empty or nearly empty bins. Largest change against the cubic, with its sign:")
for t, sel in (("table 5.1, the seven weights without empty bins", lambda f: f == 'final200b'), ("table 5.1, the three diluted weights", lambda f: f == 'rough/final_h'), ("all weights without empty bins", lambda f: f in SMOOTH), ("all diluted weights", lambda f: f in DILUTED),
               ("h and its strictly positive version on the grids of 6.2", lambda f: f in ('rough/final_h', 'rough/final_hfine', 'rough/final_eps')), ("step function (6.2)", lambda f: f == 'rough/final_step'), ("weight with a contact peak and empty bins (6.2)", lambda f: f == 'rough/final_mix')):
    S = [(x, k) for (f, k), x in C.items() if sel(f)]; print("%s (%d)" % (t, len(S)))
    for i, (n, d, o) in enumerate(FITS):
        a, s = (max(S, key=lambda y: abs(y[0][i][j])) for j in (0, 1)); print("   %-33s alpha_d %+.4f (%s, p = %d)   Sigma_d %+.5f (%s, p = %d)" % (n, a[0][i][0], a[1][0], a[1][1], s[0][i][1], s[1][0], s[1][1]))
G = {}
for f in ('box/boxfold', 'box/boxfold1600', 'box/boxfold3200', 'contfinal'): G.update({(k[0], k[1]): v for k, v in D[f].items()})
print("Differences in 6.1 (sL, aL: maxima of the local surfaces for Sigma_d and alpha_d), for the cubic and the other fits in the order above:")
for a, b, j, t in (('sL', 'g2', 1, "Sigma_d(sL) - Sigma_d(g_2)"), ('g1', 'aL', 0, "alpha_d(g_1) - alpha_d(aL) ")):
    for p in (800, 1600, 3200): print("   %s  p = %4d:  %s" % (t, p, "  ".join("%+.4f" % (fit(G[(a, p)], d, i)-fit(G[(b, p)], d, i))[j] for n, d, i in (('cubic', 3, False),)+FITS)))
