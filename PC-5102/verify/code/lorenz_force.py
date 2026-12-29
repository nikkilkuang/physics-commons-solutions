"""Radial self-force in the Lorenz gauge on Kerr from the harmonic-chart field and the recovered gauge vector, against arXiv:2611.03888.

m=0: the field that is regular on the horizon (including the bifurcation sphere) AND asymptotically flat ("Berndtson-type completion"),
  h = h0 + dM k_M + dJ k_J + L_xi g,   box xi_a = -H_a[h0 + dM k_M + dJ k_J],   xi stationary,
h0 = static harmonic-chart field with unperturbed hole, k_M, k_J = static harmonic-chart perturbations with (dM,dJ) = (1,0), (0,1).
The unknowns are (dM, dJ, s), s = multiple of omega.  One equation: no term tau*omega,  b_H + dM b_M + dJ b_J = 0  (b_M=2, b_J=0);  the rest by least squares from
the vanishing of h_tr, h_t theta, h_phi r, h_phi theta (Boyer-Lindquist).   Closed form (solution.md, Corollary 10):
  dM = -mu Om L,   dJ = -2 a mu Om L - (r_+/2)(r_+ - r_-)^2 kappa2       <=>   surface gravity and angular velocity of the hole are unperturbed.
Force:  F_r = (1/2) sum_l ( <d_r H_l> - B' ) + (1/2)(u^t)^2 (k.k)'' xi^r ,  F^r = (Delta/r0^2) F_r,   H=(u^t)^2 h_ab k^a k^b,  <> = mean of the one-sided derivatives
  source=fd: static solution for m=0, periodic solutions of the discrete equations for m>=1
  source=td: everything from the time-domain runs: m=0 from run_m0.py plus the exact homogeneous solution that removes its growth (Corollary 12),
    m>=1 from production.py, without the closed-form recoil left over by the finite switch-on width (m=1)
usage: lorenz_force.py a r0 J [fd|td] [nproc]"""

import os
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from blocksolve import BlockLU
from charges import Charges
from coeffs import geometry
from discretize import LocalMap, Mode, cached_tables, limit_threads
from freq import EDGES, NC, NN, Bterm, elements, regular, static_solve
from lorenz_static import coulomb, evolved_state, frame, one_form_vec
from orbit import circular, jump_vector
from run_m0 import EDGES as EDGES0, NC as NC0, NN as N0
from secular import deltaJ_circular
from selfforce import B_dr, d2kk, dH_modes, recoil_interface, xir_modes

HERE = os.path.dirname(os.path.abspath(__file__))
# (a, r0): F^r, its uncertainty, F^t, its uncertainty; Tables "results_a06", "redshift_spins" and "results_spins" of arXiv:2611.03888 (mu=M=1)
LEATHER = {
    (-0.6, 8.0): (3.2608418e-2, 1.6e-8, None, None),
    (0.0, 8.0): (2.7020117e-2, 1.3e-8, -3.30739750955e-4, 1.1e-14),
    (0.6, 8.0): (2.3880872e-2, 1.1e-8, -2.50305114e-4, 1.3e-11),
    (0.9, 8.0): (2.2963101e-2, 1.0e-8, -2.20898033e-4, 7.4e-11),
    (-0.6, 9.0): (2.46996449e-2, 8.3e-9, -2.15903328e-4, 4.1e-11),
    (-0.6, 10.0): (1.95210436e-2, 5.0e-9, -1.13471243e-4, 1.1e-11),
    (0.0, 7.0): (3.5399779e-2, 2.6e-8, -7.41112784891e-4, 2.1e-14),
    (0.0, 10.0): (1.74327562e-2, 4.7e-9, -9.19075772023e-5, 3.2e-15),
    (0.6, 5.0): (5.220687e-2, 1.3e-7, -3.4878808e-3, 1.1e-9),
    (0.6, 6.0): (3.8944289e-2, 4.4e-8, -1.21799936e-3, 1.6e-10),
    (0.6, 7.0): (3.0059985e-2, 2.0e-8, -5.17052935e-4, 1.2e-11),
    (0.6, 10.0): (1.61037560e-2, 4.6e-9, -7.6317158e-5, 1.1e-11),
    (0.6, 15.0): (7.6858462e-3, 1.8e-9, -9.2707350e-6, 2.4e-12),
    (0.9, 6.0): (3.6635495e-2, 3.7e-8, -9.86683464e-4, 6.9e-11),
    (0.9, 10.0): (1.56675792e-2, 4.6e-9, -7.0084080e-5, 3.3e-11),
}


