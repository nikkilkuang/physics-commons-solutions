"""Theorem 4 of solution.md, proved with nothing but Python and numpy.

    python3 theorem4_numpy.py [number of processes]       expected last line: PROVED for all D in [0, 1] and p in [0, 1/4]

The mathematics is that of sections 5-8 and 12 of solution.md.  Formulas and names are those of ../arb/theorem4.py, but all
quantities are arrays, so that many boxes are treated at once.  Two things are done in another way (section 12 (iv) and (v)).  In
the outer region Y = sqrt(R) y is a variable of its own, restricted by (5.1), and the functions are also bounded with the help of
enclosures of their partial derivatives (mean value form).  The orbit B is enclosed on all parts of [0, pi/2] at once and not step
by step.

Intervals (class I).  numpy computes +, -, *, / and sqrt in IEEE double precision, each with one rounding to the nearest number.
The function out moves both ends of every result outwards by more than this rounding error.  Sine, cosine and cube root are built
from these operations.  Undefined results become nan, and a comparison with nan is False; a box is accepted only if a comparison is
True.  Numbers such as 0.5, 1.5 or 64 in the formulas are exact.  Of the other decimal fractions only 0.8 in neck_table matters (see
there); nothing depends on the exact values of the rest (0.7, 0.05, ...).

Boxes.  A variable that runs through an interval [a, b] is given by an integer h >= 1: h = 2^j+i with 0 <= i < 2^j stands for the
i-th of the 2^j equal parts of [a, b]; its halves are 2h and 2h+1.  All end points are dyadic numbers with few digits, hence exact.
Functions of one variable are tabulated for all h < 2^(J+1); the entry h+2^(J+1) belongs to the midpoint of the part h.

Names:  m.c the mass c = 1-mu; m.D, m.g, m.RL, m.kappa, m.GL: D, g, R_L, kappa, Gamma_L of section 1.4; fa, fb, fe, fh1+i fh2: the
fraktur letters a, b, e, h (the tide); C, S: cos and sin of phi; co, si: of psi; cx, sx: of chi; u1, u2: u/k (in neck: u)."""

import math
import os
import sys
import time
from collections import namedtuple
from multiprocessing import Pool

import numpy as np

np.seterr(all="ignore")
EPS, TINY = 2.0**-52, 2.0**-1000


# ------------------------------------------------------------------------- interval arithmetic
class I:
    """an array of intervals [lo, hi]; an end that is nan means that nothing is known"""
    __slots__ = ("lo", "hi")
    __array_ufunc__ = None

    def __init__(self, lo, hi):
        self.lo, self.hi = lo, hi

    def __neg__(a):
        return I(-a.hi, -a.lo)

    def __add__(a, b):
        if type(b) is V:
            return NotImplemented
        return out(a.lo+b.lo, a.hi+b.hi) if type(b) is I else out(a.lo+b, a.hi+b)

    __radd__ = __add__

    def __sub__(a, b):
        return a+(-b)

    def __rsub__(a, b):
        return -a+b

    def __mul__(a, b):
        if type(b) is V:
            return NotImplemented
        if type(b) is not I:                            # an exact number
            return out(a.lo*b, a.hi*b) if b >= 0 else out(a.hi*b, a.lo*b)
        p, q, r, s = a.lo*b.lo, a.lo*b.hi, a.hi*b.lo, a.hi*b.hi
        return out(np.minimum(np.minimum(p, q), np.minimum(r, s)), np.maximum(np.maximum(p, q), np.maximum(r, s)))

    __rmul__ = __mul__

    def __truediv__(a, b):
        """a/b for b > 0; nan where b > 0 is not certain"""
        if type(b) is not I and not b > 0:
            raise ValueError("division by a number <= 0")
        low, high = (np.where(b.lo > 0, b.lo, np.nan), b.hi) if type(b) is I else (b, b)
        return out(np.minimum(a.lo/low, a.lo/high), np.maximum(a.hi/low, a.hi/high))

    def __rtruediv__(a, b):
        return exact(b)/a

    def __getitem__(a, i):
        return I(a.lo[i], a.hi[i])


def out(lo, hi):
    """lo and hi are rounded values of numbers x and y.  The rounding error of lo is at most half the distance to the next number,
    so at most |lo| 2^-53 or 2^-1075 (2^-1022 if the processor replaces very small results by 0).  |lo| 2^-52+2^-1000 is at least
    twice as much; so the new lo is below x although this subtraction is rounded as well.  In the same way the new hi is above y.
    (An infinite end becomes infinite or nan.)"""
    return I(lo-(np.abs(lo)*EPS+TINY), hi+(np.abs(hi)*EPS+TINY))


def exact(x):
    return I(x, x)


def meet(a, b):
    """intersection of two enclosures of the same number; an end that is nan is ignored"""
    return I(np.fmax(a.lo, b.lo), np.fmin(a.hi, b.hi))


def hull(a, b):
    return I(np.minimum(a.lo, b.lo), np.maximum(a.hi, b.hi))


def size(a):
    """the largest |x| for x in a"""
    return np.maximum(np.abs(a.lo), np.abs(a.hi))


class V:
    """an enclosure v of a function on a box, and enclosures d[i] of its partial derivatives there (None: it does not depend on the
    i-th variable)"""
    __slots__ = ("v", "d")

    def __init__(self, v, d):
        self.v, self.d = v, d

    def __neg__(a):
        return V(-a.v, [x and -x for x in a.d])

    def __add__(a, b):
        if type(b) is not V:
            return V(a.v+b, a.d)
        return V(a.v+b.v, [x+y if x and y else x or y for x, y in zip(a.d, b.d)])

    __radd__ = __add__

    def __sub__(a, b):
        return a+(-b)

    def __rsub__(a, b):
        return -a+b

    def __mul__(a, b):
        if type(b) is not V:
            return V(a.v*b, [x and x*b for x in a.d])
        return V(a.v*b.v, [x*b.v+a.v*y if x and y else x*b.v if x else y and a.v*y for x, y in zip(a.d, b.d)])

    __rmul__ = __mul__

    def __truediv__(a, b):
        if type(b) is not V:
            return V(a.v/b, [x and x/b for x in a.d])
        q = a.v/b.v
        return V(q, [(x-q*y)/b.v if x and y else x/b.v if x else y and -(q*y)/b.v for x, y in zip(a.d, b.d)])

    def __rtruediv__(a, b):
        q = b/a.v
        return V(q, [x and -(q*x)/a.v for x in a.d])

    def __getitem__(a, i):
        return V(a.v[i], [x and x[i] for x in a.d])


def val(a):
    return a.v if type(a) is V else a


def sq(a):
    if type(a) is V:
        return V(sq(a.v), [x and 2*(a.v*x) for x in a.d])
    x, y = np.abs(a.lo), np.abs(a.hi)
    low, high = np.where((a.lo <= 0) & (a.hi >= 0), 0., np.minimum(x, y)), np.maximum(x, y)
    return out(low*low, high*high)


