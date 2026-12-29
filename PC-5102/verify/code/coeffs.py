"""Pointwise coefficients of the linearised field operators on Kerr, components in the harmonic chart.

V_b = nabla^c hbar_cb ,   H_b = Gamma_{b cd} h^{cd} ,   Gamma: Christoffel symbols of Kerr in the harmonic chart
   HCG : harmonic-chart gauge, Upsilon = V - H ;  E = DRic(h)_ab - d_(a Upsilon_b)       (partial derivatives in the chart)
                                                    = -1/2 box h_ab - R_acbd h^cd + d_(a H_b) - Gamma^c_ab V_c
   LG  : Lorenz gauge, Upsilon = V ;              E = DRic(h)_ab - nabla_(a V_b) = -1/2 box h_ab - R_acbd h^cd
   LGc : Lorenz gauge, Upsilon = V ;              E = DRic(h)_ab - d_(a V_b)     = -1/2 box h_ab - R_acbd h^cd - Gamma^c_ab V_c
         (same gauge as LG, but the constraints propagate as scalar waves: no Coulomb-type constraint mode)
One-form operators: LG  (box xi)_a ; HCG  box acting on each component xi^a (needs no table).
All tables refer to phit=0 and to the helicity basis dX^+-=dX+-idY; they are evaluated in long double
because the terms are O(M/r^2) small differences near infinity.
"""

import numpy as np
from jets import Jet, JetSpace
from kerr_harmonic import harmonic_metric, inverse4, christoffel

LD, CLD = np.longdouble, np.clongdouble
S2 = JetSpace(3, 3)  # order 3: the chart Jacobian costs one order, and d Gamma needs g to 2nd order
VARS = (None, 0, 1, 2)
COMP = [("T", "T"), ("T", "+"), ("T", "-"), ("T", "Z"), ("+", "+"), ("+", "-"), ("-", "-"), ("+", "Z"), ("-", "Z"), ("Z", "Z")]
SPIN = {"T": 0, "+": 1, "-": -1, "Z": 0}
IDX = {"T": 0, "+": 1, "-": 2, "Z": 3}
# vectors e_A = d/dX^A  (rows: A, columns: Cartesian a) and covectors e^A
EV = np.array([[1, 0, 0, 0], [0, 0.5, -0.5j, 0], [0, 0.5, 0.5j, 0], [0, 0, 0, 1]], dtype=CLD)
EC = np.array([[1, 0, 0, 0], [0, 1, 1j, 0], [0, 1, -1j, 0], [0, 0, 0, 1]], dtype=CLD)


def geometry(r, ct, M, a):
    """arrays at phit=0; returns g, gi, Gam^c_ab, dGam^c_ab,d and derivatives of (tau,x,theta,phit) w.r.t. X^a"""
    r = np.asarray(r, LD)
    ct = np.asarray(ct, LD)
    M = LD(M)
    a = LD(a)
    st = np.sqrt(1 - ct * ct)
    R = r - M
    X0 = [np.zeros_like(r), R * st, a * st, R * ct]
    G = harmonic_metric(S2, X0, M, a, vars_=VARS)
    g = G["g"]
    gi = inverse4(S2, g)
    Gm = christoffel(S2, g, gi, vars_=VARS)
    P = r.shape
    gv = np.zeros((4, 4) + P, LD)
    giv = np.zeros((4, 4) + P, LD)
    Gv = np.zeros((4, 4, 4) + P, LD)
    dG = np.zeros((4, 4, 4, 4) + P, LD)
    dg = np.zeros((4, 4, 4) + P, LD)
    for i in range(4):
        for j in range(4):
            gv[i, j] = g[i][j].v
            giv[i, j] = gi[i][j].v
            for k in range(3):
                dg[i, j, k + 1] = g[i][j].diff(k).v
            for c in range(4):
                Gv[c, i, j] = Gm[c][i][j].v
                for k in range(3):
                    dG[c, i, j, k + 1] = Gm[c][i][j].diff(k).v
    rj = G["r"]
    dr = np.zeros((4,) + P, LD)
    for k in range(3):
        dr[k + 1] = rj.diff(k).v
    e = np.eye(4, dtype=LD)
    ex = lambda v: v.reshape((4,) + (1,) * r.ndim)
    dtau = ex(e[0]) - (1 + 2 * M / r) * dr
    dx = -dr / r**2
    dth = -(ex(e[3]) / R - ct * dr / R) / st
    Xc = X0[1] + 1j * X0[2]
    dph = ((ex(e[1]) + 1j * ex(e[2])) / Xc - dr / (R + 1j * a)).imag
    return dict(
        g=gv, gi=giv, G=Gv, dG=dG, dg=dg, dy=np.array([dtau, dx, dth, dph]), Sigma=r * r + a * a * ct * ct, r=r, X=X0, M=M, a=a
    )


