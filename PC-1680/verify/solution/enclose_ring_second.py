"""Interval evaluation of the second seed displacement from the full metric jets."""
from itertools import product

import numpy as np
from mpmath import iv

from enclose_ring_12 import fine_contact_box


ZERO = (0, 0, 0)
UNITS = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
ODD = [(i, n-i) for n in (1, 3) for i in range(n+1)]
PAIRS = np.triu_indices(5)


def grade(key):
    return key[0]+key[1]+2*key[2]


class Jet:
    """Taylor polynomial in two coordinates and a shape displacement of weight two."""

    def __init__(self, coefficients):
        if isinstance(coefficients, dict):
            self.c = coefficients
        else:
            self.c = {} if coefficients == 0 else {ZERO: coefficients}

    def constant(self):
        return self.c.get(ZERO, 0)

    def __add__(self, other):
        other = other if isinstance(other, Jet) else Jet(other)
        out = self.c.copy()
        for key, val in other.c.items():
            out[key] = out.get(key, 0)+val
        return Jet(out)

    __radd__ = __add__

    def __neg__(self):
        return self*(-1)

    def __sub__(self, other):
        return self+(-other)

    def __rsub__(self, other):
        return -self+other

    def __mul__(self, other):
        if not isinstance(other, Jet):
            return Jet({k: v*other for k, v in self.c.items()})
        out = {}
        for k, v in self.c.items():
            for j, w in other.c.items():
                ij = tuple(a+b for a, b in zip(k, j))
                if grade(ij) <= 4:
                    out[ij] = out.get(ij, 0)+v*w
        return Jet(out)

    __rmul__ = __mul__

    def __pow__(self, n):
        value = Jet(1)
        for _ in range(n):
            value = value*self
        return value

    def series(self, exponent):
        constant = self.constant()
        tail = Jet({k: v/constant for k, v in self.c.items() if k != ZERO})
        result = term = Jet(1)
        for n in range(1, 5):
            term = term*tail*((exponent-n+1)/iv.mpf(n))
            result = result+term
        factor = iv.sqrt(constant) if exponent == 0.5 else iv.mpf(1)/constant
        return result*factor

    def __truediv__(self, other):
        return self*other.series(-1) if isinstance(other, Jet) else self*(iv.mpf(1)/other)

    def __rtruediv__(self, other):
        return self.series(-1)*other

    def diff(self, axis):
        out = {}
        for key, val in self.c.items():
            if key[axis]:
                power = list(key)
                power[axis] -= 1
                out[tuple(power)] = key[axis]*val
        return Jet(out)

    def part(self, degree, direction):
        return sum(v*direction[0]**i*direction[1]**j*direction[2]**n
                   for (i, j, n), v in self.c.items() if i+j+2*n == degree)


def sqrt(value):
    return value.series(0.5) if isinstance(value, Jet) else iv.sqrt(value)


def ring(T, X, J, root=sqrt, u=None, ratio=2):
    # Mostly-plus version of PS (1)–(3), at length scale 1/u.
    if u is None:
        u = 2*root(T)/((1+T)*ratio+root((1+T)**2*ratio**2-4*T))
    lam, nu = u*(1+T), u**2*T
    Y = -(u+(1-u)*J)/u

    def H(x, y):
        return (1+lam**2-nu**2+2*lam*nu*(1-x**2)*y
                +2*x*lam*(1-y**2*nu**2)+x**2*y**2*nu*(1-lam**2-nu**2))

    def G(x):
        return (1-x**2)*(1+lam*x+nu*x*x)

    def F(x, y):
        p = G(x)*(1-y**2)*(((1-nu)**2-lam**2)*(1+nu)+y*lam*(1-lam**2+2*nu-3*nu**2))
        q = G(y)*(2*lam**2+x*lam*((1-nu)**2+lam**2)+x**2*((1-nu)**2-lam**2)*(1+nu)
                  +x**3*lam*(1-lam**2-3*nu**2+2*nu**3)-x**4*(1-nu)*nu*(-1+lam**2+nu**2))
        return 2*(p+q)/(u**2*(x-y)**2*(1-nu)**2)

    hxy, hyx = H(X, Y), H(Y, X)
    spin = (2*(1-X**2)*(1-Y**2)*lam*root(nu)/((X-Y)*(1-nu)**2*u**2)
            *(1+lam**2-nu**2+2*(X+Y)*lam*nu-X*Y*nu*(1-lam**2-nu**2)))
    common = -2*lam*root((1+nu)**2-lam**2)/(u*hyx)
    clock = [1, common*(1+Y)/(1-lam+nu)*(1+lam-nu+X**2*Y*nu*(1-lam-nu)+2*nu*X*(1-Y)),
             common*(1-X**2)*Y*root(nu)]
    orbit = np.array([[-hyx/hxy*clock[i]*clock[j] for j in range(3)] for i in range(3)], dtype=object)
    orbit[1, 1] -= F(X, Y)/hyx
    orbit[1, 2] -= spin/hyx
    orbit[2, 1] = orbit[1, 2]
    orbit[2, 2] += F(Y, X)/hyx
    merid = 2*hxy/(u**2*(X-Y)**2*(1-nu)**2)
    return orbit, (merid/G(X), -merid/G(Y)*((1-u)/u)**2)


