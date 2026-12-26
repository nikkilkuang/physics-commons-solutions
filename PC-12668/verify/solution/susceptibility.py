"""A growing electric shape mode on the distorted thermal disk and its transfer."""
import math

import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import gammaln, hyp2f1

from coordinate_mode import field_equations
from toric_spectrum import defects, functions, geometry, matrices


def radial(z, gamma):
    x, v = np.cosh(z), np.sinh(z)
    mass = gamma*(1+gamma)
    P = hyp2f1(-gamma, gamma+1, 1, (1-x)/2)
    Px = mass*hyp2f1(1-gamma, 2+gamma, 2, (1-x)/2)/2
    Pz = v*Px
    return (np.array([P, Pz, mass*P-x*Px]),
            np.array([v*Pz, v*mass*P, mass*(x*P+v*Pz)]))


def product(f, g):
    return np.array([f[0]*g[0], f[0]*g[1]+f[1]*g[0],
                     f[0]*g[2]+2*f[1]*g[1]+f[2]*g[0]])


def jets(shape, components, mode=0):
    values = np.zeros(shape, complex)
    first = np.zeros((5,)+shape, complex)
    second = np.zeros((5, 5)+shape, complex)
    for indices, a, b in components:
        values[indices] += a[0]*b[0]
        first[(1,)+indices] += a[1]*b[0]
        first[(2,)+indices] += a[0]*b[1]
        second[(1, 1)+indices] += a[2]*b[0]
        second[(1, 2)+indices] += a[1]*b[1]
        second[(2, 2)+indices] += a[0]*b[2]
    second[2, 1] = second[1, 2]
    first[3] = 1j*mode*values
    second[:, 3] = 1j*mode*first
    second[3, :] = second[:, 3]
    return values, first, second


def physical(k, n):
    val, vec = matrices(k, n)
    near = np.flatnonzero((val.real > -.25) & (val.real < 0) & (abs(val.imag) < 1e-9))
    err = np.max(defects(k, n, val[near], vec[:, near]), axis=0)
    which = near[err < 2e-7]
    assert len(which) == 1
    i = which[0]
    coeff = vec[:, i].real.reshape(5, n)
    return val[i].real, coeff/np.sum(coeff[3])


def direct(k, mass, coeff, z, x):
    gamma = (np.sqrt(1+4*mass)-1)/2
    B0, I, _, tf = geometry(np.array([x]), k)
    B = B0[:, 0]
    I = I[:, :, 0]
    G = np.array([1/I[0], -I[1]/I[0]**2, 2*I[1]**2/I[0]**3-I[2]/I[0]**2])
    tf = tf[..., 0]
    pol = functions(np.array([x]), coeff.shape[1])[:, 0, :]@coeff.T
    H = np.sum([product(tf[:, j], pol[:, j]) for j in range(3)], axis=0)
    X = np.array([x, 1., 0.])
    P, q = product(X, pol[:, 3]), product(X, pol[:, 4])
    v, c = np.sinh(z), np.cosh(z)
    tt = -np.array([v*v, 2*v*c, 2*(v*v+c*c)])
    unit = np.array([1., 0., 0.])
    bg = [((0, 0), tt, B), ((1, 1), unit, B)]
    bg.extend(((2+i, 2+i), unit, G[:, i]) for i in range(3))
    g = jets((5, 5), bg)
    S, V = radial(z, gamma)
    h0 = [((0, 0), product(tt, S), product(P, B)), ((1, 1), S, product(P, B))]
    h0.extend(((2+i, 2+j), S, H[:, i, j]) for i, j in np.ndindex(3, 3))
    h = jets((5, 5), h0, 2)
    e = np.sqrt(3)/4
    _, dA, ddA = jets((5,), [((0,), e*np.array([c-1, v, c]), unit)])
    _, dv, ddv = jets((5,), [((0,), e*V, q)], 2)
    F, dF = dA-dA.T, dv-dv.T
    E, J = field_equations(*g, *h, F, dF, ddA-ddA.transpose(0, 2, 1),
                           ddv-ddv.transpose(0, 2, 1))
    inv = np.linalg.inv(g[0])
    dinv = -inv@h[0]@inv
    invariant = np.sum((inv@F@inv)*F)
    delta = 2*np.sum((dinv@F@inv)*F)+2*np.sum((inv@F@inv)*dF)
    expected = 2*(mass*q[0]-P[0])*S[0]
    ortho = np.sqrt(abs(np.diag(inv)))
    return (np.max(abs(E)*ortho[:, None]*ortho[None, :]),
            np.max(abs(J)/ortho), abs(delta/invariant-expected))


def matching(gamma):
    eta, correction = .31, .23
    mass0 = gamma*(1+gamma)
    mass1 = (gamma+eta)*(1+gamma+eta)
    leading = np.exp(gamma*np.log(2)+gammaln(.5+gamma)
                     -gammaln(1+gamma)-.5*np.log(np.pi))
    # The exact extremal profile is rho**gamma * (1+correction*rho**eta).
    def mass(rho):
        x = correction*rho**eta
        return (mass0+mass1*x)/(1+x)

    previous = np.inf
    for length in (16., 32., 56.):
        h = np.exp(-length)
        z0 = 4.e-6
        end = np.arccosh(1/h)
        def equation(z, U):
            return [U[1], mass(h*np.cosh(z))*U[0]-U[1]/np.tanh(z)]
        sol = solve_ivp(equation, (z0, end), [1+mass(h)*z0**2/4, mass(h)*z0/2],
                        method='DOP853', rtol=3e-12, atol=2e-15)
        assert sol.success
        horizon = (1+correction)/sol.y[0, -1]
        err = abs(horizon*h**(-gamma)-1/leading)
        print(f'log(h)={-length:g}, scaled scalar Dirichlet response {horizon*h**(-gamma):.11f}, '
              f'error from 1/A_gamma {err:.3g}')
        assert err < previous
        previous = err
    assert previous < 1e-7
    return leading


def main():
    k = 1.01
    low, first = physical(k, 6)
    mass, coeff = physical(k, 8)
    gamma = (math.sqrt(1+4*mass)-1)/2
    ratio = 2*(mass*np.sum(coeff[4])-1)
    low_ratio = 2*(low*np.sum(first[4])-1)
    assert abs(mass-low) < 1e-9 and abs(ratio-low_ratio) < 2e-8
    print(f'k={k}, mass {mass:.12f}, upper exponent {gamma:.12f}, '
          f'axis delta(F^2)/F^2 per unit axis P {ratio:.10f}')
    errors = np.max([direct(k, mass, coeff, z, x)
                     for z in (.22, .89, 1.8) for x in (.17, .52, .82)], axis=0)
    print('Unreduced thermal metric, electric and invariant errors', errors)
    assert np.max(errors) < 2e-8 and abs(ratio) > 1
    print(f'Legendre transfer A_gamma {matching(gamma):.12f}')


if __name__ == '__main__':
    main()
