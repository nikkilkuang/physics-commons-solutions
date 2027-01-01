"""Sec. 9(vii), test 3: F_s = Lambda v in (U), d = 3, lattice constant 1, with a field that falls at a constant rate c, h = h0 - c l, from the static state at h0.
For each noise sample: static descending branch h_s(m) on a grid of fields, and ramps with several c.  F_s = h_s(m(l)) - h(l), same sample, averaged over a window of m = <g>;
mean speed in the window: average over bins of m of (width of the bin)/(mean time spent in it, averaged over the samples).  Errors: jackknife over the samples.
usage: friction_rate.py run out.npz nproc L r h0 h1 dh seed0 nsamp c1,c2,.. [dl [tol]]  (dl: time step, 0.1; tol: tolerance of the static branch, 1e-5)
              friction_rate.py more file.npz nproc seed0 c1,c2,..      (more rates for the samples of a file)
              friction_rate.py ana m1 m2 nbins file.npz [..]        stored output: friction_rate.out
              (a.npz+b.npz: rates of two files for the same samples together)
              friction_rate.py parts file.npz [..]                  the fit and the differences in parts of the branch (v from intervals of 0.025)
              friction_rate.py prof m1 m2 file.npz [..]             F_s/v along the branch, in intervals of 0.025, for every rate
              friction_rate.py match rate.npz friction.npz [w]      F_s/v at the same m and the same v: relaxation at fixed h (friction_law.py) and constant rate (interval m +- w, default 0.025, interpolated in ln v)
              friction_rate.py matchstop rate.npz stop.npz w m1,m2,..    the same for the motion after the stop (mode stop), same samples, at the given m; last column: against the constant rate at a speed 4 times smaller (1 if F_s is linear in v, 4 for a square-root law)
              friction_rate.py stop out.npz nproc L r h0 hs seed0 nsamp c1,c2,.. T      the field falls from h0 to hs at the rate c and is then held for a time T;  friction_rate.py anastop file.npz [..]: F_s/v before and after the stop
ana also prints [F_s(c)-F_s(c')]/(v-v') for successive rates and the fit F_s = F0 + Lam v + c1 v^2 (weights 1/v).  All rates of a file share the same static branch, whose error is an offset F0 of F_s; it cancels in the differences."""
import os
for v in ('NUMBA_NUM_THREADS', 'OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ[v] = '1'
import sys, time, numpy as np
import lattice_sor as F, lattice_fast as P
from numba import njit
NOS = np.zeros(0), np.zeros((1, 1, 1, 1, 1), np.float32)


@njit(fastmath=True, error_model='numpy', cache=True)
def ramp(g, b, r, h0, c, h1, d, tol, mstop, every, out):
    """lattice_sor._evolve with a field that falls by c d in every step.  out rows: h, m, v, <(dg/dl)^2>"""
    r = np.float32(r); om = np.float32(1.4); x = g.copy(); N = g.size; gf = g.ravel(); xf = x.ravel(); bf = b.ravel(); nb = np.empty(g.shape[3], np.float32); w0 = np.zeros(N, np.float32); idl2 = np.float32(1/d**2); ti = np.float32(1/(tol*d)); h = h0; K = 0; n = 0; sv = sk = 0.
    base = bf.copy()
    while h > h1 and K < out.shape[0]:
        h -= c*d; n += 1; f = np.float32(h)
        for k in range(N): bf[k] = base[k]+f; xf[k] = gf[k]-w0[k]
        for q in range(100000):
            if F._sweep(x, g, b, nb, np.float32(1), idl2, r, ti, om) < 1: break
        m = a = e = 0.
        for k in range(N): v = float(xf[k]); w = float(gf[k])-v; m += v; a += w; e += w*w; w0[k] = np.float32(w); gf[k] = xf[k]
        sv += a; sk += e
        if n % every == 0: out[K, 0] = h; out[K, 1] = m/N; out[K, 2] = sv/N/(every*d); out[K, 3] = sk/N/(every*d*d); K += 1; sv = sk = 0.
        if m/N < mstop: break
    return K


def settle(g, b, r, tol=1e-5, stop=1e-8): d = .8/max(abs(r), .5); return F._evolve_act(g, b, r, 1., 1e6, 1e6+4e4*d, d, 1.0, tol, 100000, stop, *NOS, 40100, 1.4, 10, 1)[-1, 1]


def sample(a):
    L, r, h0, h1, dh, seed, cs, dl, tol = a; s = F.noise(L, 1., seed); g = F.run(L, 1., r, h0, seed, 6., tol=1e-4, s=s)[2]; H = np.arange(h0, h1-1e-9, -dh); M = []; g0 = None; t0 = time.time()
    for x in H: M.append(settle(g, s+np.float32(x), r, tol, tol/1000)); g0 = g.copy() if g0 is None else g0
    t1 = time.time(); R = []; mstop = M[-1]+.02
    for c in cs: o = np.zeros((6000, 4)); every = max(1, int((h0-h1)/c/dl/5000)); K = ramp(g0.copy(), s.copy(), r, h0, c, h1, dl, 1e-4, mstop, every, o); R.append(o[:K])
    print(f'  L={L} r={r} seed {seed}: static {t1-t0:.0f} s, ramps {time.time()-t1:.0f} s', flush=True); return H, np.array(M), R


def stopped(a):
    L, r, h0, hs, seed, cs, T, dl = a; s = F.noise(L, 1., seed); t0 = time.time(); g = F.run(L, 1., r, h0, seed, 6., tol=1e-4, s=s)[2]; settle(g, s+np.float32(h0), r, 1e-5, 1e-8); g0 = g.copy(); S = []
    for c in cs: g = g0.copy(); pre = np.zeros((20000, 4)); post = np.zeros((int(T/dl), 4)); k = ramp(g, s.copy(), r, h0, c, hs+1e-12, dl, 1e-4, -9., 1, pre); ramp(g, s.copy(), r, hs, 0., hs-1, dl, 1e-4, -9., 1, post); S.append((pre[max(0, k-int(6/dl)):k], post))
    H = hs+np.array([.02, .015]+[1e-3*j for j in range(12, 3, -1)]+[2.5e-4*j for j in range(12, -1, -1)]); M = np.array([settle(g0, s+np.float32(x), r, 1e-5, 1e-8) for x in H]); print(f'  L={L} r={r} seed {seed}: {time.time()-t0:.0f} s', flush=True); return S, H, M


def load(f):
    """a.npz+b.npz: rates of both files together (same samples and static branch)"""
    a, *o = f.split('+'); D = dict(np.load(a))
    for g in o:
        z = np.load(g); n = len(D['cs']); D['cs'] = np.concatenate([D['cs'], z['cs']])
        for i in range(len(D['M'])):
            for j in range(len(z['cs'])): D[f's{i}c{n+j}'] = z[f's{i}c{j}']
    return D


def lam(F, v): return np.linalg.lstsq(np.array([1/v, v**0, v]).T, F/v, rcond=None)[0]         # F0, Lam, c1


def slower(a):
    L, r, h0, h1, seed, cs, dl, tol, m1 = a; s = F.noise(L, 1., seed); g = F.run(L, 1., r, h0, seed, 6., tol=1e-4, s=s)[2]; settle(g, s+np.float32(h0), r, tol, tol/1000); t1 = time.time(); R = []
    for c in cs: o = np.zeros((6000, 4)); every = max(1, int((h0-h1)/c/dl/5000)); K = ramp(g.copy(), s.copy(), r, h0, c, h1, dl, 1e-4, m1, every, o); R.append(o[:K])
    print(f'  L={L} r={r} seed {seed}: ramps {time.time()-t1:.0f} s', flush=True); return R


if __name__ == '__main__':
    A = sys.argv[2:]
    if sys.argv[1] == 'run':
        out, nproc, L, r, h0, h1, dh, s0, ns = A[0], int(A[1]), int(A[2]), float(A[3]), float(A[4]), float(A[5]), float(A[6]), int(A[7]), int(A[8]); cs = [float(x) for x in A[9].split(',')]; dl = float(A[10]) if len(A) > 10 else .1; tol = float(A[11]) if len(A) > 11 else 1e-5; t0 = time.time()
        with P.pool(nproc) as p: R = p.map(sample, [(L, r, h0, h1, dh, s, cs, dl, tol) for s in range(s0, s0+ns)], chunksize=1)
        D = {'L': L, 'r': r, 'cs': cs, 'dl': dl, 'H': R[0][0], 'M': np.array([x[1] for x in R])}
        for i in range(ns):
            for j in range(len(cs)): D[f's{i}c{j}'] = R[i][2][j].astype(np.float32)
        np.savez_compressed(out, **D); print(f'L={L} r={r}: {ns} samples, {time.time()-t0:.0f} s')
    elif sys.argv[1] == 'more':
        D = dict(np.load(A[0])); L, r, H, M, ns, old = int(D['L']), float(D['r']), D['H'], D['M'], len(D['M']), list(D['cs']); cs = [float(x) for x in A[3].split(',')]; t0 = time.time()
        with P.pool(int(A[1])) as p: R = p.map(slower, [(L, r, H[0], H[-1], int(A[2])+i, cs, float(D['dl']), 1e-5, M[i][-1]+.02) for i in range(ns)], chunksize=1)
        D['cs'] = np.array(old+cs)
        for i in range(ns):
            for j in range(len(cs)): D[f's{i}c{len(old)+j}'] = R[i][j].astype(np.float32)
        np.savez_compressed(A[0], **D); print(f'L={L} r={r}: {ns} samples, c={cs} added, {time.time()-t0:.0f} s')
    elif sys.argv[1] == 'stop':
        out, nproc, L, r, h0, hs, s0, ns = A[0], int(A[1]), int(A[2]), float(A[3]), float(A[4]), float(A[5]), int(A[6]), int(A[7]); cs = [float(x) for x in A[8].split(',')]; t0 = time.time()
        with P.pool(nproc) as p: X = p.map(stopped, [(L, r, h0, hs, s, cs, float(A[9]), .1) for s in range(s0, s0+ns)], chunksize=1)
        D = {'L': L, 'r': r, 'hs': hs, 'h0': h0, 'cs': cs, 'dl': .1, 'H': X[0][1], 'M': np.array([x[2] for x in X])}
        for q in range(len(cs)): D[f'pre{q}'] = np.array([x[0][q][0] for x in X]).astype(np.float32); D[f'post{q}'] = np.array([x[0][q][1] for x in X]).astype(np.float32)
        np.savez_compressed(out, **D); print(f'L={L} r={r}: {ns} samples, {time.time()-t0:.0f} s')
    elif sys.argv[1] == 'anastop':
        np.seterr(all='ignore')
        for f in A:
            z = np.load(f); H, M, hs, d, I = z['H'], z['M'], float(z['hs']), float(z['dl']), np.arange(len(z['M'])); B = [(m, H[j]) for m, j in (np.unique(x, return_index=True) for x in M)]; Fs = lambda X: np.array([np.interp(X[i, :, 1], *B[i], left=hs) for i in I])-X[:, :, 0]; jk = lambda G: np.std([G(np.delete(I, i)) for i in I])*(len(I)-1)**.5; jk2 = lambda G: np.std([G(np.delete(I, i)) for i in I], axis=0)*(len(I)-1)**.5; print(f'{os.path.basename(f)}: L={int(z["L"])} r={float(z["r"])}, {len(I)} samples, field held at h={hs}')
            for q, c in enumerate(z['cs']):
                a, b = z[f'pre{q}'].astype(float), z[f'post{q}'].astype(float); Fa, Fb = Fs(a), Fs(b); k = round(3/d); G = lambda w: Fa[w, -k:].mean()/a[w, -k:, 2].mean(); print(f'   c={c:.0e}, last 3 units before the stop: v={a[:, -k:, 2].mean():.2e}  m={a[:, -k:, 1].mean():+.3f}  F_s/v={G(I):.3f} ({jk(G):.3f})\n      time after the stop, v, m, F_s/v:')
                for t in (0, 1, 2, 3, 4, 6, 8, 10, 13, 16, 20, 25, 30, 40, 50):
                    j = slice(max(0, int(t/d)-3), int(t/d)+4); G = lambda w: Fb[w, j].mean()/b[w, j, 2].mean()
                    if j.stop <= b.shape[1] and b[:, j, 2].mean() > 1e-4: print(f'      {t:4d}  {b[:, j, 2].mean():.2e}  {b[:, j, 1].mean():+.4f}  {G(I):.3f} ({jk(G):.3f})')
                x = (np.arange(b.shape[1])+.5)*d; u = (x > 2) & (x < 14); T = lambda w: (lambda p: np.array([-1/p[0], 1-np.exp(p[1])/np.polyfit(np.arange(-40, 0)*d+d/2, a[w][:, -40:, 2].mean(0), 1)[1]]))(np.polyfit(x[u], np.log(b[w][:, u, 2].mean(0)), 1, w=np.sqrt(b[w][:, u, 2].mean(0)))); q = T(I), jk2(T); print(f'      exponential fit of v, 2 < time < 14: time constant {q[0][0]:.2f} ({q[1][0]:.2f}), share of v that is missing at once {q[0][1]:.2f} ({q[1][1]:.2f})')
    elif sys.argv[1] == 'parts':
        for f in A:
            z = load(f); cs = z['cs']; n = len(z['M']); I = np.arange(n); jk = lambda G: np.std([G(np.delete(I, k)) for k in I], axis=0)*(n-1)**.5; B = [(m, z['H'][j]) for m, j in (np.unique(M, return_index=True) for M in z['M'])]; print(f'{'+'.join(map(os.path.basename, f.split('+')))}: L={int(z["L"])} r={float(z["r"])}, {n} samples, c = '+', '.join(f'{c:.0e}' for c in cs))
            for a, b in [(x-.05, x+.05) for x in np.arange(-.6, .51, .1)]+[(-.2, .2)]:
                e = np.linspace(a, b, int(round((b-a)/.025))+1); x = np.linspace(a, b, 401); Fm = np.full((len(cs), n), np.nan); T = np.full((len(cs), n, len(e)-1), np.nan)
                for q, c in enumerate(cs):
                    for i, (m, h) in enumerate(B): o = z[f's{i}c{q}'].astype(float); w = np.minimum.accumulate(o[:, 1]); k = np.unique(w, return_index=True)[1]; hd = lambda y: np.interp(y, w[k], o[k, 0], left=np.nan, right=np.nan); Fm[q, i] = (np.interp(x, m, h, left=np.nan, right=np.nan)-hd(x)).mean(); T[q, i] = np.diff(hd(e))/c
                if not (np.isfinite(Fm).all() and np.isfinite(T).all()): print(f'   {a:+.2f} < m < {b:+.2f}:  not covered by all runs'); continue
                V = lambda w: (np.diff(e)/T[:, w].mean(1)).mean(1); D = lambda w: np.diff(Fm[:, w].mean(1))/np.diff(V(w)); G = lambda w: lam(Fm[:, w].mean(1), V(w)); q, s = G(I), jk(G); print(f'   {a:+.2f} < m < {b:+.2f}:  Lam {q[1]:.3f} ({s[1]:.3f})  c1 {q[2]:+.2f} ({s[2]:.2f})  F0 {q[0]:+.1e} ({s[0]:.0e});  differences '+' '.join(f'{x:.3f} ({y:.3f})' for x, y in zip(D(I), jk(D)))+';  v '+' '.join(f'{x:.1e}' for x in V(I)))
    elif sys.argv[1] == 'prof':
        for f in A[2:]:
            z = load(f); cs = z['cs']; n = len(z['M']); I = np.arange(n); B = [(m, z['H'][j]) for m, j in (np.unique(M, return_index=True) for M in z['M'])]; print(f'{'+'.join(map(os.path.basename, f.split('+')))}: L={int(z["L"])} r={float(z["r"])}, {n} samples; v and F_s/v for c = '+', '.join(f'{c:.0e}' for c in cs))
            for m0 in np.arange(float(A[0]), float(A[1])+1e-9, .025):
                x = np.linspace(m0-.0125, m0+.0125, 51); s = ''
                for k, c in enumerate(cs):
                    X, T = np.zeros(n), np.zeros(n)
                    for i, (m, h) in enumerate(B): o = z[f's{i}c{k}'].astype(float); w = np.minimum.accumulate(o[:, 1]); u = np.unique(w, return_index=True)[1]; hd = lambda y: np.interp(y, w[u], o[u, 0], left=np.nan, right=np.nan); X[i] = (np.interp(x, m, h, left=np.nan, right=np.nan)-hd(x)).mean(); T[i] = (hd(x[-1])-hd(x[0]))/c
                    G = lambda w: X[w].mean()*T[w].mean()/.025; s += f'   {.025/T.mean():.1e} {G(I):.3f} ({np.std([G(np.delete(I, q)) for q in I])*(n-1)**.5:.3f})' if np.isfinite(X).all() and np.isfinite(T).all() else '   -'
                print(f'   m = {m0:+.3f} {s}')
    elif sys.argv[1] == 'matchstop':
        z, y, W = load(A[0]), np.load(A[1]), float(A[2]); cs = z['cs']; n = len(y['M']); I = np.arange(n); B, Y = ([(m, q['H'][j]) for m, j in (np.unique(M, return_index=True) for M in q['M'][:n])] for q in (z, y)); hs = float(y['hs'])
        for q, c in enumerate(y['cs']):
            b = y[f'post{q}'].astype(float); mt = b[:, :, 1].mean(0); print(f'{os.path.basename(A[1])}, field held at h={hs} after falling at c={c:.0e}; the same {n} samples in {os.path.basename(A[0])}, interval m +- {W}\n      m        v        after the stop    constant rate     ratio           ratio to constant rate at v/4')
            for m0 in map(float, A[3].split(',')):
                if not mt[-4] < m0 < mt[3]: continue
                t = np.argmax(mt < m0); j = slice(t-3, t+4); ms = b[:, j, 1].mean(1); Fb = np.array([np.interp(ms[i], *Y[i], left=hs) for i in I])-hs; vb = b[:, j, 2].mean(1); Fm = np.full((len(cs), n), np.nan); T = Fm.copy()
                for i, (m, H) in enumerate(B):
                    x = np.linspace(ms[i]-W, ms[i]+W, 101)
                    for k in range(len(cs)): o = z[f's{i}c{k}'].astype(float); w = np.minimum.accumulate(o[:, 1]); u = np.unique(w, return_index=True)[1]; hd = lambda s: np.interp(s, w[u], o[u, 0], left=np.nan, right=np.nan); Fm[k, i] = (np.interp(x, m, H, left=np.nan, right=np.nan)-hd(x)).mean(); T[k, i] = (hd(x[-1])-hd(x[0]))/cs[k]
                ok = np.isfinite(Fm).all(1) & np.isfinite(T).all(1)
                def g(w): V = 2*W/T[ok][:, w].mean(1); v = vb[w].mean(); a = Fb[w].mean()/v; r, r4 = np.interp(np.log([v, v/4]), np.log(V[::-1]), (Fm[ok][:, w].mean(1)/V)[::-1], left=np.nan, right=np.nan); return np.array([a, r, a/r, a/r4])
                a, e = g(I), np.std([g(np.delete(I, k)) for k in I], axis=0)*(n-1)**.5; print(f'   {m0:+.3f}  {vb.mean():.2e}   {a[0]:.3f} ({e[0]:.3f})     {a[1]:.3f} ({e[1]:.3f})     {a[2]:.2f} ({e[2]:.2f})     {a[3]:.2f} ({e[3]:.2f})')
    elif sys.argv[1] == 'match':
        W = float(A[2]) if len(A) > 2 else .025; z = load(A[0]); y = np.load(A[1]); h = float(y['h']); n = len(z['M']); cs = z['cs']; I = np.arange(n); B = [(m, z['H'][j]) for m, j in (np.unique(M, return_index=True) for M in z['M'])]
        print(f'{os.path.basename(A[1])} (L={int(y["L"])}) and {os.path.basename(A[0])} (L={int(z["L"])}), r={float(y["r"])}, h={h}, interval m +- {W}\n      v         m       fixed h          constant rate')
        for q in np.argsort(-y['vb']):
            v, F = y['vb'][q], y['Fs'][:, q]
            if not 2e-4 < v < 2e-2 or not np.isfinite(F).all(): continue
            ms = [np.interp(h+F.mean(), H, m) for m, H in B]; Fm = np.full((len(cs), n), np.nan); T = Fm.copy()
            for i, (m, H) in enumerate(B):
                x = np.linspace(ms[i]-W, ms[i]+W, 101)
                for k in range(len(cs)): o = z[f's{i}c{k}'].astype(float); w = np.minimum.accumulate(o[:, 1]); u = np.unique(w, return_index=True)[1]; hd = lambda s: np.interp(s, w[u], o[u, 0], left=np.nan, right=np.nan); Fm[k, i] = (np.interp(x, m, H, left=np.nan, right=np.nan)-hd(x)).mean(); T[k, i] = (hd(x[-1])-hd(x[0]))/cs[k]
            ok = np.isfinite(Fm).all(1) & np.isfinite(T).all(1); g = lambda w: (lambda V: np.interp(np.log(v), np.log(V[::-1]), (Fm[ok][:, w].mean(1)/V)[::-1], left=np.nan, right=np.nan))(2*W/T[ok][:, w].mean(1)); a = g(I) if ok.sum() > 1 else np.nan
            print(f'   {v:.2e}  {np.mean(ms):+.3f}   {F.mean()/v:.3f} ({F.std(ddof=1)/v/len(F)**.5:.3f})'+(f'    {a:.3f} ({np.std([g(np.delete(I, s)) for s in I])*(n-1)**.5:.3f})' if np.isfinite(a) else '    -'))
    else:
        m1, m2, nb = float(A[0]), float(A[1]), int(A[2]); e = np.linspace(m1, m2, nb+1); x = np.linspace(m1, m2, 1601)
        for f in A[3:]:
            z = load(f); cs = z['cs']; n = len(z['M']); H = z['H']; Fm = np.full((len(cs), n), np.nan); T = np.full((len(cs), n, nb), np.nan); sl = []
            for i in range(n):
                m, j = np.unique(z['M'][i], return_index=True); h = H[j]; sl.append((np.interp(m2, m, h)-np.interp(m1, m, h))/(m2-m1))
                for q, c in enumerate(cs):
                    o = z[f's{i}c{q}'].astype(float); a = np.minimum.accumulate(o[:, 1]); k = np.unique(a, return_index=True)[1]; hd = lambda y: np.interp(y, a[k], o[k, 0], left=np.nan, right=np.nan); Fm[q, i] = (np.interp(x, m, h)-hd(x)).mean(); T[q, i] = np.diff(hd(e))/c
            print(f'{'+'.join(map(os.path.basename, f.split('+')))}: L={int(z["L"])} r={float(z["r"])} dl={float(z["dl"])}, {n} samples, window {m1} < m < {m2}, mean slope of the static branch {np.mean(sl):.4f}, h_s from {np.mean([np.interp(m2, *np.unique(z["M"][i], return_index=True)[:1], H[np.unique(z["M"][i], return_index=True)[1]]) for i in range(n)]):.4f}'); old = None
            S = np.isfinite(Fm).all(0) & np.isfinite(T).all((0, 2)); V = lambda w: np.array([((e[1:]-e[:-1])/T[q][w].mean(0)).mean() for q in range(len(cs))]); J = np.where(S)[0]; jk = lambda G: np.std([G(np.delete(J, k)) for k in range(len(J))], axis=0)*(len(J)-1)**.5
            for q, c in enumerate(cs):
                ok = np.isfinite(Fm[q]) & np.isfinite(T[q]).all(1); g = lambda w: (lambda v: (v, Fm[q][w].mean()/v))(((e[1:]-e[:-1])/T[q][w].mean(0)).mean()); I = np.where(ok)[0]
                if len(I) < 2: continue
                v, La = g(I); er = np.std([g(np.delete(I, k))[1] for k in range(len(I))])*(len(I)-1)**.5; print(f'   c={c:.0e}: v={v:.3e}  F_s={Fm[q][I].mean():.3e}  F_s/v={La:.4f} ({er:.4f})  F_s/v^2={La/v:.3g}   {len(I)} samples')
            G = lambda w: -np.diff(Fm[:, w].mean(1))/-np.diff(V(w)); print('   differences of successive rates, [F_s-F_s\']/(v-v\'):', '  '.join(f'{x:.4f} ({y:.4f})' for x, y in zip(G(J), jk(G))))
            if len(cs) > 3: G = lambda w: lam(Fm[:, w].mean(1), V(w)); a, b = G(J), jk(G); print(f'   fit F_s = F0 + Lam v + c1 v^2:  F0 = {a[0]:.1e} ({b[0]:.1e})   Lam = {a[1]:.4f} ({b[1]:.4f})   c1 = {a[2]:.2f} ({b[2]:.2f})')
