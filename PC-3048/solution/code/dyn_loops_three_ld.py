"""App. A.5: three loops in extended precision (80-bit numbers).  In double precision terms of order 1e15 cancel in F3 for N >= 5 and large y (N=8, y=32: -11.556 instead of -11.394).
 linear systems by LU in double precision + iterative refinement with residuals in extended precision; tensor algebra of dyn_loops_two/three unchanged.
The result must not depend on the shift c (B.1); a c that centres the overlaps around 0 reduces the cancellation.
usage: python3 dyn_loops_three_ld.py N y1,y2,.. [shift c added to all overlaps]      stored output: dyn_loops_three_ld.out  (N=5: 30 s, N=6: 80 s, N=8: 7 min per value, one thread)"""
import sys, time, numpy as np, scipy.linalg as sl
import dyn_loops_three as T3
from dyn_loops_two import full, lattice
LD = np.longdouble; VERB = False


def rsolve(A, R):
    lu = sl.lu_factor(A.astype(np.float64)); x = sl.lu_solve(lu, R.astype(np.float64)).astype(LD); s = float(abs(x).max())
    last = np.inf
    for k in range(60):
        e = R-A.dot(x); d = sl.lu_solve(lu, (e*LD(2)**60).astype(np.float64)).astype(LD)/LD(2)**60; m = float(abs(d).max())/s
        if m >= last*.7 and k > 3 or m == 0: break
        x = x+d; last = m
    if VERB: print('      size', A.shape, 'steps', k, 'last correction', last, 'cond', np.linalg.cond(A.astype(np.float64)))
    return x, last


def propagator_ld(f, r, mu, x0, p):
    """dyn_loops_two.propagator for one site, source T"""
    M = len(r); f = f.astype(LD); r = r.astype(LD); mu = mu.astype(LD); p = LD(p); src = (LD(-4), LD(1), LD(1)); C = src[2]/(x0-2*f+r[:, None]+r[None, :]); B = np.empty((M, M, M), LD); er = 0.
    for c in range(M):
        K = np.diag(x0+r+r[c]-2*f[:, c])-(f+p)*mu[None, :]; K[:, c] += 2*f[:, c]+2*p; R = src[1]+C[c][None, :]*(f+p); B[c], e = rsolve(K, R); er = max(er, e)
    a, b = np.triu_indices(M); Kn = len(a); I = np.arange(Kn); pos = np.empty((M, M), int); pos[a, b] = I; pos[b, a] = I; rs = np.zeros((M, Kn), LD)
    for z in range(M): np.add.at(rs, (np.arange(M), pos[np.arange(M), z]), mu[z])
    rs[np.arange(M), pos[np.arange(M), np.arange(M)]] -= 1; L = -p*(rs[a]+rs[b]-2*(mu.dot(rs))[None, :]); fm = f*mu[None, :]
    for z in range(M): np.add.at(L, (I, pos[z, b]), -fm[a, z]); np.add.at(L, (I, pos[a, z]), -fm[b, z])
    L[I, I] += r[a]+r[b]-2*f[a, b]; np.add.at(L, (I, pos[a, a]), f[a, b]); np.add.at(L, (I, pos[b, b]), f[a, b]); L[I, I] += x0
    u = B[a, :, b].T; v = B[b, :, a].T; w = u+v
    R = src[0]+f[a][:, a]*u[b]+f[b][:, a]*u[a]+f[a][:, b]*v[b]+f[b][:, b]*v[a]+p*(w[a]+w[b]-2*(mu.dot(w))[None, :]); F, e = rsolve(L, R); return F[None, :, None], B[None, None], C[None, None], pos, max(er, e)


def run(N, y, c=0.):
    H = np.concatenate([[LD(0)], np.cumsum(1/np.arange(1, N+3, dtype=LD))]); g = lambda k: -H[k-1]                    # g(k) = -H_(k-1), k >= 1
    tab = np.concatenate([[LD(0)], [g(k) for k in range(1, N+3)]]); M, w, phi, r, _ = lattice(N, lambda x: tab.astype(float)[np.rint(np.asarray(x, float)).astype(int)])
    near = lambda z: tab[np.abs(np.asarray(z, LD)[..., None]-tab[None, :]).argmin(-1)]; phi = near(phi); r = near(r)              # the same numbers in extended precision
    k = LD(c); phi = phi+k; r = r+k; y = LD(y); q = propagator_ld(y*phi, y*r, w, LD(1), 3*y); G = full(*q[:4], M)[0]
    F1 = T3.one_loop(q[0][:, :, :, q[3][np.arange(M), 0]], *q[1:4], w, M-2)[0]; F2, p = T3.loops23(G, w.astype(LD), M-2); return F1, F2, p, q[4]


if __name__ == '__main__':
    N = int(sys.argv[1]); c = float(sys.argv[3]) if len(sys.argv) > 3 else 0.
    for y in [float(v) for v in sys.argv[2].split(',')]: t0 = time.time(); F1, F2, p, e = run(N, y, c); print(f'N={N} y={y} shift {c:+.1f}: F1/y={float(F1)/y:.9f} F2={F2:.7f} F3={sum(p):.7f} = '+' '.join(f'{x:.6f}' for x in p)+f'   refinement {e:.0e}  {time.time()-t0:.0f} s', flush=True)
