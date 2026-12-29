"""Bound geodesics of Kerr with any eccentricity and inclination: delta source moving through the spectral elements, low modes.

static : orbit-averaged m=0 problem -> growth rate of the Lorenz-gauge field, compared with
         c = 2 mu (E - <d tau_p/dt>) = 2 mu sum_i Omega_i J_i     (solution.md, Theorem 6)
evolve : time-domain run of one m-mode in one reflection sector (parity 0: even, 1: odd under Z -> -Z): harmonic-chart field h and Lorenz gauge
         vector xi.  The secular part deposited by the switch-on is subtracted in closed form (Theorem 3); nothing is fitted.
         The time-averaged energy and angular-momentum fluxes at null infinity are compared with reference_generic.py if its output exists.
usage: generic.py static a p e inc J                 (inc in degrees; inc>90: retrograde)
       generic.py evolve a p e inc m parity J w h T
       generic.py flux   a p e inc m parity J        (fluxes from the saved output of an evolution)"""

import os
import sys

import mpmath as mp
import numpy as np
from blocksolve import BlockLU
from charges import Charges
from coeffs import COMP, EV, IDX
from discretize import LocalMap, Mode, bary_lgl, cached_tables, legendre
from evolve import Evolver, TurnOn
from exact_modes import exact
from freq import static_solve
from lorenz_static import coulomb, one_form_vec
from scipy.integrate import solve_ivp
from scri_flux import ScriFlux
from secular import deposits

DEMO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "demo")


