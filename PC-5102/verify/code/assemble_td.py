"""Benchmarks of the time-domain runs of one spin (circular equatorial orbit).

Reads data/td/HCG_a{a}_r{r0}_J{J}/m*.npz (production.py, run_m0.py) and data/fd/HCG_a{a}_r{r0}_J{J}.npz (freq.py) and prints
  * mode by mode, the largest difference between the evolved field and the periodic/stationary solution of the same discrete equations,
  * the redshift Delta z against arXiv:2611.05259 and the energy flux against the Teukolsky code pybhpt (reference_flux.py).
Two closed-form contributions of the switch-on are removed, without any fit (solution.md, Theorem 3):
  m=0: the change delta J_H of the hole's spin;   m=1: the recoil (beta, d) left over by the finite switch-on width.
usage: assemble_td.py a r0 J"""

import os
import sys

import numpy as np
from blocksolve import BlockLU
from charges import Charges
from discretize import Mode, cached_tables
from evolve import TurnOn
from exact_modes import exact
from freq import NC, NN, elements, report
from orbit import circular, hkk_modes
from secular import deltaJ_circular, recoil_circular

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")


def grid(a, r0, J, m):
    return Mode(cached_tables(1.0, a, r0, "HCG", nth=max(48, J + 20), nc=NC, edges=elements(a, r0)), m, J, NN)


def spin_change_modes(a, r0, J):
    """l-modes of H for the zero mode d_a g|_X / M (delta M=0, delta J=1), from the kernel of the discrete static operator"""
    md = grid(a, r0, J, 0)
    rng = np.random.default_rng(0)
    B, C = rng.standard_normal((md.n, 2)), rng.standard_normal((2, md.n)) / np.sqrt(md.n)
    lu = BlockLU(md, 0.0, static=True, border=(B, C))
    K = [lu.solve(np.zeros(md.n), np.eye(2)[i])[0] for i in (0, 1)]
    Q = np.array([Charges(md, [md.nx - 1])(k)[0] for k in K]).T
    c = np.linalg.solve(Q, [0.0, 1.0])
    return hkk_modes(md, md.interface(c[0] * K[0] + c[1] * K[1]), r0, J)


def recoil_modes(a, r0, J, w, t):
    """l-modes of H, times e^{i Omega t}, for the closed-form recoil field at time t after a switch-on of width w"""
    md = grid(a, r0, J, 1)
    beta, d = recoil_circular(a, r0, TurnOn(w))
    b0, b1 = exact(md, "boost")
    u = -beta * (b0 + t * b1) - d * exact(md, "trans")[0]
    return hkk_modes(md, md.interface(u), r0, J) * np.exp(1j * circular(1.0, a, r0)[0] * t), beta, d


def load(a, r0, J):
    """corrected l-modes H[m, l] of the time-domain runs, and the messages"""
    d = f"{DATA}/td/HCG_a{a}_r{r0}_J{J}"
    ms = [m for m in range(J + 1) if os.path.exists(f"{d}/m{m}.npz")]
    H, raw, msg = np.zeros((J + 1, J + 1), complex), np.zeros((J + 1, J + 1), complex), []
    for m in ms:
        z = np.load(f"{d}/m{m}.npz")
        raw[m] = H[m] = z["H"][-1].astype(complex)
        if m == 0:
            q, dJ = z["q"][-1], deltaJ_circular(a, r0)
            H[0] -= dJ * spin_change_modes(a, r0, J)
            k = np.argmin(abs(z["t"] - 2.4e4))
            msg.append(
                f"m=0: final time {z['t'][-1]:.4g}M, |u|={z['umax'][-1]:.6f} (at {z['t'][k]:.3g}M: {z['umax'][k]:.6f}), |xi|={z['ximax'][-1]:.3e};"
                f" hole dM={q[2, 0]:+.1e}, dJ={q[2, 1]:+.9e} (at {z['t'][k]:.3g}M: {z['q'][k, 2, 1]:+.9e}; closed form {dJ:+.9e});"
                f" outside E={q[0, 0]:.10f}, J={q[0, 1]:.10f}"
            )
        if m == 1:
            h, beta, off = recoil_modes(a, r0, J, z["par"][-2], z["t"][-1])
            H[1] -= h
            msg.append(
                f"m=1: closed-form recoil left over by the switch-on: |beta|={abs(beta):.1e}, |d|={abs(off):.1e}, contribution to H {abs(h).max():.1e}"
            )
    return ms, H, raw, msg


if __name__ == "__main__":
    a, r0, J = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
    L = J - 6
    ms, H, raw, msg = load(a, r0, J)
    fd = np.load(f"{DATA}/fd/HCG_a{a}_r{r0}_J{J}.npz")["H"]
    print(f"a={a} r0={r0} J={J}, modes m={ms[0]}..{ms[-1]} ({len(ms)} of {L + 1})")
    print("\n".join("  " + s for s in msg))
    diff = {m: abs(H[m] - fd[m])[m : L + 1].max() for m in ms}
    print("  max_l |H_td - H_fd|:", " ".join(f"{m}:{v:.1e}" for m, v in diff.items()))
    print(f"  (m=1 before the subtraction: {abs(raw[1] - fd[1])[1:L + 1].max():.1e})")
    if ms == list(range(L + 1)):
        ref = np.load(f"{DATA}/ref_flux_r{r0}.npz", allow_pickle=True)[f"a{a}"].sum()
        for name, h in (("TIME DOMAIN     ", H), ("FREQUENCY DOMAIN", fd)):
            _, F = report(h, a, r0, J, name)
            print(f"    flux relative to pybhpt {ref:.12e}:", " ".join(f"{f / ref - 1:+.1e}" for f in F))
