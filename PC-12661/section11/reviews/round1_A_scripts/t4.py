"""B1a: how large can max rho_bar/R be for ANY passive interior (network limit of surfaces with handles, axis circles and rough coefficients)?
Exterior of r=R (half plane) = DtN matrix D (Dirichlet on the axis), source 2 R sin(theta). Interior = arbitrary graph Laplacian with weights >= 0 and killing >= 0.
Projected ascent of g_p in the weights. The proved bound is pi*sin^2(theta_p)."""
import numpy as np
from scipy.optimize import minimize
N = 40; th = (np.arange(N)+.5)*np.pi/N; h = np.pi/N
# discrete exterior DtN as an M-matrix from the exact kernel: |D|g(p) = int k(p,q)(g_p-g_q)dq + kappa g_p
P, Q = np.meshgrid(th, th, indexing='ij')
with np.errstate(divide='ignore'):
    k = (1/(4*np.pi))*(1/np.sin((P-Q)/2)**2-1/np.sin((P+Q)/2)**2)
np.fill_diagonal(k, 0)
D = -k*h; np.fill_diagonal(D, 0); np.fill_diagonal(D, -D.sum(1)+2/(np.pi*np.sin(th)))
s = 2*np.sin(th); g0 = np.linalg.solve(D, s); print("no interior: max g/R =", g0.max(), "(exact 2)")
iu = np.triu_indices(N, 1)
def sol(w, p):
    L = np.zeros((N, N)); L[iu] = -w; L = L+L.T; L[np.diag_indices(N)] = -L.sum(1)
    A = D+L; g = np.linalg.solve(A, s); G = np.linalg.solve(A, np.eye(N)[p]); return g, G
best = 0
rng = np.random.default_rng(0)
for p in range(0, N//2, 2):
    for trial in range(3):
        f = lambda x: (lambda g, G: (-g[p], (G[iu[0]]-G[iu[1]])*(g[iu[0]]-g[iu[1]])*2*x))(*sol(x**2, p))
        x0 = rng.uniform(0, .6, len(iu[0]))*(rng.random(len(iu[0])) < .3)
        r = minimize(f, x0, jac=True, method='L-BFGS-B', bounds=[(0, 60)]*len(x0), options=dict(maxiter=400))
        g, _ = sol(r.x**2, p)
        if -r.fun > best: best = -r.fun; print(f"p at theta={np.degrees(th[p]):.1f}: g_p/R={-r.fun:.4f}, max g/R={g.max():.4f}, bound pi sin^2={np.pi*np.sin(th[p])**2:.4f}, active weights {(r.x>1e-3).sum()}", flush=True)
print("largest value found", best, " proved bound pi")
