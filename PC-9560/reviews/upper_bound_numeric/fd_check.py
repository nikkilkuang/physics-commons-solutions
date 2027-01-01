#!/usr/bin/env python3
"""Cross-check of the jet evaluation with a second code path that uses only VALUES of g~, K~:
 (1) constraints from 8th order central finite differences of g~, K~ in Cartesian coordinates,
     R from the Riemann tensor in the form 1/2(dd g)+Gamma Gamma;
 (2) boundary data on S_1 from the (N,X,g_AB) formula used in Step 3, in polar coordinates (s,theta,phi), derivatives by finite differences.
"""
import time
from run_test import *
t0 = time.time(); seed, ratio, delta, r = 1, 0.7, 0.2, 0.1
D = LocalData(seed, ratio); X = Exterior(D, delta); rng = np.random.default_rng(3)
W = np.array([4 / 5, -1 / 5, 4 / 105, -1 / 280]); W2 = np.array([8 / 5, -1 / 5, 8 / 315, -1 / 560]); W20 = -205 / 72

def values(pts, jet=False):
    s = np.linalg.norm(pts, axis=1); Q = X.linear(pts); g, K, _ = X.corrected(r, Q, pts / s[:, None], np.arange(len(pts)))
    return (tens(g), tens(K)) if not jet else (g, K)
P0 = rng.normal(size=(12, 3)); P0 *= (np.array([1.02, 1.07, 1.12, 1.18, 1.22, 1.3, 1.35, 1.4, 1.45, 1.49, 1.7, 3.0]) / np.linalg.norm(P0, axis=1))[:, None]
h = 2.5e-3; off = [(0, 0, 0)]
for i in R3:
    for m in range(1, 5):
        for sg in (1, -1): e = [0, 0, 0]; e[i] = sg * m; off.append(tuple(e))
for i in R3:
    for j in range(i + 1, 3):
        for m in range(1, 5):
            for m2 in range(1, 5):
                for sg in (1, -1):
                    for sg2 in (1, -1): e = [0, 0, 0]; e[i] = sg * m; e[j] = sg2 * m2; off.append(tuple(e))
ix = {o: k for k, o in enumerate(off)}
gv, Kv = values((P0[None] + h * np.array(off)[:, None, :]).reshape(-1, 3)); sh = (3, 3, len(off), len(P0)); gv = gv.reshape(sh); Kv = Kv.reshape(sh)
def e_(i, m, j=None, m2=0):
    e = [0, 0, 0]; e[i] += m
    if j is not None: e[j] += m2
    return ix[tuple(e)]
def d1(F, i): return sum(W[m - 1] * (F[:, :, e_(i, m)] - F[:, :, e_(i, -m)]) for m in range(1, 5)) / h
def d2(F, i, j):
    if i == j: return (W20 * F[:, :, 0] + sum(W2[m - 1] * (F[:, :, e_(i, m)] + F[:, :, e_(i, -m)]) for m in range(1, 5))) / h ** 2
    if i > j: i, j = j, i
    return sum(W[m - 1] * W[q - 1] * (F[:, :, e_(i, m, j, q)] - F[:, :, e_(i, -m, j, q)] - F[:, :, e_(i, m, j, -q)] + F[:, :, e_(i, -m, j, -q)]) for m in range(1, 5) for q in range(1, 5)) / h ** 2
g0 = np.moveaxis(gv[:, :, 0], -1, 0); K0 = np.moveaxis(Kv[:, :, 0], -1, 0); gi = np.linalg.inv(g0)
dg = np.moveaxis(np.array([d1(gv, k) for k in R3]), -1, 0); dK = np.moveaxis(np.array([d1(Kv, k) for k in R3]), -1, 0)          # [p,k,i,j]
ddg = np.moveaxis(np.array([[d2(gv, k, l) for l in R3] for k in R3]), -1, 0)                                                    # [p,k,l,i,j]
low = 0.5 * (np.einsum("pjik->pijk", dg) + np.einsum("pkij->pijk", dg) - np.einsum("pijk->pijk", dg))                            # Gamma_{i,jk}
Gam = np.einsum("pil,pljk->pijk", gi, low)
# R_{ijkl} = 1/2( d_j d_k g_il + d_i d_l g_jk - d_i d_k g_jl - d_j d_l g_ik ) + g^{mn}( Gamma_{m,jk}Gamma_{n,il} - Gamma_{m,jl}Gamma_{n,ik} )
Rm = 0.5 * (np.einsum("pjkil->pijkl", ddg) + np.einsum("piljk->pijkl", ddg) - np.einsum("pikjl->pijkl", ddg) - np.einsum("pjlik->pijkl", ddg)) \
   + np.einsum("pmn,pmjk,pnil->pijkl", gi, low, low) - np.einsum("pmn,pmjl,pnik->pijkl", gi, low, low)
