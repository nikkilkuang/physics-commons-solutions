"""Sec. 12: exponent phi of l*, the time of <g> = 0 below the shifted singularity, with the time l0 in which the plateau is reached:  l* = l0 + A (h_c-h)^(-phi).
 1. field of the largest quasi-static jump, h_J(L) = h_c - c L^(-y), y = beta delta/nu = 1.285 (exponents of cond-mat/9807336): h_c for each r
 2. fits of l* with and without l0, h_c free or fixed; ranges of fields; one field left out; another form of the correction, l* = A x^(-phi) (1 + B x^w), w = 0.5, 1, 2
 3. the same exponent from two time scales without such an offset: W, the time from <g> = 0.4 to -0.4 of each sample, averaged over the samples (fields at which a sample has not finished are not used), and 1/v_m, v_m largest slope of the averaged curve
 4. height of the final decay:  (a) from the point of smallest D = -d<g>/dln l before the drop, (b) from the point of smallest slope v before the drop, to the final value
usage: phi_shift.py     (reads ../data/relax_r065_L128.npz, relax_r065_L256.npz, relax_edges_L128.npz, jumps_a1_L*.npz)      stored output: phi_shift.out"""
import os, numpy as np
from scipy.optimize import least_squares
data = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data'); rng = np.random.default_rng(7)


def crossing(t, g): return np.interp(0, -g[t > 2.5], t[t > 2.5]) if g.min() < 0 else np.nan


def height(t, g):
    x = np.log(t); u = np.arange(np.log(2.5), x[-1], .02); y = np.interp(u, x, g); w = 5; D = -(y[2*w:]-y[:-2*w])/(.04*w); v = D*np.exp(-u[w:-w]); ym = y[w:-w]; up = ym > .45; return ym[up][D[up].argmin()]-g[-1], ym[up][v[up].argmin()]-g[-1]


def slope(t, g): x = np.log(t); u = np.arange(np.log(2.5), x[-1], .02); y = np.interp(u, x, g); w = 5; v = -(y[2*w:]-y[:-2*w])/(np.exp(u[2*w:])-np.exp(u[:-2*w])); return v[y[w:-w] < .62].max()


def width(t, g): i = int(np.argmin(np.where(g > .4, g, 9))); j = int(np.argmax(np.where(g < -.4, g, -9))); f = lambda k, c: t[k]+(t[k+1]-t[k])*(g[k]-c)/(g[k]-g[k+1]); return f(j-1, -.4)-f(i, .4) if g[-1] < -.4 else np.nan


def table(files, r):
    """for each field the largest system whose decay is complete: h, L, l*, error, heights, W, error, 1/v_m, error"""
    T = {}
    for fn in files:
        z = np.load(os.path.join(data, fn)); t = z['grid']; ir = int(np.argmin(abs(z['rs']-r))) if 'rs' in z else 0
        for j, h in enumerate(z['hs']):
            g = z['D'][ir, j, :, 0].astype(float)
            if np.any(g) and np.mean(g[:, -1]) < -.5: n = len(g); m = g.mean(0); W = np.array([width(t, x) for x in g]); nf = int((~np.isfinite(W)).sum()); T[round(float(h), 4)] = (float(h), int(z['L']), crossing(t, m), np.nanstd([crossing(t, g[rng.integers(0, n, n)].mean(0)) for _ in range(300)]), *height(t, m), W.mean(), W.std(ddof=1)/len(W)**.5, 1/slope(t, m), np.std([1/slope(t, g[rng.integers(0, n, n)].mean(0)) for _ in range(300)]), nf)
    return np.array([T[k] for k in sorted(T)])


def fit(q, form='l0', hc=None, y=None):
    """returns phi, error, h_c, error, l0 (or B), error, chi2, dof;  relative error of l* at least 1 %"""
    x0 = -q[:, 0]; y = q[:, 2] if y is None else y; e = np.maximum(q[:, 3], .01*q[:, 2])
    def f(p):
        h = p[1]/100 if hc is None else hc; x = np.maximum(h+x0, 1e-6)/.02; k = p[2]; A = np.exp(p[-1]) if form != 'pure' else np.exp(p[2]); s = x**(-p[0])*A
        return ((s if form == 'pure' else k+s if form == 'l0' else s*(1+k*x**form))-y)/e
    best = None
    for ph in (1., 1.3, 1.6):
        for h0 in ((-1.2, -1.55, -1.75) if hc is None else (0.,)):
            if hc is None and h0/100 <= q[:, 0].max(): continue
            p0 = [ph, h0]+([np.log(100.)] if form == 'pure' else [1. if form == 'l0' else 0., np.log(100.)]); s = least_squares(f, p0, x_scale=[.1, .05]+[.1]*(len(p0)-2)); best = s if best is None or s.cost < best.cost else best
    s = best; k = [i for i in range(len(s.x)) if not (i == 1 and hc is not None)]; C = np.zeros((len(s.x),)*2); C[np.ix_(k, k)] = np.linalg.pinv(s.jac[:, k].T@s.jac[:, k]); er = np.sqrt(np.diag(C))
    return s.x[0], er[0], s.x[1]/100 if hc is None else hc, er[1]/100, s.x[2] if form != 'pure' else np.nan, er[2], 2*s.cost, len(q)-len(k)