class Geodesic:
    """r = p/(1 + e cos psi), cos(theta) = z_m cos(chi); psi and chi are functions of the Mino time; start at periastron with chi = chi0
    (chi0 = 0: maximal height)"""

    def __init__(self, a, p, e, inc, chi0=0.0):
        self.a, self.p, self.e, self.inc, self.chi0 = a, p, e, inc, chi0
        self.zm = zm = np.sin(np.radians(min(inc, 180 - inc)))
        self.r1, self.r2 = p / (1 - e), p / (1 + e)
        # constants of motion from the radial turning points
        Q = lambda E, L: zm**2 * (a * a * (1 - E * E) + L * L / (1 - zm**2))
        R = lambda r, E, L: (E * (r * r + a * a) - a * L) ** 2 - (r * r - 2 * r + a * a) * (r * r + (L - a * E) ** 2 + Q(E, L))
        if e > 1e-6:
            f = lambda E, L: [R(self.r1, E, L), R(self.r2, E, L)]
        else:
            f = lambda E, L: [R(p, E, L), mp.diff(lambda r: R(r, E, L), p)]
        E0 = mp.sqrt(((p - 2) ** 2 - 4 * e * e) / (p * (p - 3 - e * e)))
        L0 = (1 if inc < 90 else -1) * mp.sqrt(p * p / (p - 3 - e * e)) * mp.sqrt(1 - zm**2)
        E, L = (float(v) for v in mp.findroot(f, (E0, L0)))
        self.E, self.L, self.Q = E, L, float(Q(E, L))
        s, q = 2 / (1 - E * E) - self.r1 - self.r2, a * a * self.Q / ((1 - E * E) * self.r1 * self.r2)  # r3+r4, r3*r4
        self.r3 = s / 2 + np.sqrt(s * s / 4 - q)
        self.r4 = q / self.r3
        # torus averages: uniform grids in psi and chi are spectrally accurate
        n = 256
        ang = 2 * np.pi * (np.arange(n) + 0.5) / n
        r, z = self.rz(ang, ang)
        wr, wz = 1 / self.dpsi(ang), 1 / self.dchi(ang)
        av = lambda F, w: (F * w).sum() / w.sum()
        tr, tz, pr, pz = self.mino(r, z)
        self.Yt, Yp = av(tr, wr) + av(tz, wz), av(pr, wr) + av(pz, wz)
        self.zbar = (av(r * r, wr) + a * a * av(z * z, wz)) / self.Yt  # <d tau_p/dt>
        self.Om = np.array([1 / wr.mean(), 1 / wz.mean(), Yp]) / self.Yt  # Omega_r, Omega_theta, Omega_phi
        ur = e * np.sin(ang) * self.dpsi(ang) * r * r / p
        Jr = (ur**2 / (r * r - 2 * r + a * a) * wr).mean()  # actions over 2 pi
        Jz = ((self.dchi(ang) * zm * np.sin(ang)) ** 2 / (1 - z * z) * wz).mean()
        self.c, self.c2 = 2 * (E - self.zbar), 2 * (self.Om @ np.array([Jr, Jz, L]))

    def rz(self, psi, chi):
        return self.p / (1 + self.e * np.cos(psi)), self.zm * np.cos(chi)

    def dpsi(self, psi):
        r = self.p / (1 + self.e * np.cos(psi))
        return np.sqrt((1 - self.E**2) * (r - self.r3) * (r - self.r4) * self.r1 * self.r2) / r

    def dchi(self, chi):
        return np.sqrt(self.a**2 * (1 - self.E**2) * (1 - (self.zm * np.cos(chi)) ** 2) + self.L**2 / (1 - self.zm**2))

    def mino(self, r, z):
        """dt/dlambda and dphi/dlambda (Boyer-Lindquist), split into r and theta parts"""
        a, E, L = self.a, self.E, self.L
        D, P = r * r - 2 * r + a * a, E * (r * r + a * a) - a * L
        return (r * r + a * a) * P / D + a * L, -a * a * E * (1 - z * z), a * P / D - a * E, L / (1 - z * z)

    def velocity(self, psi, chi):
        """r, z = cos(theta), (u^r, u^theta, u^phit, u^tau), Sigma = d tau_p/d lambda"""
        a, (r, z) = self.a, self.rz(psi, chi)
        Sg, D, rm = r * r + a * a * z * z, r * r - 2 * r + a * a, 1 - np.sqrt(1 - a * a)
        tr, tz, pr, pz = self.mino(r, z)
        ur = self.e * np.sin(psi) * self.dpsi(psi) * r * r / self.p
        uth = self.zm * np.sin(chi) * self.dchi(chi) / np.sqrt(1 - z * z)
        utau = tr + tz + ((r * r + a * a) / D - 2 - 2 / (r - rm) - 2 / r) * ur
        return r, z, np.array([ur, uth, pr + pz + a / D * ur, utau]) / Sg, Sg

    def integrate(self, T):
        """dense solution lambda -> (psi, chi, t, phi); returns self, afterwards .at(tau) can be used for 0 <= tau <= T"""
        a = self.a

        def rhs(_, y):
            tr, tz, pr, pz = self.mino(*self.rz(y[0], y[1]))
            return [self.dpsi(y[0]), self.dchi(y[1]), tr + tz, pr + pz]

        span = (0, (T + 200) / self.Yt * 1.1 + 1)
        self.sol = solve_ivp(rhs, span, [0, self.chi0, 0, 0], method="DOP853", rtol=1e-13, atol=1e-13, dense_output=True).sol
        rp, rm = 1 + np.sqrt(1 - a * a), 1 - np.sqrt(1 - a * a)
        if a:
            rs = lambda r: r + (2 * rp * np.log(r - rp) - 2 * rm * np.log(r - rm)) / (rp - rm)
            self.gp = lambda r: a / (rp - rm) * np.log((r - rp) / (r - rm))  # phit - phi
        else:
            rs, self.gp = (lambda r: r + 2 * np.log(r - 2)), (lambda r: 0.0)
        self.gt = lambda r: rs(r) - 2 * r - 2 * np.log(r - rm) - 2 * np.log(r)  # tau - t
        self.tau0 = self.gt(self.r2)
        return self

    def at(self, tau):
        """r, z, (u^r, u^theta, u^phit, u^tau), phit at slice time tau (tau=0 at the start)"""
        lam = tau / self.Yt
        for _ in range(60):
            y = self.sol(lam)
            r, z, u, Sg = self.velocity(y[0], y[1])
            d = (y[2] + self.gt(r) - self.tau0 - tau) / (u[3] * Sg)
            if abs(d) < 1e-14 * (1 + lam):
                break
            lam -= d
        return r, z, u, y[3] + self.gp(r)


