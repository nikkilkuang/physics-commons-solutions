"""Real exterior inverse for far sources, including two radiation derivatives.

Direct integrations of the original spin equation are compared with a rescaled
boundary value problem for its Taylor coefficients. The radial source is at the
right boundary of the latter interval. Its boundary condition includes the
unit jump before imposing the outgoing solution to its right.
"""
from functools import lru_cache
from math import exp, log, log1p

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.linalg import eigh, lu_factor, lu_solve

from verify_real_axis_proof import chebyshev_grid, fd_coefficients
from verify_scattering import angular_L2, angular_matrix, jost


def exact_checks():
    n = sp.symbols("n", nonnegative=True)
    ell = 1+n
    h = sp.Rational(1, 1024)
    gap = ((ell+sp.Rational(1, 2))**2-2*(ell+1)*h
           -(sp.Rational(1, 16)+2*h+(ell+2*h)/64)**2-sp.Rational(16, 9))
    coefficients = sp.Poly(gap, n).all_coeffs()
    assert all(c > 0 for c in coefficients)
    left, right, lp, rp, outer_left, outer_right = sp.symbols("L R Lp Rp U V")
    wronskian = left*rp-lp*right
    u, du = [outer_left*v/wronskian for v in (right, rp)]
    v, dv = [outer_right*f/wronskian for f in (left, lp)]
    assert sp.cancel(v*du-dv*u-outer_left*outer_right/wronskian) == 0
    assert 4+6-22+8+2 == -2 and 22+5+1+1 == 29
    # Independent estimates of the infinite cell supremum sum in (R22).
    mp.mp.dps = 52
    exact = 8*(mp.pi**2/6-1)
    series = 2*mp.nsum(lambda k: (1+k/2)**-2, [0, mp.inf])
    assert abs(series-exact) < mp.mpf('1e-49') and exact < 6
    print("The quadratic gap in ell-1, the signed Wronskian and the "
          "29-derivative and axial-tail counts are exact.")
    print(f"Uniform sum of rescaled cell suprema {float(series):.12f}.")


def interval_distance(y, z, alpha):
    if abs(alpha) >= 1/1024:
        return 0.
    left, right = log(64), -log(16*abs(alpha))
    return abs(min(max(y, left), right)-min(max(z, left), right))


def weight(x, alpha, m, B):
    threshold = 64*B**2
    y = log(x)
    left = log(abs(2*alpha-m)/threshold)
    right = log(threshold/abs(alpha))
    if y <= left:
        return exp((left-y)/2)
    if y >= right:
        return exp((y-right)/2)
    return (1+min(abs(y), y-left, right-y))**3


def spatial_checks():
    g = 4/3
    count, worst = 0, 0.
    for power in [7, 10, 20, 32, 48, 64]:
        R = float(2**power)
        for eta in [.00012, -.07, .25, 1.5, -25., R/128, 3.*R]:
            alpha = eta/R
            for m in [-8, 0, 1, 4]:
                if 2*alpha == m:
                    continue
                B = max(4, 1+abs(m)+abs(alpha))
                for S in [R, 1.81*R]:
                    z = log(S-1)
                    for X in [1.25, 2, 32, R/2, R, 1.4*R, R**1.5, R**3]:
                        y = log(X-1)
                        distance = interval_distance(y, z, alpha)
                        # An independent intersection-length calculation.
                        if abs(alpha) < 1/1024:
                            direct = max(0., min(max(y, z), -log(16*abs(alpha)))
                                         -max(min(y, z), log(64)))
                        else:
                            direct = 0.
                        assert abs(direct-distance) < 1e-13
                        for w in [-2., (y+z)/2, z+2.]:
                            assert distance <= (interval_distance(y, w, alpha)
                                                +interval_distance(w, z, alpha)+1e-13)
                        lhs = (-1.5*log(X)+log(weight(X-1, alpha, m, B))
                               +log(weight(S-1, alpha, m, B))-g*distance
                               -5*log1p(abs(eta)))
                        rhs = (6*log1p(log(R))-g*log(R)+min(0., log(R/X))
                               -2*log1p(abs(eta)))
                        worst = max(worst, exp(lhs-rhs))
                        count += 1
    assert worst < 1000
    print(f"{count} real spatial factors through R=2^64; largest ratio of "
          f"the two sides of (R21) with unit constant {worst:.8f}.")


