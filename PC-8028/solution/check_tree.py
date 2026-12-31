"""Independent finite-density check of the signed, ordered tree response in (15).

The outputs are Monte Carlo diagnostics for a smooth two-coordinate readout.
The manuscript's inequality does not use these estimates.
"""

from itertools import product
from math import asin, pi, sqrt

import numpy as np
from scipy.special import erf


# Multilinear extension of the Boolean predicate
# (1+x0*x1)(1+x1*x2*x3*x4)/4 on the vertices of the 5-cube.
ARITY = 5
MONOMIALS = ((0, 1), (1, 2, 3, 4), (0, 2, 3, 4))
Q = 2*asin(1/3)/pi
FIELD_VARIANCE = (Q+4*Q**3)/8


def value(inputs):
    return (1+sum(np.prod(inputs[:, a], axis=1) for a in MONOMIALS))/4


def derivative(signed_inputs, index):
    remaining = [tuple(j for j in a if j != index) for a in MONOMIALS if index in a]
    return sum(np.prod(signed_inputs[:, a], axis=1) for a in remaining)/4


def independent_cavity_fields(rng, alpha, roots):
    # Each slot has Poisson(alpha) clauses at a variable. For the other
    # positions, the independent literal signs can be absorbed in the odd
    # initial magnetizations. The variable's own sign multiplies the derivative.
    count = roots*ARITY
    field = np.zeros(count)
    for i in range(ARITY):
        degrees = rng.poisson(alpha, count)
        owners = np.repeat(np.arange(count), degrees)
        starts = erf(rng.normal(size=(len(owners), ARITY))/2)
        signs = 2*rng.integers(0, 2, size=len(owners))-1
        contributions = signs*derivative(starts, i)
        field += np.bincount(owners, weights=contributions, minlength=count)
    return field.reshape(roots, ARITY)/sqrt(alpha)


def sample_batch(rng, alpha, roots):
    seed = rng.normal(size=(roots, ARITY))
    starts = erf(seed/2)
    y = independent_cavity_fields(rng, alpha, roots)
    original = erf((seed+y/sqrt(FIELD_VARIANCE))/sqrt(2))
    response = np.zeros(roots)
    # Integrate all signs of the marked factor and the final spin rounding.
    for sign_tuple in product((-1, 1), repeat=ARITY):
        signs = np.array(sign_tuple)
        directions = np.stack([signs[i]*derivative(signs*starts, i)
                               for i in range(ARITY)], axis=1)
        full = erf((seed+(y+directions/sqrt(alpha))/sqrt(FIELD_VARIANCE))/sqrt(2))
        response += value(signs*full)-value(signs*original)
    return response*sqrt(alpha)/(2**ARITY)


def main():
    target = sqrt(FIELD_VARIANCE)*sqrt(2/(3*pi))
    print(f"Gaussian limit {target:.9f}")
    for alpha in (8, 64, 256):
        rng = np.random.default_rng(8028000+alpha)
        responses = np.concatenate([sample_batch(rng, alpha, 64) for _ in range(64)])
        standard_error = responses.std(ddof=1)/sqrt(len(responses))
        print(f"alpha {alpha:3d}  roots {len(responses)}  scaled response {responses.mean():.7f}"
              f"  Monte Carlo SE {standard_error:.7f}")


if __name__ == "__main__":
    main()