def root(a):
    """square root of a number that is known to be >= 0"""
    if type(a) is V:
        r = root(a.v)
        return V(r, [x and x/(2*r) for x in a.d])
    return out(np.sqrt(np.maximum(a.lo, 0.)), np.sqrt(np.maximum(a.hi, 0.)))


def cube_root(a):
    """cube root of a positive number: an approximation, moved outwards and verified by cubing"""
    if type(a) is V:
        r = cube_root(a.v)
        return V(r, [x and x/(3*sq(r)) for x in a.d])
    low, high = np.cbrt(a.lo)*(1-2.**-45), np.cbrt(a.hi)*(1+2.**-45)
    good = (low > 0) & ((exact(low)*exact(low)*exact(low)).hi <= a.lo) & ((exact(high)*exact(high)*exact(high)).lo >= a.hi)
    return I(np.where(good, low, np.nan), np.where(good, high, np.nan))


def cut(a, bound):
    """enclosure of a number that lies in a and is known to satisfy |number| <= bound"""
    b, v = val(bound).hi, val(a)
    v = I(np.fmax(v.lo, -b), np.fmin(v.hi, b))
    return V(v, a.d) if type(a) is V else v


def at_least(a, low):
    """enclosure of a number that lies in a and is known to be >= low"""
    v = val(a)
    v = I(np.fmax(v.lo, low), v.hi)
    return V(v, a.d) if type(a) is V else v


PI = I(math.pi, np.nextafter(math.pi, 4.))              # math.pi is the double below pi
UNIT = I(-1., 1.)
T1, T2, CUT = exact(3.)/10, exact(6.)/10, exact(15149.)/10000                      # section 4: t_1, t_2, the bound for |sigma'|


# ------------------------------------------------------------------------- sine and cosine
def series(z):
    """cos(y) and sin(y)/y for z = y^2, 0 <= z <= 2: 1-z/(1*2)(1-z/(3*4)(...)) and 1-z/(2*3)(1-z/(4*5)(...)).  The terms alternate and
    decrease, so every bracket lies in [0, 1]; this is used for the last one."""
    c = s = I(0., 1.)
    for n in range(20, 0, -2):
        c, s = 1-z*c/(n*(n-1)), 1-z*s/(n*(n+1))
    return c, s


def cos_sin(y):
    """cos(y) and sin(y) for intervals y in [-4, 4]: at the midpoint q by halving the angle twice; for |y-q| <= h they differ from
    these values by at most h"""
    q = (y.lo+y.hi)/2
    h = np.maximum((y.hi-exact(q)).hi, (exact(q)-y.lo).hi)
    e = exact(q)/4
    c, s = series(sq(e))
    s = e*s
    for i in range(2):
        c, s = sq(c)-sq(s), 2*c*s
    return c+I(-h, h), s+I(-h, h)


def cos_pi(x):
    """cos(pi x) for exact numbers |x| <= 2"""
    x = np.abs(x)
    x = np.minimum(x, 2-x)                              # 0 <= x <= 1, with the same cosine
    y = np.minimum(x, 1-x)                              # cos(pi x) = -cos(pi y) if x > 1/2
    t = np.minimum(y, 0.5-y)                            # cos(pi y) = sin(pi t) if y > 1/4; 0 <= t <= 1/4
    angle = PI*exact(t)
    c, s = series(sq(angle))
    s = angle*s
    c = I(np.where(y <= 0.25, c.lo, s.lo), np.where(y <= 0.25, c.hi, s.hi))
    return I(np.where(x > 0.5, -c.hi, c.lo), np.where(x > 0.5, -c.lo, c.hi))


def cosine(a, b):
    """cos(pi x) for a <= x <= b with exact numbers |a|, |b| <= 2; it is 1 at even and -1 at odd numbers x"""
    c = hull(cos_pi(a), cos_pi(b))
    return I(np.where(2*np.ceil((a-1)/2)+1 <= b, -1., c.lo), np.where(2*np.ceil(a/2) <= b, 1., c.hi))


def sine(a, b):
    return cosine(a-0.5, b-0.5)


# ------------------------------------------------------------------------- tables for the functions of one variable
J = 14                                                  # no part of D, p, z, phi or psi is halved more than J times
MID = 2**(J+1)
LEFT = np.full(2*MID, np.nan)                           # the part h of [0, 1] is [LEFT[h], RIGHT[h]]
RIGHT = LEFT.copy()
for j in range(J+1):
    LEFT[2**j:2**(j+1)], RIGHT[2**j:2**(j+1)] = np.arange(2**j)/2**j, np.arange(1, 2**j+1)/2**j
LEFT[MID:] = RIGHT[MID:] = (LEFT[:MID]+RIGHT[:MID])/2

Mass = namedtuple("Mass", "D g c RL kappa GL")
Energy = namedtuple("Energy", "p P delta")
Angle = namedtuple("Angle", "cos sin")
Length = namedtuple("Length", "z")
VARIABLES = range(6)                                    # D, p, z, phi, psi as functions of a number in [0, 1]; and Y


def variable(i, factor):
    return V(I(factor*LEFT, factor*RIGHT), [exact(np.full(2*MID, factor)) if i == j else None for j in VARIABLES])


def angle(i, n):
    """cos(n pi t) and sin(n pi t), n = 1, 2"""
    c, s, w = cosine(n*LEFT, n*RIGHT), sine(n*LEFT, n*RIGHT), n*PI
    return Angle(V(c, [-(w*s) if i == j else None for j in VARIABLES]), V(s, [w*c if i == j else None for j in VARIABLES]))


def masses(D):
    """(1.5)"""
    N = sq(1-D)+D*D*D*(2-D)
    g = (3-D*(3-D))/N
    RL = cube_root(N/(1+D+D*D))
    return Mass(D, g, D*D*D*g, RL, (1-D)/RL, 2*(1/RL+sq(RL)*(0.5+sq(D)*g)))


def energies(p):
    """p, P = p^3, delta = 24 P^2"""
    P = p*p*p
    return Energy(p, P, 24*sq(P))


MASS, ENERGY, LENGTH = masses(variable(0, 1.)), energies(variable(1, .25)), Length(variable(2, 1.))
HALF, FULL = angle(3, 1), angle(4, 2)                   # angles from 0 to pi, and from 0 to 2 pi
LOW = exact(LEFT/4)                                     # the largest value of Gamma = 1/(4p^2)-4p, at the left end of the part of p
GMAX = np.where(LEFT > 0, (1/(4*sq(LOW))-4*LOW).hi, np.inf)


def at(table, h, midpoint=False):
    """the functions of a table on the parts h, with derivatives; or their values at the midpoints, without derivatives"""
    return type(table)(*(f.v[h+MID] if midpoint else f[h] for f in table))


