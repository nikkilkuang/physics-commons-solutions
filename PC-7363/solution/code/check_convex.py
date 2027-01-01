"""Step (f) of the theorem: E g(nu) for a convex g is monotone in l under the unconditioned law R_l of the message, P_l(d nu) = p nu(0) R_l(d nu), but not under P_l itself.
Test (example of the reviewer, reviews/review_final_T.md, F7): 5-colouring, alpha = 5.5, g(nu) = max(nu(1)-.4, 0). usage: check_convex.py [U]"""
import sys, numpy as np
U = int(sys.argv[1]) if len(sys.argv) > 1 else 100000; p, alpha, rng = 5, 5.5, np.random.default_rng(1); f = np.ones(p); f[0] = 0; f /= f.mean(); nu = np.zeros((U, p)); nu[:, 0] = 1; idx = np.arange(p)
print(" l   E_P g        E_R g        E_P sum_a nu(a) g(nu shifted by a)  (equals E_P g if P(d nu) = p nu(0) R(d nu))")
for l in range(1, 13):
    D = rng.poisson(2*alpha, U); lw = np.zeros((U, p))
    for k in range(D.max()):
        m = np.nonzero(D > k)[0]; b = rng.integers(1, p, len(m)); v = nu[rng.integers(0, U, len(m))]          # b ~ n f: uniform on the 4 other colours
        H = (v.sum(1, keepdims=True)-v)*f[1]                                                                 # H(a) = sum_b f_{b-a} nu(b)
        lw[m] += np.log(np.maximum(np.take_along_axis(H, (idx[None, :]-b[:, None]) % p, 1), 1e-300))
    w = np.exp(lw-lw.max(1, keepdims=True)); nu = w/w.sum(1, keepdims=True); G = np.maximum(nu-.4, 0); g = G[:, 1]; R = G.mean(1); c = (nu*np.roll(G, -1, 1)).sum(1)
    # R is the mixture over the true value x of the laws P shifted by x, so E_R g = E_P (1/p) sum_a max(nu(a)-.4, 0)
    print("%2d   %.5f(%d)   %.5f(%d)   %.5f(%d)" % (l, g.mean(), round(g.std()/U**.5*1e5), R.mean(), round(R.std()/U**.5*1e5), c.mean(), round(c.std()/U**.5*1e5)), flush=True)