def show(name, p): print(f'   {name:44s} phi = {p[0]:.2f}({p[1]:.2f})   h_c = {p[2]:+.4f}({p[3]:.4f})   l0/B = {p[4]:5.2f}({p[5]:.2f})   chi2 = {p[6]:.1f}/{p[7]}')


Y = 1.285; HJ = {}
print(f'1. field of the largest jump, y = {Y} fixed')
Z = {L: np.load(os.path.join(data, f'jumps_a1_L{L}.npz')) for L in (16, 32, 64, 128)}
for r in (-.60, -.65, -.70):
    for Lm in (16, 32):
        x = []; h = []; e = []
        for L in Z:
            k = int(np.argmin(abs(Z[L]['rs']-r)))
            if L >= Lm and abs(Z[L]['rs'][k]-r) < 1e-6 and np.any(Z[L]['HJ'][k]): a = Z[L]['HJ'][k]; x.append(L**-Y); h.append(a.mean()); e.append(a.std(ddof=1)/len(a)**.5)
        A = np.array([np.ones(len(x)), x]).T/np.array(e)[:, None]; b = np.array(h)/np.array(e); c = np.linalg.inv(A.T@A); p = c@A.T@b; print(f'   r = {r:.2f}, L >= {Lm}: h_c = {p[0]:+.4f}({c[0, 0]**.5:.4f})   chi2 = {((A@p-b)**2).sum():.1f}/{len(x)-2}')
        if Lm == 16: HJ[r] = p[0]
hi = lambda r: np.interp(-r, [.60, .65, .70], [HJ[-.60], HJ[-.65], HJ[-.70]]); print('   interpolated: '+', '.join(f'h_c({r}) = {hi(r):+.4f}' for r in (-.64, -.68)))

Q = {-.65: table(['relax_r065_L128.npz', 'relax_r065_L256.npz'], -.65), -.64: table(['relax_edges_L128.npz'], -.64), -.68: table(['relax_edges_L128.npz'], -.68)}
for r in (-.65, -.64, -.68):
    q = Q[r]; print(f'2. r = {r}: h, L, l*(error): '+'  '.join(f'{a[0]:+.3f} {a[1]:.0f} {a[2]:.2f}({a[3]:.2f})' for a in q)); q = q[q[:, 0] > -.121]
    for hm in ((-.12, -.08, -.055) if r == -.65 else (-.12, -.08)):
        s = q[q[:, 0] > hm-1e-6]
        for form in ('pure', 'l0'): show(f'{len(s)} fields, h >= {hm}, '+('without l0' if form == 'pure' else 'with l0'), fit(s, form))
    for h in ((-.0155, -.0158, -.0161) if r == -.65 else (hi(r)-.0005, hi(r), hi(r)+.0005)):
        for form in ('pure', 'l0'): show(f'{len(q)} fields, h_c fixed, '+('without l0' if form == 'pure' else 'with l0'), fit(q, form, h))
q = Q[-.65]; q = q[q[:, 0] > -.121]
for w in (.5, 1., 2.): show(f'r = -0.65, correction factor 1+B x^{w}', fit(q, w))
show('r = -0.65, field -0.2 included, with l0', fit(Q[-.65], 'l0'))
for k in range(len(q)): show(f'r = -0.65, field {q[k, 0]:+.3f} left out, with l0', fit(np.delete(q, k, 0), 'l0'))
B = np.array([fit(q, 'l0', y=q[:, 2]+rng.standard_normal(len(q))*np.maximum(q[:, 3], .01*q[:, 2]))[:5:2] for _ in range(200)]); print('   bootstrap (l* shifted within its errors): phi = %.2f, 68 %% %.2f ... %.2f;  h_c 68 %% %.4f ... %.4f;  l0 %.2f ... %.2f' % (np.median(B[:, 0]), *np.percentile(B[:, 0], [16, 84]), *np.percentile(B[:, 1], [16, 84]), *np.percentile(B[:, 2], [16, 84])))
for c, name in ((6, 'W'), (8, '1/v_m')):
    for r in (-.65, -.64, -.68):
        q = Q[r][:, [0, 1, c, c+1]]; q = q[(q[:, 0] > -.081) & np.isfinite(q[:, 2])]; print(f'3. {name}, r = {r}: '+'  '.join(f'{a[0]:+.3f} {a[1]:.0f} {a[2]:.2f}({a[3]:.2f})' for a in q))
        for hm in (-.08, -.055):
            u = q[q[:, 0] > hm-1e-6]
            for h in (None, {-.65: -.0158, -.64: hi(-.64), -.68: hi(-.68)}[r]): show(f'{len(u)} fields, h >= {hm}, h_c {"free" if h is None else "fixed"}', fit(u, 'pure', h))
print('4. height of the final decay, r = -0.65:  h (a) (b) [samples not finished]: '+'  '.join(f'{a[0]:+.3f} {a[4]:.3f} {a[5]:.3f} [{a[10]:.0f}]' for a in Q[-.65]))
