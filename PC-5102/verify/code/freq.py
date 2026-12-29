"""Frequency-domain solution of the same discretised equations for circular orbits (cross-check of the time-domain code), Detweiler redshift Dz,
dissipative self-force, and interface data for F_r.   usage: freq.py a r0 jmax [gauge] [nproc] [xi]   -> data/fd/{gauge}_a{a}_r{r0}_J{jmax}.npz
"""

import sys, time, os
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.special import ellipk, zeta
from discretize import *
from orbit import *
from charges import Charges
from blocksolve import BlockLU

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "fd")
EDGES, NC, NN = (0.45, 1.0, 1.95), (26, 30, 32, 34), (16, 22, 24, 26)
BENCH = {
    (-0.998, 8.0): 0.141484828,
    (-0.8, 8.0): 0.13399014563,
    (-0.6, 8.0): 0.12723224130,
    (0.0, 8.0): 0.11107483971,
    (0.6, 8.0): 0.09980690304,
    (0.8, 8.0): 0.09691323996,
    (0.998, 8.0): 0.09441078312,
    (0.9, 8.0): 0.095606380,
    (0.6, 6.0): 0.120961324,
}  # arXiv:2611.05259 (r0=8M); a=0.9 and r0=6M: arXiv:2611.03888, uncertainty 5e-8


def elements(a, r0, outer=EDGES[:1]):
    """inner boundaries r0/r of the radial elements; for an orbit close to the hole the last one is moved inwards"""
    q = r0 / (1 + np.sqrt(1 - a * a))
    return (*outer, 1.0, EDGES[2] if q > 2.5 else round(float(np.sqrt(q)), 4))


