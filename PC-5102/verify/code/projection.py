"""Third cure of the m=1 growth: projection onto the (discrete) dual zero modes; Kerr version of the l=m=1 projection used on Schwarzschild.

First-order form  x=(u, u_tau),  x' = A x + source,  A from  M0 u'' + M1 u' + M2 u = F.   Near zero frequency the m=1 spectrum of A consists of the
translation/boost pair (an exact Jordan block in the continuum, split by the angular truncation), the static l=0 constants at scri+, and a few small
negative eigenvalues that represent the end point of the continuous spectrum.  ZeroModes computes this cluster by two-sided block inverse iteration.
The left vectors of the pair are the discrete version of the closed-form dual fields L_zeta g of solution.md, Sec. 4.2; applied to a state they return the
momentum and the mass dipole of the field.  With a source these amplitudes obey  a' = Lambda a - Y.F ;  for a source F e^{s tau} the particle's share is the
periodic solution  -(s - Lambda)^{-1} Y.F e^{s tau}  (ZeroModes.share; no field equation has to be solved).  ZeroModes.remove subtracts the rest, i.e. the
corresponding combination of translation and boost: one application, at one instant, after the source has been switched on.

usage: projection.py a J T h seed [gauges]    random constraint-violating data plus a fast switch-on of a particle at r0=8M, with and without projection
       -> data/demo/projection_a{a}_J{J}_s{seed}.npz"""

import sys, os
import numpy as np
from blocksolve import BlockLU


class ZeroModes:
    def __init__(self, md, k=12, s=5e-3, it=30, seed=1, vectors=None):
        """vectors: two states (columns, length 2n) spanning translation and boost; default: the numerical right eigenvectors of the pair"""
        self.md, self.s = md, s
        lu, n, rng = BlockLU(md, s), md.n, np.random.default_rng(seed)
        R, L = (rng.standard_normal((2 * n, k)).astype(complex) for _ in range(2))
        right = lambda X: np.stack([self._right(lu, x[:n], x[n:]) for x in X.T], 1)
        left = lambda Y: np.stack([self._left(lu, y[:n], y[n:]) for y in Y.T], 1)
        for _ in range(it):
            R, L = np.linalg.qr(right(R))[0], np.linalg.qr(left(L))[0]
        G = np.linalg.inv(L.T @ R)
        e, W = np.linalg.eig(G @ (L.T @ right(R)))
        self.lam, Wi = s - 1 / e, np.linalg.inv(W)
        cond = np.linalg.norm(Wi, axis=1) * np.linalg.norm(
            W, axis=0
        )  # the nearly defective pair has by far the largest condition number
        self.pair = np.argsort(-cond)[:2]
        self.dual = Wi[self.pair] @ G @ L.T  # two functionals (eigenvalues lam[pair]); they annihilate every other eigenvector
        self.Y = np.stack([(s - la) * lu.solve_transposed(d[:n] + s * d[n:]) for la, d in zip(self.lam[self.pair], self.dual)])
        self.vec = R @ W[:, self.pair] if vectors is None else vectors

    def _m0(self, v):
        md = self.md
        V = v.reshape(md.nq, md.nx)
        return (md.gtt * V + md.a**2 * (md.s2 @ V)).reshape(-1)

    def _m1(self, v):
        md = self.md
        V = v.reshape(md.nq, md.nx)
        return ((V @ md.Dx.T) * md.gtx + np.einsum("pqi,qi->pi", md.Ct, V)).reshape(-1)

    def _m1t(self, y):
        md = self.md
        Y = y.reshape(md.nq, md.nx)
        return ((Y * md.gtx) @ md.Dx + np.einsum("qpi,qi->pi", md.Ct, Y)).reshape(-1)

    def _right(self, lu, f, g):
        """(s-A)^{-1} (f,g)"""
        u = lu.solve(self._m0(g) + self.s * self._m0(f) + self._m1(f))
        return np.concatenate([u, self.s * u - f])

    def _left(self, lu, p, q):
        """the functional x -> p.u + q.v composed with (s-A)^{-1}"""
        y = lu.solve_transposed(p + self.s * q)
        return np.concatenate([self.s * self._m0(y) + self._m1t(y) - q, self._m0(y)])

    def share(self, F, s):
        """values of the two functionals on the response ~e^{s t} to the source  M0 u'' + M1 u' + M2 u = -F e^{s t}"""
        return -(self.Y @ F) / (s - self.lam[self.pair])

    def amplitudes(self, u, v, share=0):
        """coefficients (c1,c2) of self.vec in the state (u,v), after subtraction of the particle's share"""
        return np.linalg.solve(self.dual @ self.vec, self.dual @ np.concatenate([u, v]) - share)

    def remove(self, u, v, share=0):
        c = self.amplitudes(u, v, share)
        w = self.vec @ c
        n = self.md.n
        return u - w[:n], v - w[n:], c


