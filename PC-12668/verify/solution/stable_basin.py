"""Critical quadrupole flow, its unrestricted basin, and two stable shapes at one charge."""
from math import comb, sqrt

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import root

from quadrupole_stable_check import axial_shot, torus_shot, charge

U = -sp.Rational(1091, 60)
V = -sp.Rational(187, 5)
DT = -(4*U+V)
DA = -(12*U+7*V)
DM = -(2*U+V)
TF = sp.eye(4)-sp.ones(4)/4
TORIC = sp.Matrix([1, 1, -1, -1])
AXIAL = sp.Matrix([3, -1, -1, -1])
MIDDLE = sp.Matrix([1, 0, 0, -1])


def exact():
    entries = sp.Matrix(sp.symbols("a:4"))
    c, h, eps = sp.symbols("c h eps")
    field = ((eps + U*entries.dot(entries))*entries
             + TF*(c*entries.applyfunc(lambda a: a**2)/2 + V*entries.applyfunc(lambda a: a**3)))
    J = field.jacobian(entries)
    e = sp.eye(4)
    for ray, scale, quad, modes in (
        (TORIC, DT, 0, ((e[:, 0]-e[:, 1], c*h+2*V*h**2),
                         (e[:, 2]-e[:, 3], -c*h+2*V*h**2))),
        (AXIAL, DA, 1, ((e[:, 1]-e[:, 2], -2*h*(c+2*V*h)),
                         (e[:, 2]-e[:, 3], -2*h*(c+2*V*h)))),
        (MIDDLE, DM, 0, ((e[:, 1]-e[:, 2], -V*h**2),
                          (sp.Matrix([1, -1, -1, 1]), V*h**2/2)))):
        cc = 0 if ray == MIDDLE else c
        at = dict(zip(entries, ray*h))
        at.update({eps: scale*h**2-quad*c*h, c: cc})
        at_field = field.subs(at).applyfunc(sp.factor)
        assert at_field == sp.zeros(4, 1)
        for direction, eigenvalue in ((ray, quad*c*h-2*scale*h**2), *modes):
            assert (J.subs(at)*direction-eigenvalue.subs(c, cc)*direction).applyfunc(sp.factor) == sp.zeros(4,1)
    assert (DT, DA, DM) == (sp.Rational(1652,15), 480, sp.Rational(2213,30))
    lower = -2*V/sp.sqrt(DA+2*V)
    upper = -2*V/sp.sqrt(DT)
    y = (sp.sqrt(1+DA/DT)-1)/DA
    equal = (DA*y-1)/sp.sqrt(y)
    assert sp.simplify(y/4+60*y**2-1/(8*DT)) == 0
    # Check inequalities using exact arithmetic in their most convenient coordinates.
    assert 0 < DT < DA+2*V
    assert (20/sp.sqrt(14))**2 > lower**2 and (20/sp.sqrt(14))**2 < upper**2
    for cc, sign in ((lower, -1), (upper, 1)):
        amplitude = (cc+sp.sqrt(cc**2+4*DA))/(2*DA)
        delta = amplitude**2/4+60*amplitude**4-1/(8*DT)
        assert sp.simplify(sign*delta) > 0
    print("Restoring radial eigenvalue -2 in inward rescaled time. Toric, axial, middle denominators:",
          DT, DA, DM)
    print(f"Coexistence thresholds {float(lower):.9f}, {float(upper):.9f}; equal-area crossing "
          f"{float(equal):.9f}; connecting-path ratio {20/sqrt(14):.9f}.")


def path():
    p = sp.symbols("p", real=True)
    eps = 14*p**2
    sigma = sp.Rational(7,4)+sp.Rational(5,4)*p*(1-p)
    x = eps/8-sigma
    z = 3+6*sigma-6*x
    B = 1/(4+16*sigma-eps/2)
    kap, d = (z+4*x)/z, (z+12*x)/z
    assert x.subs(p, 1) == 0 and sp.factor(x) == (p-1)*(12*p+7)/4
    assert sp.factor(-28+16*sigma-13*eps/2) == -p*(111*p-20)
    assert sp.factor(z+12*x-3-3*eps/4) == 0
    tests = []
    for k in (8, 15):
        det = ((B*(k-4)+sp.Rational(1,4))*(B*kap*(k/d+4*z)+sp.Rational(1,4))
               -8*B**2*kap*z*(sp.Rational(2*k,3)-2))
        num, den = sp.fraction(sp.factor(det))

        def min_bernstein(expr):
            poly = sp.Poly(expr, p)
            n = poly.degree()
            return min(sum(poly.nth(j)*sp.Rational(comb(i,j),comb(n,j)) for j in range(i+1))
                       for i in range(n+1))

        tests.append((min_bernstein(num), min_bernstein(den)))
        assert sp.factor(den-(48 if k == 8 else 16)*(7*p**2+2)*(27*p**2-20*p-32)**2) == 0, den
    assert tests == [(96256, 98304), (62505, 32768)]
    print("Two-shape path BF numerator, denominator Bernstein minima:", tests)


