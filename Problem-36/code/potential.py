"""continuous relaxation of the coil problem (own code): surface current K = n x grad(Phi) on a torus around the plasma, Phi = G phi/(2 pi) + I theta/(2 pi) + sum Phi_mn sin(m theta - 2 n phi).
For fixed G (poloidal current = toroidal flux) the squared normal field on the plasma boundary + lam x squared current density is minimised over Phi_mn (and I).  Question: which ratio
I/G of net toroidal to net poloidal current is natural, i.e. which helical coils (p turns around the plasma, q around the machine axis have q/p = I/G)."""
import os
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_k] = '8'
import sys, json, importlib.util, numpy as np
spec = importlib.util.spec_from_file_location('chk', '/task/check.py'); chk = importlib.util.module_from_spec(spec); spec.loader.exec_module(chk); modes = chk.load_target()
XP, NP_, WP = chk.surface(modes, 24, 48, 0.0)


def torus(R0, a, b, d=0.0, h=0.0, nt=64, nf=128):
    """R = R0 + a cos t + d cos 2t + h cos(t - 2 f), Z = b sin t - h sin(t - 2 f)... on the full torus"""
    t = np.arange(nt) * 2 * np.pi / nt; f = (np.arange(nf) + 0.5) * 2 * np.pi / nf; t, f = np.meshgrid(t, f, indexing='ij'); t, f = t.ravel(), f.ravel(); al = t - 2 * f
    R = R0 + a * np.cos(t) + d * np.cos(2 * t) + h * np.cos(al); Rt = -a * np.sin(t) - 2 * d * np.sin(2 * t) - h * np.sin(al); Rf = 2 * h * np.sin(al); Z = b * np.sin(t) - h * np.sin(al); Zt = b * np.cos(t) - h * np.cos(al); Zf = 2 * h * np.cos(al); c, s = np.cos(f), np.sin(f)
    X = np.stack([R * c, R * s, Z], 1); Xt = np.stack([Rt * c, Rt * s, Zt], 1); Xf = np.stack([Rf * c - R * s, Rf * s + R * c, Zf], 1); return t, f, X, Xt, Xf, 4 * np.pi ** 2 / (nt * nf)


def system(S, M=8, N=6):
    """matrices of the normal field (rows: plasma points, weighted) and of the current density for the unknowns [G, I, Phi_mn]"""
    t, f, X, Xt, Xf, dA = S; mn = [(m, n) for m in range(M + 1) for n in range(-N, N + 1) if m > 0 or n > 0]; P = [np.full(len(t), 0.0), np.full(len(t), 1 / (2 * np.pi))]; Q = [np.full(len(t), 1 / (2 * np.pi)), np.full(len(t), 0.0)]
    for m, n in mn: a = m * t - 2 * n * f; P.append(m * np.cos(a)); Q.append(-2 * n * np.cos(a))
    P, Q = np.array(P), np.array(Q); J = np.linalg.norm(np.cross(Xt, Xf), axis=1); r = XP[:, None] - X[None]; r3 = (r ** 2).sum(-1) ** -1.5; g1 = (np.cross(Xf[None], r) * NP_[:, None]).sum(-1) * r3; g2 = (np.cross(Xt[None], r) * NP_[:, None]).sum(-1) * r3
    A = (g1 @ P.T - g2 @ Q.T) * dA * 1e-7; w = np.sqrt(WP / WP.sum()); A = A * w[:, None]
    # current density |K| = |Phi_t Xf - Phi_f Xt| / J
    K = np.stack([(P * Xf[:, k] - Q * Xt[:, k]) for k in range(3)], 2) / np.sqrt(J)[None, :, None]; C = np.einsum('iqk,jqk->ij', K, K) * dA; return A, C, mn, X


def solve(A, C, lam, ratio=None):
    """G = 1; I free or fixed; returns (rms of B.n relative to the field of G on the axis, rms K, ratio, x)"""
    n = A.shape[1]; sg = 1.0; fix = np.zeros(n); fix[0] = 1.0; free = list(range(2, n)) + ([1] if ratio is None else [])
    if ratio is not None: fix[1] = ratio
    H = A[:, free].T @ A[:, free] + lam * C[np.ix_(free, free)]; b = -(A[:, free].T @ (A @ fix) + lam * C[free] @ fix); x = fix.copy(); x[free] = np.linalg.solve(H, b); B0 = 2e-7 * 1.0; return np.sqrt(((A @ x) ** 2).sum()) / B0, np.sqrt(x @ C @ x), x[1], x


if __name__ == '__main__':
    print('surface | target K | best I/G and field error with I free | field error for I/G = -1, 0, 0.5, 1, 1.5, 2, 2.5, 3 at the same K')
    for R0, a, b, d, h in [(1.0, 0.5, 0.55, 0, 0), (1.0, 0.7, 0.75, 0, 0), (1.05, 0.85, 0.9, 0, 0), (1.2, 1.0, 1.1, 0, 0), (1.3, 1.1, 1.3, 0, 0), (1.1, 0.95, 1.2, 0, 0), (1.0, 0.7, 0.75, 0, 0.1), (1.2, 1.0, 1.1, 0.1, 0.1)]:
        S = torus(R0, a, b, d, h); dist = np.sqrt(((XP[::7, None] - S[2][None]) ** 2).sum(-1)).min(); A, C, mn, X = system(S); K0 = solve(A, C, 1e6, None)[1]
        for fk in (1.3, 1.6, 2.0, 2.6):
            def at(ratio):
                lo, hi = -40.0, 2.0
                for _ in range(40):
                    m = 0.5 * (lo + hi); lo, hi = (m, hi) if solve(A, C, 10 ** m * 1e-13, ratio)[1] > fk * K0 else (lo, m)
                return solve(A, C, 10 ** hi * 1e-13, ratio)
            e, K, r, x = at(None); print('R0 %.2f a %.2f b %.2f d %.1f h %.1f dist %.2f | K %.1f | I/G %.2f err %.2e |' % (R0, a, b, d, h, dist, fk, r, e), ' '.join('%.1e' % at(q)[0] for q in (-1, 0, 0.5, 1, 1.5, 2, 2.5, 3)), '| other sign', ' '.join('%.1e' % at(-q)[0] for q in (1, 2)), flush=True)
