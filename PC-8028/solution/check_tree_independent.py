"""Second implementation of the finite-density diagnostic, using a truth table.

This samples one Poisson(5*alpha) count at a variable and marks each hit with
its slot. Signed derivatives are evaluated by finite differences of the
multilinear extension. One random sign pattern is sampled at the root.
"""

from itertools import combinations, product
from math import sqrt

import numpy as np
from scipy.integrate import quad
from scipy.special import ndtr


N_SLOTS = 5
CUBE = np.array(list(product((-1, 1), repeat=N_SLOTS)))
TRUTH = ((CUBE[:, 0]*CUBE[:, 1] == 1) &
         (CUBE[:, 1]*CUBE[:, 2]*CUBE[:, 3]*CUBE[:, 4] == 1))

FOURIER = {}
for k in range(N_SLOTS+1):
    for a in combinations(range(N_SLOTS), k):
        c = np.mean(TRUTH*np.prod(CUBE[:, a], axis=1))
        if c:
            FOURIER[a] = c


def interpolate(x):
    result = np.full(x.shape[0], FOURIER[()])
    for a, coefficient in FOURIER.items():
        if a:
            result += coefficient*np.prod(x[:, a], axis=1)
    return result


def finite_difference(x, slots):
    rows = np.arange(len(x))
    saved = x[rows, slots].copy()
    x[rows, slots] = 1.0
    upper = interpolate(x)
    x[rows, slots] = -1.0
    lower = interpolate(x)
    x[rows, slots] = saved
    return (upper-lower)/2


def initial(seed):
    return 2*ndtr(seed/sqrt(2))-1


def scaled_scores(rng, roots, alpha, variance):
    variables = roots*N_SLOTS
    counts = rng.poisson(N_SLOTS*alpha, variables)
    owner = np.repeat(np.arange(variables), counts)
    slots = rng.integers(N_SLOTS, size=len(owner))
    literals = 2*rng.integers(2, size=(len(owner), N_SLOTS))-1
    child = literals*initial(rng.standard_normal(literals.shape))
    amplitudes = literals[np.arange(len(owner)), slots]*finite_difference(child, slots)
    cavity = np.bincount(owner, weights=amplitudes, minlength=variables).reshape(roots, N_SLOTS)/sqrt(alpha)
    seed = rng.standard_normal(cavity.shape)
    signs = 2*rng.integers(2, size=cavity.shape)-1
    root_inputs = signs*initial(seed)
    directions = np.column_stack([signs[:, i]*finite_difference(root_inputs, i) for i in range(N_SLOTS)])
    full = 2*ndtr(seed+(cavity+directions/sqrt(alpha))/sqrt(variance))-1
    omitted = 2*ndtr(seed+cavity/sqrt(variance))-1
    return sqrt(alpha)*(interpolate(signs*full)-interpolate(signs*omitted))


def main():
    phi = lambda z: np.exp(-z*z/2)/np.sqrt(2*np.pi)
    q = quad(lambda z: phi(z)*initial(z)**2, -12, 12, epsabs=1e-13)[0]
    variance = sum(len(a)*c*c*q**(len(a)-1) for a, c in FOURIER.items() if a)
    for alpha in (8, 64, 256):
        rng = np.random.default_rng(314159+10*alpha)
        values = np.concatenate([scaled_scores(rng, 32, alpha, variance) for _ in range(128)])
        se = np.std(values, ddof=1)/sqrt(len(values))
        print(f"alpha {alpha:3d}  roots {len(values)}  scaled response {values.mean():.7f}"
              f"  Monte Carlo SE {se:.7f}")


if __name__ == "__main__":
    main()

