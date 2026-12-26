"""Check the finite-shape eigenvalue against equations and the symmetric form."""
import numpy as np

from toric_energy import eig
from toric_spectrum import defects, matrices


def physical_root(k, n, gauge, mode=2):
    values, vectors = matrices(k, n, weight=gauge, mode=mode)
    use = np.flatnonzero((values.real > -5) & (values.real < 0.5) &
                         (abs(values.imag) < 1e-8))
    errors = np.asarray(defects(k, n, values[use], vectors[:, use], mode=mode))
    passed = np.max(errors, axis=0) < 2e-5
    if not passed.any():
        raise AssertionError(f'No root passed the raw equations at k={k}, n={n}')
    col = np.flatnonzero(passed)[np.argmin(values[use[passed]].real)]
    result = values[use[col]].real
    mixed, angular, others = errors[:, col]
    print(f'k={k:g}, n={n}, gauge={gauge:g}: lambda={result:.12f}, '
          f'raw residuals mixed={mixed:.3g}, angular={angular:.3g}, '
          f'fibre/Maxwell={others:.3g}')
    return result, errors[:, col]


if __name__ == '__main__':
    round_value, _ = physical_root(1., 6, 1.)
    assert abs(round_value) < 1e-9
    small, _ = physical_root(1.01, 8, 1.)
    assert abs(small + .0454882408) < 1e-8
    low, _ = physical_root(2., 16, 1.)
    high, residuals = physical_root(2., 24, 1.)
    changed, _ = physical_root(2., 20, .7)
    assert max(abs(high-low), abs(high-changed)) < 3e-9
    assert np.max(residuals) < 5e-9
    values, _, asymmetry = eig(2., 8)
    print(f'Symmetric form k=2, n=8: lambda={values[0]:.12f}, '
          f'relative antisymmetric part={asymmetry:.3g}')
    assert high < -1.21959 and abs(high-values[0]) < 1e-8 and asymmetry < 1e-9
