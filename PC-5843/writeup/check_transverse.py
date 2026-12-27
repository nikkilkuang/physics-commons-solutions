"""Exact checks of the curvature identity and the ring Taylor equation."""
import sympy as sp


def check_curvature_identity():
    # In arbitrary product coordinates a spatial two-form can be encoded by
    # (B_23,B_31,B_12); this uses the coordinate volume, not a Hodge star.
    r = sp.Symbol("r")
    coords = sp.symbols("y1:4")
    h = sp.Matrix([sp.Function(f"h{i}")(r, *coords) for i in range(3)])
    curl = sp.Matrix([
        h[(i + 2) % 3].diff(coords[(i + 1) % 3])
        - h[(i + 1) % 3].diff(coords[(i + 2) % 3])
        for i in range(3)
    ])
    B = curl - r * h.cross(h.diff(r))
    divergence = sum(B[i].diff(coord) for i, coord in enumerate(coords))
    assert sp.expand(divergence - r * h.dot(B.diff(r)) + r * h.diff(r).dot(B)) == 0


def check_indicial_operator():
    # The line one-form is H=-k dt; include the volume density of a
    # round sphere of radius R, and allow arbitrary circle dependence.
    k, R = sp.symbols("k R", positive=True)
    n = sp.Symbol("n", integer=True, positive=True)
    t, theta, phi = coords = sp.symbols("t theta phi", real=True)
    u = sp.Function("u")(*coords)
    grad_u = sp.Matrix([u.diff(c) for c in coords])
    H = sp.Matrix([-k, 0, 0])
    psi = grad_u - (n + 1) * H * u
    volume = R**2 * sp.sin(theta)
    dual = sp.diag(1, 1 / R**2, 1 / (R**2 * sp.sin(theta)**2))
    flux = volume * dual * psi
    lhs = (sum(flux[i].diff(c) for i, c in enumerate(coords)) - n * H.dot(flux)) / volume
    sphere = (u.diff(theta, 2) + sp.cot(theta) * u.diff(theta)
              + u.diff(phi, 2) / sp.sin(theta)**2) / R**2
    expected = u.diff(t, 2) + sphere + (2*n + 1)*k*u.diff(t) + n*(n + 1)*k**2*u
    assert sp.trigsimp(lhs - expected) == 0

    # Leading order of the smooth right-hand side for *B in the r equation.
    # Independent symbols keep the first derivative of h and other data free.
    r, z, h1, dz, sphere_flux, gauge, p1 = sp.symbols("r z h1 dz flux C Phi1")
    h = -k + r*h1
    phi0 = k/3
    Delta = r**n*z
    rhs = r**n*dz + (Delta-r*Delta.diff(r))*h + 2*r*Delta*h.diff(r)
    rhs += 6*(phi0+r*p1)*Delta*(1+r*sphere_flux) + r*Delta**2*gauge
    assert sp.expand(sp.expand(rhs/r**n).subs(r, 0) - dz - (n+1)*k*z) == 0


def check_ratios():
    s = sp.Symbol("s", positive=True)
    ratio = (s + 2)**2 / (s * (s-4))
    nonresonant = 4 + sp.sqrt(2)
    resonant = 4 + 3*sp.sqrt(2)
    assert sp.simplify(ratio.subs(s, nonresonant) - (5+32*sp.sqrt(2))/7) == 0
    assert sp.simplify(ratio.subs(s, resonant) - 3) == 0
    y = sp.Symbol("cos_theta")
    mode = sp.legendre(2, y)
    assert sp.expand(((1-y**2)*mode.diff(y)).diff(y) + 2*3*mode) == 0
    assert sp.integrate(mode, (y,-1,1)) == 0


if __name__ == "__main__":
    check_curvature_identity()
    check_indicial_operator()
    check_ratios()
    print("Curvature Jacobi identity, signed ring Taylor operator and both scalar-ratio examples: exact.")