def tables(a, r0, J, nc=NC, edges=EDGES):
    return lambda g, k: cached_tables(1.0, a, r0, g, nth=max(48, J + 20), nc=nc, edges=edges, kind=k)


def closed(a, r0):
    """kappa1, kappa2 (Theorem 9) and dM, dJ (Corollary 10)"""
    Om, ut = circular(1.0, a, r0)
    q, rp = np.sqrt(1 - a * a), 1 + np.sqrt(1 - a * a)
    k1, k2 = ut / r0 * (1 - a * a * Om**2 * (r0 + 1)), ut * Om / r0 * (2 - a * Om * (r0 + 2))
    dM = -(k1 - 2 * a * k2)
    return k1, k2, dM, 2 * a * dM - 0.5 * rp * (2 * q) ** 2 * k2


def completion(a, r0, J, verbose=True, evolved=False):
    """m=0 part: l-modes of H, one-sided d_r H and xi^r at the particle.  evolved=True: h0 and xi are not the static solutions but the final state of the
    evolution run_m0.py (grid of that run); its gauge vector grows like b tau omega, with b read off from d xi/d tau, and the same homogeneous solutions are added"""
    N, kw = (N0, dict(edges=elements(a, r0, EDGES0[:3]), nc=NC0)) if evolved else (NN, {})
    tb = tables(a, r0, J, **kw)
    md, O = Mode(tb("HCG", "tensor"), 0, J, N), Mode(tb("LG", "oneform"), 0, J, N)
    u, info = static_solve(md, -md.jump_forcing(jump_vector(md, r0), static=True)[1])
    K = np.array(info["kernel"]).T
    Q = np.array([Charges(md, [md.nx - 1])(k)[0] for k in K.T]).T  # (dM, dJ) of the kernel elements
    K = K @ np.linalg.inv(Q)
    w = one_form_vec(O, coulomb(a))
    M1w = 0.5 * (O.pencil(1.0) @ w - O.pencil(-1.0) @ w)
    Hm = LocalMap(tb("-", "H"), O, md)
    rhs = -np.array([Hm(u), Hm(K[:, 0]), Hm(K[:, 1])]).T
    rows = [p * O.nx for p, l in enumerate(O.lq) if l == 0]  # regularity rows at x=0
    rhs[rows], M1w[rows] = 0.0, 0.0
    C = np.random.default_rng(5).standard_normal((1, O.n)) / np.sqrt(O.n)
    lu = BlockLU(O, 0.0, static=True, border=(M1w[:, None], C))
    x, b = zip(*(lu.solve(rhs[:, i]) for i in range(3)))
    x, b = list(x), np.array([q[0].real for q in b])
    if evolved:
        z, rate, d, near = evolved_state(a, r0, J, O, w)
        W, static = w.reshape(-1), x[0].reshape(-1)
        k = np.vdot(W[near], (d - static)[near]) / np.vdot(W[near], W[near])  # the multiple of omega in the static solution is arbitrary
        print(f"a={a} r0={r0} J={J}: evolved m=0 field at tau={z['t'][-1]:.0f}: growth rate {rate:.12f} (static problem {b[0]:.12f}); max|xi|={abs(z['xi']).max():.3e};")
        print(f"   xi - rate tau omega = static solution + multiple of omega + rest: largest rest {abs((d - static - k * W)[near]).max():.1e} of {abs(d[near]).max():.2f} (r<=100)")
        u, x[0], b[0] = z["u"], d, rate
    lie, ct = LocalMap(tb("-", "lie"), md, O), md.tab.ct
    A = [u + lie(x[0]), K[:, 0] + lie(x[1]), K[:, 1] + lie(x[2]), lie(w)]
    rr = 1 / md.x[1:]
    ids = [int(np.argmin(abs(rr - f * r0))) + 1 for f in (12.0, 5.0, 2.5, 1.6, 0.6)] + [
        int(np.argmin(abs(rr - (md.tab.rp + d)))) + 1 for d in (0.6, 0.15, 0.0)
    ]
    ch, rowsL = Charges(md, sorted(set(ids))), []
    st = np.sqrt(1 - ct**2)
    for ix, (r, gd) in zip(ch.nodes, ch.L):
        E = frame(r, ct, a)
        f = [np.einsum("map,nbp,abp->mnp", E, E, ch.fields(q, 0 * q, ix, gd)[0]).real for q in A]
        f = [f[0] - b[0] / b[1] * f[1], f[2] - b[2] / b[1] * f[1], f[3]]  # eliminates dM = -(b_H + dJ b_J)/b_M
        rowsL.append([np.concatenate([q[0, 1], q[0, 2], q[3, 1] / st, q[3, 2] / st]) / r**2 for q in f])
    v = [np.concatenate([q[i] for q in rowsL]) for i in range(3)]
    (dJ, s), *_ = np.linalg.lstsq(np.array(v[1:]).T, -v[0], rcond=None)
    dM = -(b[0] + dJ * b[2]) / b[1]
    left = abs(v[0] + dJ * v[1] + s * v[2]).max()
    k1, k2, cM, cJ = closed(a, r0)
    cJ -= deltaJ_circular(a, r0) if evolved else 0.0  # the switch-on has already changed the spin of the hole
    if verbose:
        print(f"a={a} r0={r0} J={J}: m=0 completion regular at the horizon and at infinity")
        print(f"   growth rates of xi for h0, k_M, k_J: {b[0]:.12f}, {b[1]:.12f}, {b[2]:+.1e}   closed forms 2 Om L={-2 * cM:.12f}, 2, 0")
        print(f"   dM={dM:.12f}  closed form -Om L      ={cM:.12f}  difference {dM - cM:+.1e}")
        print(
            f"   dJ={dJ:.12f}  closed form            ={cJ:.12f}  difference {dJ - cJ:+.1e}   (largest odd component left {left:.1e}, at dJ=s=0: {abs(v[0]).max():.1e})"
        )
    ut_, xi = u + dM * K[:, 0] + dJ * K[:, 1], x[0] + dM * x[1] + dJ * x[2] + s * w
    if evolved:  # stored one-sided derivatives of the evolved field
        dx = z["uIx"] + sum(k * md.interface_dx(K[:, i], 0 * ut_, 0 * ut_) for i, k in enumerate((dM, dJ)))
    else:
        dx = md.interface_dx(ut_, 0 * ut_, 0 * ut_)
    H, dH = dH_modes(md, md.interface(ut_), dx, r0, J)
    return H.real, dH.real, xir_modes(O, O.interface(xi), r0, J, a).real, (dM, dJ, s)