def on(table, h):
    """the functions of a table on the parts h, without derivatives"""
    return type(table)(*(f.v[h] for f in table))


def level_of(h):
    """j for h = 2^j+i"""
    return np.frexp(h)[1]-1


# ------------------------------------------------------------------------- section 5: the tide
def tide_a(m, r, C, inside=True):
    """Delta, its root, and fa by (5.9); also a bound for |fb| and |fe|.  Used are Delta >= (1-r)^2 and the bounds (1.2) for r < 1; if
    inside is True, then R <= R_L, hence r <= d_1 = 1-D, and the bounds are those of (1.6)."""
    if inside:
        low, bound_a, bound = m.D, m.g*sq(m.D), 2*m.g*m.D
    else:
        low = 1-r
        bound_a, bound = m.c/low, m.c*(2-r)/sq(low)
    Delta = at_least(sq(1-r)+2*r*(1+C), sq(val(low)).lo)
    rt, j = root(Delta), 1-r*C
    return Delta, rt, cut(-m.c*(sq(C)*(3-2*r*C)-sq(j))/(rt*(1+j*rt)), bound_a), bound


def tide(m, r, C, S, inside=True, second=True):
    """fa, fb, fe, and also Q2, E2 if they are needed, by (5.9)"""
    Delta, rt, fa, bound = tide_a(m, r, C, inside)
    w = 1/(Delta*rt)                                    # Delta^(-3/2)
    Pi = (2*C+r)*(Delta+rt+1)*w/(rt+1)
    CPi, SPi = C*Pi, S*Pi
    fb, fe = cut(-m.c*(CPi-w), bound), cut(m.c*SPi, bound)
    if not second:
        return fa, fb, fe
    return fa, fb, fe, m.c*(CPi+w*(1-3*sq(S)/Delta)), m.c*(SPi+3*S*(C+r)*w/Delta)


# ------------------------------------------------------------------------- section 6: the outer region, (O)
ND, NF, NZ = 8, 6, 32                                   # the table for Lemma 5 has 2^ND parts for D, 2^NF for phi, NZ for R/R_L


def neck_table():
    """Lemma 5: entry [h, h', l] is a positive lower bound of g_phi = 1/R+2R^2+R^2 Q2 for D in the part h of [0, 1], phi/pi in the
    part h' of [0, 1] and all z = R/R_L in [l/NZ, 1], or 0 (none found)"""
    i, j, l = (v.ravel() for v in np.meshgrid(2**ND+np.arange(2**ND), 2**NF+np.arange(2**NF), np.arange(NZ), indexing="ij"))
    m, (C, S), z = on(MASS, i), on(HALF, j), I(l/NZ, (l+1)/NZ)
    R, r = z*m.RL, z*(1-m.D)
    v = (1/R+sq(R)*(2+tide(m, r, C, S)[3])).lo
    Delta, rt, _, _ = tide_a(m, r, C)                   # after (5.10): Q2 >= C(c-w)/r-0.35g for r >= 0.8, 0 <= w = c Delta^(-3/2) <= g
    w = meet(m.c/(Delta*rt), I(0., m.g.hi))
    # (the double 0.8 is greater than 4/5)
    v2 = np.where(r.lo > 0.8, (1/R+sq(R)*(2+C*(m.c-w)/r-7*m.g/20)).lo, np.nan)
    v = np.nan_to_num(np.fmax(v, v2), nan=0., neginf=0., posinf=0.).reshape(2**ND, 2**NF, NZ)
    table = np.zeros((2**(ND+1), 2**(NF+1), NZ))
    v = np.minimum.accumulate(v[:, :, ::-1], axis=2)[:, :, ::-1]                    # minimum over the parts from l on
    table[2**ND:, 2**NF:] = np.maximum(v, 0.)
    for h in range(2**NF-1, 0, -1):                     # longer intervals: the minimum over their halves
        table[:, h] = np.minimum(table[:, 2*h], table[:, 2*h+1])
    for h in range(2**ND-1, 0, -1):
        table[h] = np.minimum(table[2*h], table[2*h+1])
    return table


def neck_bound(hD, hf, l):
    """entry of the table for parts hD, hf of any size: for smaller parts that of the part of the table in which they lie"""
    return NECK[hD >> np.maximum(level_of(hD)-ND, 0), hf >> np.maximum(level_of(hf)-NF, 0), l]


NECK = neck_table()
Outer = namedtuple("Outer", "x R Y2 fh1 fh2 X x5 Umin tmax F0 F1 F2 G0 G1 G2")
SPLIT = 15/64                                           # the value of p between the two cases in outer_box
if not (16*SPLIT**2*on(MASS, 64+np.arange(64)).kappa).hi.max() < 1:                # 16 SPLIT^2 kappa < 1 for all D
    raise ArithmeticError("SPLIT is too large")


def outer_box(m, e, z, f, large):
    """The quantities in (5.1)-(5.3) that do not depend on psi and Y, as functions of D, p, a number z in [0, 1], and phi.
    large is False: p <= SPLIT, and x = 4z (x <= 4 by Lemma 1(c)); then r = kappa x^2 p^2 <= 16 SPLIT^2 kappa < 1.
    large is True: p >= SPLIT, and R = z^2 R_L, x = k sqrt(R); then R <= R_L and r = z^2 d_1.
    So the bounds used in tide hold at all points of the box, also at those that do not belong to L.  (The mean value form needs this,
    because it uses the midpoint and the segments from there.)
    (5.2) is F0 + F1 Y sin(psi) + F2 tau and (5.3) is G0 + G1 Y sin(psi) + G2 tau with tau = x^5 Im(fh conj U)/|U|^2; the collision
    points Z = 0 are the points x = 0, where the two functions are 1/2-3P/4 and 1-16P."""
    (p, P, delta), (C, S) = e, f
    if large:
        x, R, r = z*root(m.RL)/p, sq(z)*m.RL, sq(z)*(1-m.D)
    else:
        x = 4*z
        R = sq(x)*sq(p)
        r = m.kappa*R
    x2 = sq(x)
    x4 = sq(x2)
    x5, x6 = x4*x, x4*x2
    fa, fb, fe = tide(m, r, C, S, large, False)
    Y2 = 8-x2*(1-16*P)+4*x6*sq(P)*(1-2*fa)              # (5.1)
    ell, n, d = 1/(1+2*x2*P), 1-(fb+2*fa)/2, 1-delta
    fh1 = fb+ell*fa
    return Outer(x, R, Y2, fh1, fe, x*(1+2*x2*P), x5, x2*sq(T1), val(x4)*(exact(size(val(fh1)))+exact(size(val(fe))))/T1,
                 0.5+P*(2*x2-d*x6*(1-fb)/32+x6*P*n)-0.75*P, x*(ell/16-d*x2/64+x2*P/2), P/4,
                 1-16*P-64*sq(P)*x2-32*x6*(P*P*P)*n, -2*x*P*(ell+8*x2*P), -8*sq(P))


