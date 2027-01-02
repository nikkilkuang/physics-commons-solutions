"""Test of theorem4_numpy.py (not part of the proof).

    python3 test_theorem4_numpy.py [points] [seed] [runs]       comparison with direct evaluation, coverage of the domain; runs (default 1)
                                                                runs with the seeds seed, seed+1, ... in parallel, results added up
    python3 test_theorem4_numpy.py mutate [points] [seed]       the same test for copies of the program with one planted error each

Arithmetic: the results of the interval operations are compared with exact fractions, the elementary functions with 50 digits (mpmath).
Formulas: values of F_W, G_W, F_g, G_g, Re(Xu/(ku)), of the tide and of the orbit B are computed without the formulas of sections 5-8, and they must
lie in the enclosures that the functions of theorem4_numpy.py return for boxes that contain the point.  The functions (2.1) come from the Hamiltonian
(1.1) by numerical differentiation in the variables (Z, w) with 30 digits, the orbit B from the Runge-Kutta integration in ../num/scan1.py.
Derivatives: difference quotients between two points of a box that differ in one variable must lie in the enclosures of the partial derivatives.
Coverage: the boxes accepted by outer and inner on some parameter slabs are recorded; random points of the region must lie in one of them.
Decisions: where functions of the program are replaced by others that give wrong or useless data, nothing may be accepted."""
import contextlib
import io
import os
import resource
import signal
import sys
import types
from fractions import Fraction
from multiprocessing import Pool

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")       # otherwise every process may start one thread per processor
import numpy as np  # noqa: E402
from mpmath import findroot, mp, mpc, mpf  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "num"))
from rtbp import crit  # noqa: E402
from scan1 import find_B, uB_fourier  # noqa: E402

mp.dps = 30
J = 14                                                   # level of the finest parts
np.seterr(all="ignore")


class Count(dict):
    def put(self, name, good):
        good = np.asarray(good)
        n, wrong = self.get(name, (0, 0))
        self[name] = n+good.size, wrong+int((~good).sum())

    def inside(self, name, a, v, tol, known=None):
        """v must lie in the interval a, apart from the errors of the reference values (tol); known: only for these entries"""
        tol = tol*(1+np.abs(v))
        good = (a.lo-tol <= v) & (v <= a.hi+tol)
        self.put(name, good if known is None else good[known])


# ---------------------------------------------------------------- direct evaluation from (1.1) and (2.1), as in ../arb/test_theorem4.py
def par(D):
    """c, kappa, R_L"""
    D = mpf(D)
    RL = ((1-2*D+D**2+2*D**3-D**4)/(1+D+D*D))**(mpf(1)/3)
    return 1-((1-D)/RL)**3, (1-D)/RL, RL


def tide_h(x, y, kap):
    """h of (1.1) at q = kappa(x+iy)"""
    return (1-kap*x-1/mp.sqrt((1+kap*x)**2+(kap*y)**2))/kap**2 if kap > 0 else -(2*x*x-y*y)/2


def K4(Z, w, c, kap, Gam):
    R, q = abs(Z)**2, Z*Z
    return (abs(w)**2/2+2*Gam*R-4-2*R*(mp.conj(Z)*w).imag+4*c*R*tide_h(q.real, q.imag, kap))/4


def direct(Z, w, k, c, kap, ub=None, dub=None):
    """F and G of (2.1) for arg(Zu), or for arg(Z(u-u_B)) if u_B and du_B/ds are given; u; Xu"""
    Gam, e = k*k/4-4/k, mpf(10)**-10
    diff = lambda f: (f(e)-f(-e))/(2*e)
    Zp = mpc(diff(lambda x: K4(Z, w+x, c, kap, Gam)), diff(lambda x: K4(Z, w+1j*x, c, kap, Gam)))
    wp = -mpc(diff(lambda x: K4(Z+x, w, c, kap, Gam)), diff(lambda x: K4(Z+1j*x, w, c, kap, Gam)))
    dot = lambda a, b: (mp.conj(a)*b).real
    Lam, XS, W, Wp = (dot(w, Zp)-dot(Z, wp))/2, dot(Zp, w)+dot(Z, wp), w+1j*k*Z, wp+1j*k*Zp
    if ub is not None:
        W, Wp = W-ub*Z, Wp-ub*Zp+dub*(Zp/Z).imag*Z       # d/dt u_B(-theta) = -u_B' dtheta/dt
    XA, beta, omega = (Wp/W).imag, 2/k**2, k/4*(1-24/k**6)
    return omega*Lam-XA+beta*XS, XA-beta*XS, w/Z+1j*k, (wp*Z-w*Zp)/Z**2


def middle(h):
    """midpoint of the part h of [0, 1]"""
    n = 2**(h.bit_length()-1)
    return (2*(h-n)+1)/(2*n)


def part(v, level=J):
    """the part of [0, 1] with length 2^-level that contains v"""
    return 2**level+min(int(v*2**level), 2**level-1)


def below(D, p, R, c, kap, RL):
    """R < R_L and Gamma > Gamma_L"""
    return R < RL and mpf(1)/(4*mpf(p)**2)-4*mpf(p) > 2*(1/RL+RL**2/2+c*RL**2/(1-kap*RL))


def outer_point(rng, near):
    """a random point of L with |u| >= t_1 k: the parts of level J for D, 4p, z, phi/pi, psi/(2 pi), the midpoints of which are this point; y;
    R; c, kappa, R_L.  near: close to L_1 and to the critical energy"""
    while True:
        D, p, z, phi, psi = rng.random(5)
        p /= 4
        if near:
            c, kap, RL = par(D)
            p = 1/(crit(float(1-c))[2]*(1+10**(-1-3*rng.random())))
            phi, z = 1-0.5*rng.random()**2, np.sqrt(1-0.4*rng.random()**2)
            if p < 15/64:
                z *= float(mp.sqrt(RL))/p/4
        h = [part(min(v, 1.)) for v in (D, 4*p, z, phi, psi)]
        D, p, z, phi, psi = (mpf(middle(i)) for i in h)
        p /= 4
        (c, kap, RL), k = par(D), 1/p
        R = z*z*RL if p >= mpf(15)/64 else (4*z*p)**2
        if p < 0.01 or not below(D, p, R, c, kap, RL):
            continue
        y2 = 8*(1/R+R*R/2-c*tide_h(R*mp.cos(mp.pi*phi), R*mp.sin(mp.pi*phi), kap)-(k*k/4-4/k)/2)
        if y2 >= 0 and abs(1j*(k+2*R)+mp.sqrt(y2)*mp.expj(2*mp.pi*psi)) >= 0.3*k:
            return h, mp.sqrt(y2), R, phi, psi, k, c, kap, RL