def job(q):
    """l-modes of H, d_r H and xi^r for one m >= 1"""
    a, r0, m, J, source, nth = q
    with limit_threads(nth):
        tb = tables(a, r0, J)
        md, O = Mode(tb("HCG", "tensor"), m, J, NN), Mode(tb("LG", "oneform"), m, J, NN)
        if source == "td":
            z = np.load(f"{HERE}/../data/td/HCG_a{a}_r{r0}_J{J}/m{m}.npz")
            uI, uIx, xiI = z["uI"], z["uIx"], z["xiI"][-1]  # xiI: time series
            if m == 1:  # remove the recoil left over by the finite switch-on width (closed form)
                y = recoil_interface(md, O, LocalMap(tb("-", "H"), O, md), r0, z["par"][-2], z["t"][-1])
                uI, uIx, xiI = uI - y[0], uIx - y[1], xiI - y[2]
            return *dH_modes(md, uI, uIx, r0, J), xir_modes(O, xiI, r0, J, a)
        w = m * circular(1.0, a, r0)[0]
        g1, g2 = md.jump_forcing(jump_vector(md, r0), static=False)
        u = BlockLU(md, -1j * w).solve(-(-1j * w * g1 + g2))
        xi = BlockLU(O, -1j * w).solve(-LocalMap(tb("-", "H"), O, md)(u))
        return *dH_modes(md, md.interface(u), md.interface_dx(u, -1j * w * u, -w * w * u), r0, J), xir_modes(
            O, O.interface(xi), r0, J, a
        )