def inverse_three(a):
    cofactor = np.empty((3, 3), dtype=object)
    for i, j in product(range(3), repeat=2):
        i1, i2 = (i+1)%3, (i+2)%3
        j1, j2 = (j+1)%3, (j+2)%3
        cofactor[i, j] = a[i1, j1]*a[i2, j2]-a[i1, j2]*a[i2, j1]
    det = sum(a[0, j]*cofactor[0, j] for j in range(3))
    return cofactor.T*(1/det)


def contact_frame(base=None, ratio=2):
    def enclosure(pair):
        lo, hi = [iv.mpf(x.numerator)/x.denominator for x in pair]
        return iv.mpf([lo.a, hi.b])
    T, X, J = map(enclosure, fine_contact_box()) if base is None else base
    orbit, merid = ring(T, X, J, ratio=ratio)
    inverse = inverse_three(orbit)
    # Constant time-normal, longitudinal and axial basis, and unit meridional scales.
    Z = np.array([0, 1, ratio], dtype=object)
    frame = np.zeros((3, 3), dtype=object)
    frame[:, 0] = -inverse[:, 0]/sqrt(-inverse[0, 0])
    f = orbit[1:, 1:]
    longitudinal = np.array([f[1, 1]*ratio+f[0, 1], -f[0, 0]-ratio*f[0, 1]], dtype=object)
    frame[1:, 1] = longitudinal/sqrt(longitudinal @ f @ longitudinal)
    frame[:, 2] = Z/sqrt(Z @ orbit @ Z)
    scales = [1/sqrt(value) for value in merid]
    return (T, X, J), frame, scales


def metric_in_frame(base, frame, scales, ratio=2):
    T, X, J = base
    z1, z2, displacement = [Jet({key: iv.mpf(1)}) for key in UNITS]
    orbit, merid = ring(Jet(T)-displacement, Jet(X)+z1*scales[0], Jet(J)+z2*scales[1], ratio=ratio)
    g = np.full((5, 5), Jet(0), dtype=object)
    for i, j in product(range(3), repeat=2):
        g[i, j] = sum(orbit[a, b]*(frame[a, i]*frame[b, j]) for a, b in product(range(3), repeat=2))
    for i in range(2):
        g[3+i, 3+i] = merid[i]*scales[i]**2
    inv = np.full((5, 5), Jet(0), dtype=object)
    inv[:3, :3] = inverse_three(g[:3, :3])
    inv[3, 3], inv[4, 4] = 1/g[3, 3], 1/g[4, 4]
    cov = np.array([*(frame.T @ np.array([0, ratio, -1], dtype=object)), 0, 0], dtype=object)
    potential = sum(inv[i, j]*(cov[i]*cov[j]) for i, j in product(range(3), repeat=2))
    return g, inv, cov, potential


def geometry():
    g, inv, cov, potential = metric_in_frame(*contact_frame())
    for key in (ZERO, UNITS[0], UNITS[1], (1, 1, 0)):
        assert 0 in potential.c[key]
    frequencies = [sqrt(potential.c[key]) for key in ((2, 0, 0), (0, 2, 0))]
    slope = potential.c[UNITS[2]]
    a = sqrt(sum(w*w for w in frequencies)/2)
    sigma = (4*a-sum(frequencies))/slope
    assert iv.mpf("0.552766742686") < sigma < iv.mpf("0.552766742688")
    return g, inv, cov, potential, frequencies, a, slope, sigma