# ---------------------------------------------------------------- the tests
def test_arithmetic(T, n, rng, count):
    def numbers(n):
        x = rng.standard_normal(n)*2.**rng.integers(-30, 30, n)
        x = np.where(rng.random(n) < .1, np.round(x), x)
        return np.where(rng.random(n) < .05, x*2.**-rng.integers(400, 1040, n).astype(float), x)

    def interval(n, positive=False):
        a = numbers(n)
        b = np.where(rng.random(n) < .3, a, np.where(rng.random(n) < .5, a*(1+2.**-rng.integers(1, 52, n)), numbers(n)))
        a, b = (np.abs(a), np.abs(b)) if positive else (a, b)
        return T.I(np.minimum(a, b), np.maximum(a, b))

    def points(a):
        q = a.lo+(a.hi-a.lo)*rng.random(len(a.lo))
        return [[Fraction(float(x)) for x in v] for v in (a.lo, a.hi, np.clip(q, a.lo, a.hi), np.clip(0., a.lo, a.hi))]

    def check(name, r, values, known):
        """values: list of lists of exact results for the intervals in known"""
        for l, v in zip(np.flatnonzero(known), zip(*values)):
            good = np.isfinite(r.lo[l]) and np.isfinite(r.hi[l]) and Fraction(float(r.lo[l])) <= min(v) and max(v) <= Fraction(float(r.hi[l]))
            count.put(name, good)
    n = max(20, n//10)
    a, b, c = interval(n), interval(n), interval(n, True)
    A, B, C, every = points(a), points(b), points(c), np.ones(n, bool)
    pairs = lambda f, A, B: [[f(x, y) for x, y in zip(u, v)] for u in A for v in B]
    check("a+b", a+b, pairs(lambda x, y: x+y, A, B), every)
    check("a-b", a-b, pairs(lambda x, y: x-y, A, B), every)
    check("a*b", a*b, pairs(lambda x, y: x*y, A, B), every)
    for q in (3.5, -2.5, 0.):
        check("with numbers", a+q, [[x+Fraction(q) for x in u] for u in A], every)
        check("with numbers", q-a, [[Fraction(q)-x for x in u] for u in A], every)
        check("with numbers", a*q, [[x*Fraction(q) for x in u] for u in A], every)
    check("with numbers", a/7, [[x/7 for x in u] for u in A], every)
    usual = (c.lo > 2.**-300) & (np.abs(a.hi) < 2.**300)
    for name, r, f in (("a/b", a[usual]/c[usual], lambda x, y: x/y), ("a/b", 5/c[usual], lambda x, y: 5/y)):
        check(name, r, pairs(f, *([[x for x, ok in zip(u, usual) if ok] for u in v] for v in (A, C))), np.ones(usual.sum(), bool))
    zero = ~(b.lo > 0)
    count.put("a/b undefined", np.isnan((a/b).lo[zero]) & np.isnan((a/b).hi[zero]))
    check("square", T.sq(a), [[x*x for x in u] for u in A], every)
    r = T.root(c)
    count.put("square root", [max(Fraction(float(x)), 0)**2 <= min(v) and max(v) <= Fraction(float(y))**2 for x, y, v in zip(r.lo, r.hi, zip(*C))])
    c = c[usual]
    r = T.cube_root(c)
    count.put("cube root", [x > 0 and Fraction(float(x))**3 <= Fraction(float(u)) and Fraction(float(v)) <= Fraction(float(y))**3 for x, y, u, v in zip(r.lo, r.hi, c.lo, c.hi)])
    d = np.abs(numbers(n))
    r = T.cut(a, T.exact(d))
    v = np.clip(np.array([float(x) for x in A[2]]), -d, d)
    known = (a.lo <= v) & (v <= a.hi)
    count.put("cut", (r.lo[known] <= v[known]) & (v[known] <= r.hi[known]))
    count.inside("meet, hull", T.hull(a, b), np.array([float(x) for x in A[2]]), 0.)
    both = (np.maximum(a.lo, b.lo) <= np.minimum(a.hi, b.hi))
    count.inside("meet, hull", T.meet(a, b), np.maximum(a.lo, b.lo), 0., both)
    # elementary functions
    mp.dps = 50
    x = np.round(np.sort(4*rng.random((2, 2*n))-2, axis=0)*2.**12)/2.**12
    x[1] = np.where(rng.random(2*n) < .4, x[0], x[1])
    x[1] = np.where(rng.random(2*n) < .2, np.minimum(np.ceil(x[0]), 2), x[1])
    x = np.sort(x, axis=0)
    q = x[0]+(x[1]-x[0])*np.round(rng.random(2*n)*2**10)/2**10
    small = (np.abs(x) <= 1.5).all(axis=0)
    for v in (x[0], x[1], q):
        for name, f, g, ok in (("cos(pi x)", T.cosine, mp.cospi, small | True), ("sin(pi x)", T.sine, mp.sinpi, small)):
            r = f(x[0][ok], x[1][ok])
            count.put(name, [mpf(float(l)) <= g(mpf(float(w))) <= mpf(float(h)) for l, h, w in zip(r.lo, r.hi, v[ok])])
        y = T.I(2*x[0], 2*x[1])
        for name, r, g in zip(("cos y", "sin y"), T.cos_sin(y), (mp.cos, mp.sin)):
            count.put(name, [mpf(float(l)) <= g(mpf(float(2*w))) <= mpf(float(h)) for l, h, w in zip(r.lo, r.hi, v)])
    z = np.abs(x[0])
    for name, r, g in zip(("cos y", "sin y"), T.series(T.exact(z)), (lambda z: mp.cos(mp.sqrt(z)), lambda z: mp.sin(mp.sqrt(z))/mp.sqrt(z) if z > 0 else mpf(1))):
        count.put(name, [mpf(float(l)) <= g(mpf(float(w))) <= mpf(float(h)) for l, h, w in zip(r.lo, r.hi, z)])
    count.put("pi", mpf(float(T.PI.lo)) < mp.pi < mpf(float(T.PI.hi)))
    mp.dps = 30
    # integrals of step functions
    f, w = rng.standard_normal((n, T.CELLS)), rng.random((n, T.CELLS))*(rng.random((n, 1)) < .7)
    I, total = T.integral(T.I(f-w, f+w*rng.random((n, T.CELLS))))
    s, old = rng.random(n), np.concatenate([np.zeros((n, 1)), np.cumsum(f, axis=1)], axis=1)
    j = rng.integers(0, T.CELLS, n)
    count.inside("integral", I[np.arange(n), j], old[np.arange(n), j]+s*f[np.arange(n), j], 1e-12)
    count.inside("integral", total[:, 0], old[:, -1], 1e-12)


def test_tables(T, n, rng, count):
    for i in range(n):
        j = int(rng.integers(0, J+1))
        h = 2**j+int(rng.integers(0, 2**j))
        count.put("parts", T.LEFT[h] == (h-2**j)/2**j and T.RIGHT[h] == (h-2**j+1)/2**j and T.LEFT[h+T.MID] == middle(h) == T.RIGHT[h+T.MID] and T.level_of(np.array([h]))[0] == j)
        a, b = sorted(rng.random(2))
        points = [T.LEFT[h], middle(h), T.LEFT[h]+a/2**j, T.LEFT[h]+b/2**j, T.RIGHT[h]]

        def mass(D):
            c, kap, RL = par(D)
            return D, (3-3*D+D*D)/((1-D)**2+D**3*(2-D)), c, RL, kap, 2*(1/RL+RL**2/2+(c*RL**2/(1-kap*RL) if D > 0 else 0))
        energy = lambda v: ((v/4), (v/4)**3, 24*(v/4)**6)
        for name, table, k, f in (("(1.5)", T.MASS, 0, mass), ("energy", T.ENERGY, 1, energy), ("length", T.LENGTH, 2, lambda v: (v,)),
                                  ("phi", T.HALF, 3, lambda v: (mp.cospi(v), mp.sinpi(v))), ("psi", T.FULL, 4, lambda v: (mp.cospi(2*v), mp.sinpi(2*v)))):
            box, mid, values = T.at(table, h), T.at(table, h, True), [f(mpf(float(v))) for v in points]
            for l, (q, q0, q1) in enumerate(zip(box, mid, T.on(table, h))):
                count.put(name+" known", j < 5 or np.isfinite([q.v.lo, q.v.hi, q.d[k].lo, q.d[k].hi]).all())         # nan: nothing is known
                for v in values:
                    count.put(name, not (v[l] < max(q.v.lo, q1.lo)-1e-25 or v[l] > min(q.v.hi, q1.hi)+1e-25))
                count.put(name+", midpoint", q0.lo <= values[1][l] <= q0.hi and q0.hi-q0.lo < 1e-11*(1+abs(q0.lo)))
                quotient = (values[3][l]-values[2][l])/(mpf(float(points[3]))-mpf(float(points[2]))) if points[3] > points[2] else mpf(0)
                count.put(name+", derivative", all((d is None) == (i != k) for i, d in enumerate(q.d)) and (points[2] == points[3] or not (quotient < q.d[k].lo-1e-9 or quotient > q.d[k].hi+1e-9)))
        for v in points[1:]:
            count.put("largest Gamma", 1/(4*(mpf(float(v))/4)**2)-mpf(float(v)) <= T.GMAX[h])


def test_outer(T, n, rng, count):
    data = [outer_point(rng, i % 2) for i in range(n)]
    reference = []
    for h, y, R, phi, psi, k, c, kap, RL in data:
        Z = mp.sqrt(R)*mp.expj(mp.pi*phi/2)
        u = 1j*(k+2*R)+y*mp.expj(2*mp.pi*psi)
        F, G, _, _ = direct(Z, Z*(u-1j*k), k, c, kap)
        scale = abs(u)**2/y if y > 1e-6 else mpf('nan')
        reference.append([float(v) for v in (y*mp.sqrt(R), F*k*k/8, 4*G/k, F*scale, G*scale, R, k*mp.sqrt(R), R/RL)])
    H, values = np.array([q[0] for q in data]).T, np.array(reference).T
    value = lambda a: (a.lo+a.hi)/2
    size = lambda a: a.hi-a.lo
    for large in (False, True):
        t = np.flatnonzero((H[1] >= 15*2**(J-4)+2**J) == large)
        if not len(t):
            continue
        h0, (Y, F, G, FN, GN, R, x, ratio) = H[:, t], values[:, t]

        def functions(h, Y):
            """the functions at the midpoints of the parts h"""
            m, e, z, f, a = (T.at(table, v, True) for table, v in zip((T.MASS, T.ENERGY, T.LENGTH, T.HALF, T.FULL), h))
            b = T.outer_box(m, e, z.z, f, large)
            F, G = T.direct(b, a, T.exact(Y), False)
            return b, (b.Y2, F, G, *T.neck(b.R, b.fh2, e, b.x, a, T.exact(Y), T.exact(.7)))
        b, (Y2, F0, G0, N1, N2, A1, A2) = functions(h0, Y)
        for name, a, v in (("x", b.x, x), ("R", b.R, R), ("(5.1)", Y2, Y*Y), ("(5.2)", F0, F), ("(5.3)", G0, G)):
            count.inside(name+", point", a, v, 1e-8)
        theta = .7+(FN-value(N1))/value(A1)                                          # = q/y by the formula for F_W
        known = (np.abs(value(A1)) > .1) & np.isfinite(theta) & (np.abs(theta) < 100)
        count.inside("(12.1), point", N2+T.exact(np.where(known, theta-.7, 0.))*A2, GN, 1e-7, known)
        for kind in range(5):
            level = rng.integers(*((10, J+1), (6, 13), (4, J+1), (4, 8), (1, 6))[kind], h0.shape)
            level = np.where(rng.random(h0.shape) < .1, 4, level)
            level[1] = np.maximum(level[1], 4)           # p on one side of 15/64
            shift = J-level
            h = h0 >> shift
            a, b = 2.**-rng.integers(1, 14, (2, len(t)))*rng.random((2, len(t)))*(Y+.1)
            whole = rng.random(len(t)) < .2
            box, record = T.I(np.where(whole, 0., np.maximum(Y-a, 0.)), np.where(whole, np.inf, Y+b)), {}
            done, Y1, _, _ = T.examine(h, box, large, record)
            count.put("box not empty", ~record["empty"])
            ok = [record[name] > 0 for name in "FG"]
            for i, name in enumerate(("neck F", "neck G")):
                if name in record:
                    ok[i][record[name][0]] |= record[name][1] > 0
            count.put("accepted boxes", done == (record["empty"] | ok[0] & ok[1]))
            count.inside("(5.1)", Y1, Y, 1e-9)
            count.inside("(5.1)", record["Y2"], Y*Y, 1e-9, np.isfinite(record["Y2"].lo) & np.isfinite(record["Y2"].hi))
            for name, low, v, plain in (("(5.2)", record["F"], F, record["plain"][0]), ("(5.3)", record["G"], G, record["plain"][1])):
                count.put(name+", bound", ~(low > v+1e-7*(1+np.abs(v))))
                count.inside(name, plain, v, 1e-7, np.isfinite(plain.lo) & np.isfinite(plain.hi))
            for name, v in (("neck F", FN), ("neck G", GN)):
                if name in record:
                    l, low = record[name]
                    count.put(name, ~(low > v[l]+1e-6*(1+np.abs(v[l]))))
            count.put("index of the neck table", record["l"] <= T.NZ*ratio*(1+1e-12))
            # partial derivatives: two points of the box that differ in one variable
            m, e, z, f, a = (T.at(table, v) for table, v in zip((T.MASS, T.ENERGY, T.LENGTH, T.HALF, T.FULL), h))
            b = T.outer_box(m, e, z.z, f, large)
            Y6 = T.V(Y1, [None]*5+[T.exact(np.ones(len(t)))])
            enclosures = b.Y2, *T.direct(b, a, Y6, False), *T.neck(b.R, b.fh2, e, b.x, a, Y6, T.exact(.7))[:2]
            base = [(h0[i] & 0)+(h[i] << shift[i])+rng.integers(0, 2**shift[i]) for i in range(5)]
            Ya = Y1.lo+(Y1.hi-Y1.lo)*rng.random(len(t))
            old = functions(base, Ya)[1]
            for name, A in (("neck F", old[5]), ("neck G", old[6])):
                if name in record:                       # where the neck criterion is used, A > 0 (A' > 0) at all points of the box
                    l, low = record[name]
                    count.put("neck, A > 0", ~(low > -np.inf) | (A.hi[l] > 0))
            for i in range(6):
                other, Yb = list(base), Ya
                if i < 5:
                    other[i] = (h[i] << shift[i])+rng.integers(0, 2**shift[i])
                    step = (other[i]-base[i])/2**J
                else:
                    Yb = Y1.lo+(Y1.hi-Y1.lo)*rng.random(len(t))
                    step = Yb-Ya
                new = functions(other, Yb)[1]
                for name, V, f1, f2 in zip(("Y^2", "F", "G", "neck F", "neck G"), enclosures, old, new):
                    change, error = value(f2)-value(f1), size(f1)+size(f2)
                    if V.d[i] is None:
                        count.put("derivatives of "+name, ~(np.abs(change) > error))
                        continue
                    known = np.isfinite(V.d[i].lo) & np.isfinite(V.d[i].hi) & (np.abs(step) > 1e-6) & np.isfinite(error)
                    quotient, error = change[known]/step[known], error[known]/np.abs(step[known])+1e-9
                    count.put("derivatives of "+name, (V.d[i].lo[known]-error <= quotient) & (quotient <= V.d[i].hi[known]+error))


def test_outside(T, n, rng, count):
    """the tide in outer_box at points with R > R_L, which occur in boxes with p < 15/64"""
    H, values = [], []
    while len(H) < n//2:
        h = [part(v) for v in (rng.random(), 1-.25*rng.random(), 1-.3*rng.random()**2, 1-.5*rng.random()**2)]
        D, p, z, phi = (mpf(middle(v)) for v in h)
        p, angle, e, (c, kap, RL) = p/4, mp.pi*phi, mpf(10)**-10, par(D)
        R = (4*z*p)**2
        if p < mpf(15)/64 and RL < R:
            f = lambda a, b: c*tide_h(R*mp.exp(a*e)*mp.cos(angle+b*e), R*mp.exp(a*e)*mp.sin(angle+b*e), kap)/R**2
            H.append(h)
            values.append([float(v) for v in ((f(1, 0)-f(-1, 0))/(2*e)+f(0, 0)/(1+32*z*z*p**3), (f(0, 1)-f(0, -1))/(2*e))])
    for kind in range(3):
        h = [v >> (0 if kind == 0 else rng.integers(0, (1, 5, 8)[kind], len(H))) for v in np.array(H).T]
        b = T.outer_box(*(T.at(table, v) for table, v in zip((T.MASS, T.ENERGY), h)), T.at(T.LENGTH, h[2]).z, T.at(T.HALF, h[3]), False)
        for name, a, v in zip(("outside of L: h1", "outside of L: h2"), (b.fh1.v, b.fh2.v), np.array(values).T):
            count.inside(name, a, v, 1e-7, np.isfinite(a.lo) & np.isfinite(a.hi))


def test_tide(T, n, rng, count):
    mp.dps = 60
    for inside in (True, False):
        H, values = [], []
        for i in range(n):
            D = rng.random()**(1+i % 3)
            z = 1-10**(-4*rng.random()) if i % 2 else rng.random()
            phi = 1-10**(-4*rng.random()) if i % 4 > 1 else rng.random()
            h = [part(v) for v in (D, z, phi)]
            D, z, phi = (mpf(middle(v)) for v in h)
            (c, kap, RL), e, angle = par(D), mpf(10)**-14, mp.pi*phi
            r = z*(1-D) if inside else z*mpf(.96875)
            R = r/kap
            f = lambda a, b: c*tide_h(R*mp.exp(a*e)*mp.cos(angle+b*e), R*mp.exp(a*e)*mp.sin(angle+b*e), kap)/R**2
            fa, fb, fe, Q2 = f(0, 0), (f(1, 0)-f(-1, 0))/(2*e), (f(0, 1)-f(0, -1))/(2*e), -(f(1, 0)-2*f(0, 0)+f(-1, 0))/e**2
            E2 = (f(1, 1)-f(1, -1)-f(-1, 1)+f(-1, -1))/(4*e*e)
            H.append(h)
            values.append([float(v) for v in (fa, fb, fe, Q2, E2, fa+c*(3*mp.cos(angle)**2-1)/2, fb+c*(3*mp.cos(angle)**2-1), fe-3*c*mp.sin(angle)*mp.cos(angle),
                                              1/R+2*R*R+R*R*Q2, z, z*(1-D) if inside else r)])
        H, values = np.array(H).T, np.array(values).T
        for kind in range(4):
            if kind == 0:
                m, z, (C, S) = (T.at(table, v, True) for table, v in zip((T.MASS, T.LENGTH, T.HALF), H))
            else:
                h = [v >> (J-rng.integers(*((9, J+1), (4, 10), (1, J+1))[kind-1], n)) for v in H]
                m, z, (C, S) = (T.on(table, v) for table, v in zip((T.MASS, T.LENGTH, T.HALF), h))
            r = z.z*(1-m.D) if inside else z.z*.96875
            for name, a, v in zip(("fa", "fb", "fe", "Q2", "E2"), T.tide(m, r, C, S, inside), values):
                known = np.isfinite(a.lo) & np.isfinite(a.hi)
                count.inside("tide "+name, a, v, 1e-9, known)
            known = r.hi < 0.5
            for name, a, v in zip(("fa", "fb", "fe"), T.tide_rest(m.c, r, C, S), values[5:8]):
                count.inside("tide_rest "+name, a, v, 1e-9, known)
            if kind and inside:
                l = np.minimum((values[9]*T.NZ*(1-rng.random(n)*(rng.random(n) < .5))).astype(int), T.NZ-1)
                count.put("Lemma 5, g_phi", T.neck_bound(h[0], h[2], l) <= values[8]+1e-9*np.abs(values[8]))
    mp.dps = 30


ORBITS = ((1e-4, 1.0003), (.01, 1.02), (.1, 1.1), (.3, 1.4), (.5, 2), (.7, 1.0003), (.9, 1.05), (.99, 1.0003), (.999, 1.2), (.2, 1.0003), (.05, 1.6), (.6, 1.3))


def test_inner(T, n, rng, count):
    """orbits for 12 values of mu and k (given as multiple of the critical k); n points in the region |u| <= t_2 k"""
    column = lambda q: type(q)(*(T.I(np.reshape(v.lo, (-1, 1)), np.reshape(v.hi, (-1, 1))) for v in q))
    for mu, factor in ORBITS:
        RL, _, kc = crit(mu)
        k = kc*factor
        x0, TX, action, _ = find_B(mu, k)
        a, _, _ = uB_fourier(mu, k, x0, TX)
        freq = np.fft.fftfreq(len(a), 1/len(a))
        a, freq = a[abs(a) > 1e-14*k], freq[abs(a) > 1e-14*k]
        uB = lambda s: complex((a*np.exp(1j*freq*s)).sum())
        duB = lambda s: complex((1j*freq*a*np.exp(1j*freq*s)).sum())
        D, p, c, kap, k = 1-RL*mu**(1/3), 1/k, 1-mpf(mu), mpf(mu)**(mpf(1)/3), mpf(k)
        P = float(k**-3)
        sharp = T.masses(T.I(np.array([D-1e-12]), np.array([D+1e-12]))), T.energies(T.I(np.array([p-1e-13]), np.array([p+1e-13])))
        # the differential equation at single points
        (m, e), s = sharp, np.pi/2*rng.random(40)
        nu = 2/(1+8*e.P)
        l0 = nu/2
        A0, Ap, Am = 16*m.c*e.P*(2+l0), 24*nu*m.c*e.P*(4+l0)/(4-nu), 24*nu*m.c*e.P*l0/(4+nu)
        b, db = (np.array([f(v) for v in s])/p**2 for f in (uB, duB))
        C4, S4, C2, S2 = (T.I(v-1e-15, v+1e-15) for v in (np.cos(4*s), np.sin(4*s), np.cos(2*s), np.sin(2*s)))
        G1, G2, _, _ = T.field(m, e, nu, C2, -S2, T.exact(b.real), T.exact(b.imag))
        d1 = 4*(Ap+Am)*C4+e.P*G1-nu*(b.imag-A0+(Ap-Am)*C4)
        d2 = 4*(Ap-Am)*S4+e.P*G2+nu*(b.real-(Ap+Am)*S4)
        count.inside("(7.1)", d1, db.real, 1e-7)
        count.inside("(7.1)", d2, db.imag, 1e-7)
        for kind in (0, 1, 2):
            if kind == 0:
                m, e = sharp
            else:
                hD, hp = part(D, int(rng.integers(*((6, J+1), (3, 7))[kind-1]))), part(4*p, int(rng.integers(*((7, J+1), (5, 9))[kind-1])))
                m, e = T.on(T.MASS, np.array([hD])), T.on(T.ENERGY, np.array([hp]))
            good, mean, parts = T.orbit(column(m), column(e))
            if kind == 0:
                count.put("orbit found for a tiny box", good)
            if not good[0]:
                continue
            value = float((1-k*action/(8*mp.pi))/mpf(P)**2)
            count.inside("(7.3)", mean, value, 1e-6)
            if kind == 0:                                # the enclosure is long because the integrand varies in the cells, but its middle is exact
                count.put("(7.3), middle", abs((mean.lo+mean.hi)/2-value) < 0.01*(mean.hi-mean.lo)+1e-6)
            s = np.pi/2*rng.random(200)
            b, db, j = np.array([uB(v) for v in s])/p**2, np.array([duB(v) for v in s])/p**2, (s/(np.pi/2)*T.PARTS).astype(int)
            for name, q, v in zip(("Re b", "Im b", "Re b'", "Im b'"), parts, (b.real, b.imag, db.real, db.imag)):
                count.inside("orbit "+name, q[0, j], v, 1e-6)
            # which cells are accepted, and which rays, for orbit parts with artificial errors of different size and for p up to 0.45,
            # where the functions G may be negative (the formulas do not know that p <= 1/4)
            l, h = rng.integers(0, T.PARTS, 400), 2**5+rng.integers(0, 2**5, 400)
            f, q, w, record, cells = T.on(T.HALF, T.PARTS+l), T.on(T.FULL, h), 12*rng.random(400)**2, [], T.GRIDS[1]
            x = np.where(rng.random(400) < .5, float(p), .2+.25*rng.random(400))
            b = [v[0, l]+T.I(-w, w) for v in parts]
            proved = T.ray(T.Ray(*(v[0*l] for v in m), *T.energies(T.exact(x)), f.cos, -f.sin, *q, *b), cells, record)
            b1, b2, cx, sx = ((v.lo+v.hi)/2 for v in (*b[:2], *q))
            square = lambda t: (x**3*b1+t*cx)**2+(x**3*b2+t*sx)**2                  # |u/k|^2 for some u_B and chi in the given intervals
            needed, accepted = np.array([square(a[0]) < .36-1e-9 for a in cells]), np.zeros((len(cells), 400), bool)
            for i, (rows, t0, t1, F, G, FW, GW, _, cost, near, good) in enumerate(record):
                cost2 = T.exact(32*x[rows]**3)*cost
                ok = [np.where(near, 0., b.hi) < a.lo for a, b in ((F, cost), (G, cost2))]+[near | (b.hi < a.lo) for a, b in ((FW, cost), (GW, cost2))]
                count.put("accepted cells", good == ok[0] & ok[1] & ok[2] & ok[3])
                count.put("|u| < t_1 k", ~near | (np.maximum(square(t0), square(t1))[rows] < .09+1e-9))
                accepted[i, rows[good]] = True
            count.put("proved rays", (~proved | (accepted | ~needed).all(axis=0))[x**3*(np.hypot(b1, b2)+2*w) < .3])
            for i in range(max(1, n//36)):
                s, t, x = np.pi/2*rng.random(), 0.65*rng.random(), rng.random()
                u = uB(s)+k*t*mp.expj(2*mp.pi*mpf(x))
                if abs(u) > 0.6*k:
                    continue
                level = lambda R: R*(k-u.imag+abs(u)**2/(2*(k+2*R))+4*c*tide_h(R*mp.cos(2*s), -R*mp.sin(2*s), kap)/(k+2*R))-4/k       # (3.1)
                Z = mp.sqrt(findroot(level, 4/k**2))*mp.expj(-mpf(s))
                w = Z*(u-1j*k)
                Fg, Gg, _, _ = direct(Z, w, k, c, kap, mpc(uB(s)), mpc(duB(s)))
                FW, GW, _, Xu = direct(Z, w, k, c, kap)
                j, h = int(s/(np.pi/2)*T.PARTS), part(x, J if kind == 0 else int(rng.integers(3, J+1)))
                f, q = T.on(T.HALF, np.array([T.PARTS+j])), T.on(T.FULL, np.array([h]))
                if kind == 0:                            # cells of length 1/256, and then a tiny or a long cell that contains t
                    N, last = 2**24, int(t*2**24)
                    cells = T.grid([*range(0, last, 2**16), last, last+(1, 2**20)[i % 2]], N)
                else:
                    cells = T.GRIDS[rng.integers(2)]
                record = []
                proved = T.ray(T.Ray(*m, *e, f.cos, -f.sin, *q, *(v[:, j] for v in parts)), cells, record)
                hit = [q for q in record if q[1] <= t <= q[2]]
                count.put("points on proved rays", len(hit) > 0 or not proved[0])
                f = abs(mp.arg((u-uB(s))/u))
                for _, _, _, *enclosures, cost, near, good in hit:
                    values = Fg*k**2/8, 4*Gg/k, FW*k**2/8, 4*GW/k, (Xu/u).real/k
                    for name, q, v in zip(("(5.5)", "(5.6)", "(5.7) F", "(5.7) G", "(5.7) Re"), enclosures, values):
                        if name[:5] != "(5.7)" or np.isfinite(q.lo[0]) and np.isfinite(q.hi[0]):
                            count.inside(name, q, float(v), 1e-6)
                    count.put("|u| < t_1 k", not near[0] or abs(u) < 0.3*k)
                    if abs(u) >= 0.3*k and np.isfinite(cost.hi[0]):
                        count.put("cost", cost.hi[0] >= float(1.5149/8*f*k**3*abs((Xu/u).real/k))-1e-6)


def test_coverage(T, n, rng, count):
    """records what outer and inner accept on some slabs; changes T, so this must be the last test"""
    for cells in T.GRIDS:
        count.put("cells of t", cells[0][0] == 0 and cells[-1][1] >= .64 and all(a[1] == b[0] for a, b in zip(cells, cells[1:]))
                  and all(c[2].lo == c[0] and c[2].hi == c[1] and c[3].lo <= c[0]**2 and c[3].hi >= c[1]**2 for c in cells))
    boxes, examine = [], T.examine

    def recorder(h, Y, large, record=None):
        result = examine(h, Y, large, record)
        boxes.append(np.array([*h, Y.lo, Y.hi])[:, result[0]])
        return result
    T.examine = recorder
    for hD, hp in ((32+16, 64+52), (64, 32+31), (64+63, 64+48), (16+5, 32+4)):
        boxes.clear()
        T.outer(np.array([hD]), np.array([hp]))
        q = np.concatenate(boxes, axis=1)
        h, Y = q[:5].astype(int), q[5:]
        found = 0
        while found < n//4:                              # points of the region with parameters in the slab
            v = rng.random(5)
            v[0], v[1] = T.LEFT[hD]+(T.RIGHT[hD]-T.LEFT[hD])*v[0], T.LEFT[hp]+(T.RIGHT[hp]-T.LEFT[hp])*v[1]
            (c, kap, RL), p = par(v[0]), mpf(v[1])/4
            R = mpf(v[2])**2*RL if p >= mpf(15)/64 else (4*v[2]*p)**2
            if not below(v[0], p, R, c, kap, RL):
                continue
            y2 = 8*(1/R+R*R/2-c*tide_h(R*mp.cos(mp.pi*v[3]), R*mp.sin(mp.pi*v[3]), kap)-(1/(4*p*p)-4*p)/2)
            if y2 < 0 or abs(1j*(1/p+2*R)+mp.sqrt(y2)*mp.expj(2*mp.pi*v[4])) < 0.3/p:
                continue
            found, y = found+1, float(mp.sqrt(R*y2))
            good = (Y[0] <= y+1e-9) & (y-1e-9 <= Y[1])
            for a, b in zip(h, v):
                good &= (T.LEFT[a] <= b) & (b <= T.RIGHT[a])
            count.put("coverage, outer region", good.any())
    rays, accepted, old_ray, old_rays = [], [], T.ray, T.rays

    def ray(q, cells, record=None):
        proved = old_ray(q, cells, record)
        rays.append(np.array([w[proved] for v in (q.D, q.p, q.C, q.S, q.cx, q.sx) for w in (v.lo, v.hi)]))
        return proved

    def all_rays(m, e, parts, *more):
        good = old_rays(m, e, parts, *more)
        accepted.append(np.array([w[good] for v in (m.D, e.p) for w in (v.lo, v.hi)]))
        return good
    T.ray, T.rays = ray, all_rays
    isin = lambda v, a, tol=0.: (a[0]-tol <= v) & (v <= a[1]+tol)
    for hD, hp in ((32+16, 128+104), (32+31, 128+108), (64+3, 32+8)):
        rays.clear()
        accepted.clear()
        T.inner(np.array([hD]), np.array([hp]))
        q, boxes = np.concatenate(rays, axis=1), np.concatenate(accepted, axis=1)
        for i in range(n):
            D, p = T.LEFT[hD]+(T.RIGHT[hD]-T.LEFT[hD])*rng.random(), (T.LEFT[hp]+(T.RIGHT[hp]-T.LEFT[hp])*rng.random())/4
            s, x = np.pi/2*rng.random(), 2*np.pi*rng.random()
            good = isin(D, boxes[:2]) & isin(p, boxes[2:])
            if not good.any():
                c, kap, RL = par(D)
                count.put("coverage, inner region", not below(D, p, RL/2, c, kap, RL))
                continue
            box = boxes[:, np.flatnonzero(good)[0]]
            row = (q[0] <= box[0]) & (box[1] <= q[1]) & (q[2] <= box[2]) & (box[3] <= q[3])
            for l, v in enumerate((np.cos(2*s), -np.sin(2*s), np.cos(x), np.sin(x))):
                row &= isin(v, q[4+2*l:6+2*l], 1e-12)
            count.put("coverage, inner region", row.any())


def test_decisions(T, n, rng, count):
    """the conditions on which the acceptance of boxes depends; functions of T are replaced by others, so this is done in a copy of T"""
    I, exact = T.I, T.exact
    column = lambda q: type(q)(*(I(np.reshape(v.lo, (-1, 1)), np.reshape(v.hi, (-1, 1))) for v in q))
    hD, hp = np.array([2**6+20]), np.array([2**8+170])
    m, e = T.on(T.MASS, hD), T.on(T.ENERGY, hp)
    for u2, known in ((I(np.array([.5]), np.array([.9])), True), (I(np.array([.5]), np.array([1.])), False), (I(np.array([.5]), np.array([np.nan])), False)):
        count.put("decision: Im u < k", np.isfinite(T.level(m, e, exact(np.array([.3])), u2, exact(np.array([.8])))[0].hi) == known)

    class Wrong:                                         # numpy with a wrong cube root
        cbrt = staticmethod(lambda x: np.cbrt(x)*(1+factor))

        def __getattr__(self, name):
            return getattr(np, name)
    for factor in (1e-9, -1e-9):
        T.np = Wrong()
        r = T.cube_root(exact(rng.random(20)))
        count.put("decision: cube root", np.isnan(r.lo) & np.isnan(r.hi))
        T.np = np
    # examine: F_W > 0 and G_W > 0 may each follow from (5.2), (5.3) or from (12.1) with A > 0, A' > 0 (numbers > 0, = 0, < 0 or unknown)
    record, size = {}, 1000
    while "neck F" not in record:                        # a point where the table for Lemma 5 is of use
        h, y, R, *_ = outer_point(rng, True)
        h, Y = [np.full(size, v) for v in h], float(y*mp.sqrt(R))
        box = h, I(np.full(size, .999*Y), np.full(size, 1.001*Y)), bool(h[1][0] >= 15*2**(J-4)+2**J)
        T.examine(*box, record)
    mean_value, neck, values = T.mean_value, T.neck, rng.choice([1e-4, 1e-4, 0., -1e-4, np.nan], (6, size))
    F, G, A, A1, F1, G1 = values
    bounds = [F, G, F1, G1]
    T.mean_value = lambda plain, f, middle, half: (bounds.pop(0), np.ones((6, size)))
    T.neck = lambda *q: (T.V(None, None), T.V(None, None), exact(A), exact(A1))
    count.put("decision: F and G", T.examine(*box, record)[0] == ((F > 0) | (F1 > 0) & (A > 0)) & ((G > 0) | (G1 > 0) & (A1 > 0)))
    T.mean_value, T.neck = mean_value, neck

    def refused(f, kind):
        """does f() stop with this exception?"""
        try:
            f()
        except kind:
            return True
        return False
    for q in (0., -2.):
        count.put("decision: division", refused(lambda: exact(np.ones(1))/q, ValueError))
    count.put("decision: SPLIT", refused(lambda: load(T.source.replace("SPLIT = 15/64", "SPLIT = 16/64"), "another SPLIT"), ArithmeticError))
    # orbit: n = 1, and three rows in the verification
    image = T.Equation.image
    change = None

    def changed(self, E1, E2, alpha):
        F1, F2, g, result = image(self, E1, E2, alpha)
        return change(E1, E2, F1, F2, g, result) if len(E1.lo) == 3 and change else (F1, F2, g, result)

    def larger(row, l, cell):
        """as if I' left the set E in one cell, upwards or downwards, for one of the three rows and the real or imaginary part"""
        def f(*q):
            E, F = q[l//2], q[2+l//2]
            lo, hi = F.lo.copy(), F.hi.copy()
            if l % 2:
                hi[row, cell] = E.hi[row, cell]+1e-9
            else:
                lo[row, cell] = E.lo[row, cell]-1e-9
            return (I(lo, hi), *q[3:]) if l < 2 else (q[2], I(lo, hi), *q[4:])
        return f
    T.Equation.image = changed
    count.put("decision: orbit found", T.orbit(column(m), column(e))[0])
    for shift in (1., -1.):                              # f(alpha_-) > 0, or f(alpha_+) < 0
        change = lambda E1, E2, F1, F2, g, result: (F1, F2, g+shift, result)
        count.put("decision: signs of f", ~T.orbit(column(m), column(e))[0])
    for row in range(3):
        for l in range(4):
            change = larger(row, l, int(rng.integers(0, T.CELLS)))
            count.put("decision: I' in E", ~T.orbit(column(m), column(e))[0])
    T.Equation.image = image
    # inner, rays, outer with replaced parts
    orbit, rays, ray, examine, pool, complete = T.orbit, T.rays, T.ray, T.examine, T.Pool, T.complete
    zero = lambda e: np.zeros((len(e.P.lo), T.PARTS))
    data = {}

    def fake(m, e):
        P = e.P.lo.reshape(-1, 1)
        return np.ones(len(P), bool), I(data["mean"]+0*P[:, 0], -20.+0*P[:, 0]), [exact(zero(e)+w/P) for w in data["parts"]]
    T.orbit, T.rays = fake, lambda m, e, parts: np.ones(len(m.D.lo), bool)
    for mean, parts, good in ((-23.9, (.02, .02, .06, .06), True), (-24.1, (0., 0., 0., 0.), False), (-20., (.025, .025, 0., 0.), False), (-20., (0., .0301, 0., 0.), False),
                              (-20., (0., 0., .08, .08), False), (-20., (0., 0., .1002, 0.), False), (np.nan, (0., 0., 0., 0.), False)):
        data.update(mean=mean, parts=parts)
        result = T.inner(hD, hp)
        count.put("decision: (T), (E)", result is not None and result[0] == 1 and result[3] == 2**(2*J-14) if good else result is None)
    for l, w in enumerate((.0301, .0301, .1002, .1002)):  # too large in one of the 32 parts of [0, pi/2] only
        data.update(mean=-20., parts=[w*(np.arange(T.PARTS) == rng.integers(0, T.PARTS)) if i == l else 0. for i in range(4)])
        count.put("decision: (T), (E)", T.inner(hD, hp) is None)
    data.update(parts=(0., .0298, 0., 0.))               # P is greater than its smallest value, which is used in fake: |u_B| > 0.03k
    count.put("decision: (T), (E)", T.inner(hD, hp)[0] > 1)
    data.update(parts=(0., 0., 0., 0.))
    for i in range(10):                                  # a box with Gamma > Gamma_L at some of its points only must be examined
        a, critical = 2**6+int(rng.integers(0, 2**6)), lambda D: 2*(1/D[2]+D[2]**2/2+(D[0]*D[2]**2/(1-D[1]*D[2]) if D[0] > 0 else 0))
        g0, g1 = (critical(par(v)) for v in (T.LEFT[a], T.RIGHT[a]))
        g = g0+(g1-g0)*rng.random()
        p = findroot(lambda p: 1/(4*p*p)-4*p-g, mpf(.23))
        result = T.inner(np.array([a]), np.array([part(4*p, J-1)]))
        count.put("decision: no admissible energy", result is not None and result[:2] == (1, 0))
    T.rays = lambda m, e, parts: np.zeros(len(m.D.lo), bool)
    count.put("decision: rays needed", T.inner(hD, hp) is None)
    T.orbit, T.rays = orbit, rays
    T.ray = lambda q, cells, record=None: np.zeros(len(q.p.lo), bool)
    count.put("decision: last level of rays", ~T.rays(m, e, fake(m, e)[2]))
    bad = int(rng.integers(0, 2**11))                    # one direction chi out of 64 is never proved, for one part of s
    T.ray = lambda q, cells, record=None: ~((q.C.lo <= np.cos(np.pi*((bad % 32)+.5)/32)) & (q.C.hi >= np.cos(np.pi*((bad % 32)+.5)/32))
                                            & (q.cx.lo <= np.cos(np.pi*((bad//32)+.5)/32)) & (q.cx.hi >= np.cos(np.pi*((bad//32)+.5)/32))
                                            & (q.sx.lo <= np.sin(np.pi*((bad//32)+.5)/32)) & (q.sx.hi >= np.sin(np.pi*((bad//32)+.5)/32)))
    count.put("decision: last level of rays", ~T.rays(m, e, fake(m, e)[2]))
    T.ray = ray
    highest = [0]
    for side in range(6):
        def nothing(h, Y, large, record=None):
            highest[0] = max(highest[0], *(int(v.max()) for v in h))
            terms = rng.random((6, len(h[0])))
            terms[side] += 1
            return np.zeros(len(h[0]), bool), I(0*terms[0], 1+0*terms[0]), .5+0*terms[0], terms
        T.examine = nothing
        count.put("decision: last level of outer", T.outer(hD, hp) is None and highest[0] < 2**(J+1))            # (larger parts are not in the tables)
    count.put("decision: SPLIT", refused(lambda: T.outer(hD, np.array([2**3+7])), ValueError))
    T.examine = examine
    # main with results that are given
    def run(outer, weight, incomplete=None):
        class Fake:
            __init__ = __exit__ = lambda self, *q: None
            __enter__ = lambda self: self

            def map(self, f, tasks, size):
                result = [outer if t[0] == "outer" else (1, 0, np.zeros(3), 2**(2*J-7)*len(t[1])) for t in tasks]
                if tasks[0][0] == "inner":
                    result[0] = weight(result[0])
                return result
        T.Pool, T.complete = Fake, lambda tasks, j, l: complete(tasks, j, l) and (j, l) != incomplete
        try:
            with contextlib.redirect_stdout(io.StringIO()) as text:
                T.main(1)
        except SystemExit as error:
            return "PROVED for all" in text.getvalue() or error.code != "NOT PROVED"
        return "PROVED for all" in text.getvalue()
    count.put("decision: main", run(1, lambda r: r))
    count.put("decision: main", not run(None, lambda r: r))
    count.put("decision: main", not run(1, lambda r: None))
    count.put("decision: main", not run(1, lambda r: (*r[:3], r[3]-1)))
    for incomplete in ((6, 5), (3, 4)):                  # the list of the tasks for (O), and that for (E), (T), (I), (A)
        count.put("decision: main", not run(1, lambda r: r, incomplete))
    T.Pool, T.complete = pool, complete
    tasks = [("outer", range(64, 128), 32+j) for j in range(32)]
    count.put("decision: list of tasks", T.complete(tasks, 6, 5) and not T.complete(tasks[1:], 6, 5) and not T.complete([("outer", range(65, 128), 32+j) for j in range(32)], 6, 5))


TESTS = test_decisions, test_arithmetic, test_tables, test_outer, test_outside, test_tide, test_inner, test_coverage


def load(source, name):
    module = types.ModuleType(name)
    sys.modules[name] = module
    exec(compile(source, name, "exec"), module.__dict__)
    module.source = source
    return module


def test(args):
    source, n, seed = args
    T, rng, count = load(source, "program"), np.random.default_rng(seed), Count()
    for f in TESTS:
        f(T, n, rng, count)
    return count


# ---------------------------------------------------------------- planted errors: (text in the program, text with the error)
MUTATIONS = (
    ("lo-(np.abs(lo)*EPS+TINY)", "lo"), ("hi+(np.abs(hi)*EPS+TINY)", "hi"), ("2.0**-52, 2.0**-1000", "2.0**-52, 0."), ("out(a.lo*b, a.hi*b) if b >= 0 else out(a.hi*b, a.lo*b)", "out(a.lo*b, a.hi*b)"),
    ("np.minimum(np.minimum(p, q), np.minimum(r, s))", "np.minimum(p, q)"), ("np.where(b.lo > 0, b.lo, np.nan)", "b.lo"), ("np.minimum(a.lo/low, a.lo/high)", "a.lo/high"),
    ("x*b.v+a.v*y if x and y", "x*b.v-a.v*y if x and y"), ("(x-q*y)/b.v", "(x+q*y)/b.v"), ("x and -(q*x)/a.v", "x and (q*x)/a.v"), ("2*(a.v*x)", "a.v*x"),
    ("0., np.minimum(x, y)), np.maximum(x, y)", "np.minimum(x, y), np.minimum(x, y)), np.maximum(x, y)"), ("x/(2*r)", "x/r"), ("x/(3*sq(r))", "x/(2*sq(r))"),
    ("np.fmax(v.lo, -b), np.fmin(v.hi, b)", "np.fmax(v.lo, -b/2), np.fmin(v.hi, b/2)"), ("np.nextafter(math.pi, 4.)", "math.pi"), ("1-z*c/(n*(n-1))", "1-z*c/(n*(n+1))"),
    ("c+I(-h, h), s+I(-h, h)", "c, s"), ("2*np.ceil((a-1)/2)+1 <= b", "2*np.ceil(a/2)+1 <= b"), ("np.where(2*np.ceil(a/2) <= b, 1., c.hi)", "c.hi"),
    ("exact(np.full(2*MID, factor))", "exact(np.ones(2*MID))"), ("-(w*s) if i == j", "w*s if i == j"), ("sq(1-D)+D*D*D*(2-D)", "sq(1-D)+D*D*D*(2+D)"), ("(0.5+sq(D)*g)", "(0.5+D*g)"),
    ("LOW = exact(LEFT/4)", "LOW = exact(RIGHT/4)"), ("2*r*(1+C)", "2*r*(1-C)"), ("(3-2*r*C)-sq(j)", "(3-2*r*C)+sq(j)"), ("m.g*sq(m.D), 2*m.g*m.D", "m.g*sq(m.D)/2, m.g*m.D"),
    ("m.c/low, m.c*(2-r)/sq(low)", "m.c/low/3, m.c*(2-r)/sq(low)/3"), ("-m.c*(CPi-w)", "-m.c*(CPi+w)"), ("cut(m.c*SPi, bound)", "cut(-m.c*SPi, bound)"), ("(1-3*sq(S)/Delta)", "(1-2*sq(S)/Delta)"),
    ("3*S*(C+r)*w/Delta", "3*S*C*w/Delta"), ("(1/R+sq(R)*(2+tide", "(1/R+sq(R)*(3+tide"), ("v = np.minimum.accumulate(v[:, :, ::-1], axis=2)[:, :, ::-1]", "pass"),
    ("np.minimum(table[:, 2*h], table[:, 2*h+1])", "table[:, 2*h]"), ("np.minimum(table[2*h], table[2*h+1])", "table[2*h]"), ("C*(m.c-w)/r-7*m.g/20", "C*(m.c-w)/r+7*m.g/20"),
    ("x2*(1-16*P)+4*x6", "x2*(1-16*P)+2*x6"), ("x*(1+2*x2*P), x5", "x*(1+x2*P), x5"), ("x2*sq(T1), val", "x2*sq(T2), val"), ("-d*x6*(1-fb)/32", "-d*x6*(1+fb)/32"), ("x2*P/2), P/4", "x2*P/2), P/8"),
    ("-64*sq(P)*x2-32", "-32*sq(P)*x2-32"), ("(ell+8*x2*P)", "(ell+4*x2*P)"), ("-8*sq(P))", "8*sq(P))"), ("exact(size(val(fe))))/T1", "exact(size(val(fe))))/T1/4"), ("b.fh2*U1-b.fh1*U2", "b.fh2*U1+b.fh1*U2"),
    ("R*y*(1+sq(si))", "R*y*(2+sq(si))"), ("(k-6*R)*kbar", "(k-2*R)*kbar"), ("rest = 2*sq(R)*fe*co", "rest = -2*sq(R)*fe*co"), ("si*(omega/2-2*beta)*sq(R)+h)", "si*(omega/2-beta)*sq(R)+h)"),
    ("(theta-si*R)-h)", "(theta+si*R)-h)"), ("middle-I(0., t.hi)", "middle-I(0., t.hi/2)"), ("Y2+d*I(-w, w) if d", "Y2+d*I(0.*w, w) if d"), ("(b.R.v.lo > m.RL.v.hi)", "(b.R.v.hi > m.RL.v.lo)"),
    ("(Y2.hi < 0)", "(Y2.lo < 0)"), ("< b.Umin.v.lo", "< 2*b.Umin.v.hi"), ("new = np.where(A.lo > 0, new, np.nan)", "pass"), ("return empty | okF & okG, Y", "return empty | okG, Y"),
    ("2*v+j, v) for i, v in enumerate(h))", "2*v, v) for i, v in enumerate(h))"), ("np.where((side == 5) & (j == 1), middle, Y.lo)", "np.where(side == 5, middle, Y.lo)"), ("for j in (0, 1):                                # the two halves", "for j in (0,):"),
    ("0.*one, np.inf*one", "0.*one+2, np.inf*one"), ("4/(1-u2+ell*n/2", "4/(1-u2+ell*n"), ("rest*(M+1-M*r)/(1-r)", "rest*r"), ("-r*power, rest*r", "r*power, rest*r"), ("a0, e0, r2 = -c*(3*sq(C)-1)/2", "a0, e0, r2 = -c*(3*sq(C)-1)/3"),
    ("64*nu*(2*P*rho1-b2))", "64*nu*(2*P*rho1+b2))"), ("G2 = -d*b1*(v+2*b2)", "G2 = -d*b1*(v-2*b2)"), ("-sq(b1)+sq(b2)+2*rho", "-sq(b1)-sq(b2)+2*rho"), ("24*nu*c*P*(4+l0)/(4-nu)", "24*nu*c*P*(4+l0)/(4+nu)"),
    ("end1*self.ce+end2*self.se", "end1*self.ce-end2*self.se"), ("self.db0[0]+P*G1-nu*x2", "self.db0[0]+P*G1+nu*x2"), ("t+rho1*d1/8", "t+rho1*d1/4"), ("np.minimum(E.lo[:, j], 0.)", "E.lo[:, j]"),
    ("v.lo.reshape(n, PARTS, -1).min(axis=2)", "v.lo.reshape(n, PARTS, -1).max(axis=2)"), ("(t0*u+(t1-t0)*v)/t1", "(t0*u+t1*v)/(t0+t1)"), ("DQ, mean = [hull(u, v) for u, v in zip(mean, new)], new", "DQ, mean = new, new"),
    ("ell*ln*d+2*rl*nu", "ell*ln*d+rl*nu"), ("rho*d*(ell*fb-Q2-2*P", "rho*d*(ell*fb+Q2-2*P"), ("(1-delta)*P*r2*rho*fb/32", "(1-delta)*P*r2*rho*fb/16"), ("-64*PP*z+16*P*y", "-64*PP*z-16*P*y"),
    ("DQ[3]*cx-DQ[2]*sx", "DQ[3]*cx+DQ[2]*sx"), ("com+q.b2/32", "com-q.b2/32"), ("-8*P*dh-P*w", "-8*P*dh+P*w"), ("(fe*x1-fh1*x2)/t)", "(fe*x1+fh1*x2)/t)"), ("com+rl*u2/16+im/4", "com+rl*u2/16+im/8"),
    ("u1*(rl*P/2-0.25)", "u1*(rl*P/2+0.25)"), ("CUT/8*exact(size(Re))", "CUT/16*exact(size(Re))"), ("inner = n.hi < sq(T1).lo", "inner = n.hi < sq(T2).lo"), ("good = (F.lo > 0) & (G.lo > 0)", "good = (G.lo > 0)"), ("((F-cost).lo > 0) &", ""),
    ("beyond = n.lo > sq(T2).hi", "beyond = n.lo > sq(T1).hi"), ("I(a*a/N**2, b*b/N**2)", "I(a*a/N**2, a*b/N**2)"), ("8+np.arange(8), indexing", "8+np.arange(7), indexing"), ("np.arange(PARTS), 8+", "np.arange(PARTS-1), 8+"),
    ("(f.hi[:n] < 0) & ", ""), (" & (f.lo[n:2*n] > 0)", ""), ("good = good[:n, 0] & ", "good = "), ("good[n:2*n, 0] & good[2*n:, 0]", "good[n:2*n, 0]"), ("(E1.lo <= F1.lo) & ", ""), (" & (F2.hi <= E2.hi)", ""),
    ("(-mean.lo < 24) & ", ""), ("((100*exact(uB)).hi < 3) & ", ""), (" & ((10*exact(duB)).hi < 1)", ""), ("bad = ~(u2.hi < 1)", "bad = u2.hi != u2.hi"), ("good = (low > 0) & ((exact(low)*exact(low)*exact(low)).hi <= a.lo)", "good = (low > 0)"),
    (" & ((exact(high)*exact(high)*exact(high)).lo >= a.hi)", ""), ("if max(v[t].max() for v in h) >= 2**J or depth[t].max() >= 300:", "if False:"), ("good[i[~proved & (level_of(h) >= 6)]] = False", "pass"),
    ("if max(hD.max(), hp.max()) >= 2**J:", "if False:"), ("tide(m, r, C, S, large, False)", "tide(m, r, C, S, True, False)"), ("0., 1-1/NZ)*NZ)", "0., 1-1/NZ)*NZ+.5)"), ("np.where(A.lo > 0, new, np.nan)", "np.where(A.hi > 0, new, np.nan)"), ("ok[t] |= new > 0", "ok[t] |= ~(new <= 0)"),
    ("if None in counts or", "if"), ("!= 2**(2*J) or", "!= -1 and"), ("== {(2**j+a, 2**l+b)", "<= {(2**j+a, 2**l+b)"),
    (" or not complete(tasks, 6, 5)", ""), (" or not complete(tasks, 3, 4)", ""), (".hi.max(axis=1))).hi)", ".hi.min(axis=1))).hi)"), ("(sq(e.P)*exact(", "(sq(exact(e.P.lo))*exact("),
    ("(10*exact(duB)).hi < 1)", "(10*exact(duB)).hi < 1.01)"), ("< on(MASS, hD).GL.lo", "< on(MASS, hD).GL.hi"), ("for v in h) >= 2**J or", "for v in h) >= 2**(J+1) or"), ("okF & okG, Y, middle", "okF, Y, middle"),
    ("okF, okG = F > 0, G > 0", "okF, okG = F >= 0, G >= 0"), ("beyond = n.lo > sq(T2).hi", "beyond = n.hi > sq(T2).hi"), ("inner = n.hi < sq(T1).lo", "inner = n.lo < sq(T1).lo"), ("(F.lo > 0) & (G.lo > 0) & (inner", "(F.lo > 0) & (inner"),
    (" & ((G-32*P*cost).lo > 0)", ""), (" & ((FW-cost).lo > 0)", ""), (" & ((GW-32*P*cost).lo > 0)", ""), ('raise ValueError("division by a number <= 0")', "pass"), ('raise ArithmeticError("SPLIT is too large")', "pass"),
    ('raise ValueError("SPLIT lies inside a part of p")', "pass"),
    ("np.tile([0, 1], len(left))", "np.tile([0, 0], len(left))"), ("np.where(side, 2*hD+j, hD)", "np.where(side, 2*hD, hD)"), ("hp, 2*hp+j)) for j in (0, 1)]", "hp, 2*hp+j)) for j in (0,)]"))


def mutant(args):
    source, old, new, n, seed = args
    if source.count(old) != 1:
        return None, "this text occurs %d times" % source.count(old)
    signal.signal(signal.SIGALRM, lambda *_: 1/0)        # a program with an error may subdivide for ever
    signal.alarm(300)
    resource.setrlimit(resource.RLIMIT_AS, (2**32, resource.getrlimit(resource.RLIMIT_AS)[1]))                 # 4 GB
    try:
        T, rng, count = load(source.replace(old, new), "mutant"), np.random.default_rng(seed), Count()
        for f in TESTS:
            f(T, n, rng, count)
            if any(w for _, w in count.values()):
                break
    except ZeroDivisionError:
        return 1, "the program does not finish"
    except Exception as error:
        return 1, "the program stopped: "+type(error).__name__
    return sum(w for _, w in count.values()), ", ".join(name for name, (_, w) in count.items() if w)


if __name__ == "__main__":
    args = sys.argv[1:]
    planted = args[:1] == ["mutate"]
    numbers = [int(v) for v in args[planted:]]
    n, seed, runs = (numbers+[300 if planted else 2000, 1, 1][len(numbers):])[:3]
    with open(os.path.join(HERE, "theorem4_numpy.py"), encoding="utf-8") as file:
        source = file.read()
    with Pool(min(14, len(os.sched_getaffinity(0)))) as pool:
        if planted:
            missed = 0
            for (old, new), (wrong, text) in zip(MUTATIONS, pool.imap(mutant, [(source, *q, n, seed) for q in MUTATIONS])):
                missed += not wrong
                print("%-6s %r -> %r: %s" % ("found" if wrong else "MISSED", old, new, "%d violations in %s" % (wrong, text) if wrong and "program" not in text else text), flush=True)
            print("planted errors: %d, missed: %d" % (len(MUTATIONS), missed))
            sys.exit(missed > 0)
        total = {}
        for count in pool.imap(test, [(source, n, s) for s in range(seed, seed+runs)]):
            for name, values in count.items():
                total[name] = [a+b for a, b in zip(total.get(name, (0, 0)), values)]
    for name, values in total.items():
        print("  %-28s %8d comparisons, %d violations" % (name, *values))
    print("all: %d comparisons, %d violations" % tuple(sum(v[i] for v in total.values()) for i in (0, 1)))
    sys.exit(any(v[1] for v in total.values()))