def boost_vectors(md, tau):
    """translation (L_{d_-} g) and boost (L_{K_-} g at slice time tau) as states (u, u_tau), harmonic-chart gauge"""
    from exact_modes import exact

    U = exact(md, "trans")[0]
    b0, b1 = exact(md, "boost")
    return np.stack([np.concatenate([U, 0 * U]), np.concatenate([b0 + tau * b1, b1])], 1)


if __name__ == "__main__":
    from discretize import *
    from orbit import *
    from evolve import *
    from freq import EDGES, NC, NN
    from secular import recoil_circular

    a, J, T, h, seed = float(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
    r0, w, tp, out = 8.0, 10.0, 400.0, {}
    for g in (sys.argv[6].split(",") if len(sys.argv) > 6 else ["HCG", "LG"]):
        md = Mode(cached_tables(1.0, a, r0, g, nth=max(48, J + 20), nc=NC, edges=EDGES), 1, J, NN)
        Om, ut = circular(1.0, a, r0)
        chi = TurnOn(w)
        g1, g2 = md.jump_forcing(jump_vector(md, r0))
        per = BlockLU(md, -1j * Om).solve(-(-1j * Om * g1 + g2))
        Z = ZeroModes(md)
        s = np.argsort(abs(Z.lam))
        print(
            f"a={a} J={J} {g}: eigenvalues next to zero:",
            " ".join("%.2e%+.1ei" % (z.real, z.imag) for z in Z.lam[s][:8]),
            "; pair:",
            " ".join("%.2e%+.1ei" % (z.real, z.imag) for z in Z.lam[Z.pair]),
            flush=True,
        )
        for name in ("source", "source+random"):
            rng = np.random.default_rng(seed)
            y = md.x * (1 + np.sqrt(1 - a * a))
            prof = np.array([y**2 * np.exp(-(((y - q) / 0.25) ** 2)) for q in (0.15, 0.35, 0.6, 0.85)])
            cf = rng.standard_normal((2, md.nq, 4)) * np.exp(-0.4 * md.lq)[None, :, None]
            ev = Evolver(md, h, 5)
            if name != "source":
                ev.u = (cf[0] @ prof).reshape(-1).astype(complex)
                ev.v = 0.2 * (cf[1] @ prof).reshape(-1).astype(complex)
            n, np_ = int(round(T / h)), int(round(tp / h))
            rec = []
            for proj in (False, True):
                if proj:
                    ev.u, ev.v, ev.t = saved
                    if g == "HCG":
                        Z.vec = boost_vectors(md, ev.t)
                    ph = np.exp(-1j * Om * ev.t)
                    c0 = Z.amplitudes(
                        ev.u - per * ph, ev.v + 1j * Om * per * ph
                    )  # check: periodic field from a separate solve subtracted
                    ev.u, ev.v, c = Z.remove(ev.u, ev.v, Z.share(-1j * Om * g1 + g2, -1j * Om) * ph)
                    print(
                        f"   {name:14s} amplitudes with the particle's share from the functional and from a separate field solve: relative difference {np.abs(c - c0).max() / np.abs(c0).max():.1e}"
                    )
                    rec = [r for r in rec if r[0] <= tp]
                    if g == "HCG":
                        print(
                            "   %-14s secular amplitudes from the dual zero modes: -d^-=%.8f%+.8fi  -beta^-=%.8f%+.8fi"
                            % (name, c[0].real, c[0].imag, c[1].real, c[1].imag)
                            + (
                                "   closed form: %.8f%+.8fi  %.8f%+.8fi"
                                % tuple(x for z in recoil_circular(a, r0, chi)[::-1] for x in (-z.real, -z.imag))
                                if name == "source"
                                else ""
                            ),
                            flush=True,
                        )
                while ev.t < T - 1e-9:
                    F = []
                    for cc in ev.c:
                        t = ev.t + cc * h
                        x, dx = chi(t), chi.d(t)
                        F.append(((dx - 1j * Om * x) * g1 + x * g2) * np.exp(-1j * Om * t))
                    ev.step(F)
                    if abs(ev.t - tp) < h / 2 and not proj:
                        saved = (ev.u.copy(), ev.v.copy(), ev.t)
                    if int(round(ev.t / h)) % max(1, n // 400) == 0:
                        rec.append((ev.t, np.abs(ev.u).max(), np.abs(ev.u - per * np.exp(-1j * Om * ev.t)).max()))
                Rr = np.array(rec)
                out[f'{g}_{name}_{"proj" if proj else "raw"}'] = Rr
                k = [np.argmin(abs(Rr[:, 0] - t)) for t in (tp + 100, T / 4, T / 2, T)]
                print(
                    f'   {name:14s} {"projected at t=%.0f" % tp if proj else "raw":18s}: '
                    + " | ".join("t=%.0f |u-u_per|=%.3e" % (Rr[i, 0], Rr[i, 2]) for i in k)
                    + f"   (|u_per|={np.abs(per).max():.2f})",
                    flush=True,
                )
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "demo")
    os.makedirs(d, exist_ok=True)
    np.savez(f"{d}/projection_a{a}_J{J}_s{seed}.npz", **out)
