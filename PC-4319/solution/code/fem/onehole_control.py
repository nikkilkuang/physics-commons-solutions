"""Control for the linear estimate (Proposition 6.1): its constant with and without the parameter lambda, for ONE hole, where everything
reduces to ordinary differential equations. Numerical support only, no error bounds.
Background: exact Schwarzschild-de Sitter space, f = 1 - 2m/r - r^2 (Lambda = 3), between its two horizons. Tensors of type l = 1, even:
k_tautau = 2A f Y, k_rr = B Y/f, k_r. = I dY, k_S2 = r^2 J Y Omega; regular at the horizons iff A, C, I, J are smooth, where B = 2A + f C.
L k = D Ein(k) + 3k - (1/2) Lie_{div k} g. Printed: smallest singular value sigma of L from the norm (int r^(-2 nu) |k|^2 dr/r)^(1/2) to the norm
(int r^(4-2 nu) |L k|^2 dr/r)^(1/2), a weighted L^2 version of the norms of 2.4 with w replaced by r (comparable to w).
'without': all k. 'with': min over k orthogonal to Theta and over lambda of |L k - lambda Theta|, Theta = chi(r/(8m)) T, T the translation tensor.
Expected: 'with' stays away from 0; 'without' behaves like const*m^2, because a hole displaced by R feels a force of size R.  Usage: python3 onehole_control.py"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'kernel'))
import numpy as np, sympy as sp, scipy.linalg as sl
from scipy.interpolate import BSpline
from scipy.special import expit
from modes_lib import *
F = [sp.Function(n)(r) for n in 'ACIJ']; A, C, I, J = F; B = 2*A + f*C; Y = sp.cos(th); dY = sp.diff(Y, th); s2 = sp.sin(th)**2
h = sp.diag(2*A*f*Y, B*Y/f, r**2*J*Y, r**2*J*Y*s2); h[1, 2] = h[2, 1] = I*dY
D = cov2(h); div = [sum(gi[i, i]*D[i][i][j] for i in R4) for j in R4]; T = dEin_plus(h) - lie(div)/2
assert all(sp.simplify(T[i, j]) == 0 for i, j in ((0, 1), (0, 2), (0, 3), (1, 3), (2, 3))) and sp.simplify(T[3, 3]/s2 - T[2, 2]) == 0
comp = [sp.expand(sp.simplify(z.subs(Lam, 3))) for z in (T[0, 0]/(f*Y), T[1, 1]*f/Y, T[1, 2]/dY, T[2, 2]/(r**2*Y))]
co = [[[sp.lambdify((r, M), sp.simplify(e.coeff(sp.diff(u, r, k)) if k else e.subs({sp.diff(u, r, 2): 0}).subs({sp.diff(u, r): 0}).coeff(u)), 'numpy') for k in range(3)] for u in F] for e in comp]
def chi(t):                                            # smooth cut-off: 1 on [0,1], 0 on [2,oo)
    o = np.where(t <= 1, 1., 0.); i = (t > 1) & (t < 2); o[i] = expit(1/(t[i] - 1) - 1/(2 - t[i])); return o
def run(m, nu, per, fine, deg):
    ro = np.sort(np.roots([-1, 0, 1, -2*m]).real); rb, rc = ro[1], ro[2]; a, b = np.log(rb), np.log(rc); z1, z2 = np.log(8*m), np.log(16*m)
    seg = lambda p, q, n: list(np.linspace(p, q, max(2, int(np.ceil((q - p)*n)) + 1))[:-1])
    br = np.array(seg(a, z1, per) + seg(z1, z2, fine) + seg(z2, b, per) + [b]); kn = np.r_[[a]*deg, br, [b]*deg]; gx, gw = np.polynomial.legendre.leggauss(deg + 4)
    x = (br[:-1, None] + (gx + 1)/2*np.diff(br)[:, None]).ravel(); q = (gw/2*np.diff(br)[:, None]).ravel(); R = np.exp(x); nb = len(kn) - deg - 1
    S = BSpline(kn, np.eye(nb), deg); S0, Sx, Sxx = S(x), S.derivative(1)(x), S.derivative(2)(x); N = [S0, Sx/R[:, None], (Sxx - Sx)/R[:, None]**2]   # r-derivatives
    ff = (R - rb)*(rc - R)*(R + rb + rc)/R; cw = [np.ones_like(R), np.ones_like(R), 2*np.sqrt(ff)/R, np.sqrt(2)*np.ones_like(R)]                      # |k|^2 = 4A^2 + B^2 + 2 L f I^2/r^2 + 2 J^2, L = 2
    Z = np.zeros_like(S0); wk, wl = np.sqrt(q)*R**(-nu), np.sqrt(q)*R**(2 - nu)
    G = np.block([[2*S0, Z, Z, Z], [2*S0, ff[:, None]*S0, Z, Z], [Z, Z, S0, Z], [Z, Z, Z, S0]])      # values (2A, B, I, J) of the basis (A, C, I, J)
    W = np.concatenate([c*wk for c in cw]); K = np.vstack([(cw[i]*wl)[:, None]*np.hstack([sum(np.broadcast_to(np.asarray(co[i][j][k](R, m), float), R.shape)[:, None]*N[k] for k in range(3)) for j in range(4)]) for i in range(4)])
    BB = W[:, None]*G; sc = np.linalg.norm(BB, axis=0); Rq = np.linalg.qr(BB/sc, mode='r'); KK = sl.solve_triangular(Rq.T, (K/sc).T, lower=True).T
    s0 = np.linalg.svd(np.linalg.qr(KK, mode='r'), compute_uv=False)[-1]
    c = chi(R/(8*m)); th_ = [2*m/R**2*c, 2*m/R**2*c, 2*m/R*c, -2*m/R**2*c]                            # (2A, B, I, J) of T = Lie_{d phi} g, phi = (r - m) Y, Lemma 4.4
    Th = np.concatenate([cw[i]*wl*th_[i] for i in range(4)]); Th /= np.linalg.norm(Th); con = sum(((cw[i]**2*q*R**3*th_[i])[:, None]*G[i*len(R):(i + 1)*len(R)]).sum(0) for i in range(4))/sc
    con = sl.solve_triangular(Rq.T, con, lower=True); P = KK - np.outer(Th, Th @ KK); s1 = np.linalg.svd(np.linalg.qr(P, mode='r') @ sl.null_space(con[None, :]), compute_uv=False)[-1]
    return s0, s1, 4*nb
if __name__ == '__main__':
    ok = True
    for nu in (-0.5, -0.1):
        old = None
        for m in (1e-2, 1e-3, 1e-4, 1e-5):
            out = [run(m, nu, *p) for p in ((3, 12, 8), (5, 20, 9), (7, 32, 10))]; s0, s1, n = out[-1]
            print(f'nu={nu} m={m:.0e}  without lambda: ' + ' '.join(f'{o[0]:.3e} (dim {o[2]})' for o in out) + f'  /m^2 = {s0/m**2:.1f}   with lambda: ' + ' '.join(f'{o[1]:.4f}' for o in out), flush=True)
            ok &= s1 > 0.5 and abs(out[1][1] - s1) < 1e-3 and abs(out[1][0]/s0 - 1) < 0.1                             # bounded below; last two resolutions agree
            if old: ok &= abs(np.log10(old/s0) - 2) < 0.1                             # factor 10 in m gives a factor 100: exponent 2
            old = s0
    print('without lambda ~ m^2, with lambda bounded below:', 'OK' if ok else 'FAILED')
