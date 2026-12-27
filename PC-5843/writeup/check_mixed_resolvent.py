"""Joint large-frequency tests of (103) on one unequal-spin CCLP sphere.

The first-order rows below form a test system with analytic equivariant
coefficients.  The angular scalar principal part is (105) itself.
"""
from math import ceil, log

import numpy as np
from scipy.linalg import block_diag, eigh, solve, svdvals
from scipy.special import eval_jacobi, gammaln, roots_legendre


a, b = 5 / 17, 8 / 17


def polar_basis(k, count, y):
    """Unit L2(d eta) Jacobi functions with the smooth polar orders of k."""
    m, n = map(abs, k)
    columns, derivatives = [], []
    log_envelope = (m * np.log1p(-y) + n * np.log1p(y)) / 2
    log_derivative = (-m / (1 - y) + n / (1 + y)) / 2
    for j in range(count):
        log_norm_sq = ((m + n + 1) * log(2) - log(2 * j + m + n + 1)
                       + gammaln(j + m + 1) + gammaln(j + n + 1)
                       - gammaln(j + 1) - gammaln(j + m + n + 1))
        weight = np.exp(log_envelope - log_norm_sq / 2)
        jacobi = eval_jacobi(j, m, n, y)
        dj = ((j + m + n + 1) / 2 * eval_jacobi(j - 1, m + 1, n + 1, y)
              if j else 0)
        columns.append(weight * jacobi)
        derivatives.append(weight * (dj + log_derivative * jacobi))
    return np.array(columns).T, np.array(derivatives).T


def angular_blocks(k, count):
    chars = [np.array(k), np.array(k) + 1]
    y, weights = roots_legendre(max(130, ceil(max(sum(abs(h)) for h in chars) / 2) + 70))
    G = (1 - y**2) * (a + b + (a - b) * y) / 2
    basis, angular, drift, mult = [], [], [], []
    mass_error = 0.
    for h in chars:
        g, dg = polar_basis(h, count, y)
        basis.append(g)
        q, p = (a*h[0] + b*h[1])/2, (b*h[1] - a*h[0])/2
        mag = (p - y*q)**2/G
        def product(left, factor, right):
            return left.T @ ((weights * factor)[:, None] * right)
        mass_error = max(mass_error, np.linalg.norm(product(g, 1, g)-np.eye(count), 2))
        angular.append(product(dg, G, dg) + product(g, q*q + mag, g))
        drift.append(product(g, G, dg))
        mult.append(product(g, y, g))
    cross = product(basis[0], np.sqrt(1-y*y), basis[1])
    # Multiplication by a smooth off-diagonal equivariant coefficient
    # sqrt(1-eta^2) exp[+/- i(phi1+phi2)] rotates the component weight.
    C = np.block([[mult[0], 2.5*cross], [-.4*cross.T, -mult[1]]])
    return block_diag(*angular), block_diag(*drift), C, mass_error


def ratios(k, tau, count):
    angular, drift, E, err = angular_blocks(k, count)
    lam2, vectors = eigh(angular)
    dim = len(lam2)
    ident = np.eye(dim)
    beta = (3*k[0] - 36*k[1])/34
    row_bounds, transport_bounds = [], []
    for xi in [-beta, -beta+.75, 30*tau]:
        z = tau+1j*xi
        weights_sq = (1+abs(z))**2+lam2
        weight = (vectors*np.sqrt(weights_sq)) @ vectors.T
        inv_weight = (vectors/np.sqrt(weights_sq)) @ vectors.T
        weight_sq = (vectors*weights_sq) @ vectors.T
        A11 = z*z*ident-angular-.28*drift-.3*z*E
        A12 = -.21*drift-z*(.11*ident-.19*E)
        A21 = -.7*ident-.14*E
        A22 = (z+1j*beta)*ident-E
        transport = tau*svdvals(weight @ solve(A22, inv_weight))[0]
        transport_forward = weight @ A22 @ inv_weight
        verify_transport = tau/np.sqrt(eigh(transport_forward.conj().T @ transport_forward,
                                             eigvals_only=True, subset_by_index=[0, 0])[0])
        assert abs(transport-verify_transport) < 1e-8
        transport_bounds.append(transport)
        full = np.block([[A11, A12], [A21, A22]])
        estimate = block_diag(weight_sq, weight) @ solve(full, block_diag(ident, inv_weight))
        ratio = svdvals(estimate)[0]
        inverse_sq = (vectors/weights_sq) @ vectors.T
        forward = block_diag(ident, weight) @ full @ block_diag(inverse_sq, inv_weight)
        # Rayleigh quotient of the forward normal matrix, independent of the
        # linear solve and SVD of the inverse above.
        low = eigh(forward.conj().T @ forward, eigvals_only=True, subset_by_index=[0, 0])[0]
        assert abs(1/np.sqrt(low)-ratio) < 3e-7
        row_bounds.append(ratio)
    return max(row_bounds), max(transport_bounds), err


def main():
    for count in [12, 22]:
        for tau in [8, 16, 32, 64]:
            stats = [ratios(k, tau, count) for k in [(0, 6*tau), (4*tau, -2*tau),
                                                      (2*tau, -2*tau+1), (-5*tau, 0)]]
            wave, transport, err = np.max(stats, axis=0)
            print(f"basis={count:2} tau={tau:2} full={wave:.6f} transport={transport:.6f} "
                  f"mass error={err:.2e}")
            assert err < 4e-10 and wave < 6.0 and transport < 1.6
    print("Across both truncations the large-frequency weighted second-order and transport "
          "ratios stay bounded, including exact cancellation of the transport phase.")


if __name__ == "__main__":
    main()
