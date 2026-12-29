"""Lorenz-gauge recovery in the time domain:  h_LG(tau) = h_HCG(tau) + L_xi g(tau),  box xi_a = -H_a[h_HCG], zero initial data.
Compared at all times with a direct Lorenz-gauge (LGc) evolution of the same source.
usage: run_lg.py a r0 m lmax h T w [gauge [Honly]]
gauge: evolve h in the gauge (5.2) instead, e.g. HCG:V6:2:50:30 (m=1); then box xi_a = -H_a[h] - V_a M[h].  Honly: leave out the second term (this is wrong)"""

import sys, numpy as np
from discretize import *
from orbit import *
from evolve import *


def recover(a, r0, m, lmax, h, T, w, edges=(0.1, 1.0), N=(16, 20, 28), nc=(24, 36, 44), every=20, verbose=True, gauge="HCG", Hgauge=None):
    nth = max(48, lmax + 20)
    tb = lambda g, k: cached_tables(1.0, a, r0, g, nth=nth, edges=edges, nc=nc, kind=k)
    A = Mode(tb(gauge, "tensor"), m, lmax, N)
    B = Mode(tb("LGc", "tensor"), m, lmax, N)
    O = Mode(tb("LG", "oneform"), m, lmax, N)
    CH, LIE = LocalMap(tb(Hgauge or (gauge if ":" in gauge else "-"), "H"), O, A), LocalMap(tb("-", "lie"), A, O)
    J0 = jump_vector(A, r0)
    om = m * circular(1.0, a, r0)[0]
    chi = TurnOn(w)
    ea, eb, eo = Evolver(A, h), Evolver(B, h), Evolver(O, h)
    ga, gb = A.jump_forcing(J0), B.jump_forcing(J0)
    keep = A.lq <= lmax - 6
    out = []
    for i in range(int(round(T / h))):
        Fa, Fb = [], []
        for cc in c:
            t = ea.t + cc * h
            ph = np.exp(-1j * om * t)
            x, dx = chi(t), chi.d(t)
            p, q = (dx - 1j * om * x) * ph, x * ph
            Fa.append(p * ga[0] + q * ga[1])
            Fb.append(p * gb[0] + q * gb[1])
        ea.step(Fa)
        eb.step(Fb)
        eo.step([CH(s) for s in ea.stages_u])
        if (i + 1) % every == 0:
            rec = (ea.u + LIE(eo.u, eo.v)).reshape(A.nq, A.nx)
            d = np.abs(rec - eb.u.reshape(A.nq, A.nx))
            s = np.abs(eb.u).max()
            out.append((ea.t, np.abs(ea.u).max(), np.abs(eo.u).max(), s, d[keep].max() / s, d[keep][:, A.inner].max() / s))
            if verbose:
                print(
                    "  t=%6.0f  |u_HCG| %.5e  |xi| %.5e  |u_LG| %.5e   |HCG+L_xi g - LG|/|LG|: %.1e (all r), %.1e (r<r0)"
                    % out[-1],
                    flush=True,
                )
    return dict(A=A, B=B, O=O, ea=ea, eb=eb, eo=eo, LIE=LIE, CH=CH, hist=np.array(out), J0=J0, om=om, chi=chi)


if __name__ == "__main__":
    v = sys.argv
    print("a=%s r0=%s m=%s lmax=%s h=%s T=%s w=%s" % tuple(v[1:8]) + (f" h evolved in the gauge {v[8]}" if len(v) > 8 else "") + (", source of xi without the driver term" if len(v) > 9 else ""))
    kw = {}
    if len(v) > 8:  # element boundaries where the far cut-off of the driver begins and ends
        Rc = float(v[8].split(":")[3])
        kw = dict(gauge=v[8], Hgauge="-" if len(v) > 9 else None, edges=(float(v[2]) / (2 * Rc), float(v[2]) / Rc, 1.0), N=(18, 18, 32, 36), nc=(28, 28, 48, 52))
    R = recover(float(v[1]), float(v[2]), int(v[3]), int(v[4]), float(v[5]), float(v[6]), float(v[7]), **kw)