def driver(X, M, a, k, n, Rc):
    """f_b^{cd} of the driver for all components (supplement.md, Sec. S1, eq. (5.13))
        F_b[h] = k w/|X| (h_bc l^c + (1/4) lb_b h_cd l^c l^d),   l^a = (1, n),  lb_a = -(1, n),  n = X/|X|,
    w = (1 - r_+/r)^n / (1 + (|X|/Rc)^4); by causality the far cut-off Rc has no effect at fixed r for times much smaller than Rc
    """
    q2 = X[1] ** 2 + X[2] ** 2 + X[3] ** 2
    q = np.sqrt(q2)
    b = q2 - a * a
    r = M + np.sqrt((b + np.sqrt(b * b + 4 * a * a * X[3] ** 2)) / 2)
    rp = M + np.sqrt(M * M - a * a)
    if "s" in str(n):  # "6s8": smooth step 1/(1+(6/r)^8)
        r1, sp = (float(v) for v in n.split("s"))
        w = 1 / (1 + (r1 / r) ** sp)
    else:
        w = (1 - rp / r) ** float(n)
    w = float(k) * w / (1 + (q / float(Rc)) ** 4) / q
    l = np.stack([np.ones_like(q)] + [X[i] / q for i in (1, 2, 3)])
    d = np.eye(4, dtype=LD)
    f = np.einsum("bc,d...->bcd...", d, l)
    f = (f + f.transpose(0, 2, 1, *range(3, f.ndim))) / 2
    return w * (f - np.einsum("b...,c...,d...->bcd...", l, l, l) / 4)


def smooth_step(r, n):
    """window for |a| > 0.9 M (Lemma 6(c)): 0 for r <= 2, 1 for r >= 2 - n (n < 0; M = 1), 1/(1+e^u) with u = 1/t - 1/(1-t), t = (r-2)/(-n) between"""
    t = (r - 2) * (LD(1) / -n)
    v = t.v
    lo, hi = v < 1e-3, v > 1 - 1e-3
    t = Jet(t.S, t.c.copy())
    t.c[0] = np.where(lo | hi, LD(0.5), v)
    u = t.inv() - (1 - t).inv()
    s = 1 / (1 + np.exp(u.v))
    q = s * (1 - s)
    w = u.compose([s, -q, q * (1 - 2 * s) / 2, -q * (1 - 6 * q) / 6])  # Taylor coefficients of 1/(1+e^u) up to third order
    w.c[:, lo | hi] = 0
    w.c[0][hi] = 1
    return w


