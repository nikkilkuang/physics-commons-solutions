"""Multi-precision check of the structural identities on Kerr in the harmonic chart.
 (I0) Ric(g)=0 and g^{cd}Gamma^a_{cd}=0 (the chart is harmonic)
 (I1) gauge sector: Upsilon_b[L_xi g] = g_{bc} box(xi^c)      (four decoupled scalar waves)
 (I2) constraint sector: 2 (div G)(d_(a C_b)) = box(C_b)      (four decoupled scalar waves)
 (I3) h_M=dg_ab/dM|_X, h_a=dg_ab/da|_X solve DRic=0 and Upsilon=0
 (I4) boosts/translations solve both
 (I5) self-adjointness: k^{ab}(G E[h])_ab - h^{ab}(G E[k])_ab = nabla_a W^a,
      W^a = -(1/2)(k^{bc} nabla^a hbar_bc - h^{bc} nabla^a kbar_bc) + kbar^{ab} H_b[h] - hbar^{ab} H_b[k],  H_b[h]=Gamma_{b cd}h^{cd}
 (I6) trace-reversed form: -2 G E[h] = box hbar_ab + 2 R_acbd hbar^cd + 2 Gamma^c_ab V_c - 2 d_(a H_b) + g_ab g^{cd} d_c H_d,  V_b = nabla^a hbar_ab
 (I7) conformal factors and dilations (Lemma 12): (G E[s g])_ab = Gamma^c_ab d_c s + (1/2) g_ab box(s) for every function s, and
      E[g - (1/2) L_D g] = 0 for D = X^a d_a (the components of D are harmonic functions)
usage: check_identities.py [nproc]      (one process per Kerr point)
Upsilon_b[h] := nabla^a hbar_ab - Gamma_{b cd}h^{cd};  reduced operator E[h]:=DRic[h]-d_(a Upsilon_b)[h]
"""

import sys, random
import mpmath as mp
import numpy as np
from jets import JetSpace, Jet
from kerr_harmonic import harmonic_metric, inverse4, christoffel

mp.mp.dps = 40
random.seed(5102)
S = JetSpace(4, 4)
R4 = range(4)


def mpf(x):
    return mp.mpf(x)


def obj(x):
    a = np.empty((), dtype=object)
    a[()] = mpf(x)
    return a


def geom(M, a, X0):
    G = harmonic_metric(
        S,
        [obj(x) for x in X0],
        mpf(M),
        mpf(a),
        logf=lambda v: obj(mp.log(v[()] if isinstance(v, np.ndarray) else v)),
        sqrtf=lambda v: obj(mp.sqrt(v[()] if isinstance(v, np.ndarray) else v)) if isinstance(v, np.ndarray) else mp.sqrt(v),
    )
    g = G["g"]
    gi = inverse4(S, g)
    Ga = christoffel(S, g, gi)
    return G, g, gi, Ga


zero = lambda: S.const(0, obj(0))


def cov1(w, Ga):  # nabla_a w_b
    return [[w[b].diff(a) - sum((Ga[c][a][b] * w[c] for c in R4), zero()) for b in R4] for a in R4]


def lie(g, xi, Ga):  # (L_xi g)_ab from xi^a
    xl = [sum((g[a][b] * xi[b] for b in R4), zero()) for a in R4]
    D = cov1(xl, Ga)
    return [[D[a][b] + D[b][a] for b in R4] for a in R4]


def dGamma(h, gi, Ga):  # delta Gamma^c_ab
    Dh = [
        [[h[a][b].diff(c) - sum((Ga[e][c][a] * h[e][b] + Ga[e][c][b] * h[a][e] for e in R4), zero()) for c in R4] for b in R4]
        for a in R4
    ]
    low = [[[(Dh[b][c][a] + Dh[a][c][b] - Dh[a][b][c]) / 2 for b in R4] for a in R4] for c in R4]
    return [[[sum((gi[c][d] * low[d][a][b] for d in R4), zero()) for b in R4] for a in R4] for c in R4]


