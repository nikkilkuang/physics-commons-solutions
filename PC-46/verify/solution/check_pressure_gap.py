"""Test the rigid quadrupole comparison on a causal star with repeated c=1/4 crossings."""

from math import exp, expm1, log, log1p, pi, sqrt

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

from check_stratified_rotation import Star


SURFACE_DENSITY = 1.e-5
TRANSITION_PRESSURE = 5.e-5
CENTRAL_PRESSURE = 5.


def density(p):
    """Densities and pressures include 4*pi. d(rho)/dp >= 1 on the body."""
    if p <= 0:
        return SURFACE_DENSITY+p
    if p < TRANSITION_PRESSURE:
        ratio = (p/TRANSITION_PRESSURE)**16
        fraction = ratio/(1+ratio)
    else:
        fraction = 1/(1+(TRANSITION_PRESSURE/p)**16)
    return p+SURFACE_DENSITY+(1-SURFACE_DENSITY)*fraction


class RadiusSolution(Star):
    """Static background in log radius, with the surface scaled to one for Hartle."""

    def __init__(self, tol):
        r0 = 1.e-7
        self.log_start = log(r0)
        rho_c = density(CENTRAL_PRESSURE)
        gravity = rho_c/3+CENTRAL_PRESSURE

        def rhs(logr, state):
            c, p, nu, e = state
            r2 = exp(2*logr)
            rho = density(p)
            slope = (c+r2*p)/(1-2*c)
            return [r2*rho-c, -(rho+p)*slope, slope,
                    (4+e)*r2*(rho+p)/(1-2*c)-e*(e+3)]

        def surface(logr, state):
            return state[1]

        def crossing(logr, state):
            return state[0]-.25

        def extremum(logr, state):
            return exp(2*logr)*density(state[1])-state[0]

        surface.terminal = True
        initial = [rho_c*r0*r0/3,
                   CENTRAL_PRESSURE-(rho_c+CENTRAL_PRESSURE)*gravity*r0*r0/2,
                   gravity*r0*r0/2, (4/5)*(rho_c+CENTRAL_PRESSURE)*r0*r0]
        sol = solve_ivp(rhs, (self.log_start, log(1000.)), initial,
                        events=(surface, crossing, extremum), method="DOP853", dense_output=True,
                        rtol=tol, atol=[tol/100, tol*1e-6, tol/100, tol/100],
                        first_step=.003, max_step=.04)
        assert sol.success and len(sol.t_events[0]) == 1 and len(sol.t_events[1]) == 3
        self.static = sol.sol
        self.R = exp(sol.t[-1])
        self.C, _, nu_surface, e_surface = sol.y[:, -1]
        self.lapse_scale = sqrt(1-2*self.C)*exp(-nu_surface)
        self.crossings = np.exp(sol.t_events[1])
        self.peak = max(self.C, *sol.y_events[2][:, 0])
        self.J = e_surface/(2*(3+e_surface))
        self.check_pressure_profile()

    def check_pressure_profile(self):
        logs = np.linspace(self.log_start, log(self.R), 3001)
        c, p = self.static(logs)[:2]
        z = p*np.exp(2*logs)
        low = c <= .25
        Z = c*(3-c*(24/5+c*(96/25+128*c/25)))
        H = 3*(c+z)/((3*c+z)*np.sqrt(1-2*c))
        assert np.all(z[low] <= Z[low] + 1e-12*c[low])
        assert np.max(H[~low]) < 93*sqrt(2)/56

    def data(self, x):
        r = x*self.R
        if r == 0:
            p = CENTRAL_PRESSURE
            rho = density(p)
            mass_over_r3 = rho/3
            c = nu = db = dnu = 0.
        else:
            c, p, nu, _ = self.static(log(r))
            rho = density(p)
            mass_over_r3 = c/(r*r)
            db = -2*(rho*r*r-c)/x
            dnu = (c+p*r*r)/((1-2*c)*x)
        scale = self.R**2
        return (scale*rho/(4*pi), 0., scale*mass_over_r3, scale*p/(4*pi),
                self.lapse_scale*exp(nu), 1-2*c, db, dnu)


