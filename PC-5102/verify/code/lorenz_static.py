"""m=0 in the Lorenz gauge (solution.md, Theorems 6 and 7), circular orbits, without time evolution.

xi = kappa (T d_T - M grad r) + b tau omega + s omega + xi_s,   box xi_a = -H_a[h],   h = stationary harmonic-chart field, unperturbed hole.
One bordered static solve gives b for the two sources -H[h] and -(box(T d_T) - M box(grad r)):
  * kappa=0:  b_H is the growth rate of the retarded Lorenz-gauge field;  closed form  c = 2 mu (E - 1/u^t) = 2 mu Omega L
  * b_k is the horizon mean -2M;   stationarity needs kappa = -b_H/b_k = c/(2M), and then h_tt -> -2 kappa.
The multiple s of omega is free; it is fixed here by requiring that h(chi,chi), chi = d_t + Omega_H d_phi, has zero mean over the horizon
(for a=0 this is equivalent to t -> -t symmetry of the field).
(The gradient term M grad r only makes the field components smaller; it can be absorbed in xi_s.)
solve(..., evolved=True) takes h and xi from the end of the evolution run_m0.py instead of the static solution (Corollary 12); used by lorenz_force_a0.py.
usage: lorenz_static.py a r0 J"""

import os
import sys

import numpy as np
from blocksolve import BlockLU
from charges import Charges
from coeffs import EV, geometry
from discretize import LocalMap, Mode, bary, cached_tables
from freq import EDGES, NC, NN, elements, static_solve
from orbit import circular, jump_vector
from run_m0 import EDGES as EDGES0, NC as NC0, NN as N0
from selfforce import metric_eq, xir_modes

LD = np.longdouble
HERE = os.path.dirname(os.path.abspath(__file__))


def evolved_state(a, r0, J, O, W):
    """final state of the evolution run_m0.py: file, growth rate b of xi read off d xi/d tau, and xi - b tau omega   (W: channel vector of omega on the grid O)"""
    z = np.load(f"{HERE}/../data/td/HCG_a{a}_r{r0}_J{J}/m0.npz")
    W, near = W.reshape(-1), np.broadcast_to(O.x >= 0.01, (O.nq, O.nx)).reshape(-1)  # r <= 100
    b = (np.vdot(W[near], z["xit"][near]) / np.vdot(W[near], W[near])).real
    return z, b, z["xi"] - b * z["t"][-1] * W, near


def one_form_vec(o, fun):
    """channel vector of r*W_A for a closed-form stationary axisymmetric one-form W_a(r, cos theta, geometry), chart components at phit=0"""
    tab = o.tab
    st = np.concatenate([[0], np.cumsum([len(v) for v in tab.xs])])
    R, C = np.meshgrid(1 / np.asarray(np.concatenate(tab.xs), LD), tab.ct, indexing="ij")
    W = fun(R, C, geometry(R, C, tab.M, tab.a)) * R
    f = np.einsum("Aa,a...->A...", EV, W).astype(complex)
    parts = [np.einsum("xc,Ac...->Ax...", bary(tab.xs[d], o.x[o.dom == d]), f[:, st[d] : st[d + 1]]) for d in range(len(tab.xs))]
    return o.project(np.concatenate(parts, axis=1))


def coulomb(a):
    """omega = (r/Sigma)(dv - a sin^2 dphit) + (r_+ - r)/Delta dr   (dv = dT + (1+2M/(r-r_-)) dr)"""
    rm = 1 - np.sqrt(1 - a * a)

    def f(R, C, ge):
        dr, dphi = -R * R * ge["dy"][1], ge["dy"][3]
        dT = np.zeros_like(dr)
        dT[0] = 1
        return (R / ge["Sigma"]) * (dT + dr * (1 + 2 / (R - rm)) - a * (1 - C * C) * dphi) - dr / (R - rm)

    return f


def rescaling_source(a):
    """Sigma * [box(T k) - M box(grad r)]_a with k = d_T:  box(T k)_a = 2 g^{Tb} nabla_b k_a (box T = 0, box k = 0),  box(grad r) = grad(box r) = grad(2(r-M)/Sigma)"""

    def f(R, C, ge):
        dg, gi, Sg = ge["dg"], ge["gi"], ge["Sigma"]  # dg[a,b,c] = d_c g_ab
        F = np.zeros((4,) + R.shape, LD)
        for p in range(4):
            for b in range(4):
                F[p] += gi[0, b] * (dg[p, 0, b] - dg[b, 0, p])
        dr, dth = -R * R * ge["dy"][1], ge["dy"][2]
        dSigma = 2 * R * dr - 2 * a * a * C * np.sqrt(1 - C * C) * dth
        return Sg * F - 2 * dr + 2 * (R - 1) / Sg * dSigma

    return f


