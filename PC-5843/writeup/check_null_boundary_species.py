"""The third moment of the STU null currents from a weighted magnetic form."""

import itertools
import mpmath as mp
import sympy as sp

from check_boundary_metric_symmetries import geometry, derivative


def exact_coefficients():
    z, s, c, e, angular, J = sp.symbols("z s c e l J")
    phi = c*z**6+e*z**8
    normal = z*z*phi.diff(z, 2)-3*z*phi.diff(z)+4*phi
    assert normal.expand() == 16*c*z**6+36*e*z**8
    # A traceless species contributes this product after common rows cancel.
    centered_form = 2*s*z**4+(4*angular+(4+J)*c)*z**6
    product = (-phi*centered_form).expand()
    assert sp.expand(product.coeff(z, 12)+2*s*e+4*angular*c+(4+J)*c*c) == 0
    # Matrix check using g(K,D)=1, k(D)=1, and dk=2 e1 wedge e2.
    g = sp.Matrix([[0,1,0,0],[1,0,0,0],[0,0,1,0],[0,0,0,1]])
    k = sp.Matrix([0,1,0,0])
    ds = sp.Matrix([0,*sp.symbols("sD s1 s2")])
    dk = sp.zeros(4)
    dk[2,3], dk[3,2] = 2, -2
    field = ds*k.T-k*ds.T+s*dk
    square = sp.trace(g*field*g*field.T).expand()
    assert square == 8*s*s
    assert (square+8*s*s)/2/36 == sp.Rational(2, 9)*s*s
    variables = sp.symbols("x y")
    species = (*variables, -sum(variables))
    X = sp.symbols("X")
    assert sp.expand(sp.prod(X-u for u in species)-X**3
                     +sum(u*u for u in species)*X/2+sum(u**3 for u in species)/3) == 0


K = mp.matrix([1,0,0,2])
H = mp.matrix([0,0,0,2])


def dot(a, b, inv):
    return (a.T*inv*b)[0]


def s_field(y, i, phase_shift):
    tau, theta, phi, psi = y
    amplitude = (6+mp.cos(theta))/5
    angle = mp.sin(psi-2*tau)+mp.cos(theta)*mp.sin(phi)+phase_shift
    return amplitude*mp.sqrt(mp.mpf(2)/3)*mp.cos(angle+2*mp.pi*i/3)


def coefficient_f(y, multiplier):
    return multiplier*(1+mp.sin(y[1])/5)


def current(y, i, shift, multiplier, centered=False):
    k = geometry(y)*K
    j = s_field(y, i, shift)*k
    if centered:
        return j
    return j+mp.matrix([coefficient_f(y, multiplier), 0, 1+mp.sin(y[1]), 0])+k/5


def dform(y, covector):
    jac = mp.matrix([[derivative(lambda x: covector(x)[a], y, b)
                      for a in range(4)] for b in range(4)])
    return jac-jac.T


def angular_divergence(y, covector):
    def density_F(x):
        inv = geometry(x)**-1
        return mp.sqrt(-mp.det(geometry(x)))*inv*dform(x,covector)*inv
    return mp.matrix([sum(derivative(lambda x: density_F(x)[b,a], y, b)
                          for b in range(4) if a != b) for a in range(4)])/mp.sqrt(-mp.det(geometry(y)))


def wave(y, fun):
    def raised_density(x):
        cov = mp.matrix([derivative(fun, x, a) for a in range(4)])
        return mp.sqrt(-mp.det(geometry(x)))*geometry(x)**-1*cov
    return sum(derivative(lambda x: raised_density(x)[a], y, a)
               for a in range(4))/mp.sqrt(-mp.det(geometry(y)))


def gamma(y, z, multiplier):
    tensor = (1-z*z/4)**2 * geometry(y)
    tensor[0,0] = -(1+z*z/4)**2-2*coefficient_f(y, multiplier)*z**4
    return tensor


def center(numbers):
    mean = sum(numbers)/3
    return [v-mean for v in numbers]


def trial(y, shift, multiplier, z):
    g = geometry(y)
    inv = g**-1
    C = -g/2
    C[0,0] = -mp.mpf(1)/2
    trC = sum((inv*C)[a,a] for a in range(4))
    h = mp.mpf("1e-14")
    angular_inv = gamma(y, h, multiplier)**-1
    data, c, q8, lap_c = [], [], [], []
    for i in range(3):
        f = lambda x: current(x, i, shift, multiplier)
        j = f(y)
        F = dform(y, f)
        l = C*inv*j/2-trC*j/4-g*angular_divergence(y, f)/8
        # Full inverse of the rescaled angular block; this extracts [z^8]F^2
        # directly with errors O(h^2) from higher, unneeded coefficients.
        rad = 2*h*j+4*h**3*l
        spatial_F = h*h*F
        contracted = (2*dot(rad, rad, angular_inv)
                      +sum((angular_inv*spatial_F*angular_inv*spatial_F.T)[a,a]
                           for a in range(4)))*h**4
        sq6 = 8*dot(j, j, inv)
        c.append(-sq6/32)
        q8.append((contracted/h**6-sq6)/h**2)
        lap_c.append(wave(y, lambda x: -coefficient_f(x,multiplier)*s_field(x,i,shift)/2))
        data.append((j,l))
    c, q8 = center(c), center(q8)
    e = [(-lap_c[i]-6*trC*c[i]-q8[i]/2)/36 for i in range(3)]

    # Independent physical evaluation of the contraction on z partial_z,z^2 H.
    def f_lapse(x):
        return mp.sqrt(-(K.T*gamma(y,x,multiplier)*K)[0])/x
    def electric_H(x):
        return -(K.T*gamma(y,x,multiplier)*H)[0]/(x**2*f_lapse(x))
    inverse_scalars = [mp.exp(-c[i]*z**6-e[i]*z**8) for i in range(3)]
    S = sum(inverse_scalars)
    J_component = -1+z**2/3
    fields = []
    for i,(j,l) in enumerate(data):
        normal = (2*z*j.T*H+4*z**3*l.T*H)[0]
        time_term = mp.diff(lambda x: mp.exp(c[i]*x**6+e[i]*x**8)*electric_H(x), z)
        fields.append(z**3*(normal-time_term)+(S-inverse_scalars[i])*J_component/f_lapse(z))
    weighted = mp.fdot(center(inverse_scalars),center(fields))
    return weighted, sum(s_field(y,i,shift)**3 for i in range(3))


def numerical_check():
    mp.mp.dps = 130
    worst, min_signal = mp.mpf(0), mp.inf
    z = mp.mpf("1e-9")
    for seed, multiplier in itertools.product((1, 2), (0, -1)):
        y = tuple(mp.mpf(s)/10 for s in (seed, 7+seed, 3-seed, -1-2*seed))
        measured, moment = trial(y, mp.mpf(0), multiplier, z)
        rotated, other = trial(y, mp.mpf(".37"), multiplier, z)
        signal = mp.mpf(4)*(other-moment)/9
        min_signal = min(min_signal, abs(signal))
        worst = max(worst, abs((rotated-measured)/z**12-signal))
    assert min_signal > mp.mpf(".01") and worst < mp.mpf("1e-15"), (min_signal,worst)
    return worst, min_signal


if __name__ == "__main__":
    exact_coefficients()
    error, signal = numerical_check()
    print("Exact scalar indicial, primitive magnetic, null norm, and species cubic checks.")
    print("Four round-cylinder comparisons, including zero lapse response.")
    print("Maximum absolute coefficient discrepancy",mp.nstr(error,7),
          "and smallest cubic signal",mp.nstr(signal,7))
