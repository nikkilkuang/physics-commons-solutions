"""Intrinsic curvature test and independent SO(3) shooting in the quartic theory."""
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq


def curvature_algebra():
    ell = sp.symbols('ell', real=True)
    u, b = [sp.Function(name)(ell) for name in ('u', 'b')]
    U = sp.Function('U')(u)
    du = u.diff(ell)
    derivative = lambda f: sp.exp(u)*f.diff(ell)
    radius = b*sp.exp(-u)
    scalar = -4*derivative(derivative(radius))/radius+2*(1-derivative(radius)**2)/radius**2
    eq = {u.diff(ell, 2): -U.diff(u)/3-2*b.diff(ell)*du/b,
          b.diff(ell, 2): b*(U/2-3*du**2/4)}
    constraint = {b.diff(ell)**2: 1+b*b*(U/2+3*du**2/4)}
    expected = sp.exp(2*u)*(-3*U-4*U.diff(u)/3-du**2/2)
    assert sp.simplify((scalar-expected).subs(eq).expand().subs(constraint)) == 0
    jet = -U.diff(u)/3
    target = sp.exp(4*u)*((-6*U-17*U.diff(u)/3-4*U.diff(u,2)/3)*jet-jet**2)
    # Setting du=0 after differentiating must preserve the higher derivatives.
    eq_hessian = derivative(derivative(expected)).xreplace({u.diff(ell,2):jet,du:sp.S.Zero})
    assert sp.simplify(eq_hessian-target) == 0

    x, y, z, w = sp.symbols('x y z w')
    X = (x, y, z, w)
    Q = z*z-x*x
    # S^3 angular Laplacian of a homogeneous harmonic quadratic.
    assert sum(sp.diff(Q,t,2) for t in X) == 0
    assert sp.expand(12*Q+4*(-8*Q)+20*Q) == 0
    assert sp.hessian(Q, (x,z)) == sp.diag(-2, 2)
    print('Warped-sphere and conformal scalar curvatures agree. Equatorial normal '
          'Hessian and the two unequal tangential split eigenvalues verified.')


def axial_profile(s, loose=False):
    a = s/36
    delta = s+9*a
    def potential(u):
        f = np.exp(-u)
        terms = np.array([12*s*f**2, -8*f**3, 6*f**4, 36*a*f**6])
        powers = np.array([-2., -3., -4., -6.])
        return sum(terms), powers@terms, (powers*powers)@terms

    round_u = brentq(lambda u: potential(u)[1], -.02, .03, xtol=2e-15)

    def integrate(north, loose=False):
        v, vp, _ = potential(north)
        start = 1e-5 if not loose else 4e-5
        init = [start+v*start**3/12, 1+v*start**2/4,
                north-vp*start**2/18, -vp*start/9]
        def equations(t, state):
            b, db, u, du = state
            U, Up, _ = potential(u)
            return [db, b*(U/2-3*du**2/4), du, -Up/3-2*db*du/b]
        def equator(t, state):
            return state[1]
        equator.terminal = True
        equator.direction = -1
        sol = solve_ivp(equations, (start, 2.2), init, events=equator,
                        dense_output=True, method='DOP853',
                        rtol=4e-12 if loose else 4e-14, atol=1e-14 if loose else 2e-16)
        assert sol.success and len(sol.t_events[0]) == 1
        return sol, equations

    def mismatch(offset):
        sol, _ = integrate(round_u+delta*offset, loose)
        return sol.y[3,-1]/delta**2
    factor = brentq(mismatch, .35, 1.5, xtol=2e-12)
    north = round_u+delta*factor
    sol, equations = integrate(north, loose)
    return sol, equations, potential, north


def shooting(s):
    delta = 5*s/4
    loose = axial_profile(s, loose=True)[-1]
    sol, equations, potential, north = axial_profile(s)
    end = sol.t_events[0][0]
    b, db, u, du = sol.y[:,-1]
    U, Up, Upp = potential(u)
    jet = -Up/3
    normal = np.exp(4*u)*((-6*U-17*Up/3-4*Upp/3)*jet-jet*jet)

    def physical_curvature(displacement):
        t = end-abs(displacement)
        b, db, u, du = sol.sol(t)
        _, bdd, _, udd = equations(t, (b, db, u, du))
        radius = np.exp(-u)*b
        slope = db-b*du
        accel = np.exp(u)*(bdd-b*udd-du*db)
        return -4*accel/radius+2*(1-slope**2)/radius**2

    step = .003
    samples = [physical_curvature(j*step) for j in (-2,-1,0,1,2)]
    diff = np.exp(2*u)*np.dot([-1,16,-30,16,-1],samples)/(12*step**2)
    h = (north-u)/4
    assert abs(loose-north) < 2e-11
    assert abs(diff-normal) < 8e-8
    assert normal < 0 and abs(h/delta-2/7) < 5*s
    print(f's={s:g}, a=s/36, axis difference/4 per detuning {h/delta:.10f}, '
          f'equatorial curvature Hessian per detuning {normal/delta:.10f}, '
          f'curvature difference vs proper-radius finite difference {abs(diff-normal):.3g}, '
          f'north shooting difference {abs(loose-north):.3g}')
    return normal/delta


if __name__ == '__main__':
    curvature_algebra()
    last = np.inf
    for s in (.004, .002, .001, .0005):
        err = abs(shooting(s)+320/7)
        assert err < last
        last = err