def chart_metric(a, r, z):
    """g_AB at phit=0 and the Jacobian d X^A/d(v, r, theta, phit)"""
    s, Sg, D, rm = np.sqrt(1 - z * z), r * r + a * a * z * z, r * r - 2 * r + a * a, 1 - np.sqrt(1 - a * a)
    G, J = np.zeros((4, 4)), np.zeros((4, 4))
    G[0, 0], G[0, 1], G[0, 3], G[1, 3] = -(1 - 2 * r / Sg), 1, -2 * a * r * s * s / Sg, -a * s * s
    G[2, 2], G[3, 3] = Sg, ((r * r + a * a) ** 2 - D * a * a * s * s) * s * s / Sg
    G = np.triu(G) + np.triu(G, 1).T
    J[0] = 1, -1 - 2 / (r - rm), 0, 0
    J[1] = 0, s, (r - 1) * z, -a * s
    J[2] = 0, 0, a * z, (r - 1) * s
    J[3] = 0, z, -(r - 1) * s, 0
    Ji = np.linalg.inv(J)
    return Ji.T @ G @ Ji, J


def covariant(a, r, z, u):
    """covariant chart components of the velocity (u^r, u^theta, u^phit, u^tau) in the frame rotated to phit=0; also g_AB"""
    g, J = chart_metric(a, r, z)
    uv = u[3] + (2 + 2 / (r - 1 + np.sqrt(1 - a * a)) + 2 / r) * u[0]
    return g @ J @ np.array([uv, u[0], u[1], u[2]]), g


class Load:
    """load vector of the delta source at an arbitrary point (r, z, phit) inside the grid: weak form, spectrally accurate"""

    def __init__(self, md):
        self.md = md
        self.st = np.concatenate([[0], np.cumsum(md.N)])
        self.xe = [md.x[self.st[k] : self.st[k + 1] + 1] for k in range(len(md.N))]

    def __call__(self, r, z, u, ph):
        md, xp = self.md, 1 / r
        ul, g = covariant(md.a, r, z, u)
        S = np.array(EV @ (np.outer(ul, ul) + g / 2) @ EV.T, complex)
        s = np.zeros(md.nf, complex)
        for (i0, i1, mu, ls), (A, B) in zip(md.blk, md.comps):
            if ls:
                s[i0:i1] = legendre(mu, ls, np.array([z]))[0][:, 0] * (-8 * r / u[3] * S[IDX[A], IDX[B]])
        k = next(k for k, xe in enumerate(self.xe) if xe[0] <= xp <= xe[-1])
        b, rg = bary_lgl(self.xe[k], [xp])[0], slice(self.st[k], self.st[k + 1] + 1)
        out = np.zeros((md.nq, md.nx), complex)
        out[:, rg] = np.outer(md.restrict(s), b * xp**2 / md.W[rg])
        return out.reshape(-1) * np.exp(-1j * md.m * ph)


def grid(o):
    """reference radius, element edges (in units of 1/r0), Gauss nodes and polynomial degrees"""
    if o.e <= 1e-6:
        return o.p, (0.45, 1.0, 1.95), (26, 30, 32, 34), (16, 22, 24, 26)
    r0 = 0.5 * (o.r1 + o.r2)
    return r0, (0.35, r0 / o.r1, 1.0, r0 / o.r2, 1.6 * r0 / o.r2), (26, 28, 26, 26, 30, 32), (14, 18, 18, 18, 18, 22)


def static(o, tb, J, N):
    """orbit-averaged source: growth rate b of the Lorenz-gauge field from a bordered solve of box xi = -H[h]"""
    md, O = Mode(tb("HCG", "tensor"), 0, J, N), Mode(tb("LG", "oneform"), 0, J, N)
    load, F, W = Load(md), np.zeros(md.n, complex), 0
    n1, n2 = 400 if o.e > 1e-6 else 1, 60 if o.zm > 0 else 1
    for s1 in 2 * np.pi * (np.arange(n1) + 0.5) / n1:
        for s2 in 2 * np.pi * (np.arange(n2) + 0.5) / n2:
            r, z, u, Sg = o.velocity(s1, s2)
            w = u[3] * Sg / (o.dpsi(s1) * o.dchi(s2))
            F, W = F + w * load(r, z, u, 0.0), W + w
    u, _ = static_solve(md, F / W)
    om = one_form_vec(O, coulomb(o.a))
    M1w = 0.5 * (O.pencil(1.0) @ om - O.pencil(-1.0) @ om)  # box(tau omega) = M1 omega, because box(omega) = 0
    s = -LocalMap(tb("-", "H"), O, md)(u)
    rows = [q * O.nx for q, l in enumerate(O.lq) if l == 0]
    s[rows], M1w[rows] = 0, 0
    C = np.random.default_rng(5).standard_normal((1, O.n)) / np.sqrt(O.n)
    b = BlockLU(O, 0.0, static=True, border=(M1w[:, None], C)).solve(s)[1][0].real
    q = Charges(md, [md.outer[5], md.nx - 1])(u).real
    print(f"   J={J}: charges outside E={q[0, 0]:.10f} J={q[0, 1]:.10f} (orbit: {o.E:.10f} {o.L:.10f})")
    print(f"   measured Lorenz growth rate {b:.12f}   relative difference {b / o.c - 1:+.1e}")


