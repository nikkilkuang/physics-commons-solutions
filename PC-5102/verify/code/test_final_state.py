"""m=1 after a fast switch-on: the closed-form final state (solution.md, Theorem 3) against the time domain, nothing fitted.

    h -> h_per - beta^- L_{K_-} g - d^- L_{d_-} g
usage: test_final_state.py a r0 J h w T"""

import sys
import numpy as np
from blocksolve import BlockLU
from discretize import Mode, cached_tables
from evolve import Evolver, TurnOn
from exact_modes import exact
from freq import EDGES, NC, NN
from orbit import circular, hkk_modes, jump_vector
from secular import recoil_circular

if __name__ == "__main__":
    a, r0, J, h, w, T = (f(v) for f, v in zip((float, float, int, float, float, float), sys.argv[1:7]))
    md = Mode(cached_tables(1.0, a, r0, "HCG", nth=max(48, J + 20), nc=NC, edges=EDGES), 1, J, NN)
    Om = circular(1.0, a, r0)[0]
    g1, g2 = md.jump_forcing(jump_vector(md, r0))
    periodic = BlockLU(md, -1j * Om).solve(-(-1j * Om * g1 + g2))
    chi = TurnOn(w)
    beta, d = recoil_circular(a, r0, chi)
    U = exact(md, "trans")[0]
    b0, b1 = exact(md, "boost")
    ev = Evolver(md, h, 5)
    print(f"a={a} r0={r0} J={J} h={h} w={w}: closed form beta^-={beta:.8f}  d^-={d:.8f}")
    n = int(round(T / h))
    for i in range(n):
        F = []
        for c in ev.c:
            t = ev.t + c * h
            x, dx = chi(t), chi.d(t)
            F.append(((dx - 1j * Om * x) * g1 + x * g2) * np.exp(-1j * Om * t))
        ev.step(F)
        if (i + 1) % max(1, n // 6) == 0:
            res = ev.u - periodic * np.exp(-1j * Om * ev.t)
            sec = -beta * (b0 + ev.t * b1) - d * U
            fit = np.linalg.lstsq(np.stack([-(b0 + ev.t * b1), -U], 1), res, rcond=None)[0]
            e, s = np.abs(res - sec).max(), np.abs(res).max()
            H = hkk_modes(md, md.interface(res - sec), r0, J)[: J - 5].sum()
            print(
                f"   t={ev.t:6.0f}  |h-h_per|={s:.3e}  minus closed form: {e:.2e} (relative {e / s:.1e});"
                f" effect of the remainder on sum_l H_l1: {abs(H):.1e};  fitted beta^-={fit[0]:.8f}, d^-={fit[1]:.6f}",
                flush=True,
            )
