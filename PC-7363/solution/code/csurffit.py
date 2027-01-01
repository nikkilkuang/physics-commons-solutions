"""Fit alpha(Q_k;psi), Sigma(Q_k;psi) by polynomials in psi for every Q_k, build alpha_d(psi)=min_Q alpha, Sigma_d(psi)=Sigma(Q_d), and maximize each under alpha_KS>=margin*alpha_d.
continuum family cfam.py. usage: csurffit.py file which(alpha|sigma) [margin] [KSmin] [outfile.json]"""
import os; os.environ['OPENBLAS_NUM_THREADS'] = '1'
import sys, json, itertools, numpy as np
from scipy.optimize import minimize
from csurf import QS
from cfam import cfam
from pdlib import ks
R = [json.loads(l) for l in open(sys.argv[1])]; which = sys.argv[2]; margin = float(sys.argv[3]) if len(sys.argv) > 3 else 1.05; R = [r for r in R if r['KS'] >= (float(sys.argv[4]) if len(sys.argv) > 4 else 0)]; p = R[0]['p']; ell = R[0]['l']; qd = R[0]['qd']; fam = lambda x, p: cfam(x, p, ell, qd)
X = np.array([r['psi'] for r in R]); Y = np.array([r['rows'] for r in R]); lo, hi = X.min(0), X.max(0); Z = lambda x: (2*np.atleast_2d(x)-lo-hi)/(hi-lo); QQ = np.array(QS); g = np.linspace(min(QS), max(QS), 81); u = lambda q: (2*q-QQ.min()-QQ.max())/(QQ.max()-QQ.min())
T = [t for k in (0, 1, 2) for t in itertools.combinations_with_replacement(range(4), k)]+([(0, 0, 0), (0, 0, 1), (0, 0, 2)] if len(R) < 80 else list(itertools.combinations_with_replacement(range(4), 3)))
F = lambda x: np.stack([np.prod(Z(x)[:, list(t)], axis=1) if t else np.ones(len(Z(x))) for t in T], 1)
Vq = np.vander(u(QQ), 5); Vg = np.vander(u(g), 5); Pq = Vg@np.linalg.pinv(Vq)          # deg-4 interpolation in Q
def fit(idx): A = F(X[idx]); return np.linalg.lstsq(A, Y[idx][:, :, 0], rcond=None)[0], np.linalg.lstsq(A, Y[idx][:, :, 2], rcond=None)[0]
def ev(x, c): a = (F(x)@c[0])[0]; S = (F(x)@c[1])[0]; ag = Pq@a; i = int(np.argmin(ag)); return ag[i], (Pq@S)[i], g[i]
allix = np.arange(len(R)); c0 = fit(allix); H = F(X)@np.linalg.pinv(F(X)); h = np.diag(H)[:, None]
loo = [((Y[:, :, j]-F(X)@c0[i])/(1-h)) for i, j in ((0, 0), (1, 2))]; print("N=%d terms=%d  leave-one-out rms: alpha %.3f  Sigma %.4f" % (len(R), len(T), np.sqrt((loo[0]**2).mean()), np.sqrt((loo[1]**2).mean())))
LAM = np.cos(2*np.pi*np.outer(np.arange(1, p//2+1), np.arange(p))/p)/p
KSf = lambda x: 0.5/np.max((LAM@fam(x, p))**2)
def best(c, nst=12, seed=0):
    r = np.random.default_rng(seed); b = None
    def J(z):
        x = lo+(hi-lo)*(np.clip(z, 0, 1)); a, S, q = ev(x, c); k = KSf(x); return -(a if which == 'alpha' else 10*S)+5*max(0, margin*a-k)+20*np.sum(np.abs(z-np.clip(z, 0, 1)))
    st = [r.random(4) for _ in range(nst)]
    for z0 in st:
        m = minimize(J, z0, method='Nelder-Mead', options=dict(xatol=2e-3, fatol=2e-4, maxiter=300)); 
        if b is None or m.fun < b.fun: b = m
    return lo+(hi-lo)*np.clip(b.x, 0, 1)
x = best(c0); a, S, q = ev(x, c0); print(which, "maximizer psi", np.round(x, 3), " alpha_d %.3f Sigma_d %.4f Q_d %.3f KS %.1f" % (a, S, q, KSf(x)), " at box edge:", [(n, 'lo' if v-l < .02*(m-l) else 'hi') for n, v, l, m in zip("B B1 B2 C".split(), x, lo, hi) if min(v-l, m-v) < .02*(m-l)])
rng = np.random.default_rng(1); B = []
for b in range(12): c = fit(rng.choice(allix, len(allix))); y = best(c, 4, b); B.append(np.r_[y, ev(y, c)])
print("bootstrap sd: psi", np.std(B, 0)[:4].round(3), "alpha_d %.3f Sigma_d %.4f Q_d %.3f" % tuple(np.std(B, 0)[4:]))
if len(sys.argv) > 5: json.dump(dict(which=which, psi=[float(v) for v in x], psi_sd=[float(v) for v in np.std(B, 0)[:4]], alpha_d=float(a), Sigma_d=float(S), sd=[float(v) for v in np.std(B, 0)[4:]], KS=float(KSf(x)), file=sys.argv[1], margin=margin, N=len(R)), open(sys.argv[5], "w"), indent=1)
