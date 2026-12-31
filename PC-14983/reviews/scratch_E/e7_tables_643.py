"""Rerun of the table in 6.4 (3) with at most 4 processes, one (d,eps) per run, no files written.
The numerical routines are the authors' (authors_copy/); the double eye is recomputed here, not read from /tmp.
usage: python3 e7_tables_643.py d eps      (eps=0: only the double eye)"""
import os, sys, time
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[v] = '1'
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'authors_copy'))
import numpy as np, multiprocessing as mp
import check_triangles as T
from check_double_eye import solve_T, field, quadform, invdirs, Delta, c, G

d, eps = float(sys.argv[1]), float(sys.argv[2])
t0 = time.time()
bT, sv, rs = solve_T(d)
P, Q = field(bT, d)
(a, bb, g), (a2, b2, g2) = quadform(P, Q, 0.)
e = np.array([a2 - b2*ci + g2*ci*ci + ci*G(ci) for ci in c])
_, lp = invdirs(P, Q, 0.); _, lq = invdirs(P, Q, 1.); lp = lp[::-1]
lam0 = {'I': lp[1]/lp[2], 'S1': lp[2]/lp[0], 'M': lp[0]/lp[1], "I'": lq[0]/lq[1], 'S2': lq[2]/lq[0], "M'": lq[1]/lq[2]}
ratio = lambda q: np.log(q['S2']*q['S1']*q['M'])/-np.log(q['S2']*q['S1']*q["M'"])
print('d=%g max|Delta|=%.1e |e|/d=%s  p: %.3f, %.3f  q: %.3f, %.3f  limit ratio %.4f  (%.0f s)' % (
    d, rs, ('%.3f' % (abs(e).max()/d)) if d else '-', lp[0]/lp[1], lp[2]/lp[1], lq[0]/lq[1], lq[2]/lq[1], ratio(lam0), time.time()-t0), flush=True)
if eps > 0:
    with mp.Pool(4) as pool:
        b0, _ = T.darboux(0.); b1, g = T.darboux(eps); V = T.verts(g)
        beta = bT + (b1 - b0); J = None; hist = []
        for it in range(12):
            if J is None or it == 2:
                hh = 1e-6*eps
                B = np.vstack([beta] + [beta + hh*u for u in np.eye(15)] + [beta - hh*u for u in np.eye(15)])
                g_ = T.gaps(pool, B, d, V); F = g_[:, 0]; J = (g_[:, 1:16] - g_[:, 16:])/(2*hh)
            else:
                F = T.gaps(pool, beta[None], d, V)[:, 0]
            hist.append(abs(F).max())
            if hist[-1] < 3e-12:
                break
            beta = beta + np.linalg.lstsq(J, -F, rcond=1e-12)[0]
    CP, CQ = T.coefs(beta[None], d); lam = {}
    for v in lam0:
        s = T.saddle(CP, CQ, *V[v]); lam[v] = float(-s[6][0]/s[7][0])
    print('   eps=%g max gap %.0e -> %.0e  ratio %.4f   max|exponent-limit|=%.4f  (%.0f s)' % (
        eps, hist[0], hist[-1], ratio(lam), max(abs(lam[v]-lam0[v]) for v in lam0), time.time()-t0), flush=True)
