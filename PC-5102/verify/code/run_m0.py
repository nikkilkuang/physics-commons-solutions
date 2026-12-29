"""Time-domain m=0 mode in the harmonic-chart gauge (field h) together with the Lorenz gauge vector xi: smooth turn-on, then step doubling to very late
times on a radial grid refined towards scri+ (the approach to the stationary field is a power law and lives at x~1/tau).
usage: run_m0.py a r0 gauge jmax w T [xi] [h0] [nstep]   -> data/td/{gauge}_a{a}_r{r0}_J{jmax}/m0.npz"""

import sys, os, time, numpy as np
from discretize import *
from orbit import *
from evolve import *
from charges import Charges
from freq import elements
from production import OUT, tables
from secular import deltaJ_circular

EDGES, NC, NN = (0.02, 0.15, 0.45, 1.0, 1.95), (18, 20, 22, 30, 32, 34), (8, 10, 14, 22, 24, 26)


def run(a, r0, gauge, jmax, w, T, N=NN, xi=True, h0=2.0, nstep=24, out=None, chi=None, verbose=True):
    t0 = time.time()
    tab, tO, tH = tables(a, r0, gauge, jmax, xi, edges=elements(a, r0, EDGES[:3]), nc=NC)
    md = Mode(tab, 0, jmax, N)
    Om, ut = circular(1.0, a, r0)
    J0 = jump_vector(md, r0)
    chi = chi or TurnOn(w)
    g1, g2 = md.jump_forcing(J0)
    ev = Evolver(md, h0)
    if xi:
        O = Mode(tO, 0, jmax, N)
        CH = LocalMap(tH, O, md)
        eo = Evolver(O, h0)
    nd = [md.outer[-6], md.inner[5], md.nx - 1]
    ch = Charges(md, nd)
    rec = []
    k = 0
    tr = 2 * chi.t0
    while ev.t < T - 1e-9:
        if ev.t >= tr and k >= nstep:
            ev.set_step(2 * ev.h)
            (eo.set_step(2 * eo.h) if xi else None)
            k = 0
            (print(f"   t={ev.t:.0f} h={ev.h:.0f} wall {time.time() - t0:.0f}s", flush=True) if verbose else None)
        F = [chi.d(ev.t + cc * ev.h) * g1 + chi(ev.t + cc * ev.h) * g2 for cc in c]
        ev.step(F)
        if xi:
            eo.step([CH(s) for s in ev.stages_u])
        if ev.t >= tr:
            k += 1
        uI = md.interface(ev.u)
        q = ch(ev.u, ev.v, None).real
        r = dict(t=ev.t, h=ev.h, H=hkk_modes(md, uI, r0, jmax), q=q, umax=np.abs(ev.u).max())
        if xi:
            r.update(xiI=O.interface(eo.u), xiIt=O.interface(eo.v), ximax=np.abs(eo.u).max())
        rec.append(r)
    res = {k_: np.array([o[k_] for o in rec]) for k_ in rec[0]}
    res.update(
        uI=md.interface(ev.u),
        uIx=md.interface_dx(ev.u, ev.v, ev.acc),
        uIt=md.interface(ev.v),
        u=ev.u,
        v=ev.v,
        par=np.array([a, r0, 0, jmax, *N, h0, w, T]),
        wall=time.time() - t0,
    )
    if xi:
        res.update(xiIx=O.interface_dx(eo.u, consistent=False), xiItx=O.interface_dx(eo.v, consistent=False), xi=eo.u, xit=eo.v)
    d = out or f"{OUT}/{gauge}_a{a}_r{r0}_J{jmax}"
    os.makedirs(d, exist_ok=True)
    np.savez(f"{d}/m0.npz", **res)
    return md, res


if __name__ == "__main__":
    v = sys.argv
    a, r0 = float(v[1]), float(v[2])
    md, R = run(
        a,
        r0,
        v[3],
        int(v[4]),
        float(v[5]),
        float(v[6]),
        xi=bool(int(v[7])) if len(v) > 7 else True,
        h0=float(v[8]) if len(v) > 8 else 2.0,
        nstep=int(v[9]) if len(v) > 9 else 24,
        out=os.environ.get("TD_OUT"),
    )
    print(f'a={a} r0={r0} {v[3]} n={md.n} wall {R["wall"]:.0f}s; predicted hole dM=0, dJ={deltaJ_circular(a, r0):.9e}')
    n = len(R["t"])
    pr = None
    for i in [np.argmin(abs(R["t"] - t)) for t in np.geomspace(300, R["t"][-1], 9)]:
        print(
            "  t=%8.0f |u|=%.6f  hole dM=%+.3e dJ=%+.9e  outside E=%.9f J=%.9f  sum_l H(l<=J-6)=%.11f"
            % (R["t"][i], R["umax"][i], R["q"][i, 2, 0], R["q"][i, 2, 1], *R["q"][i, 0], R["H"][i].real[: int(v[4]) - 5].sum())
            + ("  |xi|=%.4e" % R["ximax"][i] if "ximax" in R else "")
        )
