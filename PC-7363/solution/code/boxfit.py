"""Maximizers of alpha_d and Sigma_d over the whole parameter box of the family (F) at p = 800 (solution.md 6.1) or, with a last argument p200, of the four-parameter family at p = 200 (5.3).
usage: boxfit.py box.jsonl csurf_a.jsonl csurf_s.jsonl out.json   |   boxfit.py box.jsonl surf3_a.jsonl surf_s_all.jsonl out.json p200
All designs (output of csurf.py or surf.py: alpha, q, Sigma, e at seven overlaps) are used in four ways:
 1. raw folds: cubic in q for every design; alpha_d = minimum of alpha(q), Sigma_d = Sigma at the minimum; no assumption about the dependence on the parameters
 2. test of the two older surfaces (one per sub-region, cubic) on the new designs inside their regions
 3. one surface over the whole box: for each overlap a polynomial of degree 3 or 4 in the four parameters; maximizers with alpha_KS >= m alpha_d (m = 1.05, 1.00); bootstrap over the designs
 4. local surfaces, fitted only to the designs with a large predicted value
Written independently of csurffit.py."""
import os; os.environ['OPENBLAS_NUM_THREADS'] = '1'
import sys, json, itertools, numpy as np
from scipy.optimize import minimize
from cfam import cfam
QS = np.array([0.95, 0.92, 0.89, 0.86, 0.83, 0.79, 0.75])
def setup(kind):
    """family, box, number of states, levels: thresholds of the lists in part 1 and of the local surfaces in part 4"""
    global LO, HI, NAMES, P, fam, LAM, TA, TS, LEV
    if kind == 'F': LO, HI, NAMES, P, fam, TA, TS, LEV = np.array([3.2, -.3, -.6, -.1]), np.array([13, 1.6, .3, .1]), 'B B1 B2 C'.split(), 800, cfam, (36, 36.5, 37, 37.3, 37.5), (.36, .38, .40, .42), (36.5, .39)
    else: import surf; LO, HI, NAMES, P, fam, TA, TS, LEV = np.array([2.25, -.25, -.6, -.15]), np.array([5.4, 1.6, .3, .15]), 'A B1 B2 C'.split(), 200, surf.fam, (37, 37.5, 38, 38.5, 38.9), (.38, .40, .42, .44), (37.8, .415)
    LAM = np.cos(2*np.pi*np.outer(np.arange(1, P//2+1), np.arange(P))/P)/P
setup('F')
load = lambda fn: [json.loads(l) for l in open(fn)]
def ks(x): return .5/np.max((LAM@fam(x, P))**2)
def rawfold(rows):
    """cubic fits in the measured q (centred); returns alpha_d, Sigma_d, Q_d, rms residual of alpha, minimum inside the window?"""
    r = np.array(rows); u = (r[:, 1]-.85)/.1; a = np.polyfit(u, r[:, 0], 3); S = np.polyfit(u, r[:, 2], 3); g = np.linspace(u.min(), u.max(), 401); v = np.polyval(a, g); i = int(np.argmin(v))
    return v[i], np.polyval(S, g[i]), .85+.1*g[i], np.sqrt(((np.polyval(a, u)-r[:, 0])**2).sum()/3), 0 < i < 400
class Surf:
    """polynomial of degree deg in the parameters for alpha and Sigma at every overlap, then a quartic in Q"""
    def __init__(s, X, Y, deg, lo, hi):
        s.lo, s.hi = lo, hi; s.T = [t for k in range(deg+1) for t in itertools.combinations_with_replacement(range(4), k)]; A = s.F(X); s.pinv = np.linalg.pinv(A); s.ca, s.cS = s.pinv@Y[:, :, 0], s.pinv@Y[:, :, 2]; s.h = np.einsum('ij,ji->i', A, s.pinv)
        s.res = (Y[:, :, 0]-A@s.ca)/(1-s.h)[:, None], (Y[:, :, 2]-A@s.cS)/(1-s.h)[:, None]; s.g = np.linspace(QS.min(), QS.max(), 201); w = lambda q: (q-.85)/.1; s.PQ = np.vander(w(s.g), 5)@np.linalg.pinv(np.vander(w(QS), 5))
    def F(s, x): z = (2*np.atleast_2d(x)-s.lo-s.hi)/(s.hi-s.lo); return np.stack([np.prod(z[:, list(t)], axis=1) if t else np.ones(len(z)) for t in s.T], 1)
    def __call__(s, x):
        A = s.F(x); a = A@s.ca@s.PQ.T; S = A@s.cS@s.PQ.T; i = a.argmin(1); k = np.arange(len(a)); return a[k, i], S[k, i], s.g[i]
def maximize(s, which, margin, lo, hi, starts, rng):
    best = None
    def J(z):
        x = lo+(hi-lo)*np.clip(z, 0, 1); a, S, q = (v[0] for v in s(x)); return -(a if which == 'alpha' else 10*S)+5*max(0, margin*a-ks(x))+20*np.abs(z-np.clip(z, 0, 1)).sum()
    Z = rng.random((4000, 4)); a, S, q = s(lo+(hi-lo)*Z); o = np.argsort(-(a if which == 'alpha' else S)); first = [Z[i] for i in o[:400] if ks(lo+(hi-lo)*Z[i]) >= margin*a[i]][:starts]
    for z in first+[rng.random(4) for _ in range(starts)]:
        m = minimize(J, z, method='Nelder-Mead', options=dict(xatol=1e-3, fatol=1e-5, maxiter=600)); best = m if best is None or m.fun < best.fun else best
    return lo+(hi-lo)*np.clip(best.x, 0, 1)
def main():
    new, A, S = load(sys.argv[1]), load(sys.argv[2]), load(sys.argv[3]); R = A+S+new; arr = lambda Q: (np.array([r['psi'] for r in Q]), np.array([r['rows'] for r in Q])); X, Y = arr(R); rng = np.random.default_rng(7); out = {}
    dev = np.abs(Y[:, :, 1]-QS).max(1); print("designs: %d new, %d + %d old; largest |q - Q| %.4f, designs with more than .01: %d" % (len(new), len(A), len(S), dev.max(), (dev > .01).sum()))
    raw = [rawfold(r['rows']) for r in R]; ad, Sd, Qd, rs, inside = (np.array(v) for v in zip(*raw)); KS = np.array([r['KS'] for r in R]); adm = (KS > ad) & inside
    print("1. raw folds: minimum inside the window %d of %d; alpha_KS > alpha_d for %d of them; rms residual of alpha: median %.3f; Q_d %.3f to %.3f" % (inside.sum(), len(R), adm.sum(), np.median(rs), Qd[adm].min(), Qd[adm].max()))
    lab = ['a']*len(A)+['s']*len(S)+['new']*len(new)
    for nm, v in (('alpha_d', ad), ('Sigma_d', Sd)):
        print("   largest %s among the admissible designs:" % nm)
        for i in [i for i in np.argsort(-v) if adm[i]][:6]: print("     %-3s psi %s alpha_d %.2f Sigma_d %.3f Q_d %.2f KS %.1f" % (lab[i], np.round(X[i], 2), ad[i], Sd[i], Qd[i], KS[i]))
    for t in TA: m = adm & (ad >= t); print("   admissible designs with raw alpha_d >= %.1f: %d, largest Sigma_d %s" % (t, m.sum(), "%.3f" % Sd[m].max() if m.any() else "-"))
    for t in TS: m = adm & (Sd >= t); print("   admissible designs with raw Sigma_d >= %.2f: %d, largest alpha_d %s" % (t, m.sum(), "%.2f" % ad[m].max() if m.any() else "-"))
    print("2. older surfaces on new designs inside their regions")
    for nm, O in (('region of the alpha_d fit', A), ('region of the Sigma_d fit', S)):
        XO, YO = arr(O); lo, hi = XO.min(0), XO.max(0); s = Surf(XO, YO, 3, lo, hi); Xn, Yn = arr(new); m = np.all((Xn >= lo) & (Xn <= hi), 1); Pa = s.F(Xn[m])@s.ca; PS = s.F(Xn[m])@s.cS; a, SS, q = s(Xn[m]); r = np.array([rawfold(y)[:2] for y in Yn[m]])
        print("   %s: %d designs; rms of measured - predicted: alpha at fixed overlap %.3f (leave-one-out %.3f), Sigma %.4f (%.4f); alpha_d %.3f (mean %+.3f), Sigma_d %.4f (mean %+.4f)" % (nm, m.sum(), np.sqrt(((Yn[m][:, :, 0]-Pa)**2).mean()), np.sqrt((s.res[0]**2).mean()), np.sqrt(((Yn[m][:, :, 2]-PS)**2).mean()), np.sqrt((s.res[1]**2).mean()), np.sqrt(((r[:, 0]-a)**2).mean()), (r[:, 0]-a).mean(), np.sqrt(((r[:, 1]-SS)**2).mean()), (r[:, 1]-SS).mean()))
    inold = np.zeros(len(R), bool)
    for O in (A, S): XO = arr(O)[0]; inold |= np.all((X >= XO.min(0)) & (X <= XO.max(0)), 1)
    print("   new designs in neither region: %d of %d; there the largest raw alpha_d is %.2f, the largest Sigma_d %.3f (admissible ones)" % ((~inold).sum(), len(new), ad[~inold & adm].max(), Sd[~inold & adm].max()))
    print("3. one surface over the whole box")
    for deg in (3, 4):
        s = Surf(X, Y, deg, LO, HI); print("   degree %d, %d terms, %d designs: leave-one-out rms alpha %.3f, Sigma %.4f; median absolute value %.3f, %.4f" % (deg, len(s.T), len(X), np.sqrt((s.res[0]**2).mean()), np.sqrt((s.res[1]**2).mean()), np.median(np.abs(s.res[0])), np.median(np.abs(s.res[1]))))
        for which in ('alpha', 'sigma'):
            for margin in (1.05, 1.0):
                x = maximize(s, which, margin, LO, HI, 6, rng); a, SS, q = (v[0] for v in s(x)); edge = [n+('-' if v-l < .02*(h-l) else '+') for n, v, l, h in zip(NAMES, x, LO, HI) if min(v-l, h-v) < .02*(h-l)]; B = []
                if margin == 1.05:
                    for b in range(16): i = rng.integers(0, len(X), len(X)); sb = Surf(X[i], Y[i], deg, LO, HI); y = maximize(sb, which, margin, LO, HI, 2, rng); B.append(np.r_[y, [v[0] for v in sb(y)]])
                sd = np.std(B, 0) if B else None; print("   max of %s, alpha_KS >= %.2f alpha_d: psi %s alpha_d %.3f Sigma_d %.4f Q_d %.3f KS %.1f edges %s" % (which, margin, np.round(x, 3), a, SS, q, ks(x), edge)+("; bootstrap sd psi %s alpha_d %.3f Sigma_d %.4f" % (sd[:4].round(3), sd[4], sd[5]) if B else ""), flush=True)
                out['%s_%d_%.2f' % (which, deg, margin)] = dict(psi=x.tolist(), alpha_d=float(a), Sigma_d=float(SS), Q_d=float(q), KS=float(ks(x)), edges=edge, sd=sd.tolist() if B else None)
    print("4. local surfaces, fitted only to the designs for which the surface of degree 4 predicts a large value; the maximum is searched inside the same set; degree 2 or 3, the one with the smaller leave-one-out error of the objective is kept")
    s4 = Surf(X, Y, 4, LO, HI); a4, S4, q4 = s4(X)
    for which, v, level, j in (('alpha', a4, LEV[0], 0), ('sigma', S4, LEV[1], 1)):
        m = v >= level; Z = LO+(HI-LO)*rng.random((300000, 4)); p4 = [np.concatenate(w) for w in zip(*[s4(z) for z in np.array_split(Z, 60)])]; Z = Z[p4[j] >= level]; cand = []
        def top(sf):
            A_, S_, Q_ = sf(Z); o = np.argsort(-(A_ if which == 'alpha' else S_)); return next((Z[i], A_[i], S_[i], Q_[i]) for i in o[:4000] if ks(Z[i]) >= 1.05*A_[i])
        for deg in (2, 3):
            s = Surf(X[m], Y[m], deg, LO, HI); a, SS, q = s(X[m]); r = np.stack([ad[m], Sd[m]]); x, a0, S0, q0 = top(s); B = []; k = np.flatnonzero(m)
            for b in range(16): i = rng.choice(k, len(k)); y = top(Surf(X[i], Y[i], deg, LO, HI)); B.append(np.r_[y[0], y[1:]])
            sd = np.std(B, 0); loo = [np.sqrt((s.res[i]**2).mean()) for i in (0, 1)]; cand.append((loo[j], dict(psi=x.tolist(), alpha_d=float(a0), Sigma_d=float(S0), Q_d=float(q0), KS=float(ks(x)), n=int(m.sum()), degree=deg, sd=sd.tolist())))
            print("   max of %s, degree %d: %d designs with predicted value >= %s (share of the box %.4f); leave-one-out rms alpha %.3f Sigma %.4f; raw - fit: alpha_d rms %.3f, Sigma_d rms %.4f; psi %s alpha_d %.3f Sigma_d %.4f Q_d %.3f KS %.1f; bootstrap sd psi %s alpha_d %.3f Sigma_d %.4f" % (which, deg, m.sum(), level, len(Z)/300000, loo[0], loo[1], np.sqrt(((r[0]-a)**2).mean()), np.sqrt(((r[1]-SS)**2).mean()), np.round(x, 3), a0, S0, q0, ks(x), sd[:4].round(3), sd[4], sd[5]), flush=True)
        out['%s_local' % which] = min(cand, key=lambda c: c[0])[1]; print("   kept: degree %d" % out['%s_local' % which]['degree'])
    out['raw_alpha'] = [dict(psi=X[i].tolist(), alpha_d=float(ad[i]), Sigma_d=float(Sd[i]), Q_d=float(Qd[i]), KS=float(KS[i])) for i in [i for i in np.argsort(-ad) if adm[i] and KS[i] >= 1.05*ad[i]][:6]]; out['raw_sigma'] = [dict(psi=X[i].tolist(), alpha_d=float(ad[i]), Sigma_d=float(Sd[i]), Q_d=float(Qd[i]), KS=float(KS[i])) for i in [i for i in np.argsort(-Sd) if adm[i]][:6]]
    if len(sys.argv) > 4: json.dump(out, open(sys.argv[4], 'w'), indent=1)
if __name__ == '__main__':
    if sys.argv[-1] == 'p200': setup('p200'); sys.argv.pop()
    main()
