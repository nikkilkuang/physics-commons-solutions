"""Exact enumeration check (no sampling) of the two identities behind (I2), (G1), (G2) for a small clock model.
For ANY law P of messages that is Bayes-consistent (P = law of mu(.+s) with s~mu, mixture over mu), at fixed P and along symmetric df with sum df=0:
  (a) d/df E log Z_ij      = sum_a n df_a G_a[P,P]                    (one f-sampling term; the log's own f-dependence cancels)
  (b) d/df E_D log Z_i     = D sum_a n df_a G_a[F_{D-1}(P),P]         (order by order in the degree D; Poisson average gives 2 alpha E_D)
with G_a[P1,P2]=E log sum_{rs} nu1(r) f_{s-r+a} nu2(s)."""
import numpy as np, itertools
rng = np.random.default_rng(4); p = 6; n = 1/p
def sym(v): f = np.array([v[min(a, p-a)] for a in range(p)], float); return f*p/f.sum()
f0 = sym(np.r_[0.0, rng.random(p//2)+.2]); d1 = sym(np.r_[0.0, rng.random(p//2)+.2]); df = d1-f0            # f_0=0 (hard core), sum df=0
mus = [(0.6, rng.dirichlet(np.ones(p)*.5)), (0.4, rng.dirichlet(np.ones(p)*2))]
P = [(w*m[s], np.roll(m, -s)) for w, m in mus for s in range(p)]                # consistent law conditioned on planted value 0
conv = lambda f, nu: np.array([sum(f[(b-a) % p]*nu[b] for b in range(p)) for a in range(p)])
def L(f, D):                                                                  # E log Z_i at degree D
    Hs = [(w, conv(f, nu)) for w, nu in P]; el = [(w*n*f[b], np.roll(H, b)) for w, H in Hs for b in range(p) if f[b] > 0]; tot = 0
    for c in itertools.product(el, repeat=D):
        w = np.prod([x[0] for x in c]); Z = n*np.sum(np.prod([x[1] for x in c], axis=0)) if D else 1.0
        if w > 0: tot += w*np.log(Z)
    return tot
def F(f, D):                                                                  # law F_D(P) of the updated message
    Hs = [(w, conv(f, nu)) for w, nu in P]; el = [(w*n*f[b], np.roll(H, b)) for w, H in Hs for b in range(p) if f[b] > 0]; out = []
    for c in itertools.product(el, repeat=D):
        v = np.prod([x[1] for x in c], axis=0) if D else np.ones(p); out.append((np.prod([x[0] for x in c]), v/v.sum()))
    return out
def G(f, P1, P2):
    H2 = [(w, conv(f, nu)) for w, nu in P2]; A1 = np.array([nu for _, nu in P1]); w1 = np.array([w for w, _ in P1]); g = np.zeros(p)
    for w, H in H2:
        for a in range(p):                                                    # sum_c nu1(c) H(c-a)
            v = A1@np.roll(H, a); g[a] += np.sum(w1*w*np.log(np.maximum(v, 1e-300)))
    return g
E = lambda f: sum(w1*w2*n*f[b]*np.log(np.dot(nu1, np.roll(conv(f, nu2), b))) for w1, nu1 in P for w2, nu2 in P for b in range(p) if f[b] > 0)
h = 1e-5; al = f0 > 0; print("e=%.10f  sum n f G=%.10f" % (E(f0), np.sum(n*f0[al]*G(f0, P, P)[al])))
num = (E(f0+h*df)-E(f0-h*df))/(2*h); print("(a) numeric %.10f  formula %.10f" % (num, np.sum(n*df[al]*G(f0, P, P)[al])))
for D in (1, 2, 3):
    num = (L(f0+h*df, D)-L(f0-h*df, D))/(2*h); print("(b) D=%d numeric %.10f  formula %.10f" % (D, num, D*np.sum(n*df[al]*G(f0, F(f0, D-1), P)[al])))
