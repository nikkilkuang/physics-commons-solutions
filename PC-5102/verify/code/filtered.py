"""Drivers with filtered functionals: V_a M[h] -> V_a Pi_L M[h] and K_a N[h] -> K_a Pi_{L+1} N[h], where Pi_L keeps the scalar harmonics l <= L (supplement.md, Sec. S14).

If the fields are cut at total angular momentum J <= J_max, V_a M[h] sticks out of the truncated space, and what is cut off couples the component of the gauge vector
along V back to the others.  V_a Pi_L M[h] and K_a Pi_{L+1} N[h] with L <= J_max - 1 lie in the space (exactly for a = 0).
Gauge string:  "HCG:V6:2:1e5:12:10:3@1"  = the gauge in front of @ with L = J_max - 1.   Mode (discretize.py) calls add_filtered.
usage: filtered.py test [a J gauge]     with a large L the filtered operators must agree with the direct assembly"""

import sys
import numpy as np

from coeffs import COMP, EV, EC, IDX, driver_one, driver_time, geometry


def functionals(par):
    """the terms of the driver: (chart components of V^a, azimuthal number of V, number of Z indices, cut relative to L, function X, M, a -> V_b M^{cd} and its derivatives)"""
    kind, k, sec = par[0], par[0][1:], par[0][0].upper()
    V = np.array([0, 1, 1j, 0]) if sec == "V" else np.array([0, 0, 0, 1.0 + 0j])
    out = [(V, int(sec == "V"), int(sec == "Z"), 0, lambda X, M, a: driver_one(X, M, a, kind[0], k, *par[1:4]))]
    if len(par) > 4:
        out.append((np.array([1.0 + 0j, 0, 0, 0]), 0, 0, 1, lambda X, M, a: driver_time(X, M, a, sec, par[4], par[5], par[2], *par[6:7])))
    return out


def add_filtered(md, L, par=None):
    """adds the driver to the matrices Ct, Cx, C0 of a Mode that was built without driver"""
    from discretize import bary, legendre

    tab = md.tab
    par = par or tab.gauge.split("@")[0].split(":")[1:]
    es, ct, w, nf, nx = np.einsum, tab.ct, tab.w, md.nf, md.nx
    tensor = tab.kind == "tensor"
    for V, sv, nz, up, fun in functionals(par):
        ms = md.m - sv
        ls = [l for l in range(abs(ms), L + up + 1) if not md.reflection or (l + ms + nz + md.parity) % 2 == 0]
        S, dS = legendre(ms, ls, ct)
        dCt, dCx, dC0 = (np.zeros((nf, nf, nx), complex) for _ in range(3))
        for d in range(len(tab.edges)):
            sel = md.dom == d
            xg = np.asarray(tab.xs[d])
            I = bary(xg, md.x[sel])
            Rg, Cg = np.meshgrid(1 / np.asarray(xg, np.longdouble), ct, indexing="ij")
            ge = geometry(Rg, Cg, tab.M, tab.a)
            g, x = ge["g"], (1 / ge["r"])
            Vl = es("bc...,c->b...", g, V)
            f, df = fun(ge["X"], tab.M, tab.a)
            q = np.argmax([np.abs(Vl[b]).min() for b in range(4)])
            Mc = f[q] / Vl[q]  # M^{cd}
            Si = ge["Sigma"]
            left = lambda F, B: es("plx,yx->ply", es("pt,t,lt,xt->plx", B[0], w, B[1], np.asarray(F, complex)), I)  # rows: field harmonics, columns: scalar harmonics
            right = lambda F, B: es("lpx,yx->lpy", es("lt,t,pt,xt->lpx", S, w, B, np.asarray(F, complex)), I)
            n = int(sel.sum())
            if tensor:
                dV = es("bce...,c->be...", ge["dg"], V)  # d_e V_b
                e4 = np.eye(4)
                G1 = (es("b...,ae->abe...", Vl, e4) + es("a...,be->abe...", Vl, e4)) / 2
                G0 = es("Aa,Bb,ab...->AB...", EV, EV, (es("ba...->ab...", dV) + dV) / 2)
                G1 = es("Aa,Bb,abe...,ie...->ABi...", EV, EV, G1, ge["dy"])
                m2 = es("Ce,Df,ef...->CD...", EC, EC, Mc)
                Lt, Lx, L0 = (np.zeros((nf, len(ls), n), complex) for _ in range(3))
                Rt, Rx, R0, R1 = (np.zeros((len(ls), nf, n), complex) for _ in range(4))
                dM = (df[q] - es("e...,cd...->cde...", dV[q], Mc)) / Vl[q]  # d_e M^{cd}
                X_x = np.moveaxis(np.linalg.inv(np.moveaxis(np.asarray(ge["dy"], float), (0, 1), (-2, -1))), (-2, -1), (0, 1))[:, 1]  # dX^e/dx at fixed tau, theta, phi
                d2 = es("Ce,Df,efg...,g...->CD...", EC, EC, dM, X_x)
                for i, (i0, i1, mu, li) in enumerate(md.blk):
                    if i1 == i0:
                        continue
                    A, B = (IDX[t] for t in COMP[i])
                    Lt[i0:i1] = left(-2 * Si * x**2 * G1[A, B, 0], (md.B[i], S))
                    Lx[i0:i1] = left(-2 * Si * G1[A, B, 1], (md.B[i], S))
                    L0[i0:i1] = left(-2 * Si * x * G1[A, B, 2], (md.B[i], dS)) + left(-2 * Si * x * (1j * ms * G1[A, B, 3] + G0[A, B]), (md.B[i], S))
                    mj, dj = (np.asarray(t[A, B] + (t[B, A] if A != B else 0), complex) for t in (m2, d2))
                    Rt[:, i0:i1] = right(mj / x**2, md.B[i])
                    Rx[:, i0:i1] = right(mj, md.B[i])
                    R1[:, i0:i1] = right(mj / x, md.B[i])
                    R0[:, i0:i1] = right(mj / x + dj, md.B[i])
                p = lambda A_, B_: es("plx,lqx->pqx", A_, B_)
                dCt[:, :, sel], dCx[:, :, sel], dC0[:, :, sel] = p(Lt, Rt), p(Lx, Rx), p(Lx, R0) + p(L0, R1)
            else:
                VA = es("Ab,b...->A...", EV, Vl)
                m1 = es("Ce,de...,id...->Ci...", EC, -2 * Mc, ge["dy"])
                m0 = es("Ce,cd...,ecd...->C...", EC, 2 * Mc, ge["G"])
                Ls = np.zeros((nf, len(ls), n), complex)
                Rt, Rx, R0 = (np.zeros((len(ls), nf, n), complex) for _ in range(3))
                for i, (i0, i1, mu, li) in enumerate(md.blk):
                    if i1 > i0:
                        Ls[i0:i1] = left(Si * x**2 * VA[i], (md.B[i], S))
                        Rt[:, i0:i1] = right(m1[i, 0] / x**2, md.B[i])
                        Rx[:, i0:i1] = right(m1[i, 1] / x**2, md.B[i])
                        R0[:, i0:i1] = right((m1[i, 1] / x + 1j * mu * m1[i, 3] + m0[i]) / x**2, md.B[i]) + right(m1[i, 2] / x**2, md.dB[i])
                p = lambda B_: es("plx,lqx->pqx", Ls, B_)
                dCt[:, :, sel], dCx[:, :, sel], dC0[:, :, sel] = p(Rt), p(Rx), p(R0)
        if md.E is not None:
            tr = lambda K: es("pqi,qs->psi", np.tensordot(md.R, K, (1, 0)), md.E)
            dCt, dCx, dC0 = tr(dCt), tr(dCx), tr(dC0)
        md.Ct, md.Cx, md.C0 = md.Ct + dCt, md.Cx + dCx, md.C0 + dC0