if __name__ == "__main__":
    a, r0, J = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
    source = sys.argv[4] if len(sys.argv) > 4 else "fd"
    npr = int(sys.argv[5]) if len(sys.argv) > 5 else 4
    Om, ut = circular(1.0, a, r0)
    for g, k in (("HCG", "tensor"), ("LG", "oneform"), ("-", "H"), ("-", "lie")):
        tables(a, r0, J)(g, k)
    mmax = J - 6
    with ProcessPoolExecutor(npr) as ex:
        ms = ex.map(job, [(a, r0, m, J, source, max(1, 12 // npr)) for m in range(1, mmax + 1)])
        H, dH, X, (dM, dJ, s) = completion(a, r0, J, evolved=source == "td")
        if source == "td":  # the same with the static solution in place of the evolved field
            f = lambda q: ((q[1].mean(0) / 2 + 0.5 * ut**2 * d2kk(a, r0, Om) * q[2])[: J - 5].sum()) * (r0 * r0 - 2 * r0 + a * a) / r0**2
            F0, F1 = f((H, dH, X)), f(completion(a, r0, J, verbose=False))
            print(f"   m=0 part of F^r (l <= {J - 6}): evolved field {F0:.12e}, static field {F1:.12e}, difference {F0 - F1:+.1e}")
        Ft = np.zeros(J + 1)  # l-modes of F_t = sum_m m Om Im H_m (the same in every gauge)
        for m, (h, dh, xr) in enumerate(ms, 1):
            H, dH, X, Ft = H + 2 * h.real, dH + 2 * dh.real, X + 2 * xr.real, Ft + m * Om * h.imag
    B, av, L, D = B_dr(a, r0), dH.mean(0), J - 6, r0 * r0 - 2 * r0 + a * a
    pub, err, pubt, errt = LEATHER.get((a, r0), (np.nan, np.nan, None, None))
    ref = f";  published F^r={pub:.9e} +- {err:.1e} (relative {err / pub:.1e})" if pub == pub else ""
    print(
        f"   source={source}: B'={B:.12f}, (<dH_l>-B') l^2 at l=10, {L}: {(av[10] - B) * 100:.4f}, {(av[L] - B) * L * L:.4f}{ref}"
    )
    for lf, nt in (((8, L), 3), ((8, L), 4), ((8, L), 5), ((10, L), 4)):
        S, XS, HR = regular(av, B, lf, nt)[0], regular(X, 0.0, lf, nt)[0], regular(H, Bterm(1.0, a, r0), lf, nt)[0]
        F = (S / 2 + 0.5 * ut**2 * d2kk(a, r0, Om) * XS) * D / r0**2
        cmp = f"  rel. diff. {F / pub - 1:+.1e}  ({(F - pub) / err:+.2f} of the published error)" if pub == pub else ""
        print(
            f"   tail fit l={lf[0]}..{lf[1]}, {nt} terms: harmonic-chart part {S / 2 * D / r0**2:.9e}, xi^r={XS:.9e}:  F^r(Lorenz)={F:.10e}{cmp}"
        )
    up = Ft * (
        -((r0**2 + a * a) ** 2 - D * a * a) / (D * r0**2) + 2 * a / (D * r0 * Om)
    )  # F^t = g^{tt} F_t + g^{t phi} F_phi, F_phi = -F_t/Om
    print(
        "   F^t (sum over l <= 16, 20, L): "
        + ", ".join(f"{up[: k + 1].sum():.9e}" for k in (16, 20, L))
        + (
            f";  published {pubt:.10e} +- {errt:.1e}, rel. diff. "
            + ", ".join(f"{up[: k + 1].sum() / pubt - 1:+.1e}" for k in (16, 20, L))
            if pubt
            else ""
        )
    )
    if a == 0:
        print(f"   with dJ=0 (closed-form shift of arXiv:2611.03888): F^r={F + 16 * (r0 - 2) / (r0**5.5 * (r0 - 3) ** 1.5):.9e}")
