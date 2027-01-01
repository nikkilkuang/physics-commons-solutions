"""Change of alpha_d and Sigma_d of weights of (F) from p = 800 to p = 1600 (solution.md 6.1), and what it implies for the members that were simulated only at p = 800.
usage: boxfiner.py runsdir     (reads contfinal.jsonl, box/boxfold.jsonl, box/boxextra.jsonl, box/boxfold1600.jsonl, box/boxpred.jsonl and the five files of designs)
Folds and their errors: result of qfit.py with a cubic, as in the tables. Weights: the 15 candidates (g1, a3, a4, aL, ax, ar1..3, g2, s3, s4, sL, sr1..3) and the five members run because of large predicted values (ap1, ap2, sp1..3).
Model: change = c0 + c1 (B - 7) + c2 B1 + c3 B2 + c4 C, fitted by weighted least squares to the 15 candidates, or to all of them except a3; it is tested with the five later members and added to the single folds of all members at p = 800."""
import os; os.environ['OPENBLAS_NUM_THREADS'] = '1'
import sys, json, numpy as np
import boxfit as bf
from qfit import result
from scipy.optimize import linprog
R = sys.argv[1]+'/'; bf.setup('F'); G = {}
for fn in ('contfinal.jsonl', 'box/boxfold.jsonl', 'box/boxextra.jsonl', 'box/boxfold1600.jsonl', 'box/boxpred.jsonl'):
    if os.path.exists(R+fn):
        for l in open(R+fn): r = json.loads(l); G.setdefault((r['name'], r['p']), []).append(r)
def fold(v): m, e = result(v, 3)[:2]; return np.array([m[0], m[2]]), np.array([e[0], e[2]])          # alpha_d, Sigma_d and their errors
full = lambda k: k in G and len({r['Q'] for r in G[k]}) >= 6 and len(G[k]) >= 18
N = sorted((n for n, p in G if p == 1600 and full((n, 800)) and full((n, 1600))), key=lambda n: (n[1] == 'p', n)); psi = np.array([[float(v) for v in G[(n, 800)][0]['spec'][5:].split(',')[:4]] for n in N]); V8, V6 = ([fold(G[(n, p)]) for n in N] for p in (800, 1600)); D = np.array([b[0]-a[0] for a, b in zip(V8, V6)]); E = np.array([np.hypot(a[1], b[1]) for a, b in zip(V8, V6)])
old = np.array([n[1] != 'p' for n in N]); F = lambda X: np.column_stack([np.ones(len(X)), np.atleast_2d(X)[:, 0]-7, np.atleast_2d(X)[:, 1:]])
for n, x, d, e in zip(N, psi, D, E): print("%-4s B %6.2f B1 %5.2f B2 %5.2f C %5.2f   change of alpha_d %+.3f(%.3f)  of Sigma_d %+.4f(%.4f)" % (n, *x, d[0], e[0], d[1], e[1]))
for t, ref, k, nm, tol in (('a', 'g1', 0, 'alpha_d', .10), ('s', 'g2', 1, 'Sigma_d', .010)):          # rule of plan.md, item 13
    v0, e0 = V6[N.index(ref)]
    for n in [x for x in N if x[0] == t]: v, e = V6[N.index(n)]; d = v[k]-v0[k]; er = np.hypot(e[k], e0[k]); print("p = 1600: %-4s %s %.4f, minus %s: %+.4f(%.4f)  %s" % (n, nm, v[k], ref, d, er, "REPLACES" if d > tol else "larger by more than three errors" if d > 3*er else "equal within three errors" if abs(d) <= 3*er else "smaller"))
for n in [x for x in N if x[0] == 's']:          # same overlaps and seeds as g2, hence the same random numbers: difference seed by seed
    for p in (800, 1600):
        A, B = ({(r['Q'], r['seed']): r for r in G[(m, p)]} for m in (n, 'g2'))
        if set(A) == set(B): d = np.array([result([r for r in A.values() if r['seed'] == s], 3)[0][2]-result([r for r in B.values() if r['seed'] == s], 3)[0][2] for s in sorted({k[1] for k in A})]); print("p = %d: Sigma_d(%s) - Sigma_d(g2) seed by seed: %s, mean %+.4f(%.4f)" % (p, n, " ".join("%+.4f" % v for v in d), d.mean(), d.std(ddof=1)/len(d)**.5))