def mapped(array, fn):
    return np.vectorize(fn, otypes=[object])(array)


def action(matrix, tensor):
    return matrix @ tensor + tensor @ matrix.T


def connection_coefficients(g, inv, cov):
    dg = np.full((5, 5, 5), Jet(0), dtype=object)
    for i in range(2):
        dg[3+i] = mapped(g, lambda v: v.diff(i))
    lower = (dg.transpose(1, 0, 2)+dg.transpose(1, 2, 0)-dg)/2
    gamma = np.einsum("mn,nab->mab", inv, lower)
    # Only degrees through two enter the expansion of the connection.
    gamma = mapped(gamma, lambda v: Jet({k: w for k, w in v.c.items() if grade(k) <= 2}))
    covariant = np.array([-gamma[:, i, :].T for i in range(5)], dtype=object)
    ray = inv @ cov
    spin = sum(covariant[i]*ray[i] for i in range(3))
    drift = np.einsum("ab,cab->c", inv, gamma)
    derivatives = [covariant[i]*inv[i, i]*(-2) for i in (3, 4)]
    return gamma, spin, drift, derivatives


def zero_order(g, inv, gamma, tensor):
    # Algebraic curvature term and the order-zero connection part of -Box.
    metric, inverse, base = [mapped(field, Jet.constant) for field in (g, inv, gamma)]
    dg = np.zeros((5, 5, 5, 5), dtype=object)
    for i in range(2):
        dg[3+i] = mapped(gamma, lambda val: val.c.get(UNITS[i], 0))
    curvature = np.empty((5, 5, 5, 5), dtype=object)
    total = np.zeros((5, 5), dtype=object)
    for a, b in product(range(5), repeat=2):
        ga, gb = base[:, a, :], base[:, b, :]
        curvature[:, :, a, b] = dg[a, :, b, :]-dg[b, :, a, :]+ga@gb-gb@ga
        total -= (action(-dg[a, :, b, :].T, tensor)+action(-ga.T, action(-gb.T, tensor)))*inverse[a, b]
    for c in range(5):
        total += action(-base[:, c, :].T, tensor)*np.sum(inverse*base[c])
    riemann = np.einsum("ik,kpjq->ipjq", metric, curvature)
    ricci = np.einsum("ij,ipjq->pq", inverse, riemann)
    assert all(0 in val for val in ricci.flat)
    return total-2*np.einsum("ipjq,pq->ij", riemann, inverse@tensor@inverse)


def ground_state(spin, inverse, rate):
    mat = mapped(spin, Jet.constant)*iv.mpc(0, -2)
    # For -2i C_1 the characteristic polynomial is x^3(x-2a)(x+2a).
    project = mat @ mat @ mat @ (mat-np.eye(5, dtype=object)*(2*rate))
    w = project[:, 2]/((-2*rate)**3*(-4*rate))
    tensor = np.outer(w, w)
    left = inverse @ mapped(tensor, lambda z: iv.mpc(z.real, -z.imag)) @ inverse
    squared = np.sum(left*tensor)
    assert squared.real > 0 and 0 in squared.imag
    left = left/squared
    defect = action(mat, tensor)+tensor*(4*rate)
    assert all(0 in val.real and 0 in val.imag for val in defect.flat)
    return tensor, left, mat


def hermite_table(node, frequency):
    # Normalized Hermite polynomial and the first two derivatives including the Gaussian.
    h = [1, sqrt(2)*node, (2*node**2-1)/sqrt(2), (2*node**3-3*node)/sqrt(3)]
    z = node/sqrt(frequency)
    table = []
    for n, value in enumerate(h):
        first = sqrt(2*n*frequency)*h[n-1] if n else 0
        second = 2*frequency*sqrt(n*(n-1))*h[n-2] if n >= 2 else 0
        table.append((value, first-frequency*z*value,
                      second-2*frequency*z*first+(frequency**2*z**2-frequency)*value))
    return table


def quadrature():
    root = sqrt(6)
    for sign, side in product((-1, 1), repeat=2):
        yield sign*sqrt((3+side*root)/2), (3-side*root)/12


