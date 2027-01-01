"""Upper bounds of the complexity from a finite number of iterations: B_l = B[D_l], D_l = T^l(delta), with the functional
   B[D] = alpha L(D,D) - E log Z_i[D] = log p - E H(T(D)) - 2 alpha I1(D) + alpha L(D,D),
   I1(D) = E n sum_r H(r) log H(r),  H = f*nu ;   L(D,D) = E n sum_r Z(r) log Z(r),  Z(r) = sum f(a-a'+r) nu(a) nu'(a')   (Nishimori averages, low variance).
B_l decreases with l to Sigma(alpha;f) (monotonicity theorem in solution.md).  numpy only.   usage: depth.py spec alpha U L seed [p]"""
import sys, numpy as np
def xlogx(z): return np.where(z > 0, z*np.log(np.maximum(z, 1e-300)), 0.0)
def iterate(nu, f, fk, alpha, rng):
    """one application of T; nu: (U,p) or None for the planted start"""
    p = len(f); ar = np.arange(p); U = nu.shape[0]; H = np.maximum(np.fft.irfft(np.fft.rfft(nu, axis=1)*fk, n=p, axis=1), 0.0); H[H < 1e-13] = 0
    HH = np.concatenate([H, H], axis=1).ravel(); D = np.sort(rng.poisson(2*alpha, U))[::-1]; new = np.ones((U, p)); step = rng.integers(1, U, U)
    base = rng.permutation(U); cdf = np.cumsum(f)/p
    for k in range(D[0]):
        n = np.searchsorted(-D, -k, side='left'); b = np.searchsorted(cdf, rng.random(n), side='right'); j = rng.integers(0, U, n)
        new[:n] *= HH[(j*2*p+p-b)[:, None]+ar]
        if k % 4 == 3: new[:n] /= new[:n].max(1)[:, None]
    new /= new.sum(1)[:, None]; return new, H
def bounds(f, alpha, U, L, seed):
    p = len(f); f = f/f.mean(); fk = np.fft.rfft(f).real; rng = np.random.default_rng(seed); nu = np.zeros((U, p)); nu[:, 0] = 1; out = []
    for l in range(L+1):
        new, H = iterate(nu, f, fk, alpha, rng); I1 = xlogx(H).mean(1); perm = rng.permutation(U)
        Fn = np.fft.rfft(nu, axis=1); Z = np.maximum(np.fft.irfft(Fn*np.conj(Fn[perm])*fk, n=p, axis=1), 0); LL = xlogx(Z).mean(1)
        h = -xlogx(new).sum(1); x = np.log(p)-h.mean()-2*alpha*I1.mean()+alpha*LL.mean()
        er = np.sqrt((h.var()+(alpha**2)*np.var(LL-I1-I1[perm]))/U); out.append((l, x, er, h.mean(), I1.mean(), LL.mean())); nu = new
    return out
if __name__ == "__main__":
    from qrun import weight
    spec, alpha, U, L, seed = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]); p = int(sys.argv[6]) if len(sys.argv) > 6 else 200
    f = weight(spec, p); D = float(np.mean(xlogx(f/f.mean()))); o = bounds(f, alpha, U, L, seed)
    print("%s alpha=%.2f p=%d D(f)=%.5f log p-alpha D=%.4f | " % (spec, alpha, p, D, np.log(p)-alpha*D)+"  ".join("B%d=%.4f(%.4f)" % r[:3] for r in o), flush=True)
