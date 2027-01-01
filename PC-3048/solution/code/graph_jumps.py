"""Sec. 9(vii), test 2 (b), (c): laws of motion with mean-field statics and a response of finite range.  (U) on a random graph with z = 6 neighbours per site (locally a tree):
   (dg_i/dl)^2 = max(0, F_i),   F_i = J sum_{j nn i} (g_i - g_j) + r g_i + g_i^3 - h - s_i,   s_i normal with standard deviation 1,  J = 0.2.
For r + z J < 0 every site has two states of rest in a range of fields.  The static descending branch becomes vertical (critical point of the hysteresis) at r_c = -2.24.
statics:  maximal solution of F = 0 for each h, from above, Gauss-Seidel with a queue of sites whose neighbours have changed.
dynamics: all sites every step; exact step for linear F, y = -dt sqrt(F) + lam dt^2/4, lam = dF_i/dg_i, which ends at the zero of the linear F; neighbour sum at the middle of the step.
run:   coarse static branch, its steepest point (h1, m1), then relaxations from g = +infinity at h = h1 - delta
dense: static branch of the same graph at 87 fields, spaced by 2.5e-4 near h1, tolerance 1e-5; added to the file as H, M
ana:   fit H = hi + b (m-mi) + C (m-mi)^3 + D (m-mi)^4 for |m-mi| < 0.5.  F_s = h_s(m(l)) - h, h_s: monotone cubic interpolation of (M, H).
       (1) F_s/v from the averages of F_s and v over l/1.25 ... 1.25 l; last column: tau_1(v) (z J + dh_s/dm), i.e. (9.5), with the delay at constant rate from graph_delay.out (same r, interpolated in ln v) and the slope of the fit;  (2) at m = mi: slope v, F_s/v
       (3) relaxation at h1 (distance of the field from hi below 1e-3): m - mi, local exponent, and the solution of dm/dl = -F_s(m)/Lam with a constant Lam, started on the measured curve at l = 16
       (4) below hi: slope at mi / delta, width * delta^(2/3) and height / delta^(1/3) of the part in which the slope is within 20 % of it, with the distance delta = hi - h of each graph (only if
           all relaxations cover it); predicted from F_s = Lam v and the cubic branch.  Errors: scatter of the graphs, jackknife in (3), (4).
usage: graph_jumps.py run N r hc seed half n delta1,delta2,.. lmax dt out.npz      (static branch at n fields within hc +- half)
       graph_jumps.py dense out.npz
       graph_jumps.py more out.npz delta down lmax dt      (one more relaxation, or a longer one, at h1 - delta, down to m = m1 - down)
       graph_jumps.py ana Lam file.npz [file.npz ...]          stored output: graph_jumps.out
       graph_jumps.py test      step and tolerance errors for 1e5 sites"""
