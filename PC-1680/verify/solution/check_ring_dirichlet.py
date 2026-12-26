"""Solve the finite-harmonic 15-component interior Dirichlet wave problem."""
from functools import lru_cache
from itertools import product

import numpy as np
from scipy.linalg import eigh, eig
from scipy.sparse.linalg import LinearOperator, gmres
import sympy as sp

from enclose_ring_second import ring
from verify_ring_frame import metric_polynomial


PRECISE_CONTACT = np.longdouble("0.9458505407970484632061392467978846986")
CONTACT = float(PRECISE_CONTACT)
LATITUDE = -0.26627094068047523447
RADIAL = 0.63497732666240495418
PAIRS = np.triu_indices(5)
ENTRIES = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2), (3, 3), (4, 4)]
PHASES = np.array([1j if (a < 3) != (b < 3) else 1 for a, b in zip(*PAIRS)])
TENSORS = np.zeros((15, 5, 5))
for d, (a, b) in enumerate(zip(*PAIRS)):
    TENSORS[d, a, b] = TENSORS[d, b, a] = 1


@lru_cache(maxsize=1)
def metric_evaluator(square_root=None):
    t, u, x, j = sp.symbols("t u x j", positive=True)
    orbit, merid = ring(t, x, j, root=sp.sqrt, u=u)
    entries = [orbit[a, b] for a, b in ENTRIES[:6]] + list(merid)
    values = []
    for i, k in ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)):
        values.extend(sp.diff(entry, x, i, j, k) for entry in entries)
    modules = [{"sqrt": square_root}, "numpy"] if square_root is not None else "numpy"
    return sp.lambdify((t, u, x, j), values, modules, cse=True, docstring_limit=0)


def contact_frame():
    orbit, merid = ring(CONTACT, LATITUDE, RADIAL, root=np.sqrt)
    orbit = np.array(orbit, dtype=float)
    inv = np.linalg.inv(orbit)
    frame = np.zeros((5, 5))
    frame[:3, 0] = -inv[:, 0]/np.sqrt(-inv[0, 0])
    direction = np.linalg.solve(orbit[1:, 1:], [2., -1.])
    frame[1:3, 1] = direction/np.sqrt(direction @ orbit[1:, 1:] @ direction)
    axial = np.array([0., 1., 2.])
    frame[:3, 2] = axial/np.sqrt(axial @ orbit @ axial)
    frame[3, 3], frame[4, 4] = 1/np.sqrt(np.asarray(merid, float))
    return frame


FRAME = contact_frame()
COV = FRAME.T @ np.array([0., 2., -1., 0., 0.])


def metric_jets(t, z):
    x, j = LATITUDE+FRAME[3, 3]*z[:, 0], RADIAL+FRAME[4, 4]*z[:, 1]
    u = 2*np.sqrt(t)/(2*(1+t)+np.sqrt(4*(1+t)**2-4*t))
    raw = metric_evaluator()(t, u, x, j)
    jets = []
    for k, (i, m) in enumerate(((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2))):
        matrix = np.zeros((len(z), 5, 5))
        for d, (a, b) in enumerate(ENTRIES):
            matrix[:, a, b] = matrix[:, b, a] = raw[8*k+d]
        jets.append((FRAME.T @ matrix @ FRAME)*(FRAME[3, 3]**i*FRAME[4, 4]**m))
    metric = jets[0]
    first = np.zeros((len(z), 5, 5, 5))
    first[:, 3], first[:, 4] = jets[1:3]
    second = np.zeros((len(z), 5, 5, 5, 5))
    second[:, 3, 3], second[:, 3, 4], second[:, 4, 4] = jets[3:6]
    second[:, 4, 3] = second[:, 3, 4]
    return metric, first, second


def connection_lower(derivatives):
    return (derivatives.transpose(0, 2, 1, 3) + derivatives.transpose(0, 2, 3, 1) - derivatives)/2


def action(matrix):
    one_slot = np.einsum("nip,dpj->ndij", matrix, TENSORS, optimize=True)
    both = one_slot + one_slot.swapaxes(-1, -2)
    return both[:, :, PAIRS[0], PAIRS[1]].transpose(0, 2, 1)


@lru_cache(maxsize=1)
def potential_polynomial():
    polynomial = metric_polynomial()
    table = np.zeros(tuple(int(n)+1 for n in polynomial.degree_list()), dtype=np.longdouble)
    for index, coefficient in polynomial.terms():
        table[index] = int(coefficient)
    return table