def dRic(dG, Ga):
    # nabla_c dG^c_ab - nabla_a dG^c_cb
    tr = [sum((dG[c][c][b] for c in R4), zero()) for b in R4]
    out = [[None] * 4 for _ in R4]
    for a in R4:
        for b in R4:
            s = zero()
            for c in R4:
                s = s + dG[c][a][b].diff(c)
                for e in R4:
                    s = s + Ga[c][c][e] * dG[e][a][b] - Ga[e][c][a] * dG[c][e][b] - Ga[e][c][b] * dG[c][a][e]
            s = s - tr[b].diff(a) + sum((Ga[e][a][b] * tr[e] for e in R4), zero())
            out[a][b] = s
    return out


def ups(h, g, gi, Ga, dG):  # Upsilon_b = g_bc (g^{de}dGamma^c_de - h^{de}Gamma^c_de)
    hu = [[sum((gi[a][c] * gi[b][d] * h[c][d] for c in R4 for d in R4), zero()) for b in R4] for a in R4]
    Uu = [sum((gi[d][e] * dG[c][d][e] - hu[d][e] * Ga[c][d][e] for d in R4 for e in R4), zero()) for c in R4]
    return [sum((g[b][c] * Uu[c] for c in R4), zero()) for b in R4]


def box(f, gi, Ga):
    df = [f.diff(a) for a in R4]
    return sum((gi[a][b] * (df[b].diff(a) - sum((Ga[c][a][b] * df[c] for c in R4), zero())) for a in R4 for b in R4), zero())


def val(j, k=0):
    return j.c[k][()] if isinstance(j.c[k], np.ndarray) else j.c[k]


def mx(M):
    return max(abs(val(M[a][b])) for a in R4 for b in R4)


def rndpoly(X, X0, deg=4):
    f = zero()
    for al in S.alphas:
        t = S.const(1, obj(0))
        for i in R4:
            t = t * (X[i] - obj(X0[i])) ** al[i] if al[i] else t
        f = f + t * mpf(random.uniform(-1, 1))
    return f


POINTS = [
    ("1", "0", "3.1", "1.1", "0.4"),
    ("1", "0.6", "2.3", "0.9", "0.7"),
    ("1", "0.95", "1.35", "1.3", "2.1"),
    ("1.3", "-0.8", "7.5", "0.5", "-1.2"),
    ("1", "0.998", "1.07", "1.5", "0.3"),
]


