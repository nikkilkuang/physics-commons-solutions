"""m=1 mode: secular growth caused by a fast switch-on of the source, and its removal WITHOUT changing the evolution equations.
Protocols: 'erf'  : chi_1 = (1+erf((tau-t0)/w))/2 with a width w much shorter than the orbital period  -> net momentum deposit P != 0 -> |h| ~ (P/M) tau
           'free' : chi = [chi_1(tau) + 2 chi_1(tau-pi/Omega) + chi_1(tau-2pi/Omega)]/4 : int chi' e^{-i Omega tau} dtau has a double zero -> P=0 and no offset
Both in the harmonic-chart gauge (HCG) and in Lorenz gauge (LG).   usage: cures_m1.py a r0 J w h T [gauges]   -> data/demo/cures_a{a}_r{r0}_J{J}_w{w}.npz
"""

import copy, sys, os, numpy as np
from discretize import *
from orbit import *
from evolve import *
from freq import EDGES, NC, NN
from blocksolve import BlockLU


class MomentumFree:
    def __init__(self, w, Om, k=6.0):
        self.one = TurnOn(w, k)
        self.P = np.pi / Om
        self.t0 = self.one.t0

    def __call__(self, t):
        return 0.25 * (self.one(t) + 2 * self.one(t - self.P) + self.one(t - 2 * self.P))

    def d(self, t):
        return 0.25 * (self.one.d(t) + 2 * self.one.d(t - self.P) + self.one.d(t - 2 * self.P))


if __name__ == "__main__":
    a, r0, J, w, h, T = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), *map(float, sys.argv[4:7])
    gs = sys.argv[7].split(",") if len(sys.argv) > 7 else ["HCG", "LG"]
    Om, ut = circular(1.0, a, r0)
    out = {}
    for g in gs:
        md = Mode(cached_tables(1.0, a, r0, g, nth=max(48, J + 20), nc=NC, edges=EDGES), 1, J, NN)
        J0 = jump_vector(md, r0)
        g1, g2 = md.jump_forcing(J0)
        per = BlockLU(md, -1j * Om).solve(-(-1j * Om * g1 + g2))
        first = None
        for name, chi in (("erf", TurnOn(w)), ("free", MomentumFree(w, Om))):
            if first is None:
                first = ev = Evolver(md, h)
            else:  # the same factorisations, new initial data
                ev = copy.copy(first)
                ev.u, ev.v, ev.t = np.zeros(md.n, complex), np.zeros(md.n, complex), 0.0
            rec = []
            n = int(round(T / h))
            ev_ = max(1, n // 400)
            for i in range(n):
                F = []
                for cc in c:
                    t = ev.t + cc * h
                    x, dx = chi(t), chi.d(t)
                    F.append(((dx - 1j * Om * x) * g1 + x * g2) * np.exp(-1j * Om * t))
                ev.step(F)
                if (i + 1) % ev_ == 0:
                    p = per * np.exp(-1j * Om * ev.t)
                    rec.append(
                        (
                            ev.t,
                            np.abs(ev.u).max(),
                            np.abs(ev.u - p).max(),
                            np.abs(hkk_modes(md, md.interface(ev.u - p), r0, J)[: J - 1]).sum(),
                            np.abs(hkk_modes(md, md.interface(p), r0, J)[: J - 1]).sum(),
                        )
                    )
            R = np.array(rec)
            out[f"{g}_{name}"] = R
            k = [np.argmin(abs(R[:, 0] - t)) for t in np.linspace(T / 4, T, 4)]
            print(
                f"a={a} r0={r0} {g:4s} {name:5s} w={w}: "
                + " | ".join("t=%.0f |u|=%.3e |u-u_per|=%.3e" % tuple(R[i, :3]) for i in k)
                + f"  (|u_per|={np.abs(per).max():.3f})",
                flush=True,
            )
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "demo")
    os.makedirs(d, exist_ok=True)
    np.savez(f"{d}/cures_a{a}_r{r0}_J{J}_w{w:g}.npz", **out)
