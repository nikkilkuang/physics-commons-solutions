"""Nonlinear thermal scaling: null focusing and the second-order bolt area."""
import math

import numpy as np
import sympy as sp
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad, solve_ivp
from scipy.special import gammaln, hyp2f1

from susceptibility import physical
from toric_energy import forms
from toric_spectrum import functions, geometry


def null_equation():
    """Compute the rr Ricci and electric rows in ingoing coordinates."""
    time, R, x, psi, phi = coords = sp.symbols('v R x psi phi', real=True)
    a, e, alpha = sp.symbols('a e alpha', real=True)
    B = sp.Function('B')(x)
    P, q = [sp.Function(name)(x, psi) for name in ('P', 'q')]
    d1, d2 = [sp.Function(name)(x, psi) for name in ('d1', 'd2')]
    d = (d1, d2, -d1-d2)
    U = [sp.Function(name)(x) for name in ('U1', 'U2', 'U3')]
    S, w = [sp.Function(name)(R) for name in ('S', 'w')]
    f = R**2-1
    warp = B*(1+a*P*S)
    angular = [U[i]*sp.exp(a*S*d[i]+2*a*a*w/3) for i in range(3)]
    g = sp.diag(-f*warp, 0, *angular)
    g[0, 1] = g[1, 0] = warp
    inv = sp.diag(0, f/warp, *[1/v for v in angular])
    inv[0, 1] = inv[1, 0] = 1/warp
    assert (inv*g-sp.eye(5)).applyfunc(sp.simplify) == sp.zeros(5)

    from functools import lru_cache

    @lru_cache(None)
    def christoffel(i, j, k):
        return sp.factor(sum(inv[i, l]*(g[l, j].diff(coords[k])
                                        + g[l, k].diff(coords[j])
                                        - g[j, k].diff(coords[l]))/2
                             for l in range(5) if inv[i, l] != 0))

    ric = sum(christoffel(i, 1, 1).diff(coords[i])
              - christoffel(i, i, 1).diff(R) for i in range(5))
    ric += sum(christoffel(i, i, j)*christoffel(j, 1, 1)
               - christoffel(i, 1, j)*christoffel(j, 1, i)
               for i in range(5) for j in range(5))
    expected = -w.diff(R, 2)-S.diff(R)**2*sum(v*v for v in d)/4
    assert sp.simplify(ric.diff(a, 2).subs(a, 0)/2-expected) == 0

    # A_tau d(tau) in v,R coordinates. The one-form is regular at R=1.
    At = e*(R-1)+a*q*f*S.diff(R)
    A = [At, -At/f, 0, 0, 0]
    F = sp.Matrix(5, 5, lambda i, j: sp.diff(A[j], coords[i])-sp.diff(A[i], coords[j]))
    Fr = F.row(1)
    null_stress = (Fr*inv*Fr.T)[0]
    F0 = F.subs(a, 0)
    I0 = -sp.trace((inv.subs(a, 0)*F0)**2)
    assert sp.simplify(I0+2*e**2/B**2) == 0
    dq_norm = sum(q.diff(coords[i+2])**2/U[i] for i in range(3))
    assert sp.simplify(null_stress.diff(a, 2).subs(a, 0)/2-S.diff(R)**2*dq_norm) == 0
    assert null_stress.subs(a, 0) == null_stress.diff(a).subs(a, 0) == 0
    assert sp.expand(2*(1-2*alpha*I0)-2*(1+4*alpha*e**2/B**2)) == 0
    print('Five-dimensional null Einstein and nonlinear electric rows give the area integrand.')


def radial_factor(nu):
    mass = -nu*(1-nu)
    A = math.exp(-nu*math.log(2)+gammaln(.5-nu)-gammaln(1-nu)-math.log(math.pi)/2)

    def hyper(t):
        return (1-t)*hyp2f1(1+nu, nu, 2, 1-t)**2

    # t=2/(1+R) removes the infinite integration interval.
    integral, _ = quad(hyper, 0., 1., weight='alg', wvar=(2*nu-1, 0.),
                       epsabs=2e-12, epsrel=2e-13, limit=200)
    direct = mass*mass*integral/A**2

    # The Legendre virial identity allows an independent short-range IVP.
    def disk(z, state):
        value, slope, _ = state
        return [slope, mass*value-slope/np.tanh(z), slope*slope/np.sinh(z)]

    z0 = 1e-6
    init = [1+mass*z0**2/4, mass*z0/2, mass**2*z0**2/8]
    ivp = solve_ivp(disk, (z0, 45.), init, method='DOP853', rtol=2e-13, atol=2e-16)
    assert ivp.success
    from_virial = (-mass/2-ivp.y[2, -1])/A**2
    assert abs(from_virial-direct) < 3e-12
    assert mass**2/(2*nu*(1+2*nu)*A**2) < direct < -mass/(2*A**2)
    return direct, abs(direct-from_virial)


def angular_factor(k, coeff, nquad):
    y, weights = leggauss(nquad)
    x = (1+y)/2
    _, inv, _, basis = geometry(x, k)
    inv = inv[0].real
    pol = functions(x, coeff.shape[1])@coeff.T
    tensor = np.einsum('aijx,xa->ijx', basis[0], pol[0, :, :3])
    squared = np.einsum('ijx,ix,jx->x', abs(tensor)**2, inv, inv)
    e2 = 3/16
    q = x*pol[0, :, 4]
    qx = pol[0, :, 4]+x*pol[1, :, 4]
    gradient = inv[0]*qx**2+inv[1]*4*q**2
    # The cosine phase has one half of the complex Fourier norm.
    return (weights/2)@(squared/8+e2*gradient)


def main():
    null_equation()
    k = 1.01
    for n in (6, 8):
        mass, coeff = physical(k, n)
        nu = (1-math.sqrt(1+4*mass))/2
        J, radial_difference = radial_factor(nu)
        angular = angular_factor(k, coeff, 52)
        # Independently solve the constrained symmetric problem with flux
        # reconstructed from the warp constraint, without using electric q.
        from scipy.linalg import eigh
        stiffness, gram, _ = forms(k, n, 73)
        vals, vectors = eigh(stiffness, gram, subset_by_index=(0, 0))
        v = vectors[:, 0]
        v /= v[3*n:].sum()
        second = (v@gram@v)/8
        assert abs(mass-vals[0]) < 3e-9 and abs(angular-second) < 8e-8
        print(f'k={k:g}, n={n}, nu={nu:.12f}, radial factor {J:.12f}, '
              f'angular factor {angular:.11f}, area loss per squared unit pole amplitude '
              f'{J*angular:.12f}, independent radial and angular differences '
              f'{radial_difference:.3g}, {abs(angular-second):.3g}')
    for nu in (.005, .19, .37):
        J, err = radial_factor(nu)
        print(f'nu={nu:g}, radial factor {J:.12f}, virial/IVP difference {err:.3g}')


if __name__ == '__main__':
    main()