def test(a, J, g):
    from discretize import Mode, Tables

    r0, lev = 8.0, 7
    outer = [round(0.45 / 4**j, 12) for j in range(lev - 1, -1, -1)]
    m, par = (1, 0) if g.split(":")[1][0].upper() == "V" else (0, 1)
    for kind in ("gauge", "tensor"):
        ed, nc, N = (*outer, 1.0, 1.95), (24,) * lev + (32, 34, 36), (13,) * lev + (22, 24, 26)
        T0, T1 = Tables(1.0, a, r0, g.split(":")[0], 60, nc, kind, ed), Tables(1.0, a, r0, g, 60, nc, kind, ed)
        A, B, C = (Mode(t, m, J, N, parity=par) for t in (T0, T1, T0))
        add_filtered(A, J + 26, g.split(":")[1:])
        add_filtered(C, J - 1, g.split(":")[1:])
        d = lambda q: abs(getattr(A, q) - getattr(B, q)).max() / abs(getattr(B, q)).max()
        near = B.x > 1 / 200
        e = lambda q: abs(getattr(A, q) - getattr(B, q))[:, :, near].max() / abs(getattr(B, q))[:, :, near].max()
        h = lambda q: abs(getattr(C, q) - getattr(B, q)).max() / abs(getattr(B, q)).max()
        print(f"{kind} a={a} J={J} {g}: L=J+26 against the direct assembly, Ct, Cx, C0: " + " ".join(f"{d(q):.1e}" for q in ("Ct", "Cx", "C0")) + "   r<200M: " + " ".join(f"{e(q):.1e}" for q in ("Ct", "Cx", "C0"))
              + "   change by the filter L=J-1: " + " ".join(f"{h(q):.1e}" for q in ("Ct", "Cx", "C0")), flush=True)


if __name__ == "__main__":
    v = sys.argv[2:]
    test(float(v[0]) if v else 0.6, int(v[1]) if len(v) > 1 else 6, v[2] if len(v) > 2 else "HCG:V6:2:1e5:12:10:3")
