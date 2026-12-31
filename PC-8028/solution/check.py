"""Reproducible checks of identities in solution.md. No external services or data."""

from itertools import combinations, product
from math import erf, exp, pi, sqrt

import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar
from scipy.special import ndtr


def check_symbolic():
    u, m = sp.symbols("u m", real=True)
    assert sp.expand(u*m - m**2/2 - u**2/2 + (u-m)**2/2) == 0
    t = sp.Symbol("t", nonnegative=True)
    assert sp.diff(t**4, t, 2) == 12*t**2

    old, step = sp.symbols("old step", nonnegative=True)
    new = old + step
    assert sp.expand(new**2 - old**2 - (new-old)**2 - 2*old*step) == 0

    x, y, rho = sp.symbols("x y rho")
    degree = 6
    mgf = sum((rho*x*y)**k/sp.factorial(k) for k in range(degree+1))
    for i, j in product(range(degree+1), repeat=2):
        moment = sp.diff(mgf, x, i, y, j).subs({x: 0, y: 0})
        target = sp.factorial(i)*rho**i if i == j else 0
        assert sp.expand(moment - target) == 0

    # Exhaust literal signs for a generic predicate with even Fourier support at r=4.
    # Multilinearity lets a pair of independent-branch inputs at each position
    # be represented by x_j=1,y_j=q after diagonal sign averaging.
    arity = 4
    subsets = [a for k in (2, 4) for a in combinations(range(arity), k)]
    coeffs = sp.symbols("c0:" + str(len(subsets)))
    q = sp.Symbol("q")
    xi = sum(c*c*q**len(a) for a, c in zip(subsets, coeffs))
    average = 0
    for signs in product((-1, 1), repeat=arity):
        signed = [c*sp.prod(signs[h] for h in a) for a, c in zip(subsets, coeffs)]
        for i in range(arity):
            grad_one = sum(c for a, c in zip(subsets, signed) if i in a)
            grad_q = sum(c*q**(len(a)-1) for a, c in zip(subsets, signed) if i in a)
            average += grad_one*grad_q
    assert sp.expand(average/2**arity - sp.diff(xi, q)) == 0

    # Check the covariance-weighted derivative in cumulative coordinates
    # against its expression in independent innovations, equations (17), (21).
    b = sp.symbols("b1:6", positive=True)  # square roots of the variances d_j
    grad = sp.symbols("h1:6")
    clock = 0
    total = 0
    for i, root_variance in enumerate(b):
        clock += root_variance**2
        derivative = grad[i]/root_variance
        if i+1 < len(b):
            derivative -= grad[i+1]/b[i+1]
        total += clock*derivative
    assert sp.simplify(total - sum(s*h for s, h in zip(b, grad))) == 0
    print("Symbolic checks passed: square completion, quartic curvature, lag, "
          "Hermite cross moments, Fourier sign contractions, and cumulative-field derivatives.")


def quartic_by_moments():
    """Solve E[a^2]=1/2 by adaptive quadrature and a first-order action equation."""
    v1, v2 = 0.5, 3.5
    density = lambda z: sqrt(2/pi)*exp(-0.5*z*z)

    def action(z, lam):
        x = sqrt(v1)*z
        def residual(a):
            return erf((x+lam*a)/sqrt(2*v2)) - a
        return brentq(residual, 0, 1, xtol=2e-15)

    def integrate(fun):
        return quad(lambda z: density(z)*fun(z), 0, 12, epsabs=2e-13,
                    epsrel=2e-13, limit=160)[0]

    def square(lam):
        return integrate(lambda z: action(z, lam)**2)

    lam = brentq(lambda w: square(w)-0.5, 0.0, 12.0, xtol=1e-13)
    eg1 = integrate(lambda z: z*action(z, lam))
    eg2 = integrate(lambda z: sqrt(2/pi)*exp(-(sqrt(v1)*z+lam*action(z, lam))**2/(2*v2)))
    return lam, square(lam), sqrt(v1)*eg1 + sqrt(v2)*eg2, sqrt(v1)*eg2


def quartic_by_bellman():
    """Independent objective minimization, Gauss–Legendre nodes and direct action maxima."""
    z, weights = np.polynomial.legendre.leggauss(128)
    z = 5*(z+1)
    weights = 5*weights*np.sqrt(2/np.pi)*np.exp(-z*z/2)
    sigma = np.sqrt(3.5)
    x = z/np.sqrt(2)

    def objective(lam, return_actions=False):
        def gain(a):
            w = x+lam*a
            expected_abs = (2*ndtr(w/sigma)-1)*w + sigma*np.sqrt(2/np.pi)*np.exp(-w*w/(2*sigma**2))
            return expected_abs-lam*a*a/2
        # x>=0 permits a nonnegative maximizer. On that half-line the
        # action derivative has at most one positive-to-negative crossing.
        low = np.zeros_like(x)
        high = np.ones_like(x)
        for _ in range(85):
            left = (2*low+high)/3
            right = (low+2*high)/3
            favor_left = gain(left) > gain(right)
            low, high = np.where(favor_left, low, left), np.where(favor_left, right, high)
        a = (low+high)/2
        return a if return_actions else weights @ gain(a) - lam/4

    opt = minimize_scalar(objective, method="bounded", bounds=(0, 12),
                          options={"xatol": 1e-12})
    assert opt.success
    a = objective(opt.x, return_actions=True)
    w = x+opt.x*a
    tail_sign_moment = weights @ (np.sqrt(2/np.pi)*np.exp(-w*w/(2*sigma**2)))
    return opt.x, weights @ (a*a), opt.fun, tail_sign_moment/np.sqrt(2)


def check_quartic():
    names = ("interior mass", "first squared moment", "grid value", "shifted value")
    a = quartic_by_moments()
    b = quartic_by_bellman()
    tolerance = (2e-6, 2e-6, 2e-8, 2e-7)
    for name, left, right, tol in zip(names, a, b, tolerance):
        print(f"Quartic K=2 {name:20s} moment method {left:.9f}  Bellman method {right:.9f}")
        assert abs(left - right) < tol
    assert abs(a[1]-0.5) < 1e-10
    assert abs(a[2]-a[3]) <= sqrt(3.5)


def check_gaussian_readout():
    # Independent tensor quadrature for a specified smooth two-coordinate readout.
    # It provides the Gaussian target used by the tree check script.
    from scipy.special import erf as array_erf
    points, weights = np.polynomial.hermite.hermgauss(70)
    points = np.sqrt(2)*points
    weights = weights/np.sqrt(np.pi)
    g = array_erf((points[:, None]+points[None, :])/np.sqrt(2))
    m = g @ weights
    q_direct = weights @ (m*m)
    eg2_direct = weights @ (g @ (weights*points))
    q_formula = (2/pi)*np.arcsin(1/3)
    eg2_formula = sqrt(2/(3*pi))
    assert abs(q_direct-q_formula) < 1e-12 and abs(eg2_direct-eg2_formula) < 1e-12
    v = lambda q: (q+4*q**3)/8
    c_direct = sqrt(v(q_direct))*eg2_direct
    c_formula = sqrt(v(q_formula))*eg2_formula
    print(f"Mixed-predicate one-step target: quadrature {c_direct:.9f}  Gaussian formula {c_formula:.9f}")
    assert abs(c_direct-c_formula) < 1e-12


if __name__ == "__main__":
    check_symbolic()
    check_quartic()
    check_gaussian_readout()

