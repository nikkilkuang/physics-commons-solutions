"""Sec. 13: does the slow decorrelation of the random field (loops without frozen insertion, Sec. 2.5) move the singularity for mu1 < 0 ?
Quasi-static descending branch of  -lap g + r g + g^3 = h + s_x(g)  in d=3 (every site goes to the first state of rest below its present g; g only decreases.  For the walk this rule is a simplification of the two-time equation (2.20'')), where the field depends on the local g:
  frozen : s_x = xi_x                                                    variance 1                                      equation (U)
  static : s_x(g) = sqrt(1+4 tau g) xi_x                                 variance follows g, field otherwise frozen      row 6' of the table in Sec. 2.3
  walk   : Gaussian process in g with <s(g)s(g')> = 1+4 tau min(g,g')    the field makes a random walk while g decays    eq. (2.20')
The three have the same xi_x.  static and walk have the same field at g = g* = sqrt(-r/3), where a uniform region becomes unstable; frozen is the field of static at g = 0.  'walk' is calculated for a set of increments and for the set with opposite sign (average: walk).
The process is given on a grid in g with spacing dg and interpolated linearly.  Update of single sites from above: the state at h does not depend on the order of the updates nor on the steps in h.
Measured for every sample: h0, the value of h at which the plateau is lost (<g> of the branch passes 0; steps of 0.002), <g> just before and just after it (their difference: the jump J).
usage: walking_field.py out.npz nproc L r tau seed0 nsamp [dg]      stored output: walking_field.out
       walking_field.py - file1.npz file2.npz ..                    mean differences of h0 and J between the kinds of field, same samples"""