def separated_potential(t, z):
    # Evaluate the cancelled synchronized potential without subtracting large inverse-Gram slots.
    t = np.longdouble(t)
    u = 2*np.sqrt(t)/(2*(1+t)+np.sqrt(4*(1+t)**2-4*t))
    x = np.longdouble(LATITUDE)+FRAME[3, 3]*z[:, 0].astype(np.longdouble)
    j = np.longdouble(RADIAL)+FRAME[4, 4]*z[:, 1].astype(np.longdouble)
    y = -1-(1-u)*j/u
    lam, nu = u*(1+t), u*u*t
    gx = (1-x*x)*(1+u*x)*(1+u*t*x)
    d = lam*lam*gx*(y*y-1)*(1+u*t*y)
    hxy = (1+lam*lam-nu*nu+2*lam*nu*(1-x*x)*y+2*x*lam*(1-y*y*nu*nu)
           +x*x*y*y*nu*(1-lam*lam-nu*nu))
    meridional = 2*hxy/(u*u*(x-y)**2*(1-nu)**2)
    polyval = np.polynomial.polynomial.polyval
    local = polyval(t, polyval(u, potential_polynomial()))
    f = np.polynomial.polynomial.polyval2d(x, j, local)
    return np.asarray(f/(d*meridional), float)


def coefficients(t, z, return_jets=False):
    g, dg, ddg = metric_jets(float(t), z)
    potential = separated_potential(t, z)
    result = wave_coefficients(g, dg, ddg, COV, potential)
    return (result, (g, dg, ddg)) if return_jets else result


def wave_coefficients(g, dg, ddg, cov, potential):
    """Tensor wave coefficients from the physical metric jet in a constant frame."""
    inv = np.linalg.inv(g)
    lower = connection_lower(dg)
    gamma = np.einsum("nst,ntab->nsab", inv, lower)
    dgamma = np.zeros(ddg.shape)
    for i in (3, 4):
        dinv = -inv @ dg[:, i] @ inv
        dgamma[:, i] = (np.einsum("nst,ntab->nsab", dinv, lower)
                        +np.einsum("nst,ntab->nsab", inv, connection_lower(ddg[:, i])))
    ray = inv @ cov
    assert np.max(np.abs(potential-ray @ cov)) < 2e-11
    single = [-gamma[:, :, a, :].swapaxes(1, 2) for a in range(5)]
    lifted = [action(m) for m in single]
    drift = np.einsum("nab,ncab->nc", inv, gamma)
    spin = sum(lifted[a]*ray[:, a, None, None] for a in range(3))
    spin = -2j*spin*(PHASES[None, :]/PHASES[:, None])
    assert np.max(np.abs(spin.imag)) < 1e-10
    first = [drift[:, i, None, None]*np.eye(15)-2*inv[:, i, i, None, None]*lifted[i]
             for i in (3, 4)]
    zeroth = sum(drift[:, a, None, None]*lifted[a] for a in range(5))
    for a in (3, 4):
        derivative = -dgamma[:, a, :, a, :].swapaxes(1, 2)
        zeroth -= inv[:, a, a, None, None]*action(derivative)
    curv = np.zeros(ddg.shape)
    for a, b in product(range(5), repeat=2):
        ga, gb = gamma[:, :, a, :], gamma[:, :, b, :]
        if (a < 3 and b < 3) or a == b:
            zeroth -= inv[:, a, b, None, None]*(lifted[a] @ lifted[b])
        if a < b:
            val = g @ (dgamma[:, a, :, b, :]-dgamma[:, b, :, a, :]+ga@gb-gb@ga)
            curv[:, :, :, a, b] = val
            curv[:, :, :, b, a] = -val
    ricci = np.einsum("nac,nabcd->nbd", inv, curv)
    assert np.max(np.abs(ricci)) < 2e-10
    raised = inv[:, None] @ TENSORS @ inv[:, None]
    terms = np.einsum("nipjq,ndpq->ndij", curv, raised, optimize=True)
    zeroth -= 2*terms[:, :, PAIRS[0], PAIRS[1]].transpose(0, 2, 1)
    parity = (PHASES[None, :] != PHASES[:, None])
    assert max(np.max(np.abs(matrix[:, parity])) for matrix in (*first, zeroth)) < 1e-8
    return np.column_stack((inv[:, 3, 3], inv[:, 4, 4])), potential, spin.real, first, zeroth