def pairing(g, gi, Ga, X, X0):
    sym = lambda: (lambda P: [[P[min(i, j)][max(i, j)] for j in R4] for i in R4])([[rndpoly(X, X0, 3) for _ in R4] for _ in R4])
    up2 = lambda h: [[sum((gi[a][c] * gi[b][d] * h[c][d] for c in R4 for d in R4), zero()) for b in R4] for a in R4]
    tr = lambda h: sum((gi[a][b] * h[a][b] for a in R4 for b in R4), zero())
    bar = lambda h: (lambda t: [[h[a][b] - g[a][b] * t / 2 for b in R4] for a in R4])(tr(h))

    def GE(h):
        dG = dGamma(h, gi, Ga)
        R = dRic(dG, Ga)
        U = ups(h, g, gi, Ga, dG)
        return bar([[R[a][b] - (U[b].diff(a) + U[a].diff(b)) / 2 for b in R4] for a in R4])

    def D(h):
        return [
            [[h[a][b].diff(c) - sum((Ga[e][c][a] * h[e][b] + Ga[e][c][b] * h[a][e] for e in R4), zero()) for c in R4] for b in R4]
            for a in R4
        ]

    h, k = sym(), sym()
    hu, ku = up2(h), up2(k)
    hb, kb = bar(h), bar(k)
    hbu, kbu = up2(hb), up2(kb)
    Dh, Dk = D(hb), D(kb)
    H = lambda q: [sum((g[b][c] * Ga[c][d][e] * q[d][e] for c in R4 for d in R4 for e in R4), zero()) for b in R4]
    Hh, Hk = H(hu), H(ku)
    W = [
        sum((gi[a][e] * (hu[b][c] * Dk[b][c][e] - ku[b][c] * Dh[b][c][e]) / 2 for b in R4 for c in R4 for e in R4), zero())
        + sum((kbu[a][b] * Hh[b] - hbu[a][b] * Hk[b] for b in R4), zero())
        for a in R4
    ]
    div = sum((W[a].diff(a) for a in R4), zero()) + sum((Ga[a][a][b] * W[b] for a in R4 for b in R4), zero())
    A, B = GE(h), GE(k)
    L = sum((ku[a][b] * A[a][b] - hu[a][b] * B[a][b] for a in R4 for b in R4), zero())
    # I6: the terms of box hbar, Riemann, V and H separately
    V = [sum((gi[a][c] * Dh[b][a][c] for a in R4 for c in R4), zero()) for b in R4]
    dH = [[Hh[b].diff(a) for b in R4] for a in R4]
    trH = sum((gi[a][b] * dH[a][b] for a in R4 for b in R4), zero())

    def riem(e, c, b, d):  # R^e_{cbd}
        return (
            Ga[e][d][c].diff(b)
            - Ga[e][b][c].diff(d)
            + sum((Ga[e][b][f] * Ga[f][d][c] - Ga[e][d][f] * Ga[f][b][c] for f in R4), zero())
        )

    def bx(a, b):
        t = zero()
        for e in R4:
            for c in R4:
                y = Dh[a][b][c].diff(e)
                for f in R4:
                    y = y - Ga[f][e][a] * Dh[f][b][c] - Ga[f][e][b] * Dh[a][f][c] - Ga[f][e][c] * Dh[a][b][f]
                t = t + gi[e][c] * y
        return t

    err = size = 0
    for a, b in ((0, 0), (0, 1), (1, 2), (3, 3), (1, 3)):
        rm = sum((g[a][e] * riem(e, c, b, d) * hbu[c][d] for e in R4 for c in R4 for d in R4), zero())
        rhs = bx(a, b) + 2 * rm + 2 * sum((Ga[c][a][b] * V[c] for c in R4), zero()) - dH[a][b] - dH[b][a] + g[a][b] * trH
        err, size = max(err, abs(val(rhs + 2 * A[a][b]))), max(size, abs(val(A[a][b])))
    # I7
    sg = rndpoly(X, X0, 4)
    lhs = GE([[g[a][b] * sg for b in R4] for a in R4])
    bs = box(sg, gi, Ga)
    dil = lie(g, X, Ga)
    e7 = max(
        max(abs(val(lhs[a][b] - sum((Ga[c][a][b] * sg.diff(c) for c in R4), zero()) - g[a][b] * bs / 2)) for a in R4 for b in R4),
        mx(GE([[g[a][b] - dil[a][b] / 2 for b in R4] for a in R4])),
    )
    return abs(val(L - div)), abs(val(L)), err, size, e7, mx(lhs)


