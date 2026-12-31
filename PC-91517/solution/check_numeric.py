"""Numerical checks independent of the symbolic calculation. No network access."""

import numpy as np
import scipy.linalg as la
from scipy.stats import norm


def omega(k):
    eye = np.eye(k)
    zero = np.zeros_like(eye)
    return np.block([[zero, eye], [-eye, zero]])


def positive_power(matrix, power):
    values, vectors = la.eigh(matrix)
    assert values.min() > 0
    return (vectors * values**power) @ vectors.conj().T


def passive(k, rng):
    unitary, _ = la.qr(rng.normal(size=(k, k)) + 1j * rng.normal(size=(k, k)))
    return np.block([[unitary.real, -unitary.imag], [unitary.imag, unitary.real]])


def physical_seed(k, rng, pure):
    squeeze = np.exp(rng.uniform(-2, 2, k))
    transform = passive(k, rng) @ np.diag(np.r_[squeeze, 1/squeeze]) @ passive(k, rng)
    temperatures = np.full(k, 0.5) if pure else rng.uniform(0.5, 3, k)
    return (transform * np.tile(temperatures, 2)) @ transform.T


def check_poles(rng):
    # Build seeds from symplectic operations, independently of the Z,T formula.
    max_relative_error = 0.0
    trials = 0
    for k in [1, 2, 4, 7]:
        for _ in range(100):
            seed = physical_seed(k, rng, pure=True)
            lam = np.exp(rng.uniform(0, 7))
            theta = rng.uniform(-3, 3)
            eye = np.eye(k)
            target = np.vstack([eye, theta*eye])
            momentum = np.vstack([np.zeros_like(eye), eye])
            cov = lam*target@target.T + momentum@momentum.T/(4*lam) + seed
            precision = momentum.T @ la.solve(cov, momentum, assume_a="pos")
            z = seed[:k, :k]
            t = la.solve(z, seed[:k, k:], assume_a="pos")
            g = eye/lam + la.inv(z)
            poles = la.eigvals(t - 0.5j*g)
            assert poles.imag.max() < 0
            distance = theta - poles.real
            predicted = np.sum(-2*poles.imag / (distance**2 + poles.imag**2))
            relative = abs(predicted - np.trace(precision)) / np.trace(precision)
            max_relative_error = max(max_relative_error, relative)
            assert relative < 1e-8
            assert np.trace(precision) <= (1 + 1e-8)*k/min(abs(distance))

            shift = rng.uniform(-0.03, 0.03)
            query = target + shift*momentum
            covariance_change = lam*(query@query.T - target@target.T)
            relative_change = max(abs(la.eigvalsh(covariance_change, cov)))
            b = abs(shift)*np.sqrt(lam*k/min(abs(distance)))
            assert relative_change <= 2*b + b*b + 1e-8
            trials += 1
    print(f"Joint seeds checked: {trials}; max relative pole-trace error: {max_relative_error:.3e}")


def check_ancilla_reduction(rng):
    worst = 0.0
    for _ in range(50):
        k, num_spec = 2, 4
        modes = k + num_spec
        seed = physical_seed(modes, rng, pure=False)
        # Group each subsystem's positions and momenta together.
        perm = np.r_[0:k, modes:modes+k, k:modes, modes+k:2*modes]
        seed = seed[np.ix_(perm, perm)]
        target_order = 2*k
        w_tt, w_ts = seed[:target_order, :target_order], seed[:target_order, target_order:]
        w_ss = seed[target_order:, target_order:]
        lam = rng.uniform(1, 20)
        v_spec = np.diag(np.repeat([1/(4*lam), lam], num_spec))
        s_cov = w_ss + v_spec
        gain = la.solve(s_cov, w_ts.T, assume_a="pos").T
        effective = w_tt - gain @ w_ts.T
        root = positive_power(effective, 0.5)
        eig, basis = la.eigh(1j*root @ omega(k) @ root)
        pure = (root @ ((basis / abs(eig)) @ basis.conj().T) @ root).real / 2
        assert min(la.eigvalsh(effective-pure)) >= -1e-10
        assert min(la.eigvalsh(effective + 0.5j*omega(k))) >= -1e-10
        purity_error = la.norm(pure@omega(k)@pure - omega(k)/4, 2)
        worst = max(worst, purity_error)
        assert purity_error < 1e-9

        # Construct the covariance after all simulation operations in section 2.
        target_cov = physical_seed(k, rng, pure=True)
        conditional = target_cov + pure + (effective-pure)
        simulated = np.block([
            [conditional+gain@s_cov@gain.T, gain@s_cov],
            [s_cov@gain.T, s_cov],
        ])
        original = seed + la.block_diag(target_cov, v_spec)
        np.testing.assert_allclose(simulated, original, atol=1e-10)
    print(f"Ancilla reductions checked: 50; max pure-seed symplectic residual: {worst:.3e}")


def check_recent_designs(rng):
    # Nuisance compensation checked independently using QR least squares.
    d, r, count = 10, 3, 8000
    squared_lengths = np.empty(count)
    residual = 0.0
    for i in range(count):
        design = rng.normal(size=(r, d))
        q = rng.normal(size=r)
        v, _, rank, _ = la.lstsq(design, -q, lapack_driver="gelsy")
        assert rank == r
        squared_lengths[i] = v@v
        residual = max(residual, la.norm(design@v+q))
    expectation = r/(d-r-1)
    avg = squared_lengths.mean()
    err = squared_lengths.std(ddof=1)/np.sqrt(count)
    assert abs(avg-expectation) < 6*err
    assert residual < 1e-10
    print(f"Projection length squared: empirical {avg:.6f}, target {expectation:.6f}, MC SE {err:.6f}")
    print(f"Max exact-compensation numerical residual: {residual:.3e}")

    # For a recent augmented batch the prior-predictive shear precision
    # can be computed by integrating a analytically in two different ways.
    lam = 100.0
    design = np.sqrt(lam)*rng.normal(size=(r, d))
    q = np.sqrt(lam)*rng.normal(size=r)
    rows = np.column_stack([q, design])
    joint_info = np.diag(np.r_[1, np.full(d, d)]) + 4*lam*rows.T@rows
    variance = la.inv(joint_info)[0, 0]
    marginal_cov = np.eye(r)/(4*lam) + design@design.T/d
    from_marginal = 1/(1 + q @ la.solve(marginal_cov, q, assume_a="pos"))
    np.testing.assert_allclose(variance, from_marginal, rtol=1e-9)


def check_separation():
    # Smallest allowed SD ratio in the proof, dropped baseline included only
    # in the exact second value. Both directly give TV lower bounds.
    ratio_bound = 40/np.sqrt(17)
    ratio_exact = np.sqrt(1 + ratio_bound**2)
    p_self = norm.cdf(2) - norm.cdf(-2)
    p_alt = norm.cdf(2/ratio_exact) - norm.cdf(-2/ratio_exact)
    assert p_self-p_alt > 0.5
    print(f"Gaussian interval probability difference at worst boundary: {p_self-p_alt:.6f}")


if __name__ == "__main__":
    generator = np.random.default_rng(91517)
    check_poles(generator)
    check_ancilla_reduction(generator)
    check_recent_designs(generator)
    check_separation()