def direct(b, a, Y, region):
    """F_W/(8p^2) and (4/k)G_W by (5.2), (5.3).  If region is True, this is an enclosure for the points with |u| >= t_1 k only, where
    |U| >= t_1 x and therefore |tau| <= x^4(|fh1|+|fh2|)/t_1 = tmax."""
    Ys = Y*a.sin
    U1, U2 = Y*a.cos, Ys+b.X
    UU, W = sq(U1)+sq(U2), b.x5*(b.fh2*U1-b.fh1*U2)
    tau = cut(W/at_least(UU, b.Umin.lo), b.tmax) if region else W/UU
    return b.F0+b.F1*Ys+b.F2*tau, b.G0+b.G1*Ys+b.G2*tau


def neck(R, fe, e, x, a, Y, theta):
    """The neck criterion, (12.1).  With v_1 = y co, v_2 = y si, n = |u|^2, u_2 = kbar+y si and
    rest = 2c h_phi co + Ry(1+si^2) - si((k-6R)kbar-y^2)/4, (6.1) and (6.2) say (q is the function of section 6)
        n F_W/y = (q/y) A  - si(omega/2-2 beta)R^2 n + beta R y n/2 + rest,     A  = (omega-2 beta)R n - 2u_2,
        n G_W/y = (q/y) A' - 2 beta si R^2 n         - beta R y n/2 - rest,     A' = 2u_2 + 2 beta R n.
    The results are the right sides with theta in place of q/y, and A, A'.  If A > 0 and A' > 0, they are lower bounds, because
    q/y > theta (Lemma 5); for y = 0: n F_W = qA > 0 and n G_W = qA' > 0."""
    k, beta, (co, si) = 1/e.p, 2*sq(e.p), a
    omega, kbar, y = k*(1-e.delta)/4, k+2*R, Y/(x*e.p)
    u2 = kbar+y*si
    n, h, w = sq(y*co)+sq(u2), beta*R*y/2, (omega-2*beta)*R
    rest = 2*sq(R)*fe*co+R*y*(1+sq(si))-si*((k-6*R)*kbar-sq(y))/4
    return (n*(w*theta-si*(omega/2-2*beta)*sq(R)+h)-2*u2*theta+rest, n*(2*beta*R*(theta-si*R)-h)+2*u2*theta-rest,
            val(w*n-2*u2), 2*val(u2+beta*R*n))


def mean_value(plain, f, middle, half):
    """Lower bound of a function on the box: from the enclosure plain of its values, or from f = middle + sum of f_i(x)(v_i-mid_i) with
    |v_i-mid_i| <= half_i, where middle is the value at the midpoint and f_i(x) lies in f.d[i].  Also the sizes of the terms of this
    sum (they decide which side is halved)."""
    terms = [exact(size(x))*exact(w) if x else None for x, w in zip(f.d, half)]
    for t in terms:
        middle = middle-I(0., t.hi) if t else middle
    return np.fmax(plain.lo, middle.lo), np.array([t.hi if t else np.zeros(len(half[0])) for t in terms])


def examine(h, Y, large, record=None):
    """h: parts of D, p, z (see outer_box), phi/pi and psi/(2 pi); Y: intervals.  The result: which boxes are finished, either because
    they contain no point of L with |u| >= t_1 k and Y from the given interval or because F_W > 0 and G_W > 0 is proved at all these
    points; the intervals for Y, restricted by (5.1), and their middles; the terms by which the side to be halved is chosen"""
    tables = MASS, ENERGY, LENGTH, HALF, FULL
    (m, e, z, f, a), (m0, e0, z0, f0, a0) = ([at(table, v, midpoint) for table, v in zip(tables, h)] for midpoint in (False, True))
    b, b0 = outer_box(m, e, z.z, f, large), outer_box(m0, e0, z0.z, f0, large)
    half = [(RIGHT[v]-LEFT[v])/2 for v in h]
    Y2 = b0.Y2
    for d, w in zip(b.Y2.d, half):
        Y2 = Y2+d*I(-w, w) if d else Y2
    Y2 = meet(Y2, b.Y2.v)                               # two enclosures of Y^2
    Y = meet(root(Y2), Y)
    Y = I(np.maximum(Y.lo, 0.), Y.hi)
    # no point of L with |u| >= t_1 k (rule 1 of section 6): Gamma <= Gamma_L, R > R_L, (5.1) is impossible, or |U| < t_1 x
    empty = (GMAX[h[1]] < m.GL.v.lo) | (b.R.v.lo > m.RL.v.hi) | (Y2.hi < 0) | (Y.lo > Y.hi)
    empty |= (sq(Y*a.cos.v)+sq(Y*a.sin.v+b.X.v)).hi < b.Umin.v.lo
    # (5.2) and (5.3)
    middle = (Y.lo+Y.hi)/2
    half.append(np.maximum((Y.hi-exact(middle)).hi, (exact(middle)-Y.lo).hi))
    Y6, Y0 = V(Y, [None]*5+[exact(np.ones(len(middle)))]), exact(middle)
    plain = direct(Outer(*map(val, b)), Angle(*map(val, a)), Y, True)
    (F, termsF), (G, termsG) = (mean_value(*v, half) for v in zip(plain, direct(b, a, Y6, False), direct(b0, a0, Y0, False)))
    okF, okG = F > 0, G > 0
    if record is not None:                              # (used by the test)
        record.update(Y2=Y2, empty=empty, F=F, G=G, plain=plain)
    # the neck criterion, where it can be used and is needed
    l = (np.clip(np.nan_to_num((b.R.v/m.RL.v).lo), 0., 1-1/NZ)*NZ).astype(int)
    low = np.where(e.p.v.lo >= 0.05, neck_bound(h[0], h[3], l), 0.)
    t = np.flatnonzero((low > 0) & ~empty & (~(okF & okG) | (record is not None)))
    if record is not None:
        record["l"] = l
    if len(t):
        pick = lambda q: type(q)(*(v[t] for v in q))
        theta, half_t = root(exact(low[t]))/2, [v[t] for v in half]
        F1, G1, A, A1 = neck(b.R[t], b.fh2[t], pick(e), b.x[t], pick(a), Y6[t], theta)
        F2, G2, A2, A3 = neck(b0.R[t], b0.fh2[t], pick(e0), b0.x[t], pick(a0), Y0[t], theta)
        # (for the choice of the side only) what a finer part of the table would give
        fine = [np.where(level_of(v) < n, (LEFT[v+MID]*2**n).astype(int)+2**n, v) for v, n in ((h[0][t], ND), (h[3][t], NF))]
        gain = np.sqrt(neck_bound(*fine, l[t]))/2-theta.lo
        sideD = ND-level_of(h[0][t]) >= np.maximum(NF-level_of(h[3][t]), 0)
        for name, ok, bound, terms, f1, f2, A, A2 in (("neck F", okF, F, termsF, F1, F2, A, A2),
                                                      ("neck G", okG, G, termsG, G1, G2, A1, A3)):
            new, terms2 = mean_value(f1.v, f1, f2, half_t)
            new = np.where(A.lo > 0, new, np.nan)
            ok[t] |= new > 0
            if record is not None:
                record[name] = t, new
            terms2[0] += np.where(sideD, gain*np.abs(A2.hi), 0.)
            terms2[3] += np.where(sideD, 0., gain*np.abs(A2.hi))
            better = (new > -np.inf) & ~(bound[t]/terms[:, t].max(axis=0) > new/terms2.max(axis=0))
            terms[:, t] = np.where(better, terms2, terms[:, t])
    # the side with the largest term in the mean value form is halved, or the longest side if there is none
    terms = np.where(okF, termsG, termsF)
    terms = np.where(np.isfinite(terms).all(axis=0), terms, np.array(half)*np.array([[1.], [1.], [1.], [1.], [1.], [1/6]]))
    return empty | okF & okG, Y, middle, terms


