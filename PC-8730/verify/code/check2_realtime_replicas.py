"""Theorem 2: radiation register R = C^k (flavour) x L^2([0,T]) (emission time).
Dual ensemble: B has levels E_a (density D(E)), |psi_i> = sum_a sqrt(y_a) C_{ia}|E_a>, C complex Gaussian
(PSSY app. D).
rho_B = (1/norm) sum_i int_0^T dt e^{-iHt}|psi_i><psi_i|e^{iHt};  Tr rho_R^n = Tr rho_B^n.
Planar prediction (every non-crossing topology pi with weight w=+1, T -> infinity):
   Tr rho_R^n = int dE p(E)^n sum_{pi in NC(n)} N^{1-|pi|} D(E)^{|pi|-n},   N = kT/(2 pi), p = D y/Z_1.
part 'curve k'   : moments and entropies versus real time T
part 'weights'   : simulated moments and exact finite-T planar amplitudes per topology class; fitted by
                 check2_fit_weights.py.
"""

import os

for v in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS'):
    os.environ.setdefault(v, '1')
import numpy as np, sys
from math import comb

nar = lambda n, j: comb(n, j) * comb(n, j - 1) // n  # number of non-crossing partitions of n with j blocks
S1, S2, BETA = 1.20, 1.45, 1.5  # window in s, E=s^2/2, density ~ s sinh(2 pi s) ds


def spectrum(dim):
    s = np.linspace(S1, S2, 8001)
    E = s * s / 2
    rho = s * np.sinh(2 * np.pi * s)
    cdf = np.concatenate([[0], np.cumsum((rho[1:] + rho[:-1]) / 2 * np.diff(s))])
    norm = cdf[-1]
    cdf /= norm
    Ea = np.interp((np.arange(dim) + 0.5) / dim, cdf, E)
    D = dim * np.sinh(2 * np.pi * s) / norm  # D(E) = dim * rho(s)/s / norm
    return Ea, E, D


def rho_moments(k, T, Ea, rng, nmax=4):
    dim = len(Ea)
    y = np.exp(-BETA * Ea)
    w = Ea[:, None] - Ea[None, :]
    h = T * np.sinc(w * T / 2 / np.pi)  # = 2 sin(wT/2)/w ; remaining phases cancel in traces
    C = (rng.normal(size=(k, dim)) + 1j * rng.normal(size=(k, dim))) / np.sqrt(2)
    G = (C.T @ C.conj()) * h * np.sqrt(np.outer(y, y))
    G /= np.trace(G).real
    lam = np.linalg.eigvalsh(G)
    lam = lam[lam > 1e-14]
    return [np.sum(lam**n) for n in range(2, nmax + 1)] + [-np.sum(lam * np.log(lam))]


def classes(k, T, E, D, n):
    p = D * np.exp(-BETA * E)
    p /= np.trapezoid(p, E)
    N = k * T / (2 * np.pi)
    return np.array([nar(n, j) * np.trapezoid(p**n * N ** (1.0 - j) * D ** (1.0 * j - n), E) for j in range(1, n + 1)])


def S_planar(k, T, E, D):
    p = D * np.exp(-BETA * E)
    p /= np.trapezoid(p, E)
    N = k * T / (2 * np.pi)
    lo = np.minimum(N, D)
    hi = np.maximum(N, D)
    return np.trapezoid(p * (np.log(lo) - np.log(p) - lo / (2 * hi)), E)


def classes_finite_T(k, T, n, m=900):
    """exact finite-T planar amplitudes, grouped by number of blocks |pi|; continuous D(E), Gauss-Legendre in
    E"""
    x, w = np.polynomial.legendre.leggauss(m)
    a, b = S1 * S1 / 2, S2 * S2 / 2
    E = (a + b) / 2 + (b - a) / 2 * x
    w = w * (b - a) / 2
    s = np.sqrt(2 * E)
    D = np.sinh(2 * np.pi * s)
    g = np.linspace(S1, S2, 8001)
    D = D * DIM / np.trapezoid(g * np.sinh(2 * np.pi * g), g)
    y = np.exp(-BETA * E)
    d = E[:, None] - E[None, :]
    h = T * np.sinc(d * T / 2 / np.pi)  # phases cancel around every closed loop
    m1, m2, m3, m4 = [w * D * y**j for j in (1, 2, 3, 4)]
    Z1 = m1.sum()
    q = m1 @ h**2
    hh = h @ (m1[:, None] * h)
    I = {
        2: [T**2 * m2.sum(), m1 @ q],
        3: [T**3 * m3.sum(), 3 * T * (m2 @ q), m1 @ ((h * hh) @ m1)],
        4: [
            T**4 * m4.sum(),
            4 * T**2 * (m3 @ q) + 2 * T**2 * (m2 @ (h**2) @ m2),
            4 * T * (m2 @ ((h * hh) @ m1)) + 2 * (m2 @ q**2),
            m1 @ ((hh**2) @ m1),
        ],
    }[n]
    return np.array([I[j - 1] * float(k) ** (n + 1 - j) / (k * T * Z1) ** n for j in range(1, n + 1)])


DIM = 800
if __name__ == '__main__':
    if sys.argv[1] == 'curve':
        k = int(sys.argv[2])
        dim = 800
        Ea, E, D = spectrum(dim)
        rng = np.random.default_rng(7)
        print(
            'k=%d dim B=%d mean Heisenberg time 2 pi D ~ %.0f' % (k, dim, 2 * np.pi * dim / (E[-1] - E[0])), flush=True
        )
        for T in (100.0, 300.0, 1000.0, 3000.0, 10000.0):
            m = np.mean([rho_moments(k, T, Ea, rng) for _ in range(4)], 0)
            pr = [classes(k, T, E, D, n).sum() for n in (2, 3, 4)]
            print(
                'k=%d T=%6.0f N=kT/2pi=%8.1f  TrR^n sim/planar n=2,3,4: %.4f %.4f %.4f   S_vN sim %.4f planar %.4f'
                % (k, T, k * T / 2 / np.pi, m[0] / pr[0], m[1] / pr[1], m[2] / pr[2], m[3], S_planar(k, T, E, D)),
                flush=True,
            )
    else:  # python3 check2_realtime_replicas.py weights <seed> <samples>
        seed, ns = int(sys.argv[2]), int(sys.argv[3])
        Ea, E, D = spectrum(DIM)
        rng = np.random.default_rng(seed)
        out = []
        for k, T in (
            (30, 60.0),
            (30, 150.0),
            (30, 400.0),
            (60, 60.0),
            (60, 150.0),
            (60, 400.0),
            (60, 1000.0),
            (120, 60.0),
            (120, 150.0),
            (120, 400.0),
            (200, 150.0),
            (200, 400.0),
        ):
            r = np.array([rho_moments(k, T, Ea, rng) for _ in range(ns)])
            out.append([k, T] + list(r.mean(0)) + [c for n in (2, 3, 4) for c in classes_finite_T(k, T, n)])
        np.save(sys.argv[4], np.array(out))