def harmonics(o, m, par, kmax=4, nmin=-6, nmax=12):
    """orbital frequencies m Omega_phi + k Omega_theta + n Omega_r, k = parity of the sector (mod 2); near-zero ones are left to the slow terms"""
    ks = [k for k in range(-kmax - par, kmax + par + 1) if (k - par) % 2 == 0] if o.zm > 0 else [0]
    ns = range(nmin if m else -nmax, nmax + 1) if o.e > 1e-6 else [0]
    w = np.array([m * o.Om[2] + k * o.Om[1] + n * o.Om[0] for k in ks for n in ns])
    return w[abs(w) > 0.004]


def fluxes(o, m, par, t, V, q):
    """mean energy and angular-momentum flux at null infinity: the channel velocities V(t) at x=0 are fitted by the orbital harmonics plus
    slowly varying terms (switch-on tail, remainder of the truncated translation-boost pair); each harmonic contributes c^+ q c to dE/dt
    and m/omega times that to dL/dt"""
    w = harmonics(o, m, par)
    y = 2 * (t - t[0]) / (t[-1] - t[0]) - 1
    slow = np.concatenate([np.polynomial.chebyshev.chebvander(y, 3), (t[0] / t[:, None]) ** np.arange(2, 5)], axis=1)
    c = np.linalg.lstsq(np.concatenate([np.exp(-1j * np.outer(t, w)), slow], axis=1), V, rcond=1e-5)[0][: len(w)]
    P = np.einsum("ka,ab,kb->k", c.conj(), q, c).real
    return P.sum(), (m / w * P).sum()


def report_fluxes(o, md, par, name, t, scri):
    ref = f"{DEMO}/../ref_generic/{name}.npz"
    ref = np.load(ref)["flux_inf"] if os.path.exists(ref) else (np.nan, np.nan)
    for t1 in (t[-1] / 4, t[-1] / 2):
        s = t > t1
        E, L = fluxes(o, md.m, par, t[s], scri[s], ScriFlux(md, tt=True).q)
        text = f"   dL/dt={L:.8e} ({L / ref[1] - 1:+.1e})" if md.m else ""
        print(f"   mean flux at infinity from t>{t1:.0f} (relative to pybhpt): dE/dt={E:.8e} ({E / ref[0] - 1:+.1e}){text}")