def outer(hD, hp, batch=2**12):
    """Proves (O) for D, p in the parts hD[i], hp[i] (i = 0, 1, ...), with 0 <= z <= 1, 0 <= phi <= pi (symmetry), 0 <= psi <= 2 pi and
    every Y >= 0 that satisfies (5.1).  A box consists of parts of D, p, z, phi/pi, psi/(2 pi), an interval for Y and the number of
    divisions that led to it.  The result is the number of boxes examined (including those that were halved), or None if a side becomes
    too short or if 300 divisions do not suffice (this limits also the divisions of the interval for Y)."""
    one, large = np.ones(len(hD), int), bool((LEFT[hp]/4 >= SPLIT).all())
    if not large and not (RIGHT[hp]/4 <= SPLIT).all():
        raise ValueError("SPLIT lies inside a part of p")
    stack, count, finished = [(hD, hp, one, one, one, 0.*one, np.inf*one, 0*one)], 0, [0]*400
    while stack:
        box = stack.pop()
        while stack and len(box[0])+len(stack[-1][0]) <= batch:
            box = [np.concatenate(v) for v in zip(box, stack.pop())]
        count += len(box[0])
        h, depth = box[:5], box[7]
        done, Y, middle, terms = examine(h, I(*box[5:7]), large)
        for d, n in enumerate(np.bincount(depth[done])):
            finished[d] += int(n)
        t = np.flatnonzero(~done)
        if not len(t):
            continue
        if max(v[t].max() for v in h) >= 2**J or depth[t].max() >= 300:
            return None
        h, Y, middle, depth, side = [v[t] for v in h], Y[t], middle[t], depth[t]+1, np.argmax(terms[:, t], axis=0)
        for j in (0, 1):                                # the two halves
            stack.append((*(np.where(side == i, 2*v+j, v) for i, v in enumerate(h)),
                          np.where((side == 5) & (j == 1), middle, Y.lo), np.where((side == 5) & (j == 0), middle, Y.hi), depth))
    if sum(n*2**(400-d) for d, n in enumerate(finished)) != len(hD)*2**400:        # a box was lost (an error in the program)
        raise ArithmeticError("the finished boxes do not fill the domain")
    return count


# ------------------------------------------------------------------------- section 7: the orbit B, (E) and (T)
def level(m, e, C, u2, n):
    """rho and ell at the point of L with Im(u/k) = u2, |u/k|^2 = n: iteration of (5.4) from 0 <= rho <= 16 (Lemma 1(c)).
    For Gamma > Gamma_L (only these parameters of a box matter) the point exists and is unique if Im(u/k) < 1 (Lemma 1(b)); where
    Im(u/k) < 1 is not certain the result is nan."""
    bad = ~(u2.hi < 1)
    rho = I(np.where(bad, np.nan, 0.), np.where(bad, np.nan, 16.))
    for i in range(4):
        ell = 1/(1+2*rho*e.P)
        fa = tide_a(m, m.kappa*sq(e.p)*rho, C)[2]
        new = meet(4/(1-u2+ell*n/2+4*sq(e.P)*sq(rho)*ell*fa), rho)
        rho = I(np.where(bad, np.nan, new.lo), np.where(bad, np.nan, new.hi))
    return rho, 1/(1+2*rho*e.P)


def tide_rest(c, r, C, S, M=8):
    """fa, fb, fe without their values at r = 0.  By section 1.2, fa = -c sum (-r)^(n-2) P_n, fb = -c sum n (-r)^(n-2) P_n and
    fe = c S sum (-r)^(n-2) P_n' with the Legendre polynomials P_n(C), n = 2, 3, ...; here the sums run over n = 3, ..., M, and
    the terms with n > M are estimated by |P_n| <= 1, |S P_n'| <= n."""
    P0, P1, dP0, dP1 = C, (3*sq(C)-1)/2, exact(1.), 3*C  # P_(n-1), P_n and their derivatives for n = 2
    a, b, e, power, rest = exact(0.), exact(0.), exact(0.), exact(1.), 1/(1-r)
    for n in range(2, M):
        P0, P1, dP0, dP1 = P1, ((2*n+1)*C*P1-n*P0)/(n+1), dP1, dP0+(2*n+1)*P1
        power, rest = -r*power, rest*r
        a, b, e = a+power*P1, b+(n+1)*power*P1, e+power*dP1
    rest = rest*r                                       # r^(M-1)/(1-r), the sum of r^(n-2) over n > M
    rest2 = rest*(M+1-M*r)/(1-r)                        # the sum of n r^(n-2) over n > M
    return -c*(a+rest*UNIT), -c*(b+rest2*UNIT), c*(S*e+rest2*UNIT)


def field(m, e, nu, C, S, b1, b2):
    """For b = b1+i b2: real and imaginary part (12.3) of G-g0 with G from (7.1) and g0 = -64 nu ((2+l0) a0 + i e0), where
    l0 = 1/(1+8P) = nu/2 and a0, 2 a0, e0 are the values of fa, fb, fe at r = 0 (g0 is G for rho = 4, r = 0, b = 0);
    then rho ell |b|^2/8 + rho^3 ell fa and rho1 = (rho-4)/P for (7.3)."""
    c, P, l0, bb = m.c, e.P, nu/2, sq(b1)+sq(b2)
    rho, ell = level(m, e, C, P*b2, sq(P)*bb)
    da, db, de = tide_rest(c, m.kappa*sq(e.p)*rho, C, S)
    a0, e0, r2 = -c*(3*sq(C)-1)/2, 3*c*S*C, sq(rho)
    w = ell*P*bb/2+4*P*r2*ell*(a0+da)
    rho1 = 4*(b2-w)/(1-P*b2+P*w)                        # the formula after (7.1)
    d = 1/(1+2*rho*P-P*b2)                              # the denominator of (7.1) is 1/(4d)
    f0, v = 8*r2*d, nu*(2*P*rho1-b2)                    # the tide term of (7.1) is -f0 fh
    f1 = P*d*(8*rho1*(8+P*rho1)-64*nu*(2*P*rho1-b2))    # f0-64 nu
    G1 = d*(b2*v-sq(b1)+sq(b2)+2*rho*P*ell*bb)-f0*(db+ell*da)-a0*(f0*(ell-l0)+(2+l0)*f1)
    G2 = -d*b1*(v+2*b2)-f0*de-e0*f1
    return G1, G2, rho*ell*(bb/8+r2*(a0+da)), rho1