def driver_one(X, M, a, kind, k, n, Rc, sig=1.0):
    """f_b^{cd} = V_b M^{cd} of the driver for one component (solution.md, Sec. 5.3.1, eqs. (5.2)-(5.5)), and its derivatives d_e f_b^{cd} (last index e).
        M(V,.) = B/2,   M.(L_V g) = c;   the gauge vector is xi = f V with the scalar equation  box f - B.df - c f = M^{cd} h_cd
    kind "V" (m=1): V = d_X + i d_Y,
        Sigma B = (k w/r) [Delta d_r + 2(r^2+a^2) d_v + i a b sin(th)cos(th) d_th],  Sigma c = (k w/r) [R bp cos^2 + sig M sin^2 + i a b P_2(cos th)],
        R = r-M,  b = 2Mr/(r^2+a^2) + M^2/(R^2+a^2),  bp = 2M r_+/(r^2+a^2) + M^2/(R^2+a^2)
    kind "Z" (m=0, odd under Z -> -Z): V = d_Z,
        Sigma B = (k w/r) [Delta d_r + 2(r^2+a^2) d_v],  Sigma c = (k w/r) [cE(r) sin^2 + sig M cos^2]
    kinds "v", "z": the same B and c with the tensor (5.5a), which for "v" is smooth for every |a| < M without a condition on the window"""
    second, kind = kind.islower(), kind.upper()
    k, n, Rc, sig = float(k), int(n), float(Rc), float(sig)
    S = JetSpace(3, 3)
    J = harmonic_metric(S, [np.asarray(v, LD) for v in X], LD(M), LD(a), vars_=VARS)
    g, r, R = J["g"], J["r"], J["R"]
    Xc, Yc, Zc = J["X"][1:]
    one = S.const(LD(1), r.v)
    zero = one * 0
    M, a = LD(M), LD(a)
    rp, rm = M + np.sqrt(M * M - a * a), M - np.sqrt(M * M - a * a)
    q, t = (r * r + a * a).inv(), (R * R + a * a).inv()
    cs, s2 = Zc / R, (Xc * Xc + Yc * Yc) * t
    c2 = cs * cs
    Si = (r * r + c2 * (a * a)).inv()
    w = smooth_step(r, n) if n < 0 else (one - r.inv() * rp) ** n if n else one
    w = w * ((Xc * Xc + Yc * Yc + Zc * Zc) * (1 / LD(Rc) ** 2) * ((Xc * Xc + Yc * Yc + Zc * Zc) * (1 / LD(Rc) ** 2)) + 1).inv()
    w = w * r.inv() * Si * LD(k)
    D = (r - rp) * (r - rm)
    c = lambda u, v: Jet(S, u.c + 1j * v.c)  # u + i v
    d_r = [-one - (r - rm).inv() * (2 * M), (R * Xc + Yc * a) * t, (R * Yc - Xc * a) * t, Zc / R]
    B = [D * d_r[i] + ((r * r + a * a) * 2 if i == 0 else zero) for i in range(4)]
    if kind == "V":
        b = r * q * (2 * M) + t * (M * M)
        bp = q * (2 * M * rp) + t * (M * M)
        d_s = [zero, c2 * Xc, c2 * Yc, -s2 * Zc]  # sin(th) cos(th) d_theta
        B = [w * c(B[i], b * d_s[i] * a) for i in range(4)]
        cc = w * c(R * bp * c2 + s2 * (sig * M), b * (c2 * LD(1.5) - LD(0.5)) * a)
        V = np.array([0, 1, 1j, 0], CLD)
    else:
        p, h = R * R + a * a, r * r + a * a
        cE = p * (r * r - rp * rp) - D * (a * a) + h * p * 2 - h * p * (r - 2 * M) * (r + rp) * (r * (r - rm)).inv() * 2
        cE = (cE - h * r.inv() * (4 * M * a * a) - D * r * r) * (R * r * r).inv()
        B = [w * c(B[i], zero) for i in range(4)]
        cc = w * c(cE * s2 + c2 * (sig * M), zero)
        V = np.array([0, 0, 0, 1], CLD)
    con = lambda A, u, v: sum((A[i][j] * (u[i] * v[j]) for i in range(4) for j in range(4) if u[i] != 0 and v[j] != 0), zero)
    LV = [[sum((g[i][j].diff(e - 1) * V[e] for e in (1, 2, 3) if V[e] != 0), zero) for j in range(4)] for i in range(4)]
    dot = lambda A, u: [sum((A[i][j] * u[j] for j in range(4) if u[j] != 0), zero) for i in range(4)]
    Vb = V.conj()
    Vl, LVb = dot(g, V), dot(LV, Vb)
    s = con(g, V, Vb)
    si = s.inv()
    BV = sum((B[i] * Vl[i] for i in range(4)), zero)
    LVbb = sum((LVb[i] * Vb[i] for i in range(4) if Vb[i] != 0), zero)
    c0 = si * sum((LVb[i] * B[i] for i in range(4)), zero) - BV * si * si * LVbb * LD(0.5)
    kv = [one if i == 0 else zero - Vl[0] * si * Vb[i] for i in range(4)]
    Dk = sum((LV[i][j] * kv[i] * kv[j] for i in range(4) for j in range(4)), zero)
    Q = (cc - c0) / Dk
    if second:
        gi = inverse4(S, g)
        th = np.array([0, 0.5, -0.5j, 0], CLD) if kind == "V" else V
        th = [sum((gi[i][j] * th[j] for j in (1, 2, 3) if th[j] != 0), zero) for i in range(4)]
        M0 = [[(th[i] * B[j] + th[j] * B[i] - BV * th[i] * th[j]) * LD(0.5) for j in range(4)] for i in range(4)]
        E = [[sum((gi[i][k_] * gi[j][k_] for k_ in ((3,) if kind == "V" else (1, 2))), zero) for j in range(4)] for i in range(4)]
        full = lambda T: sum((T[i][j] * LV[i][j] for i in range(4) for j in range(4)), zero)
        Q = (cc - full(M0)) / full(E)
    out, dout = np.zeros((4, 4, 4) + r.v.shape, CLD), np.zeros((4, 4, 4, 4) + r.v.shape, CLD)
    for i in range(4):
        for j in range(i, 4):
            if second:
                m = M0[i][j] + Q * E[i][j]
            else:
                m = (B[j] * Vb[i] + B[i] * Vb[j]) * si * LD(0.5) - BV * si * si * (Vb[i] * Vb[j] / 2) + Q * kv[i] * kv[j]
            for e in range(4):
                f = Vl[e] * m
                out[e, i, j] = out[e, j, i] = f.v
                for d in range(3):
                    dout[e, i, j, d + 1] = dout[e, j, i, d + 1] = f.diff(d).v
    return out, dout