class Node:
    def __init__(self, locations, weight, frequencies, sigma, potential, inverse, spin, drift, derivatives):
        self.weight = weight
        self.tables = [hermite_table(x, w) for x, w in zip(locations, frequencies)]
        direction = tuple(x/sqrt(w) for x, w in zip(locations, frequencies))+(sigma,)
        self.parts = {}
        for n in (1, 2):
            self.parts[n] = (potential.part(n+2, direction),
                             [inverse[i, i].part(n, direction) for i in (3, 4)],
                             mapped(spin, lambda val: val.part(n, direction))*iv.mpc(0, -2),
                             [drift[i].part(n-1, direction) for i in (3, 4)],
                             [mapped(mat, lambda val: val.part(n-1, direction)) for mat in derivatives])

    def polynomial(self, mode):
        return self.tables[0][mode[0]][0]*self.tables[1][mode[1]][0]

    def operator(self, degree, mode, tensor):
        potential, kinetic, spin, drift, first = self.parts[degree]
        h = [tab[n] for tab, n in zip(self.tables, mode)]
        value = (tensor*potential+action(spin, tensor))*self.polynomial(mode)
        for i in range(2):
            value += (tensor*(-kinetic[i]*h[i][2]+drift[i]*h[i][1])
                      +action(first[i], tensor)*h[i][1])*h[1-i][0]
        return value


def tensor_solve(spin, rate, shift, rhs):
    columns = []
    for i, j in zip(*PAIRS):
        unit = np.zeros((5, 5), dtype=object)
        unit[i, j] = unit[j, i] = 1
        columns.append((action(spin, unit)+unit*shift)[PAIRS])
    matrix = iv.matrix(np.array(columns, dtype=object).T.tolist())
    solved = iv.lu_solve(matrix, iv.matrix(rhs[PAIRS].tolist()))
    out = np.empty((5, 5), dtype=object)
    for i, j, val in zip(*PAIRS, solved):
        out[i, j] = out[j, i] = val
    # An independent inverse follows from the exact characteristic polynomial.
    # Synthetic division gives q(x)=(p(x)-p(-shift))/(x+shift).
    polynomial = [1]
    for root_squared in (4*rate**2, 4*rate**2, 4*rate**2, 16*rate**2):
        extended = polynomial+[0, 0]
        for i, coefficient in enumerate(polynomial):
            extended[i+2] -= coefficient*root_squared
        polynomial = extended
    polynomial += [0]*7
    quotient = [1]
    for coefficient in polynomial[1:-1]:
        quotient.append(coefficient-shift*quotient[-1])
    remainder = (-shift)**7*(shift**2-4*rate**2)**3*(shift**2-16*rate**2)
    assert 0 not in remainder
    value = rhs.copy()
    for coefficient in quotient[1:]:
        value = action(spin, value)+rhs*coefficient
    direct = -value/remainder
    for diff in (out-direct).flat:
        assert 0 in diff.real and 0 in diff.imag
    return direct


def check():
    iv.dps = 95
    g, inverse, cov, potential, frequencies, rate, slope, sigma = geometry()
    gamma, spin, drift, first = connection_coefficients(g, inverse, cov)
    ground, left, spin_matrix = ground_state(spin, mapped(inverse, Jet.constant), rate)
    curvature_action = zero_order(g, inverse, gamma, ground)

    nodes = [Node((x, y), a*b, frequencies, sigma, potential, inverse, spin, drift, first)
             for (x, a), (y, b) in product(quadrature(), repeat=2)]
    forcing = {mode: np.zeros((5, 5), dtype=object) for mode in ODD}
    for node in nodes:
        value = node.operator(1, (0, 0), ground)
        for mode in ODD:
            forcing[mode] += value*(node.weight*node.polynomial(mode))
    correction = {}
    for mode in ODD:
        shift = 4*rate+2*sum(n*w for n, w in zip(mode, frequencies))
        correction[mode] = tensor_solve(spin_matrix, rate, shift, -forcing[mode])
    offset = 0
    for node in nodes:
        value = node.operator(2, (0, 0), ground)+curvature_action
        for mode in ODD:
            value += node.operator(1, mode, correction[mode])
        offset -= node.weight*np.sum(left*value)/slope
    assert iv.mpf("0.86660994576478") < offset.real < iv.mpf("0.86660994576479")
    assert 0 in offset.imag and abs(offset.imag) < iv.mpf("1e-18")
    print("Second seed offset: 0.86660994576478 < sigma_1 < 0.86660994576479")
    print("PASS  full-metric jets, vacuum Ricci, Lorentz left state, interval LU and polynomial inverses")


if __name__ == "__main__":
    check()