CELLS, PARTS = 256, 32                                  # parts of [0, pi/2] for the verification and for the result


def integral(E):
    """For functions f with f(s) in E[:, j] on the j-th of CELLS parts of length 1: enclosures of the integral from 0 to s on
    every part, and of the integral over all parts"""
    total, parts = exact(np.zeros(len(E.lo))), []
    for j in range(CELLS):
        parts.append(total+I(np.minimum(E.lo[:, j], 0.), np.maximum(E.hi[:, j], 0.)))
        total = total+E[:, j]
    return I(np.stack([v.lo for v in parts], axis=1), np.stack([v.hi for v in parts], axis=1)), I(total.lo[:, None], total.hi[:, None])


class Equation:
    """The equation of section 7 with b = b0 + e^{i nu s}(i alpha + P I), I(0) = 0, as in section 12(ii): b0 is the periodic solution of
    b0' = i nu b0 + P g0,
        b0 = (Ap+Am) sin 4s + i(A0 - (Ap-Am) cos 4s),     I' = e^{-i nu s}(G-g0).
    b0(0) and b0(pi/2) are imaginary; therefore the closing condition is f(alpha) = 0 with f from (7.2), f(alpha) = slope alpha + g.
    m, e: arrays with one row for each box of (D, p)."""

    def __init__(self, m, e):
        j = np.arange(CELLS)
        left, right = j/CELLS, (j+1)/CELLS              # s is pi/2 times a number in [left, right]
        self.m, self.e, P, c, self.h = m, e, e.P, m.c, PI/2/CELLS
        self.nu = nu = 2/(1+8*P)
        l0, eta = nu/2, 4*PI*P*nu
        A0, Ap, Am = 16*c*P*(2+l0), 24*nu*c*P*(4+l0)/(4-nu), 24*nu*c*P*l0/(4+nu)
        C4, S4 = cosine(2*left, 2*right), sine(2*left, 2*right)                     # angle 4s
        self.C, self.S = cosine(left, right), sine(left, right)                     # angle 2s = -phi
        self.cn, self.sn = cos_sin(nu*(PI/2)*I(left, right))                        # angle nu s
        self.ce, self.se = cos_sin(eta)
        self.slope = 4*PI*nu*series(sq(eta))[1]                                     # (sin eta)/P
        self.b0, self.db0 = ((Ap+Am)*S4, A0-(Ap-Am)*C4), (4*(Ap+Am)*C4, 4*(Ap-Am)*S4)

    def image(self, E1, E2, alpha):
        """If I' lies in E1+iE2 (one interval for each of the CELLS parts of [0, pi/2]) and alpha in the given interval: enclosures
        F1+iF2 of e^{-i nu s}(G-g0), g, and a function that gives the integrand of (7.3) and Re b, Im b, Re b', Im b'"""
        P, nu, cn, sn = self.e.P, self.nu, self.cn, self.sn
        (I1, end1), (I2, end2) = integral(self.h*E1), integral(self.h*E2)
        x, y = P*I1, alpha+P*I2
        x1, x2 = cn*x-sn*y, sn*x+cn*y                   # b-b0
        b1, b2 = self.b0[0]+x1, self.b0[1]+x2
        G1, G2, t, rho1 = field(self.m, self.e, nu, self.C, -self.S, b1, b2)

        def result():
            d1, d2 = self.db0[0]+P*G1-nu*x2, self.db0[1]+P*G2+nu*x1                 # b' = b0' + i nu(b-b0) + P(G-g0)
            return t+rho1*d1/8, b1, b2, d1, d2
        return cn*G1+sn*G2, cn*G2-sn*G1, end1*self.ce+end2*self.se, result


def orbit(m, e):
    """Section 7.  First a guess: alpha and I' from some steps of iteration.  Then, for alpha = alpha_-, for alpha = alpha_+ and for
    all alpha between them (three rows for every box), a set E of functions I' is looked for that contains its image: if I' lies in E,
    then e^{-i nu s}(G-g0) lies in E.  So the iteration of Picard, started with such an I, never leaves this set; it converges to the
    solution with the number alpha, which exists therefore on [0, pi/2] and satisfies I' in E.  Verified is also f(alpha_-) < 0 and
    f(alpha_+) > 0.  So for all parameters of the box with Gamma > Gamma_L f has a zero between alpha_- and alpha_+; the solution with this
    alpha has period pi and is u_B.  The result: is this verified (for each box); the mean < > in the last form of (7.3); enclosures of
    Re b, Im b, Re b', Im b' on the PARTS parts of [0, pi/2], valid for all these alpha.
    (The interval for alpha is narrow, because a long one would make these enclosures longer.  Therefore the signs of f may remain open
    for a small box although they are found for a larger one that contains it; then the smaller box is simply not accepted.)"""
    n, equation = len(e.P.lo), Equation(m, e)
    E1, E2, alpha = exact(np.zeros((n, CELLS))), exact(np.zeros((n, CELLS))), exact(np.zeros((n, 1)))
    for i in range(6):
        E1, E2, g, _ = equation.image(E1, E2, alpha)
        new = -g/equation.slope
        alpha = exact((new.lo+new.hi)/2)
    w = 0.7*(new.hi-new.lo)+0.004
    low, high = alpha.lo-w, alpha.lo+w
    three = lambda v: I(np.concatenate([v.lo]*3), np.concatenate([v.hi]*3))
    wider = lambda v: I(v.lo-0.05*(v.hi-v.lo)-0.05, v.hi+0.05*(v.hi-v.lo)+0.05)
    equation = Equation(Mass(*map(three, m)), Energy(*map(three, e)))
    alpha, E1, E2 = I(np.concatenate([low, high, low]), np.concatenate([low, high, high])), wider(three(E1)), wider(three(E2))
    for i in range(10):
        F1, F2, g, result = equation.image(E1, E2, alpha)
        good = ((E1.lo <= F1.lo) & (F1.hi <= E1.hi) & (E2.lo <= F2.lo) & (F2.hi <= E2.hi)).all(axis=1, keepdims=True)
        if good.all():
            break
        E1, E2 = (I(np.where(good, old.lo, new.lo), np.where(good, old.hi, new.hi)) for old, new in ((E1, wider(F1)), (E2, wider(F2))))
    f = (equation.slope*alpha+g)[:, 0]
    good = good[:n, 0] & good[n:2*n, 0] & good[2*n:, 0] & (f.hi[:n] < 0) & (f.lo[n:2*n] > 0)
    t, *parts = (v[2*n:] for v in result())
    parts = [I(v.lo.reshape(n, PARTS, -1).min(axis=2), v.hi.reshape(n, PARTS, -1).max(axis=2)) for v in parts]
    return good, integral(t)[1][:, 0]/CELLS, parts