def evolve(o, tb, m, par, J, N, w, h, T):
    o.integrate(T)
    md, O = Mode(tb("HCG", "tensor"), m, J, N, parity=par), Mode(tb("LG", "oneform"), m, J, N, parity=par)
    load, H, chi = Load(md), LocalMap(tb("-", "H"), O, md), TurnOn(w)
    ev, eo = Evolver(md, h, 5), Evolver(O, h, 5)
    lead, secular, tilt = m == 0 and par == 0, (m, par) in ((1, 0), (0, 1)), m == 1 and par == 1 and o.a != 0
    if lead:
        ch, om = Charges(md, [md.outer[5], md.nx - 1]), one_form_vec(O, coulomb(o.a))
        text = f"dJ_H={deposits(o, chi, 0)[0] - o.L:+.6e}"
    elif secular:
        beta, d = deposits(o, chi, m)[1:3]
        U, (b0, b1) = exact(md, "trans" if m else "transZ")[0], exact(md, "boost" if m else "boostZ")
        text = f"beta={beta:.6e} d={d:.6e}"
    elif tilt:
        c = deposits(o, chi, m)[3]
        U = c * exact(md, "tilt")[0]
        text = f"tilt c={c:.6e}, |c L_X g|={np.abs(U).max():.3e}"
    else:
        text = "no secular mode in this sector"
    print(f"   m={m} parity={par} J={J} w={w}: closed form: {text}", flush=True)
    rec, scri = [], []
    for _ in range(int(round(T / h))):
        ev.step([-chi(ev.t + c * h) * load(*o.at(ev.t + c * h)) for c in ev.c])
        eo.step([H(s) for s in ev.stages_u])
        res = ev.u + beta * (b0 + ev.t * b1) + d * U if secular else ev.u - U if tilt else ev.u
        q = ch(ev.u, ev.v, None)[1].real if lead else (0, 0)
        growth = (np.vdot(om, eo.u) / np.vdot(om, om)).real if lead else 0
        rec.append((ev.t, np.abs(ev.u).max(), np.abs(res).max(), np.abs(eo.u).max(), q[0], q[1], growth))
        scri.append(md.expand(ev.v)[:, 0])
    R, scri = np.array(rec), np.array(scri)
    os.makedirs(DEMO, exist_ok=True)
    name = f"a{o.a}_p{o.p}_e{o.e}_i{o.inc}_m{m}_par{par}"
    np.savez(f"{DEMO}/generic_{name}_J{J}.npz", rec=R, scri=scri, par=[o.E, o.L, o.Q, o.zbar, w, h, T])
    for k in range(8):
        s = (R[:, 0] > T * k / 8) & (R[:, 0] <= T * (k + 1) / 8)
        line = f"   t in ({T * k / 8:5.0f},{T * (k + 1) / 8:5.0f}]: max|h|={R[s, 1].max():.4e}  "
        line += f"max|h - secular part|={R[s, 2].max():.4e}  " if secular or tilt else ""
        line += f"max|xi|={R[s, 3].max():.4e}"
        print(line + (f"  hole dM={R[s, 4][-1]:+.1e} dJ={R[s, 5].mean():+.5e}" if lead else ""), flush=True)
    report_fluxes(o, md, par, name, R[:, 0], scri)
    if lead:  # growth rate: coefficient of tau in the component of xi along omega, orbital harmonics fitted
        s = R[:, 0] > 2 * chi.t0 + 50
        t, w = R[s, 0], harmonics(o, 0, 0, 2, 0, 4)
        w = w[w > 0]
        X = np.concatenate(
            [np.stack([np.ones_like(t), t, 1 / t, 1 / t**2], 1), np.cos(np.outer(t, w)), np.sin(np.outer(t, w))], axis=1
        )
        print(
            f"   Lorenz growth rate from the time domain: {np.linalg.lstsq(X, R[s, 6], rcond=None)[0][1]:.6f}, closed form {o.c:.6f}"
        )


if __name__ == "__main__":
    mode, a, p, e, inc = sys.argv[1], *map(float, sys.argv[2:6])
    o = Geodesic(a, p, e, inc)
    r0, ed, nc, N = grid(o)
    J = int(sys.argv[6 if mode == "static" else 8])
    tb = lambda g, k: cached_tables(1.0, a, r0, g, nth=max(48, J + 20), nc=nc, edges=ed, kind=k)
    print(f"a={a} p={p} e={e} inc={inc}: E={o.E:.12f} L={o.L:.12f} Q={o.Q:.10f}")
    print(f"   Omega(r,theta,phi)={o.Om[0]:.9f} {o.Om[1]:.9f} {o.Om[2]:.9f}   <dtau_p/dt>={o.zbar:.12f}")
    print(f"   closed-form growth rate 2(E-<dtau_p/dt>)={o.c:.12f}   2 sum Omega_i J_i={o.c2:.12f}")
    if mode == "static":
        static(o, tb, J, N)
    elif mode == "flux":
        m, par = int(sys.argv[6]), int(sys.argv[7])
        name = f"a{a}_p{p}_e{e}_i{inc}_m{m}_par{par}"
        z = np.load(f"{DEMO}/generic_{name}_J{J}.npz")
        report_fluxes(o, Mode(tb("HCG", "tensor"), m, J, N, parity=par), par, name, z["rec"][:, 0], z["scri"])
    else:
        evolve(o, tb, int(sys.argv[6]), int(sys.argv[7]), J, N, *map(float, sys.argv[9:12]))
