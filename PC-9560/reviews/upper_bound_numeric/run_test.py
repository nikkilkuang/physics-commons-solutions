#!/usr/bin/env python3
"""End-to-end numerical test of the construction in the proof of Theorem 2.1 (see ublib.py, jets.py).

usage: python3 run_test.py [seed] [ratio=|J|/mu | vac] [delta]        (about 1 minute, at most 8 processes)
"""
import sys, time
import ublib as U
from ublib import *
from multiprocessing import Pool

def norm3(v): return np.sqrt(np.sum(np.asarray(v) ** 2, 0))
def tens(T): return np.array([[T[i][j].v for j in R3] for i in R3])
def tdiff(A, B): return float(np.max(np.abs(tens(A) - tens(B))))

def points(ndir, seed=0):
    g = np.random.default_rng(seed); d = g.normal(size=(ndir, 3)); d /= np.linalg.norm(d, axis=1)[:, None]
    S = np.concatenate([np.linspace(1, 1.5, 41), np.linspace(1.5, 2, 6)[1:], np.array([2.5, 3, 5, 10, 30, 100, 1e3, 1e4, 1e6])])
    return d, S, (S[:, None, None] * d[None]).reshape(-1, 3), np.tile(np.arange(ndir), len(S)), np.repeat(S, ndir)

def one_r(arg):
    seed, ratio, delta, r = arg
    D = LocalData(seed, ratio if ratio else 1.0, vacuum=(ratio is None)); X = Exterior(D, delta)
    d, S, pts, inv, s = points(40); Q = X.linear(pts); out = dict(r=r)
    # (b) boundary data of (g#,K#) against those of the geodesic sphere, before the correction
    Q1 = X.linear(d); gr, Kr = D.rescaled(r, Q1["y"]); B0 = X.bdata(gr, Kr, Q1)
    gs, Ks = X.sharp(r, Q1); B1 = X.bdata(gs, Ks, Q1)
    cmp = lambda A, B: (tdiff(A["gam"], B["gam"]), float(np.max(np.abs(A["H"].v - B["H"].v))),
                        float(np.max(np.abs(A["p"].v - B["p"].v))), float(max(np.max(np.abs(A["om"][i].v - B["om"][i].v)) for i in R3)))
    out["bd_pre"] = cmp(B0, B1)
    # expansions of Section 1
    n = d; D0 = D; Rnn = np.einsum("pi,ij,pj->p", n, D.Ric, n); dR = np.einsum("ijm,pi,pj,pm->p", D.DR, n, n, n)
    out["H_exp"] = float(np.max(np.abs(B0["H"].v - (2 - r ** 2 / 3 * Rnn - r ** 3 / 4 * dR))))
    K1n = np.einsum("ijm,pm->pij", D.DK, n); K01 = r * D.K0 + r ** 2 * K1n
    pe = np.einsum("pii->p", K01) - np.einsum("pi,pij,pj->p", n, K01, n); out["P_exp"] = float(np.max(np.abs(B0["p"].v - pe)))
    kn = np.einsum("pij,pj->pi", K01, n); kn = kn - np.sum(kn * n, 1)[:, None] * n
    out["om_exp"] = float(np.max(np.abs(np.array([t.v for t in B0["om"]]).T - kn)))
    # corrected data
    gt, Kt, sz = X.corrected(r, Q, d, inv); out["sizes"] = sz
    g1, K1, _ = X.corrected(r, Q1, d, np.arange(len(d))); out["bd_post"] = cmp(B0, X.bdata(g1, K1, Q1))
    # (a) constraints
    eta = D.a * Q["zd"].v + delta * s ** -3.5; zd = Q["zd"].v; b = D.b
    for nm, (g, K) in dict(sharp=X.sharp(r, Q), tilde=(gt, Kt)).items():
        mu, J, Jn = constraints(g, K); em = mu - 16 * PI * r ** 2 * eta; eJ = norm3(J - 8 * PI * r ** 2 * zd * b[:, None])
        c = s <= 2; f = s >= 1.5
        out[nm] = dict(mu=float(np.max(np.abs(em[c]))), J=float(np.max(eJ[c])),
                       muf=float(np.max(np.abs(em[f]) * s[f] ** 4)), Jf=float(np.max(eJ[f] * s[f] ** 4)))
        m = mu / (16 * PI) - Jn / (8 * PI)                                   # DEC margin mu - |J|
        q = m / (r ** 2 * s ** -3.5); k = int(np.argmin(q)); out[nm].update(dec=float(q[k]), dec_s=float(s[k]), dec_b=float(np.min(q[s == 1.0])))
    # foliation: H_{S_s} - |tr_{S_s} K~|, both normalised by 2/s
    H = mean_curvature(gt, Q["s"]).v; nu, _ = normal(gt, Q["s"]); gi = inv3(gt)
    p = sum(gi[i][j].v * Kt[i][j].v for i in R3 for j in R3) - sum(Kt[i][j].v * nu[i].v * nu[j].v for i in R3 for j in R3)
    out["fol"] = float(np.min((H - np.abs(p)) * s / 2)); ev = np.linalg.eigvalsh(np.moveaxis(tens(gt), -1, 0)); out["eig"] = (float(ev.min()), float(ev.max()))
    return out