def driver_time(X, M, a, kind, k2, g2, Rc, delta=0.0):
    """K_b N^{cd} of the second driver (solution.md, Sec. 5.3.3, eqs. (5.28)-(5.31)), and its derivatives d_e (last index e).
    The gauge vector is then xi = f V + u K, K = d_T, with  box u - A(u) = N^{cd} h_cd + D(f):
        2 N(K,.) = A,  2 N(V,.) = D,  N.(L_V g) = 0,
        A = lam nu + g3 Delta/(r^2+a^2) grad r,  D = - g3 V(r) [K + a Phi/(r^2+a^2)],  nu = - grad T,  lam = k2 w/r,  g3 = g2 w/r,  w = 1/(1 + (|X|/Rc)^4)
    kind "V": V = d_X + i d_Y;  kind "Z": V = d_Z.  In kind "Z" the denominator V(g^XX + g^YY) = 2 Z F/(Sigma^2 (rho^2 + a^2 cos^2 theta)) has zeros
    for |a| >= sqrt(3)/2 M; with delta > 0 the factor 1/F is replaced by F/(F^2 + delta^2), and N.(L_V g) = e is no longer zero (eq. (5.31a))"""
    S = JetSpace(3, 3)
    J = harmonic_metric(S, [np.asarray(v, LD) for v in X], LD(M), LD(a), vars_=VARS)
    g, r, R4 = J["g"], J["r"], range(4)
    gi = inverse4(S, g)
    Xc, Yc, Zc = J["X"][1:]
    one = S.const(LD(1), r.v)
    zero = one * 0
    M, a = LD(M), LD(a)
    q = (Xc * Xc + Yc * Yc + Zc * Zc) * (1 / LD(float(Rc)) ** 2)
    w = (q * q + 1).inv() * r.inv()
    lam, g3, h = w * LD(float(k2)), w * LD(float(g2)), (r * r + a * a).inv()
    K = np.array([1, 0, 0, 0], CLD)
    # covectors th(V) = 1, th(K) = 0;  E = dZ^2 or dX^2 + dY^2 is annihilated by K and V
    V, th, E = {"V": ([0, 1, 1j, 0], [0, 0.5, -0.5j, 0], [0, 0, 0, 1]), "Z": ([0, 0, 0, 1], [0, 0, 0, 1], [0, 1, 1, 0])}[kind]
    V, th, E = np.array(V, CLD), np.array(th, CLD), np.diag(np.array(E, CLD))
    dr = [zero] + [r.diff(i) for i in range(3)]
    Vr = sum((dr[i] * V[i] for i in (1, 2, 3) if V[i] != 0), zero)
    A = [zero - lam * K[i] + g3 * (r * r - r * (2 * M) + a * a) * h * dr[i] for i in R4]  # lower index, as all tensors here
    Phi = [zero, zero - Yc, Xc, zero]
    D = [zero - g3 * Vr * (g[i][0] + sum((g[i][j] * Phi[j] for j in (1, 2)), zero) * (h * a)) for i in R4]
    on = lambda c, v: sum((c[i] * v[i] for i in R4 if v[i] != 0), zero)
    AT, AV, DV = on(A, K), on(A, V), on(D, V)
    N = [
        [
            (A[j] * K[i] + A[i] * K[j] + D[j] * th[i] + D[i] * th[j] - AV * (K[i] * th[j] + K[j] * th[i]) - AT * (K[i] * K[j]) - DV * (th[i] * th[j]))
            * LD(0.5)
            for j in R4
        ]
        for i in R4
    ]
    LV = [[zero - sum((gi[i][j].diff(e - 1) * V[e] for e in (1, 2, 3) if V[e] != 0), zero) for j in R4] for i in R4]  # (L_V g)^{ij} = - V(g^{ij})
    con = lambda T: sum((LV[i][j] * T[i][j] for i in R4 for j in R4), zero)
    if kind == "Z" and float(delta) > 0:
        rh = r - M
        y = Zc * Zc * (rh * rh).inv()  # cos^2 theta
        p2, Sig = rh * rh + a * a, r * r + y * (a * a)
        F = p2 * (r * M - r * rh.inv() * (a * a) - a * a + y * (2 * a * a)) * 2 + (1 - y) * (r * r + r * rh + r * rh.inv() * (a * a) + a * a) * (M * M + 2 * a * a)
        Q = con(N) * Sig * Sig * (rh * rh + y * (a * a)) * (Zc * 2).inv() * F * (F * F + LD(float(delta)) ** 2).inv()
    else:
        Q = zero - con(N) / sum((LV[i][i] * E[i, i] for i in R4 if E[i, i] != 0), zero)
    N = [[N[i][j] + Q * E[i, j] for j in R4] for i in R4]
    N = [[sum((gi[i][k] * N[k][l] * gi[l][j] for k in R4 for l in R4), zero) for j in R4] for i in R4]
    out, dout = np.zeros((4, 4, 4) + r.v.shape, CLD), np.zeros((4, 4, 4, 4) + r.v.shape, CLD)
    for i in R4:
        for j in range(i, 4):
            for e in R4:
                f = g[e][0] * N[i][j]
                out[e, i, j] = out[e, j, i] = f.v
                for d in range(3):
                    dout[e, i, j, d + 1] = dout[e, j, i, d + 1] = f.diff(d).v
    return out, dout