def solve(a, r0, J, verbose=True, evolved=False):
    nc, edges, N = (NC0, elements(a, r0, EDGES0[:3]), N0) if evolved else (NC, EDGES, NN)

    def tb(g, k):
        return cached_tables(1.0, a, r0, g, nth=max(48, J + 20), nc=nc, edges=edges, kind=k)

    md, O = Mode(tb("HCG", "tensor"), 0, J, N), Mode(tb("LG", "oneform"), 0, J, N)
    Om, ut = circular(1.0, a, r0)
    J0 = jump_vector(md, r0)
    u, _ = static_solve(md, -md.jump_forcing(J0, static=True)[1])
    w = one_form_vec(O, coulomb(a))
    M1w = 0.5 * (O.pencil(1.0) @ w - O.pencil(-1.0) @ w)  # box(tau omega) = M1 omega, because box(omega) = 0
    res = abs(O.pencil(0.0) @ w).max()
    rhs = np.array([-LocalMap(tb("-", "H"), O, md)(u), -one_form_vec(O, rescaling_source(a))]).T
    rows = [p * O.nx for p, l in enumerate(O.lq) if l == 0]  # regularity rows at x=0
    rhs[rows], M1w[rows] = 0.0, 0.0
    C = np.random.default_rng(5).standard_normal((1, O.n)) / np.sqrt(O.n)
    lu = BlockLU(O, 0.0, static=True, border=(M1w[:, None], C))
    (xh, bh), (xk, bk) = (lu.solve(rhs[:, i]) for i in (0, 1))
    g = geometry(np.array([r0]), np.array([0.0]), 1.0, a)["g"][..., 0].astype(float)
    En = -(ut * g @ np.array([1, -Om * a, Om * (r0 - 1), 0]))[0]
    c, bh, bk = 2 * (En - 1 / ut), bh[0].real, bk[0].real
    z = None
    if evolved:
        z, bh, xh, _ = evolved_state(a, r0, J, O, w)
        u = z["u"]
    kap = -bh / bk
    if verbose:
        print(f"a={a} r0={r0} J={J}: residual of box(omega)=0: {res:.0e}")
        print(f"   growth rate b_H={bh:.12f}   closed form 2(E-1/u^t)={c:.12f}   difference {bh - c:+.0e}")
        print(f"   b_k={bk:.12f}   closed form -2M")
        print(f"   kappa={kap:.12f}   closed form (E-1/u^t)/M={c / 2:.12f}   (E={En:.10f})")
    return dict(md=md, O=O, u=u, xi=xh + kap * xk, w=w, kap=kap, c=c, En=En, ut=ut, Om=Om, bh=bh, bk=bk, J0=J0, tb=tb, z=z)


def frame(r, ct, a):
    """columns: chart components at phit=0 of the Boyer-Lindquist vectors d_t, Delta d_r, d_theta, d_phi"""
    st, D, rm = np.sqrt(1 - ct**2), r * r - 2 * r + a * a, 1 - np.sqrt(1 - a * a)
    o, z = np.ones_like(ct), 0 * ct
    dt, dphi = np.array([o, z, z, z]), np.array([z, -a * st, (r - 1) * st, z])
    dr_ingoing = np.array([-(1 + 2 / (r - rm)) * o, st, z, ct])
    dth = np.array([z, (r - 1) * ct, a * ct, -(r - 1) * st])
    return np.array([dt, D * dr_ingoing + (r * r + a * a) * dt + a * dphi, dth, dphi])


def hess_r(r, ct, a):
    """nabla_m nabla_n r contracted with the frame above; = -Gamma^r_{mn} of the ingoing Kerr metric"""
    n, s = len(ct), np.sqrt(1 - ct**2)
    s2, Sg, D = s**2, r * r + a * a * ct**2, r * r - 2 * r + a * a
    H, Hr, Ht = 2 * r / Sg, 2 / Sg - 4 * r * r / Sg**2, 4 * r * a * a * ct * s / Sg**2
    dg = np.zeros((4, 4, 4, n))  # dg[i,j,k] = d_k g_ij, coordinates (v, r, theta, phit)
    for k, Hk in ((1, Hr), (2, Ht)):
        dg[0, 0, k] += Hk
        dg[0, 3, k] += -Hk * a * s2
        dg[3, 3, k] += Hk * a * a * s2**2
    dg[0, 3, 2] += -2 * H * a * s * ct
    dg[1, 3, 2] = -2 * a * s * ct
    dg[2, 2, 1], dg[2, 2, 2] = 2 * r, -2 * a * a * ct * s
    dg[3, 3, 1] += 2 * r * s2
    dg[3, 3, 2] += (r * r + a * a) * 2 * s * ct + 4 * H * a * a * s**3 * ct
    dg[3, 0], dg[3, 1] = dg[0, 3], dg[1, 3]
    gr = np.array([(r * r + a * a) / Sg, D / Sg, 0 * ct, a / Sg])  # g^{r l}
    G = np.array(
        [[-0.5 * sum(gr[l] * (dg[l, j, i] + dg[l, i, j] - dg[i, j, l]) for l in range(4)) for j in range(4)] for i in range(4)]
    )
    F = np.array([[1, 0, 0, 0], [r * r + a * a, D, 0, a], [0, 0, 1, 0], [0, 0, 0, 1.0]])
    return np.einsum("mi,nj,ijp->mnp", F, F, G)