def adm(X, r, Rs):
    """ADM flux integrals of (g~,K~) over |y|=R; for R>=3/2 the data are the uncorrected ones (zeta=0)."""
    q, w = X.q, X.w; res = []
    for R in Rs:
        Q = X.linear(R * q, 3); g, K = X.sharp(r, Q); n = q.T
        fl = sum((sum(g[i][j].d(j) for j in R3) - (g[0][0] + g[1][1] + g[2][2]).d(i)).v * n[i] for i in R3)
        gi = inv3(g); trK = sum(gi[i][j].v * K[i][j].v for i in R3 for j in R3)
        E = np.sum(w * fl) * R ** 2 / (16 * PI); P = np.array([np.sum(w * sum((K[i][j].v - trK * g[i][j].v) * n[j] for j in R3)) for i in R3]) * R ** 2 / (8 * PI)
        res.append((R, E / r ** 2, P / r ** 2))
    return res

if __name__ == "__main__":
    t0 = time.time(); seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    ra = sys.argv[2] if len(sys.argv) > 2 else "0.7"; ratio = None if ra == "vac" else float(ra); delta = float(sys.argv[3]) if len(sys.argv) > 3 else 0.2
    D = LocalData(seed, ratio if ratio else 1.0, vacuum=(ratio is None)); X = Exterior(D, delta); a, bn = D.a, np.linalg.norm(D.b)
    print(f"seed {seed}, delta {delta}: mu(p) = {a:.6f}, |J(p)| = {bn:.6f}, |Ric| = {np.linalg.norm(D.Ric):.3f}, |K| = {np.linalg.norm(D.K0):.3f}, |DK| = {np.linalg.norm(D.DK):.3f}")
    # ---- linear steps, tested with the Cartesian definitions of L and D
    d, S, pts, inv, s = points(40, 5); Q = X.linear(pts); eta = a * Q["zd"].v + delta * s ** -3.5
    print("Step 1 (ii)  max|L(h~)-16 pi eta|              = %.1e   (size %.1e)" % (np.max(np.abs(L_flat(Q["ht"]).v - 16 * PI * eta)), np.max(16 * PI * eta)))
    Dk, Dk1 = D_flat(Q["kt"]), D_flat(Q["k1"])
    print("Step 2 (ii)  max|D(k~)-8 pi zeta_d b|, max|D(k')| = %.1e, %.1e" % (max(np.max(np.abs(Dk[i].v - 8 * PI * Q["zd"].v * D.b[i])) for i in R3), max(np.max(np.abs(t.v)) for t in Dk1)))
    print("Step 2 (2.3) residual %.1e, |int n x omega_1| %.1e, first harmonics of p_1', omega_1' %.1e" % (X.eq23, X.ang, X.first_harm))
    Q1 = X.linear(d); n = d; y1 = Q1["y"]; P1 = Q1["P"]; K1 = D.K1(y1); h2 = X.h2(y1)
    e1 = tdiff(sandwich(P1, Q1["ht"]), sandwich(P1, h2)); e2 = np.max(np.abs(Hprime_flat(Q1["ht"], Q1["n"]).v - Hprime_flat(h2, Q1["n"]).v))
    tT = lambda k: sum(P1[i][j].v * k[i][j].v for i in R3 for j in R3)
    oT = lambda k: np.array([sum(P1[i][l].v * k[l][j].v * n[:, j] for j in R3 for l in R3) for i in R3])
    print("Step 1 (i)   h^T, H' mismatch on S_1 %.1e %.1e;  Step 2 (i) p, omega mismatch %.1e %.1e" % (e1, e2, np.max(np.abs(tT(Q1["kt"]) - tT(K1))), np.max(np.abs(oT(Q1["kt"]) - oT(K1)))))
    f = s >= 1.5; Pn = pts @ X.Pd / s; nn = np.einsum("pi,pj->ijp", pts, pts) / s ** 2; I = np.eye(3)[:, :, None]
    PnT = np.einsum("i,pj->ijp", X.Pd, pts) / s; kP = 1.5 / s ** 2 * (PnT + np.swapaxes(PnT, 0, 1) - Pn * (I - nn))
    print("Step 2 (iii) max s^2|k~-k_P| for s>=3/2 = %.1e;  Step 1 (iii) sup_{s>=3/2} s^{3/2}|u-2E_d/s| = %.3f" % (np.max(np.abs((tens(Q["kt"]) - kP) * s ** 2)[:, :, f]), np.max(np.abs(Q["u"].v - 2 * X.Ed / s)[f] * s[f] ** 1.5)))
    winf = X.radial(np.array([1e14]), 1)["W"][0].c[0][0, 0] * float(X.H[0][1][0, 0])
    print("(c) E_delta: claimed (V+c)a+8 pi delta = %.10f, from the parabolic equation wbar(inf)/2 = %.10f" % (X.Ed, winf / 2 + 8 * PI * delta * 1e-7))
    # ---- nonlinear steps
    rs = [0.1, 0.05, 0.025, 0.0125, 0.00625, 0.003125, 0.0015625, 0.00078125]
    with Pool(8) as p: T = p.map(one_r, [(seed, ratio, delta, r) for r in rs], chunksize=1)
    def show(title, get):
        v = [get(t) for t in T]; o = [np.log2(v[i] / v[i + 1]) if v[i + 1] > 0 else np.nan for i in range(len(v) - 1)]
        print("%-46s" % title + " ".join("%8.1e" % x for x in v) + "  | order " + " ".join("%5.2f" % x for x in o[1:]))
    print("%-46s" % "r =" + " ".join("%8.1e" % r for r in rs))
    show("Sec.1 H_r expansion error (claim r^4)", lambda t: t["H_exp"]); show("Sec.1 P_r expansion error (claim r^3)", lambda t: t["P_exp"]); show("Sec.1 omega_r expansion error (claim r^3)", lambda t: t["om_exp"])
    for k, nm in enumerate(("gamma", "H", "tr_S K", "K(nu,.)^T")): show(f"(b) before correction: {nm} (claim r^3)", lambda t: t["bd_pre"][k])
    for k in ("beta", "lam", "theta"): show(f"    correction size {k}_r (claim r^3)", lambda t: float(t["sizes"][k]))
    print("%-46s" % "    after correction, max mismatch of all 4 data" + " ".join("%8.1e" % max(t["bd_post"]) for t in T))
    for nm in ("sharp", "tilde"):
        show(f"(a) {nm}: |16pi mu-16pi r^2 eta|, s<=2 (r^3)", lambda t: t[nm]["mu"]); show(f"(a) {nm}: |8pi J-8pi r^2 zeta b|, s<=2 (r^3)", lambda t: t[nm]["J"])
    show("(a) s>=3/2: sup s^4|16pi mu-lin| (r^4)", lambda t: t["tilde"]["muf"]); show("(a) s>=3/2: sup s^4|8pi J| (r^4)", lambda t: t["tilde"]["Jf"])
    print("%-46s" % "DEC: min (mu-|J|)/(r^2 s^-7/2), all s" + " ".join("%8.3f" % t["tilde"]["dec"] for t in T) + "  | claim -> delta = %g" % delta)
    print("%-46s" % "     attained at s =" + " ".join("%8.3g" % t["tilde"]["dec_s"] for t in T))
    print("%-46s" % "     same, on the boundary s=1" + " ".join("%8.3f" % t["tilde"]["dec_b"] for t in T) + "  | claim -> mu-|J|+delta = %.4f" % (a - bn + delta))
    print("%-46s" % "foliation: min s(H-|tr K|)/2" + " ".join("%8.4f" % t["fol"] for t in T)); print("%-46s" % "eigenvalues of g~ (min)" + " ".join("%8.4f" % t["eig"][0] for t in T))
    r = 0.01; print("(c) ADM flux/r^2 at |y|=R, r=%g; claims: E_delta = %.8f, P_delta = %s" % (r, X.Ed, np.array2string(X.Pd, precision=8)))
    for R, E, P in adm(X, r, [2, 10, 1e2, 1e4, 1e6, 1e8]): print("    R=%8.0e  E=%.8f  E+8 pi delta R^-1/2=%.8f  P=%s  |P-P_d|=%.1e" % (R, E, E + 8 * PI * delta * R ** -.5, np.array2string(P, precision=8), norm3(P - X.Pd)))
    m = np.sqrt(X.Ed ** 2 - X.Pd @ X.Pd); print("m(X)/(V r^3) = %.6f   vs  sqrt(mu^2-|J|^2) = %.6f (delta -> 0)" % (m / V0, np.sqrt(max(a * a - bn * bn, 0))))
    print("time %.1f s" % (time.time() - t0))
