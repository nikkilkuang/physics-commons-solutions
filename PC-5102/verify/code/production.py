"""Time-domain production run of one m-mode (inertial azimuthal angle, delta source, smooth turn-on), and driver for a whole spin.
The harmonic-chart field h and (optionally) the Lorenz gauge vector xi, box xi_a = -H_a[h], are evolved together from zero data
(in a gauge with a driver the source is -H_a[h] - V_a M[h]; the driver of a run with xi=1 must be the one of its gauge string).
usage: production.py mode a r0 m gauge jmax xi [h [T]]   one mode (xi=1: evolve the gauge vector too; h: time step; T: length after the switch-on)
       production.py all  a r0 gauge jmax nproc xi [m0 m1]
Result: data/td/{gauge}_a{a}_r{r0}_J{jmax}/m{m}.npz: interface values and one-sided derivatives (times e^{i m Omega tau}), field and
constraint norms, final state.
environment: TD_ROOT replaces the directory data/td, TD_OUT (mode, run_m0.py) the whole output directory; MEM_GB: memory for `all`."""

import sys, os, time, subprocess, numpy as np
from discretize import *
from orbit import *
from evolve import *
from diagnostics import Pointwise
from freq import EDGES, NC, NN, elements

OUT = os.environ.get("TD_ROOT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "td")


def settings(m, Om, a, jmax, eps=0.2, S=9.5, ring=400.0, h=None):
    """turn-on width from (m Omega w)=S  (residual spectral weight exp(-S^2/4)), step from m*Omega*h=eps.
    From |a| = 0.8 on photon-sphere modes at the edge of the angular truncation (frequency about 0.3 jmax) grow slowly in the semi-discrete system; with
    h >= 24/jmax the L-stable integrator damps them (solution.md, Sec. 7.2; spectra.py edge).  Used for |a| > 0.8, m >= 18; the other runs are too short to need it."""
    w = S / (m * Om)
    T = 12 * w + ring
    h = h or max(eps / (m * Om), 24 / jmax if abs(a) > 0.8 and m >= 18 else 0)
    n = int(np.ceil(T / h))
    return w, h, n * h


def tables(a, r0, gauge, jmax, xi, **kw):
    nth = max(48, jmax + 20)
    t = [cached_tables(1.0, a, r0, gauge, nth=nth, **kw)]
    return t + (
        [cached_tables(1.0, a, r0, "LG" if k == "oneform" else gauge if ":" in gauge else "-", nth=nth, kind=k, **kw) for k in ("oneform", "H")]
        if xi
        else [None, None]
    )


def run_mode(a, r0, m, gauge, jmax, N=NN, xi=False, out=None, verbose=True, edges=None, nc=NC, stages=5, **kw):
    t0 = time.time()
    tab, tO, tH = tables(a, r0, gauge, jmax, xi, edges=edges or elements(a, r0), nc=nc)
    md = Mode(tab, m, jmax, N)
    Om, ut = circular(1.0, a, r0)
    om = m * Om
    w, h, T = settings(m, Om, a, jmax, **kw)
    J0 = jump_vector(md, r0)
    chi = TurnOn(w)
    ev = Evolver(md, h, stages)
    if xi:
        O = Mode(tO, m, jmax, N)
        CH = LocalMap(tH, O, md)
        eo = Evolver(O, h, stages)
    t1 = time.time()
    nodes = [md.outer[len(md.outer) // 2], md.outer[-3], md.inner[4], md.inner[len(md.inner) // 2], md.nx - 1]
    pw = Pointwise(md, nodes)
    g1, g2 = md.jump_forcing(J0)
    rec = []
    every = max(1, int(round(25 / h)))
    for i in range(int(round(T / h))):
        F = []
        for cc in ev.c:
            t = ev.t + cc * h
            x, dx = chi(t), chi.d(t)
            F.append(((dx - 1j * om * x) * g1 + x * g2) * np.exp(-1j * om * t))
        ev.step(F)
        if xi:
            eo.step([CH(s) for s in ev.stages_u])
        if (i + 1) % every == 0 or i == int(round(T / h)) - 1:
            ph = np.exp(1j * om * ev.t)
            y = pw.upsilon(ev.u, ev.v, gauge)
            U = np.abs(ev.u.reshape(md.nq, md.nx))
            uI = md.interface(ev.u)
            r = dict(
                t=ev.t,
                H=hkk_modes(md, uI, r0, jmax) * ph,
                umax=U.max(),
                uhor=U[:, -1].max(),
                usc=U[:, 0].max(),
                ups=y[:, 0],
                dh=y[:, 1],
            )
            if xi:
                r.update(xiI=O.interface(eo.u) * ph, ximax=np.abs(eo.u).max())
            rec.append(r)
    ph = np.exp(1j * om * ev.t)
    res = {k: np.array([o[k] for o in rec]) for k in rec[0]}
    res.update(
        uI=md.interface(ev.u) * ph,
        uIx=md.interface_dx(ev.u, ev.v, ev.acc) * ph,
        uIt=md.interface(ev.v) * ph,
        u=ev.u * ph,
        v=ev.v * ph,
        par=np.array([a, r0, m, jmax, *N, h, w, T]),
        wall=time.time() - t0,
    )
    if xi:
        res.update(xiIx=O.interface_dx(eo.u, consistent=False) * ph, xiIt=O.interface(eo.v) * ph, xi=eo.u * ph, xit=eo.v * ph)
    d = out or f"{OUT}/{gauge}_a{a}_r{r0}_J{jmax}"
    os.makedirs(d, exist_ok=True)
    np.savez(f"{d}/m{m}.npz", **res)
    H = [o["H"][: max(jmax - 6, m) + 1].sum() for o in rec[-5:]]
    if verbose:
        print(
            f'a={a} m={m} {gauge} n={md.n} h={h:.4f} w={w:.1f} T={T:.0f}: H_sum(l<=J-6)={H[-1]:.12f} drift(100M)={abs(H[-1] - H[0]):.1e} |u|={rec[-1]["umax"]:.3e}'
            + (f' |xi|={rec[-1]["ximax"]:.3e}' if xi else "")
            + f" setup {t1 - t0:.0f}s total {time.time() - t0:.0f}s",
            flush=True,
        )
    return md, res


if __name__ == "__main__":
    v = sys.argv
    if v[1] == "mode":
        opt = dict(zip(("h", "ring"), map(float, v[8:10])))
        run_mode(float(v[2]), float(v[3]), int(v[4]), v[5], int(v[6]), xi=bool(int(v[7])), out=os.environ.get("TD_OUT"), **opt)
    else:
        a, r0, g, J, npr, xi = v[2:8]
        m0, m1 = (int(v[8]), int(v[9])) if len(v) > 8 else (1, int(J))
        q = list(range(m0, m1 + 1))
        run = []
        cap = float(os.environ.get("MEM_GB", 30))
        tables(float(a), float(r0), g, int(J), int(xi), edges=elements(float(a), float(r0)), nc=NC)
        mem = (
            lambda m: 1.0 + 4.5 * 16e-9 * sum(n * n for n in NN) * (5 * (int(J) + 3 - max(m - 1, 0))) ** 2
        )  # GB per process (upper estimate)
        q = [m for m in q if not os.path.exists(f"{OUT}/{g}_a{float(a)}_r{float(r0)}_J{int(J)}/m{m}.npz")]
        while q or run:
            run = [(p, m) for p, m in run if p.poll() is None]
            for m in list(q):
                if len(run) < int(npr) and (not run or sum(mem(k) for _, k in run) + mem(m) < cap):
                    q.remove(m)
                    run.append((subprocess.Popen([sys.executable, __file__, "mode", a, r0, str(m), g, J, xi]), m))
            time.sleep(0.5)
