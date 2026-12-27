"""Certify an unequal-spin exchange-odd STU cone mode and check the charge pencil."""

from fractions import Fraction
from math import isqrt

import numpy as np
import sympy as sp
from numpy.polynomial import Legendre
from scipy.linalg import eigh
from scipy.special import roots_legendre


def horizon_polynomials():
    a, b, w, y, m1, m2 = sp.symbols("a b w y m1 m2", real=True)
    spin_sum = 1 + a + b
    k0 = -9*a**2*b**2 + 6*a*b*spin_sum**2 - spin_sum**3*(a+b-sp.Rational(1, 3))
    h = a-b
    geom = 1-a**2-b**2+a*b
    q = (a*m1+b*m2)/2
    p = (b*m2-a*m1)/2
    delta = 1-2*a+b
    Q = 1-(a+b)/2-3*h*y/2
    K = k0 - 2*geom*w**2-sp.Rational(8, 3)*w**3-w**4
    P = 1-a-b-a*b+a*a+b*b-w*w
    G = (1-y**2)*(a+b+h*y)/2
    drift_numerator = a*m1*(P+3*h)+b*m2*(P-3*h)
    assert sp.expand(drift_numerator-2*q*P+6*h*p) == 0
    assert sp.factor((Q+w)**2*(Q-2*w)*sp.Rational(4, 3)
                     -(P-3*h*y)**2-9*h**2*G-K) == 0
    assert sp.factor(P.subs(w, -delta)-3*h) == -3*a*(a-b)
    assert sp.factor(P.subs(w, delta/2)-3*h + 3*(4*a-b*b-2*b-1)/4) == 0
    assert sp.factor(K.subs(w, -w)-K) == 16*w**3/3
    assert sp.factor((1-G.diff(y, 2)-2*w)/3-(1-2*(Q+w)/3)) == 0
    z = sp.symbols("z")
    for s in range(5):
        u = sp.symbols("u", nonzero=True)
        f = sp.Poly((z-u)**s*(z+u)**(4-s), z)
        assert (f.nth(1) == 0) == (f.nth(3) == 0)
    print("Horizon discriminant, drift numerator, scalar pencil and finite-pole obstruction: exact.")
    return a, b, w, K


def galerkin_matrix(cutoff, mean, anisotropy):
    # Lebesgue measure in eta, normalized Legendre columns. L maps degree j to j+1.
    pts, weights = roots_legendre(2*cutoff+10)
    basis = [Legendre.basis(j)*np.sqrt((2*j+1)/2) for j in range(cutoff+2)]
    values = np.column_stack([base(pts) for base in basis])
    gradients = np.column_stack([base.deriv()(pts) for base in basis])
    stiffness = gradients.T @ ((weights*(1-pts**2)*(mean+anisotropy*pts))[:, None]*gradients)
    shifted = stiffness[:, :cutoff+1] - np.eye(cutoff+2, cutoff+1)
    C = (1+2*mean)/3 + 2*anisotropy*pts
    mass = values[:, :cutoff+1]
    return shifted.T @ shifted - mass.T @ ((weights*C)[:, None]*mass)


def integral(poly):
    return sum(2*c/(k+1) for (k,), c in poly.terms() if k % 2 == 0)


def spectral_certificate():
    a, b, w, disc = horizon_polynomials()
    R = sp.Rational
    mean, anisotropy = R(3, 10), R(1, 1000)
    a0, b0 = mean+anisotropy, mean-anisotropy
    c0 = (1+2*mean)/3
    # Spectral ordering is obtained from the min-max principle for L.
    intervals = []
    for j in range(4):
        limits = [(mean+sign*anisotropy)*j*(j+1)-1 for sign in (-1, 1)]
        lo = min(v*v for v in limits) if limits[0]*limits[1] >= 0 else 0
        hi = max(v*v for v in limits)
        intervals.append((lo-c0-2*anisotropy, hi-c0+2*anisotropy))
    assert intervals[1][1] < intervals[2][0] < intervals[2][1] < intervals[0][0]
    assert intervals[0][1] < intervals[3][0]
    w_lo, w_hi = [-3*v/2 for v in reversed(intervals[2])]
    assert -R(18, 100) < w_lo < w_hi < -R(14, 100)
    assert 1-2*a0+b0-R(18, 100) > 0
    # Monotonicity on this negative interval already follows from the real charge contraction.
    assert disc.subs({a:a0, b:b0, w:-R(18, 100)}) > R(3, 20)
    # Independent Ritz integrations on two finite polynomial spaces.
    eigenvalues, vec = eigh(galerkin_matrix(9, float(mean), float(anisotropy)))
    eig2 = eigh(galerkin_matrix(13, float(mean), float(anisotropy)), eigvals_only=True)
    assert abs(eigenvalues[1]-eig2[1]) < 1e-10
    assert float(intervals[2][0]) < eigenvalues[1] < float(intervals[2][1])
    # Convert the small-space vector to one rational polynomial. All subsequent
    # error bounds are over Q and use the differential operator on the whole sphere.
    u = np.sqrt(2*np.arange(10)+1)*vec[:, 1]
    u /= u[2]
    coeffs = [sp.Rational(Fraction(float(c)).limit_denominator(10**12)) for c in u]
    y = sp.symbols("y")
    trial = sp.Poly(sum(c*sp.legendre(j, y) for j, c in enumerate(coeffs)), y)
    G = sp.Poly((1-y**2)*(mean+anisotropy*y), y)
    C = sp.Poly(c0+2*anisotropy*y, y)

    def shifted_l(p):
        return -(G*p.diff()).diff()-p

    applied = shifted_l(shifted_l(trial))-C*trial
    norm2 = integral(trial*trial)
    rayleigh = integral(trial*applied)/norm2
    err = applied-rayleigh*trial
    residual2 = integral(err*err)/norm2
    assert residual2 > 0
    # An outward rational square-root bound, rounded upwards to multiples of 1e-20.
    scale = 10**20
    scaled_numer = int(sp.numer(residual2))*scale**2
    radius = R(isqrt(scaled_numer//int(sp.denom(residual2)))+1, scale)
    assert radius*radius >= residual2
    assert intervals[2][0] < rayleigh-radius < rayleigh+radius < intervals[2][1]
    w_center, w_radius = -3*rayleigh/2, 3*radius/2
    # Print a rational enclosure independent of the selected decimal display.
    digits = 10**11
    bounded = (sp.floor(digits*(w_center-w_radius))/digits,
               sp.ceiling(digits*(w_center+w_radius))/digits)
    assert bounded[0] < bounded[1] and bounded[1]-bounded[0] <= R(1, 10**9)
    assert abs(float(w_center)+1.5*eigenvalues[1]) < 1e-10
    print("Fixed spins", a0, b0, "give a single neutral order-one eigenvalue in",
          intervals[2], "and coarse charge interval", (w_lo, w_hi))
    print("Certified repeated charge interval", tuple(float(v) for v in bounded),
          "with upper bound on normalized differential residual", float(radius))
    print("Two independent Galerkin charge estimates", -1.5*eigenvalues[1], -1.5*eig2[1])


if __name__ == "__main__":
    spectral_certificate()