def assemble(S, a, nodes):
    """stationary Lorenz-gauge field at radial nodes: list of (r, h for s=0 without the term -2 M kappa Hess r, L_omega g)"""
    md, O = S["md"], S["O"]
    lie = LocalMap(S["tb"]("-", "lie"), md, O)
    hx, hw = lie(S["xi"]), lie(S["w"])
    C, ct, out = Charges(md, nodes), md.tab.ct, []
    for ix, (r, gd) in zip(C.nodes, C.L):
        k = np.array(geometry(np.full(len(ct), r), ct, 1.0, a)["g"], float)[0]
        dT = np.zeros_like(k)
        dT[0] = 1
        h = C.fields(S["u"] + hx, 0 * hx, ix, gd)[0] + S["kap"] * (
            np.einsum("ap,bp->abp", dT, k) + np.einsum("ap,bp->abp", k, dT)
        )
        out.append((r, h, C.fields(hw, 0 * hw, ix, gd)[0]))
    return out


def horizon_fix(S, a, r0):
    """s, the variation of h(chi,chi) and of (L_omega g)(chi,chi) over the horizon, and the mean of the latter"""
    md, ct = S["md"], S["md"].tab.ct
    r, h, hw = assemble(S, a, [md.nx - 1])[0]
    E, OH = frame(r, ct, a), a / (r * r + a * a)
    chi, c = E[0] + OH * E[3], np.array([1, 0, 0, OH])
    q = lambda t: np.einsum("ap,bp,abp->p", chi, chi, t).real
    hc = q(h) - 2 * S["kap"] * np.einsum("m,n,mnp->p", c, c, hess_r(r, ct, a))
    wc = q(hw)
    w = md.tab.w / 2
    return -(w @ hc) / (w @ wc), np.ptp(hc), np.ptp(wc), w @ wc


def closed_H(a, r0):
    """(u^t)^2 k^a k^b (L_X g)_ab along k = d_t + Omega d_phi for X = T d_T - M grad r: value and r-derivative at r0"""
    Om, ut = circular(1.0, a, r0)

    def f(r):
        g, d = metric_eq(a, r)
        return ut**2 * (2 * (g[0] + Om * g[1]) - (r * r - 2 * r + a * a) / r**2 * (d[0] + 2 * Om * d[1] + Om**2 * d[2]))

    e = 1e-3
    return f(r0), (8 * (f(r0 + e) - f(r0 - e)) - (f(r0 + 2 * e) - f(r0 - 2 * e))) / (12 * e)


def lorenz_shift(S, a, r0, J, s):
    """m=0 contributions to H^Lorenz - H: l-modes of xi^r for the static part, and (value, r-derivative) of the kappa part"""
    X = xir_modes(S["O"], S["O"].interface(S["xi"] + s * S["w"]), r0, J, a).real
    return X, S["kap"] * np.array(closed_H(a, r0))


if __name__ == "__main__":
    a, r0, J = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
    S = solve(a, r0, J)
    md, ct = S["md"], S["md"].tab.ct
    s, v1, v2, wc = horizon_fix(S, a, r0)
    kH = np.sqrt(1 - a * a) / (2 * (1 + np.sqrt(1 - a * a)))
    print(
        f"   s={s:.10f};  on the horizon h(chi,chi) varies by {v1:.1e}, (L_omega g)(chi,chi)={wc:.10f} (closed form -kappa_H/M={-kH:.10f}) varies by {v2:.0e}"
    )
    nodes = [md.outer[3], md.outer[len(md.outer) // 2], md.outer[-4], md.inner[4], md.inner[-6], md.nx - 1]
    for r, h, hw in assemble(S, a, nodes):
        E = frame(r, ct, a)
        tb = lambda q: np.einsum("map,nbp,abp->mnp", E, E, q).real
        hb = tb(h) - 2 * S["kap"] * hess_r(r, ct, a) + s * tb(hw)
        print(
            f"   r={r:9.3f}: h_tt in [{hb[0, 0].min():.6f}, {hb[0, 0].max():.6f}];  t-phi odd parts: |Delta h_tr|<{abs(hb[0, 1]).max():.0e}, |h_tth|<{abs(hb[0, 2]).max():.0e},"
            f" Delta h_rphi/sin^2 in [{(hb[3, 1] / (1 - ct**2)).min():.6f}, {(hb[3, 1] / (1 - ct**2)).max():.6f}]"
        )
    r1 = 1 / md.x[nodes[0]]
    print(
        f"   h_tt at infinity: -2 kappa={-2 * S['kap']:.9f};  -2 kappa + 2E/r at the outermost node listed: {-2 * S['kap'] + 2 * S['En'] / r1:.6f}"
    )