def driver_tables(X, M, a, par):
    """(f, df) of the driver given by the part of the gauge string behind the first colon"""
    if par[0][0] in "VZvz":  # "V6:2:1e5:30" (m=1) or "Z6:2:1e5:30" (m=0, odd sector): one-component driver; "v", "z": with the tensor (5.5a)
        f, df = driver_one(X, M, a, par[0][0], par[0][1:], *par[1:4])
        if len(par) > 4:  # "V6:2:1e5:12:10:3": with the second driver along d_T, strengths kappa_K = 10, gamma_K = 3
            F, dF = driver_time(X, M, a, par[0][0].upper(), par[4], par[5], par[2], *par[6:7])  # a seventh number is delta in (5.31a)
            f, df = f + F, df + dF
        return f, df
    X = [np.asarray(v, LD) for v in X]
    f = driver(X, M, a, *par)
    df = np.zeros((4,) + f.shape, LD)
    for i in (1, 2, 3):
        Xc = [np.asarray(v, CLD).copy() for v in X]
        Xc[i] = Xc[i] + 1e-40j
        df[i] = driver(Xc, M, a, *par).imag / LD(1e-40)
    return f, np.moveaxis(df, 0, 3)


def tensor_tables(ge, gauge):
    """K1[AB,CD,e,...], K0[AB,CD,...] with E_AB = -1/2 box(h_AB) + K1 d_e h_CD + K0 h_CD"""
    g, gi, G, dG = ge["g"], ge["gi"], ge["G"], ge["dG"]
    P = g.shape[2:]
    es = np.einsum
    sY, sC = {"HCG": (1, 1), "LG": (0, 0), "LGc": (0, 1)}[gauge.split(":")[0]]
    d = np.eye(4, dtype=LD)
    # Riemann R^a_{bcd} = d_c G^a_db - d_d G^a_cb + G G - G G ; lower first index
    Ru = (
        es("adbc...->abcd...", dG)
        - es("acbd...->abcd...", dG)
        + es("ace...,edb...->abcd...", G, G)
        - es("ade...,ecb...->abcd...", G, G)
    )
    Rl = es("ea...,abcd...->ebcd...", g, Ru)
    # ---- first-derivative terms of -1/2 box:  + g^{cd} G^e_{ca} d_d h_eb + (a<->b)
    gG = es("cd...,eca...->dea...", gi, G)  # gG[d,e,a] = g^{cd}G^e_{ca}
    K1 = es("dea...,bf->abefd...", gG, d) + es("deb...,af->abfed...", gG, d)  # coefficient of d_d h_ef
    # ---- zeroth-order terms of -1/2 box
    dGc = es("cd...,edac...->ea...", gi, dG)  # g^{cd} d_c G^e_{da}
    GG = es("cd...,fca...,edf...->ea...", gi, G, G)  # g^{cd} G^f_ca G^e_df
    Z = GG - dGc  # coefficient of h_eb in box h_ab
    K0 = -(es("ea...,bf->abef...", Z, d) + es("eb...,af->abfe...", Z, d)) / 2
    K0 = K0 - es("cd...,eca...,fdb...->abef...", gi, G, G) / 2 - es("cd...,fcb...,eda...->abef...", gi, G, G) / 2
    # ---- curvature
    Rm = es("acbd...,ce...,df...->abef...", Rl, gi, gi)
    K0 = K0 - Rm
    dgi = -es("ac...,cde...,db...->abe...", gi, ge["dg"], gi)
    if sY:
        # + d_(a H_b),  H_b = Gl_b^{cd} h_cd
        Gl = es("be...,ecd...->bcd...", g, G)
        GlU = es("bcd...,ce...,df...->bef...", Gl, gi, gi)
        dGl = es("bea...,ecd...->bcda...", ge["dg"], G) + es("be...,ecda...->bcda...", g, dG)
        dGlU = (
            es("bcda...,ce...,df...->befa...", dGl, gi, gi)
            + es("bcd...,cea...,df...->befa...", Gl, dgi, gi)
            + es("bcd...,ce...,dfa...->befa...", Gl, gi, dgi)
        )
        K0 = K0 + (es("befa...->abef...", dGlU) + es("aefb...->abef...", dGlU)) / 2
        K1 = K1 + (es("bef...,ad->abefd...", GlU, d) + es("aef...,bd->abefd...", GlU, d)) / 2
    if ":" in gauge:  # + d_(a F_b), F_b = f_b^{cd} h_cd   (gauge "HCG:6:3:1e5": k=6, n=3, Rc=1e5)
        par = gauge.split(":")[1:]
        f, df = driver_tables(ge["X"], ge["M"], ge["a"], par)
        K0 = K0 + (es("befa...->abef...", df) + es("aefb...->abef...", df)) / 2
        K1 = K1 + (es("bef...,ad->abefd...", f, d) + es("aef...,bd->abefd...", f, d)) / 2
        if not sC:  # usual Lorenz form: the constraint enters through the covariant derivative
            K0 = K0 - es("cab...,cef...->abef...", G, f)
    if sC:
        # - Gamma^c_ab V_c ,  V_c = g^{ed}(d_d h_ec - G^k_de h_kc - G^k_dc h_ek) - 1/2 d_c(g^{ef} h_ef)
        V1 = es("ed...,cf->cefd...", gi, d) - es("ef...,cd->cefd...", gi, d) / 2
        V0 = -es("ed...,fdc...->cef...", gi, G) - es("efc...->cef...", dgi) / 2  # harmonic chart: g^{ed}G^k_de=0
        K1 = K1 - es("cab...,cefd...->abefd...", G, V1)
        K0 = K0 - es("cab...,cef...->abef...", G, V0)
    # symmetrise in (e,f), go to the helicity basis and to the 10 independent components
    out1 = np.zeros((10, 10, 4) + P, CLD)
    out0 = np.zeros((10, 10) + P, CLD)
    B1 = es("Aa,Bb,abefd...->ABefd...", EV, EV, K1)
    B0 = es("Aa,Bb,abef...->ABef...", EV, EV, K0)
    C1 = es("Ce,Df,ABefd...->ABCDd...", EC, EC, B1)
    C0 = es("Ce,Df,ABef...->ABCD...", EC, EC, B0)
    for i, (A, B) in enumerate(COMP):
        for j, (C, D) in enumerate(COMP):
            A_, B_, C_, D_ = IDX[A], IDX[B], IDX[C], IDX[D]
            out1[i, j] = C1[A_, B_, C_, D_] + (C1[A_, B_, D_, C_] if C_ != D_ else 0)
            out0[i, j] = C0[A_, B_, C_, D_] + (C0[A_, B_, D_, C_] if C_ != D_ else 0)
    return out1, out0