# ------------------------------------------------------------------------- section 8: inner region and annulus, (I) and (A)
def grid(nodes, N):
    """cells of t with the given end points (divided by N), and the intervals of t and t^2"""
    return [(a/N, b/N, I(a/N, b/N), I(a*a/N**2, b*b/N**2)) for a, b in zip(nodes, nodes[1:])]


# two grids for 0 <= t <= 3/4, a coarse and a fine one; |u| <= t_2 k = 0.6k and |u_B| < 0.03k imply t <= 0.63
GRIDS = (grid([0, 2, 4, 6, *range(8, 19), 20, 22, 24], 32),
         grid([*range(0, 18, 2), *range(17, 43), 44, 46, 48], 64))
Ray = namedtuple("Ray", "D g c RL kappa GL p P delta C S cx sx b1 b2 d1 d2")


def ray(q, cells, record=None):
    """Are (I) and (A) proved at all points u/k = u_B/k + t e^{i chi} with |u| <= t_2 k?  Every row of q belongs to one box of (D, p), a part of
    0 <= s <= pi/2 with enclosures of b_B = b1+i b2 and b_B' = d1+i d2, and an interval of chi; C+iS = e^{-2is}.
    The derivatives (5.8) are enclosed on one cell of t after the other; mean is their mean over [0, t0].  For t in [t0, t1] the
    difference quotient DQ is the mean over [0, t], so by (12.4) it is a convex combination of the mean over [0, t0] and of a number
    in the enclosure on [t0, t1]; hence it lies between the means over [0, t0] and [0, t1] (the latter formed with this number).
    The first cell contains t = 0, where the quotient is the derivative; this is the second half of (I)."""
    proved, rows, mean = np.zeros(len(q.p.lo), bool), np.arange(len(q.p.lo)), None
    for t0, t1, t, tt in cells:
        C, S, cx, sx, P, delta, x1, x2 = q.C, q.S, q.cx, q.sx, q.P, q.delta, q.P*q.b1, q.P*q.b2               # x1 + i x2 = u_B/k
        PP, along, xx = sq(P), x1*cx+x2*sx, sq(x1)+sq(x2)                           # along = Re(e^{-i chi} u_B/k), xx = |u_B/k|^2
        nu, n, u1, u2 = t+along, tt+2*t*along+xx, x1+t*cx, x2+t*sx                  # nu of (5.8), |u/k|^2, u/k
        rho, ell = level(q, q, C, u2, n)
        fa, fb, fe, Q2, E2 = tide(q, q.kappa*sq(q.p)*rho, C, S)
        r2, rl, ln = sq(rho), rho*ell, ell*n
        d = rho*(sx-ell*nu)/(1-u2+ell*ln/2+4*PP*r2*ell*(fa+fb-2*P*rl*fa))
        D = d, ell*ln*d+2*rl*nu, rho*d*(ell*fb-Q2-2*P*rl*ell*fa), rho*d*E2          # (5.8)
        if t0 == 0:
            DQ = mean = D
        else:
            new = [(t0*u+(t1-t0)*v)/t1 for u, v in zip(mean, D)]
            DQ, mean = [hull(u, v) for u, v in zip(mean, new)], new
        fh1, y, z = fb+ell*fa, PP*r2*rho*(2*fa+fb), PP*sq(r2)*ell*fa
        com = (0.5-r2*ln*((1-delta)/128-P/4)-0.75*P-1.5*PP*rho+(1-delta)*P*r2*rho*fb/32
               - y/2-(1-delta)*z/16+2*P*z)
        gcom = 1+2*rho*P-16*P-8*r2*PP*ln-64*PP*z+16*P*y
        dh, w = P*(DQ[3]*cx-DQ[2]*sx), (q.d2*cx-q.d1*sx)*(2*P*DQ[0]-sx)             # q.d2 cx - q.d1 sx = Im(e^{-i chi} b_B')
        F = com+q.b2/32+sx*DQ[1]/16+dh/4+w/32           # (5.5)
        G = gcom-P*q.b2-2*P*sx*DQ[1]-8*P*dh-P*w         # (5.6)
        # Cells that may contain points of the annulus: rule 3 of section 8.  Points with |u| < t_1 k in the cell are covered too,
        # because the cost is not negative.  |f| <= zeta/sqrt(1-zeta^2), and |u/k| sqrt(1-zeta^2) = sqrt(|u/k|^2-|u_B/k|^2).
        v = P*r2/(t+2*along+xx/t) if t0 > 0 else exact(np.nan)                      # P rho^2 t/|u/k|^2
        im = v*(fe*cx-fh1*sx+(fe*x1-fh1*x2)/t)          # P rho^2 Im(fh conj(u/k))/|u/k|^2
        re = v*(fh1*cx+fe*sx+(fh1*x1+fe*x2)/t)          # P rho^2 Re(fh conj(u/k))/|u/k|^2
        FW, GW, Re = com+rl*u2/16+im/4, gcom-2*P*rl*u2-8*P*im, u1*(rl*P/2-0.25)-2*P*re     # (5.7)
        bound = root(exact((sq(q.b1)+sq(q.b2)).hi))     # an upper bound for |b_B|, with which the cost is computed
        cost = CUT/8*exact(size(Re))*bound/root(at_least(n-PP*sq(bound), 0.))
        inner = n.hi < sq(T1).lo                        # |u| < t_1 k in the whole cell
        good = (F.lo > 0) & (G.lo > 0) & (inner | (((F-cost).lo > 0) & ((FW-cost).lo > 0) & ((G-32*P*cost).lo > 0) & ((GW-32*P*cost).lo > 0)))
        if record is not None:                          # (used by the test)
            record.append((rows, t0, t1, F, G, FW, GW, Re, cost, inner, good))
        beyond = n.lo > sq(T2).hi                       # |u| > t_2 k here and for all larger t (|u| increases for t >= |u_B|/k)
        proved[rows[beyond]] = True
        keep = np.flatnonzero(good & ~beyond)           # the other rows are finished or not proved
        if not len(keep):
            break
        rows, q, mean = rows[keep], Ray(*(v[keep] for v in q)), [v[keep] for v in mean]
    return proved


