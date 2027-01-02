"""copies of a design with another parametrisation of the same curves (speed ~ (kappa^2 + k0^2)^(-alpha/2), smoothed), fitted with 16 harmonics: start points for the exact polishing, whose guard terms
(maxima of |gamma''| and |gamma'''|) depend on the parametrisation.   repar.py IN.json OUT.json [alpha,alpha,...]"""
import os
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_k] = '4'
import sys, json, numpy as np
N = 4096; t = np.arange(N) * 2 * np.pi / N; k = np.arange(1, 17)
def ev(c, t, d=0): ph = t[:, None] * k + d * np.pi / 2; return np.sin(ph) @ (c[:, 1::2] * k ** d).T + np.cos(ph) @ (c[:, 2::2] * k ** d).T + (c[:, 0] if d == 0 else 0)
def fit(P):
    n = len(P); u = np.arange(n) * 2 * np.pi / n; c = np.zeros((3, 33)); c[:, 0] = P.mean(0); c[:, 1::2] = 2 / n * (np.sin(u[:, None] * k).T @ P).T; c[:, 2::2] = 2 / n * (np.cos(u[:, None] * k).T @ P).T; return c
def info(c):
    v, a, w = ev(c, t, 1), ev(c, t, 2), ev(c, t, 3); s = np.linalg.norm(v, axis=1); kp = np.linalg.norm(np.cross(v, a), axis=1) / s ** 3; L = s.mean() * 2 * np.pi; return dict(L=L, k=kp.max(), msc=(kp ** 2 * s).mean() * 2 * np.pi / L, A=np.linalg.norm(a, axis=1).max(), W=np.linalg.norm(w, axis=1).max(), vmin=s.min())
def repar(c, alpha, k0=1.5, it=12):
    """solve ds/dt ~ g(s), g = (kappa^2 + k0^2)^(-alpha/2), smoothed with the first 6 harmonics of log g"""
    v, a = ev(c, t, 1), ev(c, t, 2); sp = np.linalg.norm(v, axis=1); kp = np.linalg.norm(np.cross(v, a), axis=1) / sp ** 3; s = np.r_[0, np.cumsum((sp + np.roll(sp, -1)) / 2)] * 2 * np.pi / N; L = s[-1]; u = np.linspace(0, L, N + 1)[:-1]
    g = -0.5 * alpha * np.log(np.interp(u, s, np.r_[kp, kp[0]]) ** 2 + k0 ** 2); F = np.fft.rfft(g); F[10:] = 0; g = np.exp(np.fft.irfft(F, N)); T = np.r_[0, np.cumsum((1 / g + np.roll(1 / g, -1)) / 2)]; T *= 2 * np.pi / T[-1]
    st = np.interp(t, T, np.r_[u, L]); tt = np.interp(st, s, np.r_[t, 2 * np.pi]); return fit(ev(c, tt))
def even(x, alpha=0.3, tol=2e-3):
    """design with an even parametrisation of all coils whose curve is kept within tol by the refit; returns (x, list of the coils changed)"""
    x = np.array(x, float).copy(); C = x[:396].reshape(4, 3, 33); ch = []
    for i in range(4):
        c = repar(C[i], alpha); e = np.sqrt(((ev(c, t)[::32][:, None] - ev(C[i], t)[None, ::2]) ** 2).sum(-1)).min(1).max()
        if e < tol: C[i] = c; ch.append(i)
    return x, ch


if __name__ == '__main__':
    o = json.load(open(sys.argv[1])); C = np.array(o['coils']); cur = np.array(o['currents']); al = [float(v) for v in (sys.argv[3].split(',') if len(sys.argv) > 3 else ['0', '0.15', '0.3', '0.45', '0.6'])]; out = []
    print('original  ' + ' | '.join('L %.3f k %.2f msc %.3f A %.1f W %.0f vmin %.2f' % tuple(info(c)[q] for q in ('L', 'k', 'msc', 'A', 'W', 'vmin')) for c in C))
    for a in al:
        D = np.array([repar(c, a) for c in C]); err = max(np.linalg.norm(ev(D[i], t)[:, None][::64] - ev(C[i], t)[None], axis=2).min(1).max() for i in range(4)); print('alpha %.2f ' % a + ' | '.join('L %.3f k %.2f msc %.3f A %.1f W %.0f vmin %.2f' % tuple(info(c)[q] for q in ('L', 'k', 'msc', 'A', 'W', 'vmin')) for c in D), 'shape error %.4f m' % err)
        out.append(dict(x=np.r_[D.ravel(), cur[1:]].tolist(), F=0.0, src='repar:%s' % os.path.relpath(sys.argv[1], '/workspace'), counter=int(round(1000 * a))))
    json.dump(out, open(sys.argv[2], 'w'))