class Shell:
    """A scalar physical spin-one level, with eta=omega*R as parameter."""

    def __init__(self, m, ell, spin, radius, observer):
        self.m, self.ell, self.spin = m, ell, spin
        self.radius, self.observer = radius, observer
        self.mu = ell+.5

    @lru_cache(maxsize=None)
    def column(self, eta, end, y, raw):
        w = eta/self.radius
        assert w > 0
        lam = angular_L2(self.m, self.ell, w, self.spin,
                         39 if raw else 30, quadrature=raw)
        return jost(self.m, None, self.spin, end, end, lam, raw, y,
                    5.1 if raw else 3.9, 21 if raw else 17,
                    frequency_pair=(w, self.m-2*w))

    def direct(self, eta):
        y, r = log(self.observer), log(self.radius)
        left = self.column(eta, -1, y, True)
        right = self.column(eta, 1, y, True)
        source = self.column(eta, 1, r, True)
        return self.radius**self.mu*left[0]*source[0]/(
            left[0]*right[1]-left[1]*right[0])

    def end_slopes(self, eta):
        slopes = []
        for end, x in ((-1, self.observer), (1, self.radius)):
            pair = self.column(eta, end, log(x), False)
            assert abs(pair[0]) > .06*np.max(abs(pair))
            slopes.append(pair[1]/pair[0])
        return np.array(slopes)

    def separation_jets(self, eta):
        # Rayleigh perturbation in the recurrence matrix, independent of the
        # Jacobi quadrature and scalar finite differences used by direct().
        R = self.radius
        matrices = [angular_matrix(self.m, a, self.spin, 29, False)
                    for a in [-1., 0., 1.]]
        negative, zero, positive = matrices
        first = (positive-negative)/2
        second = (negative+positive)/2-zero
        w = eta/R
        vals, vecs = eigh(zero+w*first+w**2*second)
        k = self.ell-max(abs(self.m), 1)
        v = vecs[:, k]
        derivative = (first+2*w*second)/R
        coupled = vecs.T @ (derivative @ v)
        mask = np.arange(len(vals)) != k
        return (vals[k], coupled[k], v @ second @ v/R**2
                +np.sum(coupled[mask]**2/(vals[k]-vals[mask])))

    def collocate(self, eta, boundary, points):
        """Solve H=exp(mu*(log R-y))*K on the observer-source interval."""
        y, derivative, _ = chebyshev_grid(log(self.observer),
                                           log(self.radius), points)
        x, R, mu = np.exp(y), self.radius, self.mu
        p = x+2+2/x
        dp = x-2/x
        w = eta/R
        k = w*p-self.m/x
        lam, lam1, lam2 = self.separation_jets(eta)
        potential = mu**2+k*k+2j*self.spin*(w*dp+self.m/x)-lam
        potential1 = (2*k*p+2j*self.spin*dp)/R-lam1
        potential2 = (p/R)**2-lam2
        matrix = derivative @ derivative+2*mu*derivative+np.diag(potential)
        for j, row in enumerate([0, -1]):
            matrix[row] = derivative[row]
            matrix[row, row] += mu-boundary[0, j]
        factor = lu_factor(matrix)
        source = np.zeros(points, complex)
        source[-1] = -1
        jets = [lu_solve(factor, source)]
        for j in (1, 2):
            source = -potential1*jets[j-1]
            if j == 2:
                source -= potential2*jets[0]
            for side, row in enumerate([0, -1]):
                source[row] = sum(boundary[h, side]*jets[j-h][row]
                                  for h in range(1, j+1))
            jets.append(lu_solve(factor, source))
        return self.observer**mu*np.array(jets)[:, 0]


def real_derivatives():
    cases = [(0, 1, -1, 2048., 1.4, .035),
             (1, 1, 1, 16384., 2.5, .10),
             (-2, 3, -1, 65536., 1.9, .042),
             (2, 2, 1, 262144., 3.7, .21)]
    for m, ell, spin, R, x, eta in cases:
        shell = Shell(m, ell, spin, R, x)
        h1, h2 = eta/90, eta/110
        ends = fd_coefficients([shell.end_slopes(eta+j*h1)
                                for j in range(-2, 3)], h1)
        direct = fd_coefficients([shell.direct(eta+j*h2)
                                  for j in range(-2, 3)], h2)
        a, b = [shell.collocate(eta, ends, points) for points in (48, 65)]
        factors = eta**np.arange(3)/max(abs(direct[0]), 1e-100)
        error = factors*abs(b-direct)
        refinement = max(factors*abs(b-a))
        assert np.max(error) < 2e-4 and refinement < 2e-7
        print(f"m={m:+d}, ell={ell}, s={spin:+d}, R={R:.0f}, "
              f"relative scaled errors K,K',K''/2 "
              f"{error[0]:.3e} {error[1]:.3e} {error[2]:.3e}; "
              f"radial-grid change {refinement:.3e}.")


if __name__ == '__main__':
    exact_checks()
    spatial_checks()
    real_derivatives()
