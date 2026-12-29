"""Independent test of B1a, (B2.2), Lemma B.4 for an ARBITRARY passive interior.
Any orbit surface inside r=R (any genus, any circles of the axis, any sigma, any measurable structure) acts on the end only through its
Dirichlet-to-Neumann form on r=R, which is a Markovian (Beurling-Deny) form: off-diagonal entries <= 0, row sums >= 0.  So replace B_R
by a random network of resistors between the nodes of r=R and to earth (Gamma), and solve the end exactly by the sine series.
Not the authors' code; R=1.  Checks:
  (1) m = max rho_bar on r=R  <= pi
  (2) |dZ^e/dZ-1| (|Z|^2-1) <= 4 for |Z| = 1.05...5
  (3) |zbar^e| <= 2+2 log 3 on r=2
  (4) flux into the earth <= 8.4
"""
import numpy as np, sys
n = 160; th = np.arange(1, n)*np.pi/n; h = np.pi/n; k = np.arange(1, n)
S = np.sin(np.outer(k, k)*np.pi/n); Lam = (2/n)*(S*k[None, :])@S          # DtN of the exterior: sum k a_k sin(k th)
def solve(L):
    g = np.linalg.solve(h*Lam+L, 2*np.sin(th)*h); return g
def quantities(g, leak):
    a = 2/n*S@(g-np.sin(th)); gam = a*(np.sin(k*np.pi/2)-1j*np.cos(k*np.pi/2)); ph = np.linspace(-np.pi, np.pi, 721)
    v2 = 0
    for t in (1.05, 1.1, 1.3, 1.6, 2., 2.3, 3., 5.):
        W = t*np.exp(1j*ph); d = -(k*gam*W[:, None]**(-k-1.0)).sum(1); v2 = max(v2, (abs(d)*(t*t-1)).max())
    W = 2*np.exp(1j*ph); z = (W+(gam*W[:, None]**(-k*1.0)).sum(1)).imag
    return g.max(), v2, abs(z).max(), (leak*g).sum()
def rnd(rng):
    kind = rng.integers(0, 6); C = np.zeros((n-1, n-1)); leak = np.zeros(n-1)
    m = rng.integers(1, 60)
    if kind in (0, 1):                                   # a few strong links between far nodes
        for _ in range(m):
            i, j = rng.integers(0, n-1, 2); C[i, j] += 10**rng.uniform(-3, 4)
    if kind == 2:                                        # blocks short-circuited
        for _ in range(rng.integers(1, 5)):
            i, w = rng.integers(0, n-1), rng.integers(2, 80); s = np.arange(i, min(i+w, n-1)); C[np.ix_(s, s)] += 10**rng.uniform(-3, 4)
    if kind == 3:                                        # everything connected, except near the two ends
        w = rng.integers(1, 40); s = np.arange(w, n-1-rng.integers(1, 40)); C[np.ix_(s, s)] += 10**rng.uniform(-4, 4)
    if kind == 4:                                        # nearest neighbour ring conductor with random gaps
        c = 10**rng.uniform(-3, 5)*(rng.random(n-2) < .9); C[np.arange(n-2), np.arange(1, n-1)] += c
    if kind == 5:                                        # mirror links (handle)
        s = np.arange(0, (n-1)//2); C[s, n-2-s] += 10**rng.uniform(-3, 5)
    if rng.random() < .5:
        for _ in range(rng.integers(0, 6)): leak[rng.integers(0, n-1)] += 10**rng.uniform(-3, 4)
    C = C+C.T; np.fill_diagonal(C, 0); return np.diag(C.sum(1)+leak)-C, leak
rng = np.random.default_rng(int(sys.argv[1])); best = np.zeros(4); N = int(sys.argv[2])
for _ in range(N):
    L, leak = rnd(rng); best = np.maximum(best, quantities(solve(L), leak))
print("random networks:", N, " max of  m, (B2.2) quantity, |zbar^e| on r=2, leak flux :", best.round(4), "  bounds:", np.round([np.pi, 4, 2+2*np.log(3), 8.4], 4))