def fit(m):
    """weighted fit for alpha_d and Sigma_d; coefficients, covariances (scaled with chi^2/dof if it is above 1), chi^2/dof, rms residual"""
    o = []
    for k in (0, 1):
        A = F(psi[m])/E[m, k][:, None]; C = np.linalg.inv(A.T@A); c = C@A.T@(D[m, k]/E[m, k]); r = D[m, k]-F(psi[m])@c; nf = m.sum()-5; x2 = ((r/E[m, k])**2).sum()/nf; o.append((c, C*max(x2, 1), x2, np.sqrt((r**2).sum()/nf)))
    return o
pred = lambda M, X: [(F(X)@c, np.sqrt(np.einsum('ij,jk,ik->i', F(X), C, F(X)))) for c, C, _, _ in M]
for lab, m in (("15 candidates", old), ("without a3", old & (np.array(N) != 'a3'))):
    M = fit(m); P = pred(M, psi); print("linear model, %s: alpha_d chi^2/dof %.1f, rms residual %.3f; Sigma_d chi^2/dof %.1f, rms residual %.4f" % (lab, M[0][2], M[0][3], M[1][2], M[1][3]))
    for i, n in enumerate(N):
        if not m[i]: s = [np.hypot(E[i, k], P[k][1][i]) for k in (0, 1)]; print("   not in the fit: %-4s change of alpha_d %+.3f(%.3f), model %+.3f(%.3f), %+.1f errors; of Sigma_d %+.4f(%.4f), model %+.4f(%.4f), %+.1f errors" % (n, D[i, 0], E[i, 0], P[0][0][i], P[0][1][i], (D[i, 0]-P[0][0][i])/s[0], D[i, 1], E[i, 1], P[1][0][i], P[1][1][i], (D[i, 1]-P[1][0][i])/s[1]))
M = fit(old); Q = sum([bf.load(R+f) for f in ('csurf_a.jsonl', 'csurf_s.jsonl', 'box/csurf_box.jsonl', 'box/top_a.jsonl', 'box/top_s.jsonl')], []); V = [bf.rawfold(r['rows']) for r in Q]; X = np.array([r['psi'] for r in Q]); a8 = np.array([v[0] for v in V]); S8 = np.array([v[1] for v in V]); ok = np.array([v[4] for v in V]) & (np.array([r['KS'] for r in Q]) > a8); (da, ea), (dS, eS) = pred(M, X); a6, S6 = a8+da, S8+dS
run = np.array([np.abs(psi-x).max(1).min() < 1e-3 for x in X]); hull = np.array([linprog(np.zeros(old.sum()), A_eq=np.vstack([psi[old].T, np.ones(old.sum())]), b_eq=np.r_[x, 1], bounds=(0, None)).status == 0 for x in X])
print("%d admissible members (single folds at p = 800), %d of them run directly on both grids; of the other %d, %d lie in the convex hull of the 15 candidates" % (ok.sum(), (ok & run).sum(), (ok & ~run).sum(), (ok & ~run & hull).sum()))
for nm, v8, v6, e, o in (('alpha_d', a8, a6, ea, S6), ('Sigma_d', S8, S6, eS, a6)):
    i = [k for k in np.argsort(-v6) if ok[k]][:10]; print("largest predicted %s at p = 1600 (single fold at p = 800 + model; error of the model):" % nm); [print("   psi %s  p = 800 %.3f  p = 1600 %.3f(%.3f)   (%s %.3f)  %s" % (np.round(X[k], 2), v8[k], v6[k], e[k], 'Sigma_d' if nm == 'alpha_d' else 'alpha_d', o[k], "direct run %s: %.3f" % ((lambda j: (N[j], V6[j][0][0 if nm == 'alpha_d' else 1]))(np.abs(psi-X[k]).max(1).argmin())) if run[k] else "not run directly")) for k in i]
for t in (37.0, 37.5): m = ok & (a6 >= t); print("predicted alpha_d >= %.1f at p = 1600: %d members, largest Sigma_d %s" % (t, m.sum(), "%.3f" % S6[m].max() if m.any() else '-'))