R = np.einsum("pik,pjl,pijkl->p", gi, gi, Rm)
trK = np.einsum("pij,pij->p", gi, K0); K2 = np.einsum("pik,pjl,pij,pkl->p", gi, gi, K0, K0); muF = R + trK ** 2 - K2
cK = dK - np.einsum("plki,plj->pkij", Gam, K0) - np.einsum("plkj,pil->pkij", Gam, K0); JF = np.einsum("pjk,pkij->pi", gi, cK) - np.einsum("pjk,pijk->pi", gi, cK)
mu, J, _ = constraints(*values(P0, True)); s0 = np.linalg.norm(P0, axis=1); zd = cutoff(s0, X.da, X.db, 0)[0]
print("(1) constraints of (g~,K~) at 12 random points, r = %g: jets against finite differences" % r)
print("    s          16pi mu (jets)   16pi mu (FD)     diff      16 pi r^2 eta     |8pi J|_FD-jets")
for k in range(len(P0)): print("    %.3f  %15.9f  %15.9f  %8.1e  %13.6f     %8.1e" % (s0[k], mu[k], muF[k], mu[k] - muF[k], 16 * PI * r * r * (D.a * zd[k] + delta * s0[k] ** -3.5), np.max(np.abs(J[:, k] - JF[k]))))
print("    max relative difference: mu %.1e, J %.1e" % (np.max(np.abs(mu - muF)) / np.max(np.abs(mu)), np.max(np.abs(J.T - JF)) / np.max(np.abs(J))))

# (2) polar-coordinate boundary data
def polar(fun, s, th, ph):                   # components of (g,K) in the coordinates (s,th,ph) at many points
    n = np.array([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)]); a = np.array([np.cos(th) * np.cos(ph), np.cos(th) * np.sin(ph), -np.sin(th)]); b = np.array([-np.sin(th) * np.sin(ph), np.sin(th) * np.cos(ph), 0 * th])
    g, K = fun((s * n).T); E = np.array([n, s * a, s * b])
    return np.einsum("aip,ijp,bjp->abp", E, g, E), np.einsum("aip,ijp,bjp->abp", E, K, E)
def data_adm(fun, th, ph, h=2e-3):
    """gamma_AB, H = (2N)^-1 g^AB(d_s g_AB - (Lie_X g)_AB), tr K, K(nu,d_A), one-sided in s (only s>=1 is used)."""
    n = len(th); T, F, S = [th], [ph], [np.ones(n)]; c = np.array([-761 / 280, 8, -14, 56 / 3, -35 / 2, 56 / 5, -14 / 3, 8 / 7, -1 / 8])
    for m in range(1, 9): T.append(th); F.append(ph); S.append(np.ones(n) + m * h)
    for w in (0, 1):
        for m in range(1, 5):
            for sg in (1, -1): T.append(th + (w == 0) * sg * m * h); F.append(ph + (w == 1) * sg * m * h); S.append(np.ones(n))
    g, K = polar(fun, np.concatenate(S), np.concatenate(T), np.concatenate(F)); g = g.reshape(3, 3, -1, n); K = K.reshape(3, 3, -1, n)
    dsg = np.einsum("m,abmp->abp", c, g[:, :, :9]) / h; dA = []
    for w in (0, 1):
        o = 9 + 8 * w; dA.append(sum(W[m] * (g[:, :, o + 2 * m] - g[:, :, o + 2 * m + 1]) for m in range(4)) / h)
    g0, K0 = g[:, :, 0], K[:, :, 0]; gam = np.moveaxis(g0[1:, 1:], -1, 0); gi = np.linalg.inv(gam); Xl = g0[0, 1:]; Xu = np.einsum("pab,bp->ap", gi, Xl)
    N = np.sqrt(g0[0, 0] - np.sum(Xu * Xl, 0)); dg = np.array(dA)                               # dg[C,a,b,p]
    Lie = np.array([[dg[A][0, 1 + B] + dg[B][0, 1 + A] - sum(Xu[C] * (dg[A][1 + B, 1 + C] + dg[B][1 + A, 1 + C] - dg[C][1 + A, 1 + B]) for C in (0, 1)) for B in (0, 1)] for A in (0, 1)])
    H = np.einsum("pab,abp->p", gi, dsg[1:, 1:] - Lie) / (2 * N); p = np.einsum("pab,abp->p", gi, K0[1:, 1:]); om = (K0[0, 1:] - np.einsum("abp,bp->ap", K0[1:, 1:], Xu)) / N
    return g0[1:, 1:], H, p, om
th = np.arccos(rng.uniform(-0.9, 0.9, 25)); ph = rng.uniform(0, 2 * PI, 25)
def geod(pts):
    y = [Jet.var(pts[:, i].copy(), i, 1, 3) for i in R3]; g, K = D.rescaled(r, y); return tens(g), tens(K)
A, B = data_adm(geod, th, ph), data_adm(values, th, ph)
print("(2) four boundary data at 25 random points of S_1, polar (N,X,g_AB) formula + finite differences, r = %g:" % r)
print("    max |gamma~-gamma_r| %.1e, |H~-H_r| %.1e, |tr K~-P_r| %.1e, |omega~-omega_r| %.1e;  sizes |H_r-2| %.1e, |P_r| %.1e, |omega_r| %.1e" % (tuple(np.max(np.abs(A[k] - B[k])) for k in range(4)) + (np.max(np.abs(A[1] - 2)), np.max(np.abs(A[2])), np.max(np.abs(A[3])))))
print("time %.1f s" % (time.time() - t0))