def pressure_solution(tol):
    """Independently evolve TOV, dragging and the original two Hartle equations in pressure."""
    rho_c = density(CENTRAL_PRESSURE)
    d2 = rho_c/3+CENTRAL_PRESSURE
    total_c = rho_c+CENTRAL_PRESSURE
    y0 = 1.e-10
    end = log1p(CENTRAL_PRESSURE/SURFACE_DENSITY)
    central_drop = -(CENTRAL_PRESSURE+SURFACE_DENSITY)*expm1(-y0)
    x0 = 2*central_drop/(total_c*d2)
    initial = [x0, rho_c*x0/3, d2*x0/2, (2/5)*total_c*x0, (4/5)*total_c*x0,
               1., d2/2, 0., -total_c/6]

    def pressure(y):
        return SURFACE_DENSITY*expm1(end-y)

    def rhs(y, state):
        x, c, nu, logw, e, ah, av, ap, aq = state
        p = pressure(y)
        rho = density(p)
        b = 1-2*c
        d = c+x*p
        Y = x*(rho+p)
        dlogr = (p+SURFACE_DENSITY)*b/((rho+p)*d)
        out = [2*x, x*rho-c, d/b, e, (4+e)*Y/b-e*(e+3)]
        # j^2 w^2 in the unnormalized central time coordinate. The combination
        # is unchanged if the lapse and angular velocity are both rescaled.
        jjww = b*exp(2*(logw-nu))
        spin = x*jjww*(e*e/6+2*Y/(3*b))
        grad_spin = x*jjww*e*e/3
        for h2, v4, source in ((ah, av, 0.), (ap, aq, 1.)):
            h, v = x*h2, x*x*v4
            dv = 2*d*h/b-source*(1+d/b)*spin
            dh = -dv+h-source*spin+(2*h*(x*rho-3*c)+4*v+source*(spin-grad_spin))/(2*d)
            out.extend([(dh-2*h)/x, (dv-4*v)/(x*x)])
        return np.asarray(out)*dlogr

    sol = solve_ivp(rhs, (y0, end), initial, method="DOP853", rtol=tol,
                    atol=tol*1.e-3, first_step=.01*y0, max_step=.06, dense_output=True)
    assert sol.success
    # Bracket crossings in a uniform pressure grid, separately from the radius events.
    grid = np.linspace(y0, end, 2001)
    xs, cs = sol.sol(grid)[:2]
    ts = xs*np.array([density(pressure(y)) for y in grid])

    def roots(values, function):
        return [brentq(function, lo, hi, xtol=2e-14)
                for lo, hi, left, right in zip(grid, grid[1:], values, values[1:])
                if left*right < 0]

    crossings = roots(cs-.25, lambda y: sol.sol(y)[1]-.25)
    extrema = roots(ts-cs, lambda y: sol.sol(y)[0]*density(pressure(y))-sol.sol(y)[1])
    x, c, nu, logw, e, ah, av, ap, aq = sol.y[:, -1]
    radius = sqrt(x)
    peak = max(c, *(sol.sol(y)[1] for y in extrema))
    crossing_radii = np.array([sqrt(sol.sol(y)[0]) for y in crossings])

    # The decaying vacuum basis is computed from its independent logarithmic form.
    import mpmath as mp
    with mp.workdps(50):
        mass = mp.mpf(float(c))  # in units of the surface radius

        def hdec(r):
            return 5/(16*mass**5)*(3*r*(2*mass-r)*mp.log1p(-2*mass/r)
                    +2*mass/r*(3*r*r-6*mass*r-2*mass**2)*(r-mass)/(2*mass-r))

        A = float(hdec(1))
        cT = float(mass/2*(mp.diff(hdec, 1)+(2*mass/(1-2*mass)+2)*hdec(1)))
    spin2 = x*(1-2*c)*exp(2*(logw-nu))*e**2/36  # J^2/R^4
    _, excess = np.linalg.solve([[ah*x, -A], [av*x*x, -cT]],
                                [(1+1/c)*spin2-ap*x, spin2-aq*x*x])
    return radius, c, peak, crossing_radii, 1+c*excess/spin2


def compare():
    radial = RadiusSolution(3.e-12)
    radius, compactness, peak, crossings, q_pressure = pressure_solution(1.5e-11)
    assert len(crossings) == 3
    coarse = radial.C*radial.hartle(3.e-7)/radial.J**2
    q_radius = radial.C*radial.hartle(1.e-7)/radial.J**2
    relative = max(abs(a/b-1) for a, b in zip(
        [radius, compactness, peak, *crossings, q_pressure, coarse],
        [radial.R, radial.C, radial.peak, *radial.crossings, q_radius, q_radius]))
    assert relative < 1.e-7, relative
    lower = 1+9*(1+peak)*(1-2*peak)**2/(50*peak)
    assert q_pressure > lower > 1.02
    print(f"layered causal TOV: R={radius:.9f}, M/R={compactness:.10f}, max m/r={peak:.10f}")
    print("c=1/4 crossing radii", ", ".join(f"{r:.9f}" for r in crossings))
    print(f"rigid -M Q2/J1^2={q_pressure:.9f}, analytic lower bound {lower:.9f}, "
          f"largest relative discrepancy in independent checks {relative:.2e}")


if __name__ == "__main__":
    compare()