def scaled_tables(r, ct, M, a, gauge):
    """tables of -2 Sigma r E[u/r] - P(u) = Ct u_tau + Cx u_x + Cth u_theta + i mu Cph u + C0 u  (x=1/r)"""
    ge = geometry(r, ct, M, a)
    K1, K0 = tensor_tables(ge, gauge)
    f = -2 * ge["Sigma"]
    x = 1 / ge["r"]
    K = np.einsum("ABe...,ie...->iAB...", K1, ge["dy"])
    return dict(t=f * K[0], x=f * K[1], th=f * K[2], ph=f * K[3], z=f * K0 + f * K[1] / x)


def oneform_tables(r, ct, M, a):
    """LG one-form wave operator: (box xi)_A = box(xi_A) + K1 d_e xi_C + K0 xi_C, scaled by Sigma r for xi=w/r"""
    ge = geometry(r, ct, M, a)
    g, gi, G, dG = ge["g"], ge["gi"], ge["G"], ge["dG"]
    es = np.einsum
    K1 = -2 * es("cd...,eca...->aed...", gi, G)
    K0 = es("cd...,fca...,edf...->ae...", gi, G, G) - es("cd...,edac...->ae...", gi, dG)
    K1 = es("Aa,Ce,aed...->ACd...", EV, EC, K1)
    K0 = es("Aa,Ce,ae...->AC...", EV, EC, K0)
    f = ge["Sigma"]
    x = 1 / ge["r"]
    K = es("ACe...,ie...->iAC...", K1, ge["dy"])
    return dict(t=f * K[0], x=f * K[1], th=f * K[2], ph=f * K[3], z=f * K0 + f * K[1] / x)


