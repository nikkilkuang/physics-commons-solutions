"""Check of the comparison statement at the end of Sec. 9(iv): (dg/dl)^2 = m(x,l) max(0,R) with c1 <= m <= c2 is enclosed by (U) with rescaled time,
g_U(l1 + sqrt(c2) (l-l1)) <= g(l) <= g_U(l1 + sqrt(c1) (l-l1)) at every site, and has the same final state.
m is drawn anew for every site and every unit of l; c1 = 0.5, c2 = 2.  Implicit Euler; a constant m = c is (U) with the time step sqrt(c) dl."""
import numpy as np
from numba import njit
@njit(cache=True)
def step(g, s, r, h, a, d, m, tol):
    """one implicit step: the largest solution x <= g of ((g-x)/d)^2 = m max(0, R(x)), Gauss-Seidel from above"""
    L = g.shape[0]; x = g.copy(); ia2 = 1/a**2
    while True:
        e = 0.0
        for c in range(2):
            for i in range(L):
                for j in range(L):
                    for k in range((i+j+c) & 1, L, 2):
                        nb = x[(i+1) % L, j, k]+x[i-1, j, k]+x[i, (j+1) % L, k]+x[i, j-1, k]+x[i, j, (k+1) % L]+x[i, j, k-1]; go = g[i, j, k]
                        R = (6*go-nb)*ia2+r*go+go**3-h-s[i, j, k]; y = 0.0
                        if R > 0:
                            K = 6*ia2+r+3*go*go; A = 1/(m[i, j, k]*d*d)-3*go; y = 2*R/(K+np.sqrt(K*K+4*A*R))
                            for _ in range(3): y -= (A*y*y+K*y-R+y**3)/(2*A*y+K+3*y*y)
                        e = max(e, abs(go-y-x[i, j, k])); x[i, j, k] = go-y
        if e < tol: return x
if __name__ == '__main__':
    L, a, l1, d, c1, c2 = 16, 1.0, 0.5, 0.02, 0.5, 2.0
    for r, h in ((0.0, -0.1), (-0.65, -0.05), (-0.65, -0.12)):
        for seed in (1, 2):
            rng = np.random.default_rng(seed); s = rng.standard_normal((L, L, L)); G = [np.full((L, L, L), 4/l1**2) for _ in range(3)]; worst = -9.0; T = []; l = l1
            for n in range(int(120/d)):
                if n % int(1/d) == 0: m = rng.uniform(c1, c2, (L, L, L))
                q = [step(G[0], s, r, h, a, d, np.full_like(m, c2), 1e-11), step(G[1], s, r, h, a, d, m, 1e-11), step(G[2], s, r, h, a, d, np.full_like(m, c1), 1e-11)]
                v = max(abs(x-y).max() for x, y in zip(q, G)); G = q; l += d; worst = max(worst, (G[0]-G[1]).max(), (G[1]-G[2]).max())
                if n % int(1/d) == 0 and n: T.append([x.mean() for x in G])
                if v < 1e-9: break
            T = np.array(T); k = min(5, len(T)-1)
            print(f"r={r:+.2f} h={h:+.2f} sample {seed}: largest violation over sites and times {worst:.1e};  <g> at l={l1+k+1:.1f}: {T[k, 0]:+.4f} <= {T[k, 1]:+.4f} <= {T[k, 2]:+.4f};  final states agree within {max(abs(G[0]-G[1]).max(), abs(G[1]-G[2]).max()):.1e} (<g> = {G[1].mean():+.4f}, l = {l:.0f})", flush=True)