def limiting_flow():
    rays = np.array([list(m) for m in (TORIC, AXIAL, MIDDLE)], dtype=float)
    for c, initial, target in (
        (0., [.043, .009, -.017, -.035], 0),
        (0., [.05, .005, .005, -.06], 2),
        (0., [.045, -.015, -.015, -.015], 1),
        (20/sqrt(14), [.028, .026, -.024, -.03], 0),
        (20/sqrt(14), [.045, -.014, -.015, -.016], 1)):
        def eigenvalues(gaps):
            values = np.r_[0., -np.cumsum(gaps)]
            return values-np.mean(values)

        def rhs(y, gaps):
            a = eigenvalues(gaps)
            left, right = a[:-1], a[1:]
            return gaps*(1+float(U)*np.dot(a, a)+c*(left+right)/2
                         +float(V)*(left**2+left*right+right**2))
        numerical = solve_ivp(rhs, (0, 125), -np.diff(initial), method="DOP853",
                              rtol=2e-12, atol=8e-15)
        assert numerical.success
        scale = [1/sqrt(float(DT)), (c+sqrt(c*c+4*float(DA)))/(2*float(DA)), 1/sqrt(float(DM))][target]
        distance = np.max(abs(np.sort(eigenvalues(numerical.y[:, -1]))-np.sort(scale*rays[target])))
        assert distance < 2e-8, (c, initial, distance)
        print(f"Reduced cubic flow c={c:.6f}, starting eigenvalues={initial}, final error={distance:.2g}.")


def matched_parameters(p, solver, refined=False):
    eps = 14*p*p
    sigma = 7/4 + 5*p*(1-p)/4
    x = eps/8-sigma
    z = 3+6*sigma-6*x
    coupling = sigma*x/z**2
    c = (20-111*p)/sqrt(14)
    toric = solver == torus_shot
    scaled = 1/sqrt(float(DT)) if toric else (c+sqrt(c*c+4*float(DA)))/(2*float(DA))
    norm = 1/3 if toric else 1.
    predicted_area = (1/(8*float(DT)) if toric else scaled**2/4+60*scaled**4)/32
    kwargs = ({"extent": 21., "tolerance": 8e-14} if toric
              else {"initial_radius": 1e-5, "tolerance": 8e-14}) if refined else {}
    target_flux = charge(sigma, coupling)

    def evaluate(params):
        amplitude = params[0]*sqrt(eps)
        sigma_e = sigma+eps*params[1]
        data = solver(amplitude, sigma_e, coupling, **kwargs)
        return data, sigma_e, data.flux*charge(sigma_e, coupling)/target_flux

    def equations(params):
        data, _, flux = evaluate(params)
        return [data.regularity/(eps**1.5*params[0]), (flux-1)/eps]

    sol = root(equations, [scaled, -(49/4)*norm*scaled**2],
               options={"eps": 3e-10, "xtol": 3e-9})
    data, sigma_e, flux = evaluate(sol.x)
    assert max(abs(np.array(equations(sol.x)))) < 1e-8
    assert data.convexity > 0 and abs(data.constraint) < 6e-12
    return (sol.x[0]*sqrt(eps), sigma_e, coupling), (
        data.shape/sqrt(eps), scaled, (1-data.area*(sigma_e/sigma)**1.5)/eps**2,
        predicted_area, flux-1)


def nonlinear_shots(p, solver, refined=False):
    return matched_parameters(p, solver, refined)[1]


if __name__ == "__main__":
    exact()
    path()
    limiting_flow()
    for solver in (torus_shot, axial_shot):
        rows = [nonlinear_shots(p, solver) for p in (.024, .016, .008)]
        for p, (m, pred, area, area_pred, flux) in zip((.024, .016, .008), rows):
            print(f"{solver.__name__} p={p}, shape/sqrt(eps)={m:.8f} leading={pred:.8f}; "
                  f"area deficit/eps^2={area:.8g} leading={area_pred:.8g}; charge mismatch={flux:.1g}")
        m, pred, area, area_pred, _ = rows[-1]
        assert abs(m/pred-1) < .05 and abs(area/area_pred-1) < .12
        ref = nonlinear_shots(.016, solver, True)
        assert abs(ref[0]-rows[1][0]) < 2e-8 and abs(ref[2]-rows[1][2]) < 4e-8