def gauge_tables(r, ct, M, a, gauge):
    """gauge operator (L xi)_b = box xi_b - f_b^{cd} (L_xi g)_{cd} of the gauge condition  div hbar_b = f_b^{cd} h_cd  (string as in tensor_tables),
    scaled by Sigma r for xi = w/r.  Without driver: LG: one-form wave operator, HCG: g_{bc} box(xi^c)"""
    ge = geometry(r, ct, M, a)
    g, gi, G, dG = ge["g"], ge["gi"], ge["G"], ge["dG"]
    es = np.einsum
    K1 = -2 * es("cd...,eca...->aed...", gi, G)
    K0 = es("cd...,fca...,edf...->ae...", gi, G, G) - es("cd...,edac...->ae...", gi, dG)
    q = gauge.split(":")
    f = np.zeros((4, 4, 4) + g.shape[2:], CLD)
    if q[0] == "HCG":
        f = f + es("be...,emn...,mc...,nd...->bcd...", g, G, gi, gi)
    if len(q) > 1:
        f = f + driver_tables(ge["X"], M, a, q[1:])[0]
    K1 = K1 - 2 * es("ade...->aed...", f)
    K0 = K0 + 2 * es("acd...,ecd...->ae...", f, G)
    K1 = es("Aa,Ce,aed...->ACd...", EV, EC, K1)
    K0 = es("Aa,Ce,ae...->AC...", EV, EC, K0)
    s = ge["Sigma"]
    x = 1 / ge["r"]
    K = es("ACe...,ie...->iAC...", K1, ge["dy"])
    return dict(t=s * K[0], x=s * K[1], th=s * K[2], ph=s * K[3], z=s * K0 + s * K[1] / x)