def check(q):
    M, a, r, th, ph = map(mpf, q)
    random.seed(5102 + POINTS.index(q))
    R = r - M
    c, s = mp.cos(th), mp.sin(th)
    X0 = [mpf("0.37"), s * (R * mp.cos(ph) - a * mp.sin(ph)), s * (R * mp.sin(ph) + a * mp.cos(ph)), R * c]
    G, g, gi, Ga = geom(M, a, X0)
    X = G["X"]
    err_r = abs(val(G["r"]) - r)
    # I0
    dGa = [[[[Ga[c_][a_][b_].diff(d_) for d_ in R4] for b_ in R4] for a_ in R4] for c_ in R4]
    ric = max(
        abs(
            sum(val(dGa[e][a_][b_][e]) - val(dGa[e][e][b_][a_]) for e in R4)
            + sum(val(Ga[e][e][f]) * val(Ga[f][a_][b_]) - val(Ga[e][a_][f]) * val(Ga[f][e][b_]) for e in R4 for f in R4)
        )
        for a_ in R4
        for b_ in R4
    )
    harm = max(abs(val(sum((gi[d][e] * Ga[c_][d][e] for d in R4 for e in R4), zero()))) for c_ in R4)
    # I1
    xi = [rndpoly(X, X0) for _ in R4]
    h = lie(g, xi, Ga)
    dG = dGamma(h, gi, Ga)
    U = ups(h, g, gi, Ga, dG)
    bx = [box(xi[c_], gi, Ga) for c_ in R4]
    I1 = max(abs(val(U[b] - sum((g[b][c_] * bx[c_] for c_ in R4), zero()))) for b in R4)
    I1s = max(abs(val(U[b])) for b in R4)
    I1r = mx(dRic(dG, Ga))
    # I2
    C = [rndpoly(X, X0) for _ in R4]
    P = [[(C[b].diff(a_) + C[a_].diff(b)) / 2 for b in R4] for a_ in R4]
    tr = sum((gi[a_][b] * P[a_][b] for a_ in R4 for b in R4), zero())
    Q = [[P[a_][b] - g[a_][b] * tr / 2 for b in R4] for a_ in R4]
    div = []
    for b in R4:
        t = zero()
        for a_ in R4:
            for c_ in R4:
                t = t + gi[a_][c_] * (
                    Q[a_][b].diff(c_) - sum((Ga[e][c_][a_] * Q[e][b] + Ga[e][c_][b] * Q[a_][e] for e in R4), zero())
                )
        div.append(t * 2)
    I2 = max(abs(val(div[b] - box(C[b], gi, Ga))) for b in R4)
    I2s = max(abs(val(div[b])) for b in R4)
    # I3: parameter derivatives at fixed X by 8th-order central differences in 40-digit arithmetic (error ~1e-28)
    w = [mpf(4) / 5, -mpf(1) / 5, mpf(4) / 105, -mpf(1) / 280]
    e = (M - abs(a)) * mpf("1e-4")
    I3 = []
    for which in (0, 1):
        dd = None
        for k, wk in enumerate(w, 1):
            gp = harm_g = geom(M + (k * e if which == 0 else 0), a + (k * e if which == 1 else 0), X0)[1]
            gm = geom(M - (k * e if which == 0 else 0), a - (k * e if which == 1 else 0), X0)[1]
            D = [[(gp[i][j] - gm[i][j]) * (wk / e) for j in R4] for i in R4]
            dd = D if dd is None else [[dd[i][j] + D[i][j] for j in R4] for i in R4]
        dG = dGamma(dd, gi, Ga)
        U = ups(dd, g, gi, Ga, dG)
        I3 += [mx(dRic(dG, Ga)), max(abs(val(U[b])) for b in R4), mx(dd)]
    # I4 boosts: xi^T = X^i , xi^i = T (index-lowered with eta: Killing field of eta), plus translations
    I4 = []
    for i in (1, 2, 3):
        xi = [zero() for _ in R4]
        xi[0] = X[i]
        xi[i] = X[0]
        h = lie(g, xi, Ga)
        dG = dGamma(h, gi, Ga)
        U = ups(h, g, gi, Ga, dG)
        I4 += [mx(dRic(dG, Ga)), max(abs(val(U[b])) for b in R4)]
    I5 = pairing(g, gi, Ga, X, X0)
    f = lambda x: mp.nstr(x, 3)
    return f"M={M} a={a} r={r}: r-err {f(err_r)} | I0 Ric {f(ric)} harm {f(harm)} | I1 {f(I1)} (size {f(I1s)}), DRic(L_xi g) {f(I1r)} | I2 {f(I2)} (size {f(I2s)}) | I3 M: {f(I3[0])},{f(I3[1])} (|h| {f(I3[2])}) a: {f(I3[3])},{f(I3[4])} (|h| {f(I3[5])}) | I4 max {f(max(I4))} | I5 {f(I5[0])} (size {f(I5[1])}) | I6 {f(I5[2])} (size {f(I5[3])}) | I7 {f(I5[4])} (size {f(I5[5])})"


if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor

    with ProcessPoolExecutor(int(sys.argv[1]) if len(sys.argv) > 1 else 5) as ex:
        for line in ex.map(check, POINTS):
            print(line, flush=True)