def rays(m, e, parts, batch=2**13):
    """(I) and (A) for all s in [0, pi/2] and all directions chi in [0, 2 pi]; the result is an array with one entry for each box of (D, p)"""
    boxes, good = len(m.D.lo), np.ones(len(m.D.lo), bool)

    def prove(i, j, h):
        """box i, part j of [0, pi/2], part h of [0, 2 pi] for chi"""
        proved = np.zeros(len(i), bool)
        for a in range(0, len(i), batch):
            todo = np.arange(a, min(a+batch, len(i)))
            for cells in GRIDS:
                i1, j1 = i[todo], j[todo]
                f, x = on(HALF, PARTS+j1), on(FULL, h[todo])                        # angles 2s = -phi and chi
                done = ray(Ray(*(v[i1] for v in m), *(v[i1] for v in e), f.cos, -f.sin, *x, *(v[i1, j1] for v in parts)), cells)
                proved[todo[done]] = True
                todo = todo[~done]
                if not len(todo):
                    break
        return proved
    i, j, h = (v.ravel() for v in np.meshgrid(np.arange(boxes), np.arange(PARTS), 8+np.arange(8), indexing="ij"))
    while len(i):
        proved = prove(i, j, h)
        good[i[~proved & (level_of(h) >= 6)]] = False   # not proved with 1/64 of the circle: the box of (D, p) will be halved
        left = np.flatnonzero(~proved & good[i])
        i, j, h = np.repeat(i[left], 2), np.repeat(j[left], 2), np.repeat(2*h[left], 2)+np.tile([0, 1], len(left))
    return good


def inner(hD, hp, batch=64):
    """Proves (E), (T), (I), (A) for D, p in the parts hD[i], hp[i].  The result: the number of boxes of (D, p) that were accepted; the
    number of boxes that contain no admissible energy; the largest upper bounds that were found for (k T_B/(8 pi)-1)/P^2, |u_B|/k and
    |u_B'|/k; and the size of all these boxes of both kinds together, in units of 2^(-2J) times the size of [0, 1] x [0, 1/4].  None if a
    side becomes too short."""
    accepted, empty, largest, weight = 0, 0, np.zeros(3), 0
    stack = [(hD, hp)]
    while stack:
        hD, hp = stack.pop()
        if len(hD) > batch:
            stack += [(hD[batch:], hp[batch:])]
            hD, hp = hD[:batch], hp[:batch]
        if max(hD.max(), hp.max()) >= 2**J:
            return None
        done = GMAX[hp] < on(MASS, hD).GL.lo            # no energy with Gamma > Gamma_L
        empty += int(done.sum())
        t = np.flatnonzero(~done)
        if len(t):
            m, e = on(MASS, hD[t]), on(ENERGY, hp[t])
            column = lambda q: type(q)(*(I(v.lo[:, None], v.hi[:, None]) for v in q))
            good, mean, parts = orbit(column(m), column(e))
            uB, duB = (root(exact((sq(e.P)*exact((sq(parts[l])+sq(parts[l+1])).hi.max(axis=1))).hi)).hi for l in (0, 2))
            good &= (-mean.lo < 24) & ((100*exact(uB)).hi < 3) & ((10*exact(duB)).hi < 1)        # (T) by (7.3), (E)
            l = np.flatnonzero(good)
            if len(l):
                pick = lambda q: type(q)(*(v[l] for v in q))
                good[l] = rays(pick(m), pick(e), [v[l] for v in parts])
                l = np.flatnonzero(good)
                largest = np.max([largest]+[[-mean.lo[i], uB[i], duB[i]] for i in l], axis=0)
            accepted += int(good.sum())
            done[t] = good
        weight += sum(2**(2*J-int(level_of(a))-int(level_of(b))) for a, b in zip(hD[done], hp[done]))
        t = np.flatnonzero(~done)
        if len(t):
            hD, hp = hD[t], hp[t]
            side = level_of(hD) <= level_of(hp)         # halve D or p
            stack += [(np.where(side, 2*hD+j, hD), np.where(side, hp, 2*hp+j)) for j in (0, 1)]
    return accepted, empty, largest, weight


# ------------------------------------------------------------------------- all parameters: 0 <= D <= 1, 0 <= p <= 1/4
def job(task):
    function, hD, hp = task
    return globals()[function](np.array(hD), np.full(len(hD), hp))


def complete(tasks, j, l):
    """do the tasks consist of each of the 2^j parts of D together with each of the 2^l parts of p?"""
    return {(h, t[2]) for t in tasks for h in t[1]} == {(2**j+a, 2**l+b) for a in range(2**j) for b in range(2**l)}


def main(processes):
    """The message PROVED is printed only if every task has ended with a proof and the tasks fill [0, 1] x [0, 1/4].  (If the system stops
    one of the processes, for instance for lack of memory, the program waits for ever.)"""
    start = time.time()
    print("Theorem 4 with Python %s and numpy %s, %d processes" % (sys.version.split()[0], np.__version__, processes), flush=True)
    with Pool(processes) as pool:
        # (O): 32 parts of p, each with 64 parts of D
        tasks = [("outer", range(64, 128), 32+j) for j in range(32)]
        counts = pool.map(job, tasks, 1)
        print("(O), for each of 32 parts of 0 <= p <= 1/4 the number of boxes:", *counts)
        if None in counts or not complete(tasks, 6, 5):
            sys.exit("NOT PROVED")
        print("    (O) is proved; %d boxes, %.0f s" % (sum(counts), time.time()-start), flush=True)
        # (E), (T), (I), (A): 16 parts of p, each with 8 parts of D; where many boxes are needed, every part of D is a task of its own
        tasks = [("inner", [8+i], 16+j) for j in (13, 14, 12, 11) for i in range(8)]+[("inner", range(8, 16), 16+j) for j in range(16) if not 11 <= j <= 14]
        results = pool.map(job, tasks, 1)
        if None in results or sum(r[3] for r in results) != 2**(2*J) or not complete(tasks, 3, 4):
            sys.exit("NOT PROVED")
        table = [[sum(r[i] for r, t in zip(results, tasks) if t[2] == 16+j) for i in (0, 1)] for j in range(16)]
        print("(E), (T), (I), (A), for each of 16 parts of 0 <= p <= 1/4 the number of boxes of (D, p), accepted + without admissible energy:")
        print("   ", *("%d+%d" % tuple(r) for r in table))
        print("    largest certified values (rounded up): (k T_B/(8 pi)-1)/P^2 <= %.3f, |u_B|/k <= %.5f, |u_B'|/k <= %.5f"
              % tuple(math.ceil(x*10**n)/10**n for x, n in zip(np.max([r[2] for r in results], axis=0), (3, 5, 5))))
        print("    (E), (T), (I), (A) are proved; %d+%d boxes, %.0f s" % (*(sum(r[i] for r in table) for i in (0, 1)), time.time()-start))
    print("PROVED for all D in [0, 1] and p in [0, 1/4]")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else min(4, os.cpu_count() or 1))