def _pairs_in(K):
    """[..., e, f, extra, P] coefficient of h_ef  ->  coefficient of the independent helicity components h_CD"""
    K = np.einsum("Ce,Df,Aef...->ACD...", EC, EC, K)
    return np.stack([K[:, IDX[C], IDX[D]] + (K[:, IDX[D], IDX[C]] if C != D else 0) for C, D in COMP], axis=1)


def _scale(K1, K0, ge, f):
    """turn f*(K1^e d_e + K0) acting on x*v into operators on v(tau,x,theta) e^{i mu phit}"""
    x = 1 / ge["r"]
    K = np.einsum("ABe...,ie...->iAB...", K1, ge["dy"])
    g = f * x
    return dict(t=g * K[0], x=g * K[1], th=g * K[2], ph=g * K[3], z=g * K0 + f * K[1])


def map_tables(r, ct, M, a, which, gauge="-"):
    """'H'   : tensor u -> Sigma F_A / x            (F_b = nabla^c hbar_bc in the given gauge, source of the Lorenz-gauge generator, times -1:
                                                    F_b = H_b = Gamma_{b cd}h^{cd} for gauge "-" or HCG, plus the driver term if the gauge string has one)
    'V'   : tensor u -> (nabla^c hbar_cA) / x
    'lie' : one-form w (xi=x w) -> (nabla_A xi_B + nabla_B xi_A) / x"""
    ge = geometry(r, ct, M, a)
    g, gi, G = ge["g"], ge["gi"], ge["G"]
    es = np.einsum
    d = np.eye(4, dtype=LD)
    P = g.shape[2:]
    x = 1 / ge["r"]
    if which == "lie":
        K1 = es("Bf,Aa->ABfa", EV, EV)
        K1 = np.broadcast_to((K1 + K1.transpose(1, 0, 2, 3)).reshape((4, 4, 4, 4) + (1,) * len(P)), (4, 4, 4, 4) + P)
        K0 = -2 * es("Aa,Bb,fab...->ABf...", EV, EV, G)
        K1 = es("Cf,ABfa...->ABCa...", EC, K1)
        K0 = es("Cf,ABf...->ABC...", EC, K0)
        sel = lambda K: np.stack([K[IDX[A], IDX[B]] for A, B in COMP])
        return _scale(sel(K1), sel(K0), ge, 1 / x)
    if which == "H":
        GU = es("Ab,be...,ecd...,ci...,dj...->Aij...", EV, g, G, gi, gi, optimize=True)
        if ":" in gauge:  # nabla^c hbar_bc = H_b + V_b M[h] (solution.md, (5.2)); for LG, LGc without H_b
            f = es("Ab,bij...->Aij...", EV, driver_tables(ge["X"], M, a, gauge.split(":")[1:])[0])
            GU = f + (GU if gauge.startswith("HCG") else 0)
        K0 = _pairs_in(GU)
        z = np.zeros_like(K0)
        return dict(t=z, x=z, th=z, ph=z, z=ge["Sigma"] * K0)
    dgi = -es("ac...,cde...,db...->abe...", gi, ge["dg"], gi)
    V1 = es("ed...,cf->cefd...", gi, d) - es("ef...,cd->cefd...", gi, d) / 2
    V0 = -es("ed...,fdc...->cef...", gi, G) - es("efc...->cef...", dgi) / 2
    K1 = _pairs_in(es("Ab,befd...->Aefd...", EV, V1))
    K0 = _pairs_in(es("Ab,bef...->Aef...", EV, V0))
    return _scale(K1, K0, ge, 1 / x)
