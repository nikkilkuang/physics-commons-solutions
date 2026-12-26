"""Direct split-plane and split-triple static Jacobi spectra on both actual angular metrics."""
from math import pi, sqrt

import numpy as np
from numpy.polynomial.legendre import leggauss, legvander, legder, legval
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
from scipy.optimize import brentq

from quadrupole_stable_check import axial_profile, axial_shot, parameters, torus_profile, torus_shot
from stable_basin import DA, DT, V, matched_parameters


def potential_jet(w, sigma, params):
    z, x, ib = params
    weights = (-2*ib, 2*z, 12*sigma, 4*x)
    powers = (-3, -4, -2, -6)
    terms = [c*np.expm1(k*w) for c, k in zip(weights, powers)]
    return (-2+sum(terms), sum(k*v for k, v in zip(powers, terms)),
            sum(k*k*(v+c) for k, v, c in zip(powers, terms, weights)))


def toric_operator(p, sector, shot):
    pole, sigma, coupling = shot
    extent = 21.
    sol = torus_profile(pole, sigma, coupling, extent, 8e-14, dense=True)
    intercept = sol.y[2, -1]+extent
    params = parameters(sigma, coupling)

    # Point the coordinate u away from the origin of the angle that is being split.
    def coefficients(u):
        w, dw, v, dv = sol.sol(sector*u)[:4]
        dw, dv = sector*dw, sector*dv
        omega = 2*dw/(dv-1)
        S, Sp, Spp = potential_jet(w, sigma, params)
        broken = np.exp(v+u+(intercept if sector < 0 else 0.))
        effective = 4/broken-(Spp/3+2*omega*Sp+3*omega**2*S)
        return np.exp(2*v), effective

    def series(n, order):
        nodes, weights = leggauss(order)
        x = (nodes+1)/2
        u = np.arctanh(nodes)
        volume, cost = coefficients(u)
        a = 2*x*(1-x)
        jacobian = volume/a
        poly = legvander(nodes, n-1)
        dpoly = np.column_stack([2*legval(nodes, legder(c)) for c in np.eye(n)])
        q, qx = x[:,None]*poly, poly+x[:,None]*dpoly
        K = q.T @ ((weights*jacobian)[:,None]*q)
        N = qx.T @ ((weights*a)[:,None]*qx) + q.T @ ((weights*jacobian*cost)[:,None]*q)
        return eigh(N, K, eigvals_only=True)[:2]

    def shoot(lam, stop):
        def rhs(u, y):
            vol, cost = coefficients(u)
            return [y[1], vol*(cost-lam)*y[0]]
        rad = solve_ivp(rhs, (-stop, stop), (1., 2.), method='DOP853', rtol=5e-12, atol=1e-13)
        assert rad.success
        # At the far regular axis q'_u is the integral of -vol*(cost-lam)*q
        # out to infinity. Its leading omitted tail equals the endpoint value/2.
        vol, cost = coefficients(stop)
        return rad.y[1,-1]/rad.y[0,-1] + vol*(cost-lam)/2
    return series, lambda: brentq(lambda l: shoot(l, 10.5), -.12, .12, xtol=1e-12)


def axial_operator(shot):
    pole, sigma, coupling = shot
    sol = axial_profile(pole, sigma, coupling, 1e-5, 8e-14, dense=True)
    length = sol.t[-1]
    factor = 2*length/pi
    params = parameters(sigma, coupling)

    def coefficients(r):
        R, Rp, w, wp = sol.sol(r)[:4]
        Spp = potential_jet(w, sigma, params)[2]
        return R, Rp, 6/R**2-Spp/3+3*wp**2

    def series(n, order):
        nodes, weights = leggauss(order)
        theta = (nodes+1)*pi/4
        R, _, cost = coefficients(factor*theta)
        x = np.cos(2*theta)
        poly = legvander(x, n-1)
        dpoly = np.column_stack([legval(x, legder(c)) for c in np.eye(n)])
        q = np.sin(theta)[:,None]**2*poly
        qt = np.sin(2*theta)[:,None]*(poly-2*np.sin(theta)[:,None]**2*dpoly)
        K = q.T @ ((weights*R**2*factor)[:,None]*q)
        N = qt.T @ ((weights*R**2/factor)[:,None]*qt) + q.T @ ((weights*R**2*factor*cost)[:,None]*q)
        return eigh(N, K, eigvals_only=True)[:2]

    def shoot(lam):
        def rhs(r, y):
            R, Rp, cost = coefficients(r)
            return [y[1], (cost-lam)*y[0]-2*Rp/R*y[1]]
        start = 1e-4
        rad = solve_ivp(rhs, (start, length), (1., 2/start), method='DOP853',
                        rtol=3e-12, atol=1e-13)
        assert rad.success
        return rad.y[1, -1]/rad.y[0, -1]
    return series, lambda: brentq(shoot, -.12, .12, xtol=9e-13)


def check(p):
    eps = 14*p**2
    c = (20-111*p)/sqrt(14)
    hu = (c+sqrt(c*c+4*float(DA)))/(2*float(DA))
    tshot, _ = matched_parameters(p, torus_shot, True)
    ashot, _ = matched_parameters(p, axial_shot, True)
    predictions = (-2*float(V)/float(DT)-c/sqrt(float(DT)),
                   -2*float(V)/float(DT)+c/sqrt(float(DT)), 2*hu*(c+2*float(V)*hu))
    result = []
    for name, (galerkin, shooting) in zip(('toric psi', 'toric phi', 'axial triple'),
            (toric_operator(p, 1, tshot), toric_operator(p, -1, tshot), axial_operator(ashot))):
        low = galerkin(7, 64)
        refined = galerkin(11, 128)
        ode = shooting()
        err = max(abs(refined[0]-low[0]), abs(refined[0]-ode))
        assert refined[1] > 13 and refined[0] > 0 and err < 2e-8
        result.append(refined[0]/eps)
        print(f"p={p:g}, {name}: J ground={refined[0]:.11g}, first excited={refined[1]:.7f}, "
              f"two resolutions and IVP disagreement={err:.2g}, J/eps={result[-1]:.8f}")
    ordered = sorted(result[:2])+result[2:]
    print("Compared to leading split eigenvalues", np.round(predictions, 8))
    return np.max(abs(np.array(ordered)-predictions))


if __name__ == '__main__':
    errs = [check(p) for p in (.012, .006, .003)]
    assert errs[-1] < .035 and errs[-1] < errs[0]/2
    print("Maximum error of the three scaled stationary eigenvalue predictions:", np.round(errs, 8))
