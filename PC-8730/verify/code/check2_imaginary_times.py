"""Theorem 2(c): saddle of the emission-time integral for a partially connected topology (n=3, pi={12}{3}).
A = int dtau Z_2(2b+i tau) Z_1(b-i tau) = 2 pi int dE D(E)^2 y0(E)^3 e^{-3bE}   (b = beta)
Claim: the contour tau in R can be shifted to tau in R + i sigma*, sigma* = argmin Z_2(2b-sigma) Z_1(b+sigma)
(unique), where |integrand| <= value at the saddle; so exactly one saddle (at an imaginary relative emission
time) with weight one.
Semiclassical scaling: s = M u, mu = M, b -> b/M.   Everything in mpmath; also the general minimum formula and
the pure-phase loss on the real axis.
"""

import mpmath as mp, sys

mp.mp.dps = 40


def logw(n, s, mu):  # log of rho(s) * (2^{1-2mu}|Gamma(mu-1/2+is)|^2)^n , S_0 = 0
    return mp.log(s * mp.sinh(2 * mp.pi * s) / (2 * mp.pi**2)) + n * (
        (1 - 2 * mu) * mp.log(2) + 2 * mp.re(mp.loggamma(mp.mpf(mu) - 0.5 + 1j * s))
    )


class Zfun:
    """Z_n(B) = int_0^inf ds e^{logw} e^{-B s^2/2} by the trapezoid rule on a fixed grid (integrand even and analytic: exponential accuracy)"""

    def __init__(self, n, mu, smax, N):
        self.h = mp.mpf(smax) / N
        self.s = [self.h * (j + 0.5) for j in range(N)]
        self.w = [logw(n, s, mu) for s in self.s]

    def __call__(self, B):
        return self.h * mp.fsum(mp.exp(w - B * s * s / 2) for w, s in zip(self.w, self.s))

    def E(self, B):
        return self.h * mp.fsum(s * s / 2 * mp.exp(w - B * s * s / 2) for w, s in zip(self.w, self.s)) / self(B)


def run(M, b, N=700):
    bb = mp.mpf(b) / M
    Z1, Z2 = Zfun(1, M, 9 * M, N), Zfun(2, M, 9 * M, N)
    f = lambda sg: Z2.E(2 * bb - sg) - Z1.E(bb + sg)  # stationarity: equal energies
    sg = mp.findroot(f, (0.0, 0.3 * bb), solver='secant', tol=1e-25)
    Zs = Z2(2 * bb - sg) * Z1(bb + sg)
    # leading-order prediction (4.2): sigma = beta_H (|pi||B|/n-1) = beta_H/3 for B={12}, |pi|=2, n=3; beta_H =
    # 2 pi/(M u_pi), 4 pi = 3 b u_pi + 6 arctan(u_pi)
    u = mp.findroot(lambda x: 3 * bb * M * x + 6 * mp.atan(x) - 4 * mp.pi, 2)
    pred = 2 * mp.pi / (M * u) / 3
    # 2 pi int dE D^2 y0^3 e^{-3bE}, dE = s ds, D(E) = rho(s)/s
    direct = 2 * mp.pi * Z1.h * mp.fsum(mp.exp(w1 + w2 - 3 * bb * s * s / 2) / s for s, w1, w2 in zip(Z1.s, Z1.w, Z2.w))
    var = mp.sqrt(abs(mp.diff(lambda q: mp.log(Z2(2 * bb - q)) + mp.log(Z1(bb + q)), sg, 2)))
    L, K = 11 / var, 61
    h = 2 * L / (K - 1)
    taus = [-L + h * j for j in range(K)]
    g = [Z2(2 * bb - sg + 1j * t) * Z1(bb + sg - 1j * t) / Zs for t in taus]
    shifted = Zs * h * mp.fsum(g)
    g0 = [abs(Z2(2 * bb + 1j * t) * Z1(bb - 1j * t)) for t in taus]
    real_abs = h * mp.fsum(g0)
    print(
        'M=%3d b=%.2f  sigma*/b=%.5f (M->oo formula (4.2): %.5f, ratio-1=%+.4f)  shifted/direct-1=%.1e  max|integrand|/saddle=%.6f at tau=%.1e  saddle+1-loop/exact=%.5f  int|real-axis integrand|/exact=%.3g'
        % (
            M,
            b,
            sg / bb,
            pred / bb,
            sg / pred - 1,
            mp.re(shifted / direct - 1),
            max(abs(x) for x in g),
            taus[max(range(K), key=lambda j: abs(g[j]))],
            Zs * mp.sqrt(2 * mp.pi) / var / direct,
            real_abs / direct,
        ),
        flush=True,
    )


if __name__ == '__main__':
    run(int(sys.argv[1]), float(sys.argv[2]))
