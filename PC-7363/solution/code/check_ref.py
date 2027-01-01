"""Independent plain numpy implementation of Algorithm 3 of arXiv:2109.13645 (no shared code with pd.c) vs the C kernel.
Compares q(t), log Z_i, log Z_ij after a few iterations from the planted start."""
import numpy as np, sys
from pdlib import Pop
def ref(f, alpha, U, T, seed):
    rng = np.random.default_rng(seed); p = len(f); F = np.array([[f[(b-a) % p] for b in range(p)] for a in range(p)])
    nu = np.zeros((U, p)); nu[:, 0] = 1; x = 2*np.pi*np.arange(p)/p; out = []
    for t in range(T):
        H = nu@F.T; new = np.empty_like(nu); lz = np.empty(U); le = np.empty(U)
        for i in range(U):
            d = rng.poisson(2*alpha); bs = rng.choice(p, d+1, p=f/p); js = rng.integers(0, U, d+1)
            idx = (np.arange(p)[None, :]-bs[:, None]) % p; h = H[js[:, None], idx]
            pr = np.exp(np.sum(np.log(np.maximum(h[:d], 1e-300)), axis=0)); Z = pr.sum()/p; new[i] = pr/pr.sum()
            lz[i] = np.log(Z); le[i] = np.log(np.dot(new[i], h[d]))
        nu = new; q = (nu@np.cos(x))**2+(nu@np.sin(x))**2
        out.append((q.mean(), q.std()/U**.5, (nu@np.cos(x)).mean(), lz.mean(), lz.std()/U**.5, le.mean(), le.std()/U**.5))
    return np.array(out)
which = int(sys.argv[1]); rng = np.random.default_rng(5)
if which == 0: f = np.zeros(40); f[2:39] = 1; al = 12.0        # small flat instance, d=2, q=20
elif which == 1:
    f = np.zeros(60); f[3:58] = 1; f[3] = f[57] = 3.0; f[10] = f[50] = 0.2; al = 20.0
else:
    f = np.zeros(48); f[4:45] = rng.random(41)+.3; f[4:45] = (f[4:45]+f[4:45][::-1])/2; al = 9.0
f = f*len(f)/f.sum(); R = ref(f, al, 6000, 6, 11)
P = Pop(f, U=1 << 16, seed=3); print("case", which)
for t in range(6):
    s = P.step(al); r = R[t]
    print(t+1, "q ref %.4f(%.4f) C %.4f | m ref %.4f C %.4f | logZi ref %.4f(%.4f) C %.4f | logZij ref %.5f(%.5f) C %.5f | dev/sig %.1f %.1f %.1f" % (r[0], r[1], s['q'], r[2], s['m'], r[3], r[4], s['lz'], r[5], r[6], s['le'], (s['q']-r[0])/r[1], (s['lz']-r[3])/r[4], (s['le']-r[5])/r[6]))