import os
for v in ('NUMBA_NUM_THREADS', 'OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ[v] = '1'
import sys, time, numpy as np
from numba import njit
from scipy.optimize import least_squares
Z, J, TOL = 6, .2, 1e-5        # the runs at r = -2.2 were made with TOL = 1e-4, which makes F_s too small by about 5e-5


def graph(N, rng):
    st = rng.permutation(np.repeat(np.arange(N, dtype=np.int32), Z)); a, b = st[::2], st[1::2]; src = np.concatenate([a, b]); dst = np.concatenate([b, a]); return dst[np.argsort(src, kind='stable')].reshape(N, Z).astype(np.int32)


def start(N, seed): rng = np.random.default_rng(seed); nb = graph(N, rng); return nb, rng.standard_normal(N)


@njit(cache=True)
def root(x, k):
    """largest real root of g^3 + k g = x"""
    D = (x/2)**2+(k/3)**3
    if D > 0: b = (abs(x)/2+np.sqrt(D))**(1/3); g = b-k/3/b; g = g if x >= 0 else -g
    else: q = np.sqrt(-k/3); g = 2*q*np.cos(np.arccos(max(-1., min(1., x/(2*q**3))))/3)
    for _ in range(3):
        f = 3*g*g+k
        if abs(f) > 1e-7: g -= (g**3+k*g-x)/f
    return g


@njit(cache=True)
def static(g, S, nb, s, r, h, tol):
    """lower g to the maximal solution at the field h (start: maximal solution at a larger h); S: sum over the neighbours"""
    N, z = nb.shape; k = r+z*J; q = np.empty(N, np.int32); inq = np.ones(N, np.uint8); head = 0; n = N
    for i in range(N): q[i] = i
    while n > 0:
        i = q[head]; head += 1; n -= 1; head = 0 if head == N else head; inq[i] = 0; y = root(h+s[i]+J*S[i], k)-g[i]
        if y < -tol:
            g[i] += y
            for a in range(z):
                j = nb[i, a]; S[j] += y
                if not inq[j]: inq[j] = 1; e = head+n; q[e-N if e >= N else e] = j; n += 1


@njit(cache=True)
def relax(g, nb, s, r, h, l, lmax, dt0, eps, mstop, vstop, out):
    """out rows: l, m, v, share of sites faster than 0.05, <(dg/dl)^2>"""
    N, z = nb.shape; k = r+z*J; y = np.zeros(N); S = np.zeros(N); dS = np.zeros(N); m = 0.; K = 0; lrec = 0.; sv = sk = sa = T = 0.; dtp = 1.
    for i in range(N):
        m += g[i]; e = 0.
        for a in range(z): e += g[nb[i, a]]
        S[i] = e
    while l < lmax and K < out.shape[0]-1:
        dt = min(dt0, eps*l); q = .5*dt/dtp; dm = 0.; k2 = 0.; c = 0
        for i in range(N):
            G = g[i]; F = k*G+G**3-h-s[i]-J*(S[i]+q*dS[i])
            if F <= 0.: y[i] = 0.; continue
            lam = k+3*G*G; w = np.sqrt(F); d = -F/lam if (lam > 0 and lam*dt >= 2*w) else -dt*w+lam*dt*dt/4; y[i] = d; dm += d; k2 += d*d; c += d < -.05*dt
        for i in range(N): g[i] += y[i]
        for i in range(N):
            e = 0.
            for a in range(z): e += y[nb[i, a]]
            dS[i] = e; S[i] += e
        dtp = dt; m += dm; l += dt; T += dt; sv -= dm; sk += k2/dt; sa += c*dt
        if l >= lrec:
            out[K, 0] = l-T/2; out[K, 1] = (m+sv/2)/N; out[K, 2] = sv/T/N; out[K, 3] = sa/T/N; out[K, 4] = sk/T/N; K += 1; stop = sv/T/N < vstop; sv = sk = sa = T = 0.; lrec = l*1.01
            if stop: break
        if m/N < mstop: break
    return K, l


def dynamics(nb, s, r, h, lmax, dt0=.1, eps=.02, mstop=-9., vstop=1e-7, l0=.3): g = np.full(len(s), 4/l0**2); out = np.zeros((20000, 5)); K, l = relax(g, nb, s, r, h, l0, lmax, dt0, eps, mstop, vstop, out); return out[:K], l, g


def branch(nb, s, r, hs, tol):
    g = np.full(len(s), 20.); S = g[nb].sum(1); M = []
    for h in hs: static(g, S, nb, s, r, h, tol); M.append(g.mean())
    return np.array(M)


def fit(H, M, w):
    d = np.diff(M)/np.diff(H); i = np.argmax(d); mi = (M[i]+M[i+1])/2; u = np.abs(M-mi) < w; f = lambda p: p[0]+p[1]*(M[u]-p[2])+p[3]*(M[u]-p[2])**3+p[4]*(M[u]-p[2])**4-H[u]
    q = least_squares(f, [H[i], .01, mi, .05, 0.], x_scale=[.01, .01, .1, .05, .05]); return q.x, u.sum(), np.sqrt(np.mean(q.fun**2))


def run(A):
    N, r, hc, seed, half, n = int(float(A[0])), float(A[1]), float(A[2]), int(A[3]), float(A[4]), int(A[5]); deltas = [float(x) for x in A[6].split(',')]; lmax, dt0, out = float(A[7]), float(A[8]), A[9]; t0 = time.time(); nb, s = start(N, seed)
    u = np.linspace(-1, 1, n); hs = np.sort(np.concatenate([[hc+.3, hc+.2, hc+.12, hc+.07], hc-half*np.sign(u)*np.abs(u)**1.5]))[::-1]; M = branch(nb, s, r, hs, TOL); p, k, e = fit(hs, M, .5); D = {'h': hs, 'm': M, 'fit': p, 'r': r, 'N': N}
    print(f'N={N} r={r} seed {seed}: static branch {time.time()-t0:.0f} s; hi={p[0]:.5f} b={p[1]:.5f} mi={p[2]:.4f} C={p[3]:.4f} D={p[4]:.4f}  ({k} points, rms {e:.1e})', flush=True)
    for d in deltas: t0 = time.time(); o, l, G = dynamics(nb, s, r, p[0]-d, lmax, dt0, mstop=p[2]-.45, vstop=1e-6); D[f'd{d}'] = o; print(f'   delta {d}: end l={l:.0f} m={G.mean():.4f}  {time.time()-t0:.0f} s', flush=True); np.savez(out, **D)


def dense(f):
    d = dict(np.load(f)); N, r, h1, seed = int(d.get('N', 1000000)), float(d.get('r', -2.2)), float(d['fit'][0]), int(f.split('_s')[-1].split('.')[0]); t0 = time.time(); nb, s = start(N, seed)
    x = np.concatenate([[.3, .2, .12, .08], np.arange(.06, .0149, -.005), np.arange(.014, .0061, -.001), np.arange(.006, -.00601, -.00025), np.arange(-.007, -.0141, -.001), np.arange(-.015, -.0501, -.005)])
    M = branch(nb, s, r, h1+x, 1e-5); d.update(H=h1+x, M=M, N=N, r=r, seed=seed); np.savez(f, **d); print(f'{f}: {len(x)} fields, {time.time()-t0:.0f} s', flush=True)


def more(f, delta, down, lmax, dt0):
    d = dict(np.load(f)); t0 = time.time(); nb, s = start(int(d['N']), int(d['seed'])); o, l, G = dynamics(nb, s, float(d['r']), d['fit'][0]-float(delta), float(lmax), float(dt0), mstop=d['fit'][2]-float(down), vstop=1e-6)
    d = dict(np.load(f)); d[f'd{float(delta)}'] = o; np.savez(f, **d); print(f'{f}: delta {delta}: end l={l:.0f} m={G.mean():.4f}  {time.time()-t0:.0f} s', flush=True)


def ana(Lam, files):
    from scipy.interpolate import PchipInterpolator as P
    D = []; se = lambda x: np.std(x, axis=0, ddof=1)/len(x)**.5; jk = lambda f, x: np.std([f(np.delete(x, i, 0)) for i in range(len(x))], axis=0)*(len(x)-1)**.5
    for f in files: d = dict(np.load(f)); m, j = np.unique(d['M'], return_index=True); d['hs'] = P(m, d['H'][j], extrapolate=False); d['p'], n, e = fit(d['H'], d['M'], .5); D.append(d)
    keys = sorted([k for k in D[0] if k[0] == 'd'], key=lambda k: float(k[1:])); B = np.array([d['p'] for d in D]); print(f'{len(D)} graphs, N = {int(D[0]["N"])}, r = {float(D[0]["r"])}\nfits hi, b, mi, C, D:'); [print('   ', np.round(x, 5), f'  hi - h1 = {x[0]-d["fit"][0]:+.5f}') for x, d in zip(B, D)]; print('mean', np.round(B.mean(0), 5), '+-', np.round(se(B), 5))
    L = 2.**np.arange(3, 10); S = {}; W = [x.split() for x in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'graph_delay.out')) if x.startswith('graph N=') and f'r={float(D[0]["r"])} ' in x and 'dt=0.1' in x]; W = np.array(sorted([[float([y for y in x if y.startswith(k)][0].split('=')[1]) for k in ('v=', 't_d=')] for x in W])); tau = (lambda v: np.interp(np.log(v), np.log(W[:, 0]), W[:, 1])) if len(W) else None
    print('(1) F_s/v:   l        v       m-mi     F_s/v (error)'+('   predicted, (9.5)' if tau else ''))
    for k in keys:
        Q = np.full((len(D), len(L), 3), np.nan)
        for a, d in enumerate(D):
            o = d[k]; F = d['hs'](o[:, 1])-(d['fit'][0]-float(k[1:])); l = o[:, 0]
            for q, x in enumerate(L):
                u = np.where((l > x/1.25) & (l < x*1.25))[0]
                if len(u) > 10 and l[-1] > x*1.25 and np.isfinite(F[u]).all(): w = o[u[-1], 1]-o[u[0], 1]; T = l[u[-1]]-l[u[0]]; Q[a, q] = -w/T, o[u, 1].mean()-d['p'][2], np.trapezoid(F[u], l[u])/-w
        ok = np.isfinite(Q[:, :, 2]).all(0); S[k] = Q; print(f'   h = h1 - {k[1:]}'); [print(f'         {L[q]:5.0f}  {Q[:, q, 0].mean():.3e}  {Q[:, q, 1].mean():+.3f}   {Q[:, q, 2].mean():.3f} ({se(Q[:, q, 2]):.3f})'+(f'   {(tau(Q[:, q, 0])*(Z*J+B[:, 1]+3*B[:, 3]*Q[:, q, 1]**2+4*B[:, 4]*Q[:, q, 1]**3)).mean():.3f}' if tau and abs(Q[:, q, 1]).max() < .8 else '')) for q in np.where(ok)[0]]
        w = np.where(ok & (L >= 16))[0]
        if len(w) > 2: g = lambda X: (lambda y, x: np.polyfit(x, y, 1)[0]/y.mean())(X[:, w, 2].mean(0), np.log(1/X[:, w, 0].mean(0))); print(f'         relative growth per unit of ln(1/v), l >= 16: {100*g(Q):+.1f} ({100*jk(g, Q):.1f}) %')
    print('(2) at m = mi:')
    for k in keys:
        c = []
        for d in D:
            o = d[k]; u = np.where(np.abs(o[:, 1]-d['p'][2]) < .05)[0]; dl = d['p'][0]-d['fit'][0]+float(k[1:])
            if len(u) > 5 and o[u[-1], 1] < d['p'][2]-.04: v = -np.polyfit(o[u, 0], o[u, 1], 1)[0]; c.append((dl, v, (d['hs'](d['p'][2])-(d['p'][0]-dl))/v))
        c = np.array(c)
        if len(c) > 2 and float(k[1:]) > 0: print(f'   delta = {c[:, 0].mean():.5f}: v = {c[:, 1].mean():.3e} ({se(c[:, 1]):.0e})   v/delta = {(c[:, 1]/c[:, 0]).mean():.3f} ({se(c[:, 1]/c[:, 0]):.3f})   F_s/v = {c[:, 2].mean():.3f} ({se(c[:, 2]):.3f})   {len(c)} graphs')
    L = 2.**np.arange(2, 10); ex = lambda x: -np.diff(np.log(x.mean(0)))/np.log(2); x = np.array([np.interp(L, d['d0.0'][:, 0], d['d0.0'][:, 1], right=np.nan)-d['p'][2] for d in D]); y = []
    for d, a in zip(D, x):
        h = d['fit'][0]; f = lambda z: max(0., float(d['hs'](z))-h)/Lam; t = L[2]; z = a[2]+d['p'][2]; Y = []
        for q in L[2:]:
            while t < q-1e-9: dt = min(.02*t, q-t); z -= dt*f(z-dt*f(z)/2); t += dt
            Y.append(z-d['p'][2])
        y.append(Y)
    y = np.array(y); print('(3) h = h1:  l', L.astype(int), '\n   m - mi          ', np.round(x.mean(0), 3), '+-', np.round(se(x), 3), '\n   exponent l..2l  ', np.round(ex(x), 2), '+-', np.round(jk(ex, x), 2), '\n   (m - mi)^(-2)   ', np.round(x.mean(0)**-2, 3), f'\n   dm/dl = -F_s/{Lam}:', np.round(y.mean(0), 3), '  minus measured', np.round((y-x[:, 2:]).mean(0), 4), '+-', np.round(se(y-x[:, 2:]), 4), '  exponent', np.round(ex(y), 2)); print('(4) scaled:'); C = B[:, 3].mean()
    for k in keys:
        if float(k[1:]) == 0: continue
        u = np.linspace(-1.2, 1.2, 25)*C**(-1/3); T = []; dl = []
        for d in D:
            e = d['p'][0]-d['fit'][0]+float(k[1:]); a = np.minimum.accumulate(d[k][:, 1]); i = np.unique(a, return_index=True)[1]
            if e > 0: dl.append(e); T.append(np.interp(d['p'][2]+u*e**(1/3), a[i], d[k][i, 0], left=np.nan, right=np.nan)*e**(2/3))

        def f(T):
            y = T.mean(0); ok = np.isfinite(y); v = np.full(len(u), np.nan)
            for j in np.where(ok)[0]: s = np.arange(max(0, j-2), min(len(u), j+3)); s = s[ok[s]]; v[j] = -1/np.polyfit(u[s]-u[j], y[s], 2)[1] if len(s) > 3 else np.nan
            c = len(u)//2; q = np.abs(v/v[c]-1); a = b = c
            while a > 0 and q[a-1] < .2: a -= 1
            while b < len(u)-1 and q[b+1] < .2: b += 1
            if not (a > 0 and q[a-1] > .2 and b < len(u)-1 and q[b+1] > .2): return np.full(3, np.nan)
            a = a-(.2-q[a])/(q[a-1]-q[a]); b = b+(.2-q[b])/(q[b+1]-q[b])
            w = np.interp([a, b], np.arange(len(u)), y); return np.array([v[c], w[0]-w[1], (b-a)*(u[1]-u[0])])
        T = np.array(T); a = f(T); print(f'   delta = {np.mean(dl):.5f} ({np.min(dl):.5f} ... {np.max(dl):.5f}): ', end='')
        if not np.isfinite(a).all(): print('the relaxation of a graph ends within the straight part'); continue
        e = jk(f, T); print(f'slope/delta {a[0]:.3f}({e[0]:.3f})   width*delta^(2/3) {a[1]:.2f}({e[1]:.2f})   height/delta^(1/3) {a[2]:.2f}({e[2]:.2f})   {len(T)} graphs')
    i = np.linspace(-.2**(1/3), .2**(1/3), 2001); print(f'   predicted, F_s = {Lam} v, C = {C:.4f}: {1/Lam:.3f}   {Lam*C**(-1/3)*np.trapezoid(1/(1+i**3), i):.2f}   {2*(.2/C)**(1/3):.2f}')


if __name__ == '__main__':
    if sys.argv[1] == 'run': run(sys.argv[2:])
    elif sys.argv[1] == 'dense': dense(sys.argv[2])
    elif sys.argv[1] == 'more': more(*sys.argv[2:])
    elif sys.argv[1] == 'ana': ana(float(sys.argv[2]), sys.argv[3:])
    else:
        nb, s = start(100000, 5); x = np.array([3., 5, 8, 12, 20, 30, 50, 80])
        for dt in (.4, .2, .1, .05): o, l, g = dynamics(nb, s, -2.2, -.40, 120., dt); print(f'dt {dt}:  m(l) at l = 3, 5, 8, 12, 20, 30, 50, 80: ', np.round(np.interp(x, o[:, 0], o[:, 1]), 4))
        o, l, g = dynamics(nb, s, -2.2, -.35, 400., vstop=1e-9); print(f'h = -0.35: end of the relaxation {g.mean():.6f}; static branch, tolerance 1e-4, 1e-5, 1e-6: ', ' '.join(f'{branch(nb, s, -2.2, [-.15, -.25, -.35], t)[-1]:.6f}' for t in (1e-4, 1e-5, 1e-6)))
