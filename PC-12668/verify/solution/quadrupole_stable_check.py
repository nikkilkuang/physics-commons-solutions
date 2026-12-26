"""Two independent nonlinear horizon shootings at the finite quartic cancellation."""
from math import exp, expm1, pi, sqrt
from typing import NamedTuple

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

CRITICAL = 7/4
COUPLING = -49/9216


def parameters(sigma, coupling=COUPLING):
    a = coupling/sigma
    z = 2*(3+6*sigma)/(1+sqrt(1+24*a*(3+6*sigma)))
    x = a*z*z
    inverse_warp = 4*sigma+4*z/3+4*x
    return z, x, inverse_warp


def potential(w, sigma, params):
    z, x, inverse_warp = params
    weights = (-2*inverse_warp, 2*z, 12*sigma, 4*x)
    powers = (-3, -4, -2, -6)
    terms = [a*expm1(p*w) for a, p in zip(weights, powers)]
    return -2+sum(terms), sum(p*t for p, t in zip(powers, terms))


def charge(sigma, coupling=COUPLING):
    z, x, _ = parameters(sigma, coupling)
    return sigma*sqrt(z)*(1+4*x/z)


def charge_and_area(area_ratio, charge_ratio, sigma):
    actual = charge(sigma)*charge_ratio
    charge_radius = brentq(lambda s: charge(s)-actual, CRITICAL-.045, CRITICAL+.18, xtol=6e-15)
    return 8*(charge_radius+parameters(charge_radius)[1]), area_ratio*(sigma/charge_radius)**1.5


class Shot(NamedTuple):
    regularity: float
    constraint: float
    shape: float
    area: float
    flux: float
    convexity: float


def torus_profile(amplitude, sigma, coupling, extent=19., tolerance=2e-13, dense=False):
    params = parameters(sigma, coupling)
    z, x, _ = params
    g = 4*x/z

    def equations(xi, state):
        w, wp, v, vp, area, flux = state
        U, Up = potential(w, sigma, params)
        vol = exp(2*v)
        return [wp, -vol*Up/3, vp, 2*vol*U, vol*exp(-3*w),
                vol*(exp(-4*w)+g*exp(-6*w))/(1+g)]

    result = solve_ivp(equations, (-extent, extent), [amplitude, 0., -extent, 1., 0., 0.],
                       rtol=tolerance, atol=tolerance/40, method="DOP853", dense_output=dense)
    assert result.success
    return result


def torus_shot(amplitude, sigma, coupling, extent=19., tolerance=2e-13):
    result = torus_profile(amplitude, sigma, coupling, extent, tolerance)
    z, x, _ = parameters(sigma, coupling)
    w, wp, v, vp, area, flux = result.y[:, -1]
    cone = exp((v+extent)/2)
    convexity = min(1+12*x/z*np.exp(-2*result.y[0]))
    return Shot(wp, vp+1, (amplitude-w)/2, 2*cone*area, 2*cone*flux, convexity)


def axial_profile(amplitude, sigma, coupling, initial_radius=2e-5, tolerance=2e-13, dense=False):
    params = parameters(sigma, coupling)
    z, x, _ = params
    g = 4*x/z
    w0 = 3*amplitude
    U0, Up0 = potential(w0, sigma, params)
    r = initial_radius
    initial = [r+U0*r**3/12, 1+U0*r*r/4, w0-Up0*r*r/18, -Up0*r/9,
               r**3*exp(-3*w0)/3, r**3*(exp(-4*w0)+g*exp(-6*w0))/(3*(1+g))]

    def equations(ell, state):
        radius, velocity, w, wp, area, flux = state
        U, Up = potential(w, sigma, params)
        return [velocity, radius*(U-1.5*wp**2)/2, wp, -2*velocity*wp/radius-Up/3,
                radius**2*exp(-3*w), radius**2*(exp(-4*w)+g*exp(-6*w))/(1+g)]

    def equator(ell, state):
        return state[1]

    equator.terminal = True
    equator.direction = -1
    result = solve_ivp(equations, (r, 2.15), initial, method="DOP853", events=equator,
                       rtol=tolerance, atol=tolerance/40, dense_output=dense)
    assert result.success and len(result.t_events[0]) == 1
    return result


def axial_shot(amplitude, sigma, coupling, initial_radius=2e-5, tolerance=2e-13):
    result = axial_profile(amplitude, sigma, coupling, initial_radius, tolerance)
    params = parameters(sigma, coupling)
    z, x, _ = params
    radius, velocity, w, wp, area, flux = result.y[:, -1]
    U, _ = potential(w, sigma, params)
    constraint = 1+radius**2*U/2+3*radius**2*wp**2/4
    return Shot(wp, constraint, (3*amplitude-w)/4, 4*area/pi, 4*flux/pi,
                min(1+12*x/z*np.exp(-2*result.y[2])))


def matched(shot, amplitude, bracket):
    def residual(sigma):
        return shot(amplitude, sigma, COUPLING).regularity/amplitude

    sigma = brentq(residual, *bracket, xtol=6e-15, rtol=1e-15)
    data = shot(amplitude, sigma, COUPLING)
    assert abs(data.constraint) < 4e-11 and abs(data.regularity) < 8e-13
    detuning, relative_area = charge_and_area(data.area, data.flux, sigma)
    return data.shape, detuning, relative_area, data.convexity


def torus(amplitude, extent=19., tolerance=2e-13):
    def shoot(value, sigma, coupling):
        return torus_shot(value, sigma, coupling, extent, tolerance)
    return matched(shoot, amplitude, (CRITICAL-2*amplitude**2, CRITICAL+9*amplitude**2))


def axial(amplitude, initial_radius=2e-5, tolerance=2e-13):
    def shoot(value, sigma, coupling):
        return axial_shot(value, sigma, coupling, initial_radius, tolerance)
    return matched(shoot, amplitude, (CRITICAL-3*amplitude**2, CRITICAL+48*amplitude**2))


def run():
    # Two different orbit types have different cubic projections. Solving both
    # in their proper intrinsic coordinates also tests the unrestricted splitting.
    for solver, expected in ((torus, 1652/15), (axial, 480.)):
        measured = []
        for input_amplitude in (.015, .008, .004):
            samples = [solver(sign*input_amplitude) for sign in (-1, 1)]
            ratio = np.mean([epsilon/t**2 for t, epsilon, area, convex in samples])
            convex = min(row[-1] for row in samples)
            assert convex > 0
            measured.append(ratio)
            print(f"{solver.__name__} |input|={input_amplitude:g}, sign-averaged detuning/amplitude^2="
                  f"{ratio:.8f}, minimum sampled constitutive derivative={convex:.6f}", flush=True)
            if solver is torus and input_amplitude == .008:
                refined = torus(input_amplitude, extent=21., tolerance=9e-14)
                assert max(abs(a-b) for a, b in zip(samples[1][:3], refined[:3])) < 2e-9
                entropy = (1-refined[2])/refined[1]**2
                print(f"Equal-charge deficit/detuning^2={entropy:.10g}, leading value "
                      f"{15/422912:.10g}", flush=True)
                assert abs(entropy/(15/422912)-1) < .015
        extrapolated = (4*measured[2]-measured[1])/3
        print(f"{solver.__name__} extrapolated {extrapolated:.8f}, cubic prediction {expected:.8f}.", flush=True)
        assert abs(extrapolated-expected) < .025


if __name__ == "__main__":
    run()
