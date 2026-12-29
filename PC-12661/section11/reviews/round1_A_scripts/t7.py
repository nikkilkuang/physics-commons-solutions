"""Network test of B1a, sharper form: at the point theta_* where rho_bar takes its maximum over r = R, max <= pi R sin^2(theta_*).
Exterior: DtN matrix as in t4.py. Interior: random graph Laplacians, weights over many orders of magnitude, random grounding (= parts of Gamma inside B_R).
Second discretization of the exterior, without the kernel used in the proof: finite differences in (log r, theta), solved mode by mode in the discrete sine basis."""
import numpy as np
rng = np.random.default_rng(5)
def D_kernel(N):
    th = (np.arange(N)+.5)*np.pi/N; P, Q = np.meshgrid(th, th, indexing='ij')
    with np.errstate(divide='ignore'): k = (1/(4*np.pi))*(1/np.sin((P-Q)/2)**2-1/np.sin((P+Q)/2)**2)
    np.fill_diagonal(k, 0); D = -k*np.pi/N; np.fill_diagonal(D, 0); np.fill_diagonal(D, -D.sum(1)+2/(np.pi*np.sin(th))); return th, D
def D_sine(N):
    th = np.arange(1, N)*np.pi/N; n = np.arange(1, N); S = np.sqrt(2/N)*np.sin(np.outer(th, n))     # exact exterior DtN: sin(n theta) -> n sin(n theta), projected on N-1 modes
    lam = 2*np.sin(n*np.pi/2/N)*N/np.pi                                                             # five-point scheme, h_s -> 0: monotone (M-matrix), lam -> n
    return th, S@np.diag(lam)@S.T
for name, mk in (('kernel', D_kernel), ('five-point/sine', D_sine)):
    for N in (30, 60, 120):
        th, D = mk(N); n = len(th); off = D-np.diag(np.diag(D)); s = 2*np.sin(th); worst = -9; top = 0; bad = 0
        for trial in range(4000):
            dens = 10**rng.uniform(-2, 0); W = np.triu(10**rng.uniform(-3, 4, (n, n))*(rng.random((n, n)) < dens), 1); W = W+W.T
            gr = 10**rng.uniform(-3, 3, n)*(rng.random(n) < 10**rng.uniform(-2.5, -.5))*(rng.random() < .5)
            g = np.linalg.solve(D+np.diag(W.sum(1)+gr)-W, s); i = g.argmax(); top = max(top, g[i]); q = g[i]/(np.pi*np.sin(th[i])**2); worst = max(worst, q); bad += g.min() < -1e-12
        print(f"{name:16s} N={N:4d}: off-diagonal entries of D <= 0: {bool(off.max() <= 1e-12)};  no interior: max/R = {np.linalg.solve(D, s).max():.4f};  4000 random interiors: largest max/R = {top:.4f}, largest max/(pi R sin^2 theta_*) = {worst:.4f}, negative values: {bad}")
