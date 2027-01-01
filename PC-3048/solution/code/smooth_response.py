"""Is the critical ladder critical at the shifted singularity?   d = 3, static states of (U) on the descending branch.
The ladder in the presence of the static state G is chi = A^-1, A = -lap + r + 3 G^2: the response of G between two jumps.  Measured here:
  chi_s(q)  response of G to a source cos(q x) without jumps (conjugate gradients); chi_s(0) and the range xi_s from 1/chi_s(q) = 1/chi_s(0) (1 + xi_s^2 q^2)
  chi_tot   dm/dh of the whole branch, jumps included (finite difference between neighbouring fields, same samples)
  K(x)      = (chi^3)(x,x), the integral in Eq. (2.15) for this background: the coefficient of J changes locally by the factor 1 - 2 [T/(mu3 dsigma2)] K(x).
            K(x) for sites on a grid of spacing 16 at a time (random signs, sum over the cell of the site), mean of K from the same random vectors.
usage: smooth_response.py nproc L a r nsamp h1,h2,..(decreasing) out.npz        the maximal static state is reached by relaxation from above at each field"""
import os
for v in ('NUMBA_NUM_THREADS', 'OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ[v] = '1'
import sys, time; import numpy as np, scipy.fft as sf, lattice_sor as F, lattice_fast as P, branch_sor as B
def cg(V, b, a, m2=0.6, tol=1e-9, nmax=4000):
    """solve (-lap + V) x = b, periodic, preconditioner (-lap + m2)^-1; also returns the smallest Ritz value seen (sign check)"""
    L = b.shape[0]; k = 2*np.pi*np.arange(L)/L; c = (2-2*np.cos(k))/a**2; D = c[:, None, None]+c[None, :, None]+c[None, None, :L//2+1]; iP = 1/(D+m2)
    A = lambda x: (6*x-np.roll(x, 1, 0)-np.roll(x, -1, 0)-np.roll(x, 1, 1)-np.roll(x, -1, 1)-np.roll(x, 1, 2)-np.roll(x, -1, 2))/a**2+V*x
    pre = lambda r: sf.irfftn(sf.rfftn(r)*iP, s=b.shape); x = np.zeros_like(b); r = b.copy(); z = pre(r); p = z.copy(); rz = (r*z).sum(); nb = np.linalg.norm(b); ok = True
    for n in range(nmax):
        Ap = A(p); pAp = (p*Ap).sum(); ok &= pAp > 0; al = rz/pAp; x += al*p; r -= al*Ap
        if np.linalg.norm(r) < tol*nb: break
        z = pre(r); rn = (r*z).sum(); p = z+rn/rz*p; rz = rn
    return x, ok and n < nmax-1
def measure(g, r, a, rng, nprobe=2, sp=16):
    L = g.shape[0]; V = r+3*g.astype(np.float64)**2; x = np.arange(L)*a; one = np.ones((L, L, L)); out = []; good = True
    for n in range(4):
        q = 2*np.pi*n/(L*a); e = np.cos(q*x)[:, None, None]*one; w, ok = cg(V, e, a); good &= ok; out.append((w*e).mean()/(e*e).mean())
    K = []
    for _ in range(nprobe):
        o = rng.integers(0, sp, 3); z = np.zeros((L, L, L)); m = L//sp; z[o[0]::sp, o[1]::sp, o[2]::sp] = rng.choice([-1.0, 1.0], (m, m, m)); w, ok1 = cg(V, z, a); u, ok2 = cg(V, w, a); good &= ok1 and ok2
        c = np.roll(w*u, tuple(sp//2-o), (0, 1, 2)).reshape(m, sp, m, sp, m, sp).sum((1, 3, 5)); K.append(c.ravel()/a**3)       # cell centred at the probed site
    return np.array(out), np.concatenate(K), good
if __name__ == '__main__':
    A = sys.argv; nproc, L, a, r, ns = int(A[1]), int(A[2]), float(A[3]), float(A[4]), int(A[5]); hs = [float(v) for v in A[6].split(',')]; out = A[7]; B.settle(P.pack(np.ones((8, 8, 8), np.float32)), P.pack(np.zeros((8, 8, 8), np.float32)), 0.1, 1.0, 1.0)
    def one(sd):
        s = F.noise(L, a, sd); rng = np.random.default_rng(1000+sd); res = []; g = F.run(L, a, r, hs[0], sd, 6.0, tol=5e-4, s=s)[2]; d = 0.8/max(abs(r), 0.5)
        for h in hs:
            m = B.settle(g, s+np.float32(h), r, a, d, tol=1e-4, stop=1e-8)[0]; chi, K, ok = measure(P.unpack(g), r, a, rng); res.append((m, chi, K, ok))
        return res
    t0 = time.time()
    with P.pool(nproc) as p: R = p.map(one, range(ns), chunksize=1)
    M = np.array([[x[0] for x in y] for y in R]); C = np.array([[x[1] for x in y] for y in R]); K = np.array([[x[2] for x in y] for y in R]); ok = np.array([[x[3] for x in y] for y in R])
    np.savez(out, L=L, a=a, r=r, hs=hs, M=M, C=C, K=K.astype(np.float32), ok=ok); q = 2*np.pi/(L*a)
    print(f"L={L} a={a} r={r}: {ns} samples, {K.shape[2]} probed sites per sample and field; solver flags all good: {ok.all()}  [{time.time()-t0:.0f}s]\n   h        m        jumped  chi_s(0)      xi_s    K: median  mean     90%    99%    P(0.18K>0.1)  P(0.18K>1)")
    for j, h in enumerate(hs):
        up = M[:, j] > 0 if r < 0 else M[:, j] > -9; c = C[up, j]; k = K[up, j].ravel(); e = c[:, 0].std()/max(1, up.sum()-1)**.5; c0 = c.mean(0); xi = np.sqrt(max(0, (c0[0]/c0[1]-1)/q**2))
        print(f"{h:+.4f}  {M[up, j].mean():+.4f}   {(~up).sum():2d}   {c0[0]:7.3f}({e:.3f})  {xi:5.2f}   {np.median(k):7.4f}  {k.mean():8.4f}  {np.quantile(k, .9):6.3f} {np.quantile(k, .99):7.3f}   {(0.18*k > .1).mean():.4f}       {(0.18*k > 1).mean():.4f}", flush=True)
    dm = [(M[:, j]-M[:, j+1])[(M[:, j+1] > 0) | (r >= 0)].mean()/(hs[j]-hs[j+1]) for j in range(len(hs)-1)]; print("chi_tot between neighbouring fields (samples without system-wide jump):", ' '.join(f"{0.5*(hs[j]+hs[j+1]):+.4f}: {v:.2f}" for j, v in enumerate(dm)))
