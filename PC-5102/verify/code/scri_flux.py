"""Energy and angular-momentum flux at null infinity, read off the harmonic-chart (or Lorenz-gauge) field at x=0.

With h^ = lim r h and the flat metric eta,
    dE/dt = (1/32 pi) oint [ d_tau h^ . d_tau h^ - (1/2) (d_tau tr h^)^2 ] dOmega,      dL/dt = -(1/32 pi) oint [ d_tau h^ . d_phi h^ - ... ] dOmega .
In a gauge of Lorenz type  k^b d_tau hbar_ab = 0 at null infinity (k: outgoing null vector), so the bracket is the square of the transverse-traceless part.
tt=True computes that part itself, from the components of h^ tangential to the sphere.  A gauge vector xi = O(1/r) changes r h at null infinity only by k_a zeta_b + k_b zeta_a, which has
no tangential components, so this form is unaffected by large gauge waves and needs no gauge condition (solution.md, Sec. 5.3.2).
Main program, circular orbits: for every m of data/td the flux at infinity, and the energy absorbed by the hole as the difference between the work of the
local self-force (from assemble_td.py, closed-form recoil removed) and the flux at infinity, both against the Teukolsky fluxes of reference_flux.py.
usage: scri_flux.py a r0 J"""

import os
import sys

import numpy as np
from discretize import Mode, cached_tables, legendre
from freq import EDGES, NC, NN
from orbit import circular

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
WEIGHT = {"T": -1, "Z": 1, "+": 2, "-": 2}  # contraction with eta^{-1} of a component with its complex conjugate
TRACE = {("T", "T"): -1, ("Z", "Z"): 1, ("+", "-"): 4, ("-", "+"): 4}


class ScriFlux:
    """ScriFlux(md)(u, v) -> (E, L) flux of the modes +m and -m together, from the state (u, v=d_tau u)"""

    def __init__(self, md, tt=False):
        self.md, self.q = md, np.zeros((md.nf, md.nf))
        if tt:
            ct, w = np.polynomial.legendre.leggauss(max(max(ls, default=0) for _, _, _, ls in md.blk) + 6)
            o = np.ones_like(ct)
            th = {"T": 0 * o, "+": ct, "-": ct, "Z": -np.sqrt(1 - ct * ct)}  # components of e_theta and (up to a factor i) e_phi, without e^(+-i phi)
            ph = {"T": 0 * o, "+": o, "-": -o, "Z": 0 * o}
            plus, cross = np.zeros((md.nf, len(ct))), np.zeros((md.nf, len(ct)))  # (h_theta,theta - h_phi,phi)/2 and h_theta,phi / i of every channel
            for (i0, i1, mu, ls), (A, B) in zip(md.blk, md.comps):
                if ls:
                    f = legendre(mu, ls, ct)[0] * (1 if A == B else 2)
                    plus[i0:i1] = f * (th[A] * th[B] + ph[A] * ph[B]) / 2
                    cross[i0:i1] = f * (th[A] * ph[B] + ph[A] * th[B]) / 2
            self.q = ((plus * w) @ plus.T + (cross * w) @ cross.T) / (4 if md.m else 8)
            return
        tr = {}
        for (i0, i1, _, ls), (A, B) in zip(md.blk, md.comps):
            for i, l in zip(range(i0, i1), ls):
                self.q[i, i] += (1 if A == B else 2) * WEIGHT[A] * WEIGHT[B]
                if (A, B) in TRACE:
                    tr.setdefault(l, []).append((i, TRACE[A, B]))
        for t in tr.values():
            for i, x in t:
                for j, y in t:
                    self.q[i, j] -= 0.5 * x * y
        self.q *= 1 / 8 if md.m else 1 / 16

    def __call__(self, u, v):
        U, V = (self.md.expand(z)[:, 0] for z in (u, v))
        return (V.conj() @ self.q @ V).real, self.md.m * (V.conj() @ self.q @ U).imag


if __name__ == "__main__":
    a, r0, J = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
    from assemble_td import load

    H = load(a, r0, J)[1].imag
    ref = np.load(f"{DATA}/ref_flux_r{r0}.npz", allow_pickle=True)[f"a{a}"]
    (Om, ut), tot, m1 = circular(1.0, a, r0), np.zeros(2), min(J - 6, len(ref) - 1)
    print(
        f"a={a} r0={r0} J={J}, time-domain runs.  m: energy flux at infinity, rel. difference to pybhpt | energy flux into the hole, same from pybhpt, rel. difference"
    )
    for m in range(1, m1 + 1):
        z = np.load(f"{DATA}/td/HCG_a{a}_r{r0}_J{J}/m{m}.npz")
        md = Mode(cached_tables(1.0, a, r0, "HCG", nth=max(48, J + 20), nc=NC, edges=EDGES), m, J, NN)
        E = ScriFlux(md, tt=True)(z["u"], z["v"])[0]
        hor = m * Om * H[m, : J - 5].sum() / ut - E
        tot += E, hor
        if m <= 8:
            print(f"   m={m:2d}: {E:.12e} {E / ref[m, 0] - 1:+.1e} | {hor:+.6e} {ref[m, 1]:+.6e} {hor / ref[m, 1] - 1:+.0e}")
    print(
        f"   sum m<={m1}: {tot[0]:.12e} {tot[0] / ref[:, 0].sum() - 1:+.1e} | {tot[1]:+.6e} {ref[:, 1].sum():+.6e} {tot[1] / ref[:, 1].sum() - 1:+.0e}"
    )