@lru_cache(maxsize=1)
def oscillator():
    zero = np.zeros((1, 2))
    (_, _, spin, _, _), (g, first, second) = coefficients(CONTACT, zero, True)
    inv = np.linalg.inv(g[0])
    ray = inv @ COV
    hessian = np.array([[ray @ (first[0, i] @ inv @ first[0, j]
                                 +first[0, j] @ inv @ first[0, i]-second[0, i, j]) @ ray
                         for j in (3, 4)] for i in (3, 4)])
    assert abs(hessian[0, 1]) < 1e-10
    frequencies = np.sqrt(np.diag(hessian)/2)
    eigen, left, right = eig(spin[0], left=True, right=True)
    pos = np.argmin(eigen.real)
    l, r = left[:, pos].real, right[:, pos].real
    l = l/(l @ r)
    def phase(shape):
        metric = metric_jets(shape, zero)[0][0]
        return COV @ np.linalg.solve(metric, COV)
    step = 1e-5
    slope = (phase(CONTACT-2*step)-8*phase(CONTACT-step)
             +8*phase(CONTACT+step)-phase(CONTACT+2*step))/(-12*step)
    return frequencies, slope, spin[0], l, r


class SineAxis:
    def __init__(self, n, width):
        self.n, self.width = n, width
        self.nodes = np.linspace(-width, width, n+2)[1:-1]
        self.wave = np.arange(1, n+1)*np.pi/(2*width)
        self.sines = self.basis(self.nodes)
        self.first = self.basis(self.nodes, 1) @ self.sines.T
        self.second = self.basis(self.nodes, 2) @ self.sines.T

    def basis(self, points, order=0):
        phase = (np.asarray(points)[:, None]+self.width)*self.wave
        trig = (np.sin(phase), np.cos(phase), -np.sin(phase))[order]
        return np.sqrt(2/(self.n+1))*trig*self.wave**order

    def interpolate(self, points, order=0):
        return self.basis(points, order) @ self.sines.T


def transform(x, h, y):
    return np.einsum("abc,jb->ajc", np.tensordot(x, h, axes=(1, 0)), y, optimize=True)


def coordinates(x, y):
    return np.stack(np.meshgrid(x, y, indexing="ij"), axis=-1).reshape(-1, 2)


