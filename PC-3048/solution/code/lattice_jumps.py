"""Sec. 13: (U) on a hypercubic lattice in d = 4, 5 with a lattice constant a >> xi_0.  With g = a^(-d/6) g' the noise has variance 1 per site and the coupling is J = a^(-(6-d)/3):
   (dg_i/dl)^2 = max(0, F_i),   F_i = J sum_{j nn i} (g_i - g_j) + r g_i + g_i^3 - h - s_i,   s_i normal, standard deviation 1, sum_i s_i = 0.
Static branch (Gauss-Seidel with a queue, from above) and dynamics (exact step for linear F) as in graph_jumps.py.
usage: lattice_jumps.py scan d L J nproc seed0 nsamp h1 h2 r1,r2,..            largest drop of <g> within a field step (41 fields, then 3 times a tenth of the interval with the largest drop)
       lattice_jumps.py run d L J r hc nproc seed0 nsamp delta1,.. lmax dt half prefix     static branch near hc, field hi of its largest drop, relaxations from g = +infinity at hi - delta
       lattice_jumps.py add nproc delta lmax dt half files                     one more relaxation at hi - delta for stored samples
       lattice_jumps.py big d L J r seed h1,h2,.. lmax dt mstop out.npz        relaxations at given fields, NUMBA_NUM_THREADS threads
       lattice_jumps.py bisect d L J r h1 h2 ml nproc seed0 nsamp delta1,.. lmax prefix     critical field of each sample by bisection with relaxations (kept at h1, lost at h2, i.e. <g> < ml); stored: mean of the two relaxations next to it (key crit), relaxations at the distances delta
       lattice_jumps.py ana mc a files        (run)  for every delta: slope of <g>(l) at mc, width and height of the part with slope within 20 % of it, W = time between mc + a and mc - a, l* = time of mc; exponents; jackknife errors
       lattice_jumps.py anabig mc a hc files  (big)  the same with delta = hc - h
       lattice_jumps.py collapse y1 y2 g1,g2,.. delta:key:files ..            fit of 1/delta and phi (and gc): <g> - gc = D^(1/delta) G(D^phi l) for the distances D; minimises the variance of ln(l D^phi) between the
                                                                    curves at equal y = (<g>-gc)/D^(1/delta), y1 < y < y2; gc free, then fixed to g1, g2, ..; then with the middle gc and the critical field shifted or free (all distances D + e); then the alternatives with the middle gc (files: names or patterns, separated by commas)
       lattice_jumps.py branch shift1,shift2,.. a b files      fit of both sides of the static branch, <g> = gc +- A+- |h-hc|^(1/delta) for a < |h-hc| < b with hc = mean field of the largest drop + shift
       lattice_jumps.py straight x delta:key:files ..                          longest part of the decay in which the slope of <g>(l) stays within a fraction x of its middle value
       lattice_jumps.py crit key g1,g2,.. files      local exponent -dln(<g>-gc)/dln l for the relaxation `key` (e.g. d1e-05, h-0.28) and gc = g1, g2, ..
stored output: lattice_jumps.out"""
import os
for v in ('NUMBA_NUM_THREADS', 'OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ.setdefault(v, '1')
import sys, time, glob, numpy as np
from numba import njit, prange
from multiprocessing import get_context


def lattice(L, d): x = np.arange(L**d, dtype=np.int32).reshape((L,)*d); return np.stack([np.roll(x, k, a).ravel() for a in range(d) for k in (1, -1)], 1).astype(np.int32)


def noise(L, d, seed): s = np.random.default_rng(seed).standard_normal(L**d); return s-s.mean()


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
def static(g, S, nb, s, J, r, h, tol):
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
def relax(g, nb, s, J, r, h, l, lmax, dt0, eps, mstop, vstop, out):
    """out rows: l, m, v, <(dg/dl)^2>"""
    N, z = nb.shape; k = r+z*J; y = np.zeros(N); S = np.zeros(N); dS = np.zeros(N); m = 0.; K = 0; lrec = 0.; sv = sk = T = 0.; dtp = 1.
    for i in range(N):
        m += g[i]; e = 0.
        for a in range(z): e += g[nb[i, a]]
        S[i] = e
    while l < lmax and K < out.shape[0]-1:
        dt = min(dt0, eps*l); q = .5*dt/dtp; dm = 0.; k2 = 0.
        for i in range(N):
            G = g[i]; F = k*G+G**3-h-s[i]-J*(S[i]+q*dS[i])
            if F <= 0.: y[i] = 0.; continue
            lam = k+3*G*G; w = np.sqrt(F); d = -F/lam if (lam > 0 and lam*dt >= 2*w) else -dt*w+lam*dt*dt/4; y[i] = d; dm += d; k2 += d*d
        for i in range(N): g[i] += y[i]
        for i in range(N):
            e = 0.
            for a in range(z): e += y[nb[i, a]]
            dS[i] = e; S[i] += e
        dtp = dt; m += dm; l += dt; T += dt; sv -= dm; sk += k2/dt
        if l >= lrec:
            out[K, 0] = l-T/2; out[K, 1] = (m+sv/2)/N; out[K, 2] = sv/T/N; out[K, 3] = sk/T/N; K += 1; stop = sv/T/N < vstop; sv = sk = T = 0.; lrec = l*1.01
            if stop: break
        if m/N < mstop: break
    return K, l


@njit(parallel=True, cache=True)
def relax_p(g, nb, s, J, r, h, l, lmax, dt0, eps, mstop, out):
    """the same as relax, several threads"""
    N, z = nb.shape; k = r+z*J; y = np.zeros(N); S = np.zeros(N); dS = np.zeros(N); m = g.sum(); K = 0; lrec = 0.; sv = sk = T = 0.; dtp = 1.
    for i in prange(N):
        e = 0.
        for a in range(z): e += g[nb[i, a]]
        S[i] = e
    while l < lmax and K < out.shape[0]-1:
        dt = min(dt0, eps*l); q = .5*dt/dtp; dm = 0.; k2 = 0.
        for i in prange(N):
            G = g[i]; F = k*G+G**3-h-s[i]-J*(S[i]+q*dS[i]); d = 0.
            if F > 0.: lam = k+3*G*G; w = np.sqrt(F); d = -F/lam if (lam > 0 and lam*dt >= 2*w) else -dt*w+lam*dt*dt/4
            y[i] = d; g[i] = G+d; dm += d; k2 += d*d
        for i in prange(N):
            e = 0.
            for a in range(z): e += y[nb[i, a]]
            dS[i] = e; S[i] += e
        dtp = dt; m += dm; l += dt; T += dt; sv -= dm; sk += k2/dt
        if l >= lrec: out[K, 0] = l-T/2; out[K, 1] = (m+sv/2)/N; out[K, 2] = sv/T/N; out[K, 3] = sk/T/N; K += 1; sv = sk = T = 0.; lrec = l*1.01
        if m/N < mstop: break
    return K, l


def branch(nb, s, J, r, hs, tol, g=None):
    g = np.full(len(s), 20.) if g is None else g; S = g[nb].sum(1); M = []
    for h in hs: static(g, S, nb, s, J, r, h, tol); M.append(g.mean())
    return np.array(M)


def steepest(a):
    """largest drop of <g> within a field step dh, with bisection of the grid around it"""
    d, L, J, r, seed, h1, h2, tol = a; nb, s = lattice(L, d), noise(L, d, seed); g = np.full(L**d, 20.); S = g[nb].sum(1); t0 = time.time(); hs = np.linspace(h1, h2, 41); H = []; M = []; best = None
    for lev in range(4):
        prev = None; top = (0, None, None, None)
        for h in hs:
            g0, S0 = g.copy(), S.copy(); static(g, S, nb, s, J, r, h, tol); m = g.mean(); H.append(h); M.append(m)
            if prev is not None and prev[1]-m > top[0]: top = (prev[1]-m, prev[0], h, (g0, S0))
            prev = (h, m)
        g, S = top[3]; hs = np.linspace(top[1], top[2], 11)
    o = np.argsort(H); return np.array(H)[o], np.array(M)[o], top[0], top[1], top[2], time.time()-t0


X0 = np.concatenate([[.3, .2, .14, .1], np.arange(.08, .0149, -.005), np.arange(.014, .0061, -.001), np.arange(.006, -.00601, -.00025), np.arange(-.007, -.0141, -.001), np.arange(-.015, -.0501, -.005), [-.07, -.1, -.14]])


def sample(a):
    """static branch on hc + X0 (step 2.5e-4 near hc), the interval with the largest drop divided by 10; then relaxations from +infinity at hi - delta"""
    d, L, J, r, hc, seed, deltas, lmax, dt0, half, out = a; t0 = time.time(); nb, s = lattice(L, d), noise(L, d, seed); g = np.full(L**d, 20.); S = g[nb].sum(1); H = []; M = []; top = (0,)
    for h in hc+X0:
        g0, S0 = g.copy(), S.copy(); static(g, S, nb, s, J, r, h, 1e-5); m = g.mean()
        if H and abs(h-hc) < .0065 and M[-1]-m > top[0]: top = (M[-1]-m, H[-1], h, g0, S0)
        H.append(h); M.append(m)
    g, S = top[3], top[4]; drop = []
    for h in np.linspace(top[1], top[2], 11)[1:-1]: static(g, S, nb, s, J, r, h, 1e-5); H.append(h); M.append(g.mean())
    o = np.argsort(H)[::-1]; H, M = np.array(H)[o], np.array(M)[o]; u = np.abs(H-hc) < .0065; D = np.where(u[1:] & u[:-1], -np.diff(M), 0); i = np.argmax(D); hi, mi = (H[i]+H[i+1])/2, (M[i]+M[i+1])/2; R = {'d': d, 'L': L, 'J': J, 'r': r, 'seed': seed, 'H': H, 'M': M, 'hi': hi, 'mi': mi, 'top': M[i], 'bot': M[i+1], 'deltas': deltas, 'dt0': dt0}
    print(f'd={d} L={L} r={r} seed {seed}: hi={hi:+.5f} largest drop {D[i]:.3f} in a step {H[i]-H[i+1]:.1e}, mi={mi:+.3f}, static {time.time()-t0:.0f} s', flush=True); np.savez(out, **R)
    for x in deltas:
        t0 = time.time(); g = np.full(L**d, 4/.09); o = np.zeros((20000, 4)); K, l = relax(g, nb, s, J, r, hi-x, .3, lmax, dt0, .02, mi-half, 1e-6, o); R[f'd{x}'] = o[:K]; np.savez(out, **R); print(f'   seed {seed} delta {x}: end l={l:.0f} m={g.mean():+.4f}  {time.time()-t0:.0f} s', flush=True)


def bisect(a):
    """critical field of a sample from relaxations alone (for couplings for which static() is too slow): plateau kept at hi, lost (<g> < ml) at lo"""
    d, L, J, r, h1, h2, ml, seed, deltas, lmax, out = a; t0 = time.time(); nb, s = lattice(L, d), noise(L, d, seed); C = {}; hi, lo = h1, h2

    def rel(h, stop, key=None): g = np.full(L**d, 4/.09); o = np.zeros((20000, 4)); K, l = relax(g, nb, s, J, r, h, .3, lmax, .1, .02, stop, 1e-6, o); C[key or h] = o[:K]; return g.mean() < ml
    while rel(hi, ml-.1): lo = hi; hi += (h1-h2)/2
    while lo not in C and not rel(lo, ml-.1): hi = lo; lo -= (h1-h2)/2
    while hi-lo > 3e-4:
        h = (hi+lo)/2
        if rel(h, ml-.1): lo = h
        else: hi = h
    x, y = C[hi], C[lo]; g = x[x[:, 0] <= min(x[-1, 0], y[-1, 0])]; crit = np.stack([g[:, 0], (g[:, 1]+np.interp(g[:, 0], y[:, 0], y[:, 1]))/2], 1); hc = (hi+lo)/2; top = x[-1, 1]; n = len(C)
    for D in deltas: rel(hc-D, -9., f'd{D}')
    np.savez(out, d=d, L=L, J=J, r=r, seed=seed, hi=hc, width=hi-lo, top=top, deltas=deltas, crit=crit, above=x, below=y, **{f'd{D}': C[f'd{D}'] for D in deltas}); print(f'd={d} L={L} J={J} r={r} seed {seed}: critical field {hc:+.5f} (+-{(hi-lo)/2:.5f}), last <g> above it {top:+.3f} (l={x[-1, 0]:.0f}), {n} relaxations, then '+', '.join(f'{D}: end <g>={C[f"d{D}"][-1, 1]:+.3f}' for D in deltas)+f'; {time.time()-t0:.0f} s', flush=True)


def cross(l, m, c): k = np.argmax(m < c); return np.interp(c, m[[k, k-1]], l[[k, k-1]]) if m.min() < c and k > 0 else np.nan


def part(l, m, mc):
    """slope at mc; width and height of the part with slope within 20 % of it (running mean over 7 points of a grid with 400 points in ln l)"""
    g = np.geomspace(3, l[-1], 400); m = np.interp(g, l, m); l = g
    if m.min() > mc: return [np.nan]*3
    p = -np.gradient(m, l); p = np.convolve(np.r_[p[:3], p, p[-3:]], np.ones(7)/7, 'valid'); i = j = k = np.argmax(m < mc); s = p[k]
    while i > 0 and .8*s < p[i-1] < 1.2*s: i -= 1
    while j < len(l)-1 and .8*s < p[j] < 1.2*s: j += 1
    return [s, l[j]-l[i], m[i]-m[j]] if j < len(l)-1 else [s, np.nan, np.nan]


def analyse(files, mc, a, hc=None):
    Z = [dict(np.load(f)) for f in files]; z = Z[0]; n = len(Z); I = np.arange(n); print(f"d={int(z['d'])} L={int(z['L'])} J={float(z['J'])} r={float(z['r'])}, {n} sample(s), mc={mc}, a={a}"+(f", hi={np.mean([x['hi'] for x in Z]):+.5f} (scatter {np.std([x['hi'] for x in Z], ddof=1):.5f}), drop at hi {np.mean([x['top']-x['bot'] for x in Z]):.3f} ({np.std([x['top']-x['bot'] for x in Z], ddof=1)/n**.5:.3f}), centre {np.mean([x['mi'] for x in Z]):+.3f}" if hc is None else f', hc={hc}'))
    D = {float(x): f'd{x}' for x in z['deltas'] if x > 1e-4} if hc is None else {hc-float(h): f'h{h}' for h in z['hs'] if hc-h > 1e-3}; D = {x: k for x, k in sorted(D.items(), reverse=True) if all(k in y for y in Z)}; jk = lambda G: np.std([G(np.delete(I, i)) for i in I], axis=0)*(n-1)**.5 if n > 1 else 0*G(I); R = {}

    def obs(k, w):
        e = min(y[k][-1, 0] for y in (Z[i] for i in w)); g = np.geomspace(3, e, 600); m = np.mean([np.interp(g, Z[i][k][:, 0], Z[i][k][:, 1]) for i in w], 0); c = lambda x: np.mean([cross(Z[i][k][:, 0], Z[i][k][:, 1], x) for i in w]); return np.array(part(g, m, mc)+[c(mc-a)-c(mc+a), c(mc)])
    for x, k in D.items(): q, e = obs(k, I), jk(lambda w: obs(k, w)); R[x] = k; print(f'   delta={x:.4f}: slope {q[0]:.3e} ({e[0]:.0e})  width {q[1]:6.1f} ({e[1]:.1f})  height {q[2]:.3f} ({e[2]:.3f})  W {q[3]:6.1f} ({e[3]:.1f})  l* {q[4]:6.1f} ({e[4]:.1f})  delta/slope {x/q[0]:.3f}')
    for u, v in zip(list(D), list(D)[1:]): ex = lambda w: np.log(obs(D[u], w)/obs(D[v], w))/np.log(u/v); q, e = ex(I), jk(ex); print(f'   exponents {u:.4f} -> {v:.4f}:  '+'  '.join(f'{nm} {x:+.3f} ({y:.3f})' for nm, x, y in zip(('slope', 'width', 'height', 'W', 'l*'), q, e)))


def mean(files, k): Z = [np.load(f) for f in files]; g = np.geomspace(3, min(z[k][-1, 0] for z in Z), 400); return g, np.mean([np.interp(g, z[k][:, 0], z[k][:, 1]) for z in Z], 0)


def names(f): return [y for p in f.split(',') for y in sorted(glob.glob(p))]


def both_sides(files, shift, a, b):
    """fit of both sides of the static branch: <g> = gc +- A+- |h-hc|^(1/delta) for a < |h-hc| < b, hc = mean field of the largest drop + shift; jackknife errors"""
    from scipy.optimize import least_squares
    Z = [np.load(f) for f in files]; n = len(Z); z = Z[0]; x = np.geomspace(a, b, 40)

    def fit(I, e=None):
        hc = np.mean([float(Z[i]['hi']) for i in I])+shift; M = lambda h: np.mean([np.interp(h, Z[i]['H'][::-1], Z[i]['M'][::-1]) for i in I], 0); up, dn = M(hc+x), M(hc-x)
        def res(p): k = p[3] if e is None else e; return np.r_[p[0]+p[1]*x**k-up, p[0]-p[2]*x**k-dn]
        q = least_squares(res, [-.5, 1.5, 1.5]+([.15] if e is None else [])); return q.x, np.sqrt(np.mean(q.fun**2)), hc
    q, e, hc = fit(range(n)); J = np.array([fit(np.delete(np.arange(n), i))[0] for i in range(n)]).std(0)*(n-1)**.5 if n > 1 else 0*q; q3, e3, _ = fit(range(n), 1/3)
    print(f"d={int(z['d'])} L={int(z['L'])} r={float(z['r'])}, {n} sample(s), hc={hc:+.5f} (shift {shift:+.4f}), {a} < |h-hc| < {b}: gc={q[0]:+.3f} ({J[0]:.3f})  A+={q[1]:.2f}  A-={q[2]:.2f}  1/delta={q[3]:.3f} ({J[3]:.3f})  rms {e:.4f};  with 1/delta=1/3: gc={q3[0]:+.2f} rms {e3:.3f}")


def straight(x, args):
    """longest part (in <g>) of each curve in which the slope d<g>/dl stays within +-x of its middle value"""
    for a in args:
        D, k, f = a.split(':'); D = float(D); l, m = mean(names(f), k); p = -np.gradient(m, l); p = np.convolve(np.r_[p[:3], p, p[-3:]], np.ones(7)/7, 'valid'); best = (0,)
        for i in range(len(l)):
            j = i; lo = hi = p[i]
            while j+1 < len(l) and max(hi, p[j+1])/min(lo, p[j+1]) < (1+x)/(1-x): j += 1; lo, hi = min(lo, p[j]), max(hi, p[j])
            if m[i]-m[j] > best[0]: best = (m[i]-m[j], m[i], m[j], l[i], l[j], (lo+hi)/2)
        print(f'   {k} {f}: slope within +-{x:.0%} for <g> from {best[1]:+.2f} to {best[2]:+.2f} (height {best[0]:.2f}), l from {best[3]:.1f} to {best[4]:.1f} (ratio {best[4]/best[3]:.1f}), slope/delta {best[5]/D:.3f}')


def spread(p, C, y1, y2):
    gc, b, ph = p; Y = np.linspace(y1, y2, 60); X = np.array([np.interp(-Y, -(m-gc)/D**b, np.log(l*D**ph), left=np.nan, right=np.nan) for D, (l, m) in C.items()]); ok = np.isfinite(X).sum(0) > 1; return np.nanvar(X[:, ok], axis=0, ddof=1).mean()+10*(1-ok.mean())


def collapse(C, y1, y2, gcs, start=(-.5, .15, .9)):
    from scipy.optimize import minimize
    o = dict(method='Nelder-Mead', options={'xatol': 1e-4, 'fatol': 1e-9, 'maxiter': 4000}); q = minimize(spread, (gcs[len(gcs)//2], *start[1:]), (C, y1, y2), **o); R = [(q.x, q.fun)]
    for g in gcs: q = minimize(lambda x: spread((g, *x), C, y1, y2), start[1:], **o); R.append(((g, *q.x), q.fun))
    for k, (p, s) in enumerate(R): print(f"   {'gc free ' if k == 0 else 'gc fixed'} gc={p[0]:+.3f}  1/delta={p[1]:.3f}  phi={p[2]:.3f}  theta=1/(delta phi)={p[1]/p[2]:.3f}   rms spread of ln l {s**.5:.4f}")
    c = gcs[len(gcs)//2]
    for e in (-.001, .001): q = minimize(lambda x: spread((c, *x), {D+e: v for D, v in C.items()}, y1, y2), start[1:], **o); print(f"   gc fixed gc={c:+.3f}, all distances shifted by {e:+.4f}: 1/delta={q.x[0]:.3f}  phi={q.x[1]:.3f}  theta={q.x[0]/q.x[1]:.3f}   rms spread of ln l {q.fun**.5:.4f}")
    if len(C) > 2: q = minimize(lambda x: spread((c, x[0], x[1]), {D+x[2]: v for D, v in C.items()}, y1, y2) if abs(x[2]) < .6*min(C) else 9, (*start[1:], 0), method='Nelder-Mead', options=dict(o['options'], initial_simplex=[[.15, .9, 0], [.2, .9, 0], [.15, 1, 0], [.15, .9, .001]])); print(f"   gc fixed gc={c:+.3f}, shift of the distances free: {q.x[2]:+.4f}  1/delta={q.x[0]:.3f}  phi={q.x[1]:.3f}  theta={q.x[0]/q.x[1]:.3f}   rms spread of ln l {q.fun**.5:.4f}")
    alt = lambda nm, q: print(f"   gc fixed gc={c:+.3f}, {nm}: rms spread of ln l {q**.5:.3f}")
    alt('mean field 1/3, 1/6', spread((c, 1/3, 1/6), C, y1, y2)); alt('mean-field statics with jumps 1/3, 2/3', spread((c, 1/3, 2/3), C, y1, y2)); q = minimize(lambda x: spread((c, 1/3, x[0]), C, y1, y2), (.9,), **o); alt(f'1/delta=1/3, phi free ({q.x[0]:.2f})', q.fun)
    return R


def critical(files, key, gcs):
    Z = [np.load(f) for f in files]; e = min(z[key][-1, 0] for z in Z); G = np.geomspace(4, e, 5*int(np.log(e/4)/np.log(2))+1); m = np.mean([np.interp(G, z[key][:, 0], z[key][:, 1]) for z in Z], 0); z = Z[0]; print(f"d={int(z['d'])} L={int(z['L'])} r={float(z['r'])}, {len(Z)} sample(s), {key}:\n   l         "+'  '.join(f'{x:6.1f}' for x in G[2::5])+'\n   <g>       '+'  '.join(f'{x:+6.3f}' for x in m[2::5]))
    for c in gcs: print(f'   gc={c:+.2f}  '+'  '.join(f'{-np.polyfit(np.log(G[i:i+5]), np.log(m[i:i+5]-c), 1)[0]:6.3f}' for i in range(0, len(G)-4, 5)))


if __name__ == '__main__':
    if sys.argv[1] == 'ana': analyse(sys.argv[4:], float(sys.argv[2]), float(sys.argv[3]))
    if sys.argv[1] == 'anabig': analyse(sys.argv[5:], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]))
    if sys.argv[1] == 'collapse':
        C = {}
        for x in sys.argv[5:]: D, k, f = x.split(':'); C[float(D)] = mean(names(f), k); print('   D = '+D, k, f)
        collapse(C, float(sys.argv[2]), float(sys.argv[3]), [float(x) for x in sys.argv[4].split(',')])
    if sys.argv[1] == 'branch':
        for x in sys.argv[2].split(','): both_sides(sys.argv[5:], float(x), float(sys.argv[3]), float(sys.argv[4]))
    if sys.argv[1] == 'straight': straight(float(sys.argv[2]), sys.argv[3:])
    if sys.argv[1] == 'crit': critical(sys.argv[4:], sys.argv[2], [float(x) for x in sys.argv[3].split(',')])
    if sys.argv[1] == 'add':       # add nproc delta lmax dt half files     (one more relaxation at hi - delta for stored samples)
        def more(f):
            R = dict(np.load(f)); d, L, J, r, x = int(R['d']), int(R['L']), float(R['J']), float(R['r']), float(sys.argv[3]); nb, s = lattice(L, d), noise(L, d, int(R['seed'])); g = np.full(L**d, 4/.09); o = np.zeros((20000, 4)); K, l = relax(g, nb, s, J, r, float(R['hi'])-x, .3, float(sys.argv[4]), float(sys.argv[5]), .02, float(R['mi'])-float(sys.argv[6]), 1e-6, o); R[f'd{x}'] = o[:K]; R['deltas'] = np.array(sorted(set(list(R['deltas'])+[x]), reverse=True)); np.savez(f, **R); print(f'{f} delta {x}: end l={l:.0f} m={g.mean():+.4f}', flush=True)
        with get_context('fork').Pool(int(sys.argv[2])) as p: p.map(more, sys.argv[7:], chunksize=1)
    if sys.argv[1] == 'big':       # big d L J r seed h1,h2,.. lmax dt mstop out.npz     (NUMBA_NUM_THREADS threads, fields given directly)
        d, L, J, r, seed = int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6]); hs = [float(x) for x in sys.argv[7].split(',')]; lmax, dt, mstop = float(sys.argv[8]), float(sys.argv[9]), float(sys.argv[10]); nb, s = lattice(L, d), noise(L, d, seed); R = {'d': d, 'L': L, 'J': J, 'r': r, 'seed': seed, 'hs': hs, 'dt0': dt}
        for h in hs: t0 = time.time(); g = np.full(L**d, 4/.09); o = np.zeros((20000, 4)); K, l = relax_p(g, nb, s, J, r, h, .3, lmax, dt, .02, mstop, o); R[f'h{h}'] = o[:K]; np.savez(sys.argv[11], **R); print(f'd={d} L={L} r={r} seed {seed} h={h}: end l={l:.0f} m={g.mean():+.4f}  {time.time()-t0:.0f} s', flush=True)
    if sys.argv[1] == 'run':       # run d L J r hc nproc seed0 nsamp delta1,.. lmax dt half prefix
        d, L, J, r, hc, nproc, s0, ns = int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6]), int(sys.argv[7]), int(sys.argv[8]), int(sys.argv[9]); ds = [float(x) for x in sys.argv[10].split(',')]; lmax, dt, half = float(sys.argv[11]), float(sys.argv[12]), float(sys.argv[13])
        with get_context('fork').Pool(nproc) as p: p.map(sample, [(d, L, J, r, hc, s, ds, lmax, dt, half, f'{sys.argv[14]}_s{s}.npz') for s in range(s0, s0+ns)], chunksize=1)
    if sys.argv[1] == 'bisect':
        v = sys.argv[2:]; d, L, J, r, h1, h2, ml, nproc, s0, ns = int(v[0]), int(v[1]), *(float(x) for x in v[2:7]), int(v[7]), int(v[8]), int(v[9]); ds = [float(x) for x in v[10].split(',')]
        with get_context('fork').Pool(nproc) as p: p.map(bisect, [(d, L, J, r, h1, h2, ml, s, ds, float(v[11]), f'{v[12]}_s{s}.npz') for s in range(s0, s0+ns)], chunksize=1)
    if sys.argv[1] == 'scan':
        d, L, J, nproc, s0, ns, h1, h2 = int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), float(sys.argv[8]), float(sys.argv[9]); rs = [float(x) for x in sys.argv[10].split(',')]
        with get_context('fork').Pool(nproc) as p: X = p.map(steepest, [(d, L, J, r, s, h1, h2, 1e-5) for r in rs for s in range(s0, s0+ns)], chunksize=1)
        for i, r in enumerate(rs): x = X[i*ns:(i+1)*ns]; j = np.array([y[2] for y in x]); h = np.array([y[3] for y in x]); print(f'd={d} L={L} J={J} r={r}: largest jump {j.mean():.4f} ({j.std(ddof=1)/ns**.5:.4f})  at h={h.mean():+.5f} ({h.std(ddof=1)/ns**.5:.5f}), step {x[0][3]-x[0][4]:.1e}, {np.mean([y[5] for y in x]):.0f} s', flush=True)