def static_solve(md, rhs, seed=0):
    """stationary m=0 problem: 2-dimensional kernel {dM, da}; bordered system, then the hole's dM and dJ are removed"""
    rng = np.random.default_rng(seed)
    n = md.n
    B = rng.standard_normal((n, 2))
    C = rng.standard_normal((2, n)) / np.sqrt(n)
    lu = BlockLU(md, 0.0, static=True, border=(B, C))
    u, mu = lu.solve(rhs)
    K = [lu.solve(np.zeros(n), np.eye(2)[i]) for i in (0, 1)]
    nd = [md.inner[len(md.inner) // 3], md.nx - 1, md.outer[-5]]
    ch = Charges(md, nd)
    q = ch(u)
    Q = np.array([ch(k)[1] for k, _ in K]).T
    c = np.linalg.solve(Q, q[1])
    u = u - c[0] * K[0][0] - c[1] * K[1][0]
    return u, dict(
        border=np.abs(mu).max(), border_ker=max(np.abs(m_).max() for _, m_ in K), charges=ch(u), kernel=[k for k, _ in K]
    )


def solve_mode(tab, m, J, N, r0):
    md = Mode(tab, m, J, N)
    Om, ut = circular(md.M, md.a, r0)
    w = m * Om
    J0 = jump_vector(md, r0)
    g1, g2 = md.jump_forcing(J0, static=(m == 0))
    info = {}
    if m == 0:
        u, info = static_solve(md, -g2)
    else:
        u = BlockLU(md, -1j * w).solve(-(-1j * w * g1 + g2))
    return md, u, J0, hkk_modes(md, md.interface(u), r0, J), info


def Bterm(M, a, r0):
    Om, ut = circular(M, a, r0)
    gpp = r0**2 + a * a + 2 * M * a * a / r0
    gtp = -2 * M * a / r0
    uph = ut * (gtp + Om * gpp)
    A = r0**2
    B = gpp + uph**2
    return 2 * (2 / np.pi) * ellipk(1 - B / A) / np.sqrt(A)


def regular(Hl, B, lfit, nt, odd=()):
    """sum_l (H_l-B) with a tail fitted to nt terms whose sums over l=0..inf vanish; odd=(p,...): and to terms (l+1/2)^-p that are present for odd l only"""
    L = lfit[1]
    l = np.arange(L + 1)
    T = []
    den = np.ones(L + 1)
    for k in range(1, nt + 1):
        den = den * (2 * l - 2 * k + 1) * (2 * l + 2 * k + 1)
        T.append(1 / den)
    far = [0.0] * nt
    for p in odd:
        T.append((l % 2) * (l + 0.5) ** -float(p))
        far.append(2.0**-p * zeta(p, 0.75))  # the sum over all odd l: l + 1/2 = 2 (k + 3/4)
    T = np.array(T)
    s = l >= lfit[0]
    sc = np.abs(T[:, s]).max(1)
    c = np.linalg.lstsq((T[:, s] / sc[:, None]).T, (Hl[: L + 1] - B)[s], rcond=None)[0] / sc
    return (Hl[: L + 1] - B).sum() - (c @ T).sum() + c @ np.array(far), c


def report(Hlm, a, r0, J, name=""):
    """redshift (several tail fits: the spread is the error estimate) and dissipative self-force"""
    Om, ut = circular(1.0, a, r0)
    Hl = Hlm[0].real + 2 * Hlm[1:].real.sum(0)
    B = Bterm(1.0, a, r0)
    b = BENCH.get((a, r0))
    L = J - 6
    res = []
    for lf, nt in (((8, L), 3), ((8, L), 4), ((8, L), 5), ((10, L), 4), ((8, L - 2), 4), ((6, L), 5)):
        HR = regular(Hl, B, lf, nt)[0] if lf[1] - lf[0] >= nt else np.nan
        res.append(-HR / ut / 2)
    m = np.arange(Hlm.shape[0])
    F = [(m[:, None] * Om * Hlm.imag)[:, : Lc + 1].sum() / ut for Lc in (12, 16, 20)]
    print(
        f"{name} a={a} r0={r0} J={J}: Dz fits:",
        " ".join("%.11f" % z for z in res),
        (f"| ref {b:.11f}, rel.diff " + " ".join("%+.1e" % (z / b - 1) for z in res)) if b else "",
        "\n    Edot=F_t/u^t (l<=12,16,20):",
        " ".join("%.11e" % f for f in F),
        flush=True,
    )
    return np.array(res), F


def job(q):
    a, r0, m, J, gauge, xi, nth = q
    with limit_threads(nth):
        tab = cached_tables(1.0, a, r0, gauge, nth=max(48, J + 20), nc=NC, edges=elements(a, r0))
        md, u, J0, H, info = solve_mode(tab, m, J, NN, r0)
        w = m * circular(1.0, a, r0)[0]
        uI, uIx = md.interface(u), md.interface_dx(u, -1j * w * u, -w * w * u)
    return m, H, uI, uIx, info.get("border"), info.get("charges")


if __name__ == "__main__":
    a, r0, J = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
    gauge = sys.argv[4] if len(sys.argv) > 4 else "HCG"
    npr = int(sys.argv[5]) if len(sys.argv) > 5 else 4
    t0 = time.time()
    cached_tables(1.0, a, r0, gauge, nth=max(48, J + 20), nc=NC, edges=elements(a, r0))
    Hlm = np.zeros((J + 1, J + 1), complex)
    d = {}
    with ProcessPoolExecutor(npr) as ex:
        for m, H, uI, uIx, bd, q in ex.map(job, [(a, r0, m, J, gauge, False, max(1, 16 // npr)) for m in range(J + 1)]):
            Hlm[m] = H
            d[f"uI{m}"], d[f"uIx{m}"] = uI, uIx
            if m == 0:
                print(
                    "m=0: border residual %.1e; charges(E,J) inside, horizon, outside:" % bd,
                    np.array2string(q.real, precision=10).replace("\n", " "),
                )
    os.makedirs(OUT, exist_ok=True)
    np.savez(f"{OUT}/{gauge}_a{a}_r{r0}_J{J}.npz", H=Hlm, **d)
    report(Hlm, a, r0, J, "FD " + gauge)
    print("time %.0f s" % (time.time() - t0))
