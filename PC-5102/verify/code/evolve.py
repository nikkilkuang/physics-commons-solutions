"""Time-domain evolution of one m-mode:  M0 u'' + M1 u' + M2 u = -(g1 J' + g2 J),  J = chi(tau) exp(-i m Omega tau) J0.
Integrator: s-stage Radau IIA (order 2s-1, L-stable; s=3 by default, s=5 for the production runs); its stage system is diagonalised into s
complex-shifted solves, so the evolution uses exact linear algebra and no artificial dissipation or boundary condition is added.
"""

import numpy as np, scipy.linalg as sl
from math import erf, exp, pi, sqrt
from blocksolve import BlockLU


class Dense:
    def __init__(self, md, lam):
        self.lu = sl.lu_factor(md.pencil(lam), overwrite_a=True, check_finite=False)

    def solve(self, b):
        return sl.lu_solve(self.lu, b, check_finite=False)


def radau(s):
    """s-stage Radau IIA collocation: nodes = zeros of d^{s-1}/dx^{s-1} [x^{s-1}(x-1)^s], order 2s-1, L-stable. Returns nodes, A, A^2 and the eigen-decomposition of A."""
    import mpmath as mp

    with mp.workdps(40):
        x = np.polynomial.polynomial
        p = [mp.mpf(1)]
        mul = lambda p, q: [
            mp.fsum(p[i] * q[k - i] for i in range(max(0, k - len(q) + 1), min(len(p), k + 1)))
            for k in range(len(p) + len(q) - 1)
        ]
        for _ in range(s - 1):
            p = mul(p, [mp.mpf(0), mp.mpf(1)])
        for _ in range(s):
            p = mul(p, [mp.mpf(-1), mp.mpf(1)])
        for _ in range(s - 1):
            p = [k * p[k] for k in range(1, len(p))]
        n = sorted((mp.re(z) for z in mp.polyroots(p[::-1], maxsteps=500, extraprec=400)))[-s:]
        A = np.zeros((s, s))
        for j in range(s):
            q = [mp.mpf(1)]
            for i in range(s):
                if i != j:
                    q = mul(q, [-n[i] / (n[j] - n[i]), 1 / (n[j] - n[i])])
            for i in range(s):
                A[i, j] = mp.fsum(q[k] * n[i] ** (k + 1) / (k + 1) for k in range(s))
        nd = np.array([float(z) for z in n])
    lam, V = np.linalg.eig(A)
    return nd, A, A @ A, lam, V, np.linalg.inv(V)


c = radau(3)[0]  # stage times of the default (order 5) scheme, for scripts that build the source themselves


class TurnOn:
    """chi = (1+erf((tau-t0)/w))/2 ; Fourier transform of chi' is exp(-omega^2 w^2/4) (times a phase)"""

    def __init__(self, w, k=6.0):
        self.w, self.t0 = w, k * w

    def __call__(self, t):
        return 0.5 * (1 + erf((t - self.t0) / self.w))

    def d(self, t):
        return exp(-(((t - self.t0) / self.w) ** 2)) / (self.w * sqrt(pi))


class Evolver:
    def __init__(self, mode, h, s=3):
        # (M0 + z M1 + z^2 M2) w = r  with z = h*lambda_i   <=>   z^2 K(1/z) w = r
        self.s = s
        self.c, self.A, self.A2, self.lam, self.V, self.Vi = radau(s)
        self.md = mode
        self.u = np.zeros(mode.n, complex)
        self.v = np.zeros(mode.n, complex)
        self.t = 0.0
        self.set_step(h)

    def set_step(self, h):
        self.lu = None
        self.h = h
        self.z = h * self.lam
        self.lu = [(BlockLU if self.md.scheme == "weak" else Dense)(self.md, 1 / z) for z in self.z]

    def m1(self, v):
        md = self.md
        U = v.reshape(md.nq, md.nx)
        return ((U @ md.Dx.T) * md.gtx + np.einsum("pqi,qi->pi", md.Ct, U)).reshape(-1)

    def m2(self, v):
        md = self.md
        U = v.reshape(md.nq, md.nx)
        return (
            (U @ md.Dxx.T) * md.cxx + np.einsum("pqi,qi->pi", md.Cx, U @ md.Dx.T) + np.einsum("pqi,qi->pi", md.C0, U)
        ).reshape(-1)

    def step(self, F):
        """F: list of the s stage source vectors g1 J'+g2 J at the times t+c_i h"""
        h, s, c = self.h, self.s, self.c
        b0 = self.m1(self.v) + self.m2(self.u)
        b1 = self.m2(self.v)
        R = np.array([-F[i] - b0 - h * c[i] * b1 for i in range(s)])
        W = self.Vi @ R
        W = np.array([self.lu[i].solve(W[i]) / self.z[i] ** 2 for i in range(s)])
        k = self.V @ W
        self.stages_u = [self.u + h * c[i] * self.v + h * h * (self.A2[i] @ k) for i in range(s)]
        self.u = self.u + h * self.v + h * h * (self.A2[-1] @ k)
        self.v = self.v + h * (self.A[-1] @ k)
        self.t += h
        self.acc = k[-1]

    def run(self, J0, omega, chi, T, every, record):
        g1, g2 = self.md.jump_forcing(J0)
        out = []
        n = int(round((T - self.t) / self.h))
        for i in range(n):
            F = []
            for cc in self.c:
                t = self.t + cc * self.h
                ph = np.exp(-1j * omega * t)
                x, dx = chi(t), chi.d(t)
                F.append(((dx - 1j * omega * x) * g1 + x * g2) * ph)
            self.step(F)
            if (i + 1) % every == 0 or i == n - 1:
                out.append(record(self))
        return out