class DirichletProblem:
    def __init__(self, frequency, n, widths):
        self.frequency, self.n = frequency, n
        self.x, self.y = [SineAxis(n, length) for length in widths]
        frequencies, self.slope, self.spin, self.left, self.right = oscillator()
        eigs, bases = [], []
        for axis, omega in zip((self.x, self.y), frequencies):
            matrix = -axis.second/frequency+np.diag(frequency*(omega*axis.nodes)**2)
            vals, vecs = eigh(matrix)
            if vecs[n//2, 0] < 0:
                vecs[:, 0] *= -1
            eigs.append(vals)
            bases.append(vecs)
        self.eigs = eigs[0][:, None]+eigs[1]
        self.bases = bases
        self.ground = np.outer(bases[0][:, 0], bases[1][:, 0])
        self.source = self.ground[:, :, None]*self.right
        self.points = coordinates(self.x.nodes, self.y.nodes)
        self.guess = None

    def value(self, u):
        return np.sum(self.ground*(u @ self.left))

    def evaluate(self, sigma, tolerance=2e-12):
        n, frequency = self.n, self.frequency
        t = PRECISE_CONTACT-np.longdouble(sigma)/frequency
        hess, potential, spin, first, zeroth = coefficients(t, self.points)
        mass = (frequency*potential[:, None, None]*np.eye(15)+spin+zeroth/frequency).reshape(n, n, 15, 15)
        kinetic = -hess.reshape(n, n, 2)/frequency
        first = [m.reshape(n, n, 15, 15)/frequency for m in first]
        identity = np.eye(n)
        def wave(u):
            out = (mass @ u[:, :, :, None])[..., 0]
            for i, (dx, dy, xx, yy) in enumerate(((self.x.first, identity, self.x.second, identity),
                                                   (identity, self.y.first, identity, self.y.second))):
                du = transform(dx, u, dy)
                out += kinetic[:, :, i, None]*transform(xx, u, yy)
                out += (first[i] @ du[:, :, :, None])[..., 0]
            return out
        augmented = lambda u: wave(u)+self.source*(self.slope*self.value(u))
        pre = self.spin + (self.eigs+self.slope*sigma)[:, :, None, None]*np.eye(15)
        pre[0, 0] += self.slope*np.outer(self.right, self.left)
        pre = np.linalg.inv(pre)
        def inverse(u):
            hx, hy = self.bases
            modes = transform(hx.T, u, hy.T)
            return transform(hx, (pre @ modes[:, :, :, None])[..., 0], hy)
        size = n*n*15
        def linear(fn):
            return LinearOperator((size, size), lambda a: fn(a.reshape(n, n, 15)).ravel(), dtype=float)
        fits = []
        solution, flag = gmres(linear(augmented), self.source.ravel(), M=linear(inverse),
                               x0=self.guess, rtol=tolerance, atol=0., restart=45, maxiter=12,
                               callback=lambda value: fits.append(value), callback_type="pr_norm")
        assert flag == 0, (flag, fits[-4:])
        self.guess = solution
        u = solution.reshape(n, n, 15)
        defect = np.linalg.norm(augmented(u)-self.source)/np.linalg.norm(self.source)
        return 1-self.slope*self.value(u), u, defect, len(fits)

    def root(self):
        from scipy.optimize import brentq
        def characteristic(sigma):
            return self.evaluate(sigma)[0]
        sigma = brentq(characteristic, 0.49, 0.61, xtol=3e-12)
        d, u, residual, iterations = self.evaluate(sigma)
        assert abs(d) < 1e-10 and residual < 4e-12, (d, residual)
        return sigma, u/np.linalg.norm(u), residual


def save_polynomial_trial(path):
    from scipy.fft import dct
    frequency = 32768
    problem = DirichletProblem(frequency, 87, (.23, .16))
    sigma, u, residual = problem.root()
    degrees = (164, 88)
    nodes = [np.cos(np.pi*np.arange(d+1)/d) for d in degrees]
    values = transform(problem.x.interpolate(problem.x.width*nodes[0]), u,
                       problem.y.interpolate(problem.y.width*nodes[1]))
    coef = dct(dct(values, type=1, axis=0), type=1, axis=1)/(degrees[0]*degrees[1])
    coef[[0, -1], :, :] /= 2
    coef[:, [0, -1], :] /= 2
    # On different linear algebra libraries the kernel can differ by a sign.
    marker = np.unravel_index(np.argmax(np.abs(coef)), coef.shape)
    if coef[marker] < 0:
        coef *= -1
    integers = np.rint(coef*2.**60).astype(np.int64)
    np.savez_compressed(path, coef=integers, frame=FRAME, center=[LATITUDE, RADIAL])
    print("Written polynomial trial, degrees, sigma and linear residual",
          degrees, format(sigma, '.14g'), format(residual, '.3g'))


def check():
    results = {}
    for frequency, n, widths in ((2048, 33, (.23, .16)), (2048, 33, (.29, .21)),
                                 (8192, 35, (.23, .16)), (8192, 43, (.23, .16)),
                                 (8192, 47, (.29, .21)), (8192, 69, (.39, .34))):
        problem = DirichletProblem(frequency, n, widths)
        sigma, _, defect = problem.root()
        print("Finite-harmonic Dirichlet solve, N, n, widths, sigma, linear residual",
              frequency, n, widths, format(sigma, '.13g'), format(defect, '.4g'), flush=True)
        results[frequency, n, widths] = sigma
    low_wall = abs(results[2048, 33, (.23, .16)]-results[2048, 33, (.29, .21)])
    high_wall = abs(results[8192, 43, (.23, .16)]-results[8192, 47, (.29, .21)])
    assert .005 < low_wall < .007 and 1e-8 < high_wall < 4e-8
    assert abs(results[8192, 35, (.23, .16)]-results[8192, 43, (.23, .16)]) < 5e-11
    assert abs(results[8192, 69, (.39, .34)]-results[8192, 47, (.29, .21)]) < 2e-11


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write-trial", metavar="PATH", help="locally generate the finite-frequency polynomial data")
    args = parser.parse_args()
    if args.write_trial:
        save_polynomial_trial(args.write_trial)
    else:
        check()