import os
for v in ('NUMBA_NUM_THREADS', 'OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ[v] = '1'
import sys, time, numpy as np
from numba import njit
GB, GT, DH = -2.2, 3.0, .002


@njit(fastmath=True, cache=True)
def relax(g, C, S0, S1, s, L, r, h, dg, tol, stop, queue, inq):
    """state of rest at h below the present g (arrays g, cell C and field S0, S1 at the ends of the cell are changed in place);  returns its mean, or at once a value < stop when the mean falls below stop"""
    n = L*L*L; L2 = L*L; head = 0; cnt = n; m = 0.
    for i in range(n): queue[i] = i; inq[i] = 1; m += g[i]
    while cnt:
        i = queue[head]; head = head+1 if head+1 < n else 0; cnt -= 1; inq[i] = 0
        z = i % L; w = i//L; y1 = w % L; x1 = i//L2; j0 = i+L2 if x1+1 < L else i-(L-1)*L2; j1 = i-L2 if x1 > 0 else i+(L-1)*L2; j2 = i+L if y1+1 < L else i-(L-1)*L; j3 = i-L if y1 > 0 else i+(L-1)*L; j4 = i+1 if z+1 < L else i-(L-1); j5 = i-1 if z > 0 else i+(L-1)
        b = h+g[j0]+g[j1]+g[j2]+g[j3]+g[j4]+g[j5]; q = g[i]; c = C[i]; s0 = S0[i]; s1 = S1[i]; lo = GB+c*dg; sl = (s1-s0)/dg
        if (6+r)*q+q*q*q-b-s0-sl*(q-lo) <= tol: continue
        q0 = q
        while True:
            if (6+r)*lo+lo*lo*lo-b-s0 <= 0 or c == 0:                                                 # first zero of the force is in this cell: Newton steps from its lower end (the force is almost linear), kept inside the cell
                p = lo
                for _ in range(3): p -= ((6+r)*p+p*p*p-b-s0-sl*(p-lo))/max((6+r)+3*p*p-sl, 1.)
                q = min(q, max(p, lo)); break
            q = lo; c -= 1; s1 = s0; s0 = s[i, c]; lo = GB+c*dg; sl = (s1-s0)/dg
        g[i] = q; C[i] = c; S0[i] = s0; S1[i] = s1; m += q-q0
        if m < stop*n: return m/n
        for j in (j0, j1, j2, j3, j4, j5):
            if inq[j] == 0:
                inq[j] = 1; t = head+cnt; queue[t if t < n else t-n] = j; cnt += 1
    return m/n


def paths(L, r, tau, seed, dg):
    """yields name, s[site, k] on the grid GB+k dg"""
    n = L**3; K = int(round((GT-GB)/dg))+1; gg = GB+dg*np.arange(K); V = 1+4*tau*gg; rng = np.random.default_rng(seed); xi = rng.standard_normal(n, dtype=np.float32); ks = int(round((np.sqrt(-r/3)-GB)/dg))
    yield 'frozen', np.repeat(xi[:, None], K, 1)
    if tau == 0: return
    yield 'static', xi[:, None]*np.sqrt(V).astype(np.float32)[None, :]
    z = rng.standard_normal((n, K), dtype=np.float32); w = np.empty((n, K), np.float32); w[:, ks] = 0                    # deviation from its mean, linear in z: s = sqrt(V(g*)) xi m(g) + w
    for q in range(ks+1, K): w[:, q] = w[:, q-1]+np.float32(np.sqrt(4*tau*dg))*z[:, q]
    for q in range(ks-1, -1, -1): w[:, q] = w[:, q+1]*np.float32(V[q]/V[q+1])+np.float32(np.sqrt(V[q]*(1-V[q]/V[q+1])))*z[:, q]
    m = np.where(np.arange(K) >= ks, 1., V/V[ks]).astype(np.float32)[None, :]*np.float32(np.sqrt(V[ks]))*xi[:, None]
    yield 'walk+', m+w
    yield 'walk-', m-w


def sample(a):
    L, r, tau, seed, dg = a; out = {}; n = L**3; queue = np.empty(n, np.int64); inq = np.zeros(n, np.uint8)
    for name, s in paths(L, r, tau, seed, dg):
        s = np.ascontiguousarray(s); K = s.shape[1]; S = [np.full(n, GT-1e-6), np.full(n, K-2, np.int32), s[:, K-2].copy(), s[:, K-1].copy()]; go = lambda h, stop: relax(*S, s, L, r, h, dg, 5e-5, stop, queue, inq); h = .01; m = go(h, -9.)
        while m > 0 and h > -.4: mo = m; h -= DH; m = go(h, 0.)
        out[name] = (h+DH/2, mo, go(h, -9.))
    return out


def analyse(files):
    print('h0: value of h at which the plateau is lost (mean over the samples); differences of h0 between the kinds of field for the same samples (error of the mean); J: jump of <g> there;  g-: <g> just before\n   L     r     tau     dg   samples | h0 frozen (sd of samples) | static-frozen       walk-static           (walk+ and walk- separately)             | J frozen      static       walk         | g- frozen static walk')
    se = lambda v: v.std(ddof=1)/np.sqrt(len(v))
    for f in files:
        d = np.load(f); A = {k: d[k] for k in ('frozen', 'static', 'walk+', 'walk-')}; wk = (A['walk+']+A['walk-'])/2; h = {k: v[:, 0] for k, v in A.items()}; q = [h['static']-h['frozen'], wk[:, 0]-h['static'], h['walk+']-h['static'], h['walk-']-h['static']]; J = [v[:, 1]-v[:, 2] for v in (A['frozen'], A['static'], wk)]
        print(f"  {int(d['L']):3d} {float(d['r']):+.3f} {float(d['tau']):6.3f} {float(d['dg']):6.3f}   {len(wk):4d}    | {h['frozen'].mean():+.4f} ({h['frozen'].std(ddof=1):.4f})          | "+f'{q[0].mean():+.5f}({se(q[0]):.5f})  {q[1].mean():+.5f}({se(q[1]):.5f})   {q[2].mean():+.5f}({se(q[2]):.5f}) {q[3].mean():+.5f}({se(q[3]):.5f}) | '+' '.join(f'{x.mean():.3f}({se(x):.3f})' for x in J)+' | '+' '.join(f'{v[:, 1].mean():.4f}' for v in (A['frozen'], A['static'], wk)))


if __name__ == '__main__':
    A = sys.argv
    if A[1] == '-': print('$ python3 walking_field.py', ' '.join(['-']+[os.path.basename(x) for x in A[2:]])); analyse(A[2:]); sys.exit()
    out, nproc, L, r, tau, s0, ns = A[1], int(A[2]), int(A[3]), float(A[4]), float(A[5]), int(A[6]), int(A[7]); dg = float(A[8]) if len(A) > 8 else .02
    import multiprocessing as mp
    sample((4, r, tau, 0, dg)); t0 = time.time(); res = []
    with mp.get_context('fork').Pool(nproc) as p:
        for o in p.imap(sample, [(L, r, tau, s, dg) for s in range(s0, s0+ns)], chunksize=1):
            res.append(o); np.savez(out, L=L, r=r, tau=tau, dg=dg, s0=s0, **{k: np.array([q[k] for q in res]) for k in o}); print(len(res), f'{time.time()-t0:.0f} s', flush=True)
    analyse([out])
