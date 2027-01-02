"""Theorem 4 of solution.md, proved once more with the public interval library Arb (package python-flint) and nothing else.

    pip install python-flint
    python3 theorem4.py [number of processes]          4 to 7 minutes with 14 processes, 50 to 90 minutes of CPU time

A number of type arb is a ball: a midpoint and a proved error bound.  Every operation returns a ball that contains all
exact results; an undefined result becomes nan; a comparison such as F > 0 is True only if it holds for all numbers of the
ball (never for nan).  A box is accepted only by such comparisons, so the inequalities hold at each of its points, and the
functions outer and inner return only when every box has been accepted.  The end points of the boxes are ordinary floating-point
numbers, but dyadic ones with few digits, so they are exact.  Other floating-point numbers occur as constants that are exact in
binary (0.5, 0.75, 1.5, ...) and in decisions that have no influence on what is proved: which box is divided next and in which
direction, when an iteration stops, which numbers alpha are tried, where the neck criterion is tried.

Numbers like (5.1) are those of solution.md; the three changes (neck criterion, integration of the orbit, rays) are derived
in its section 12.  Names:
    m.c                     the mass c = 1-mu; m.D, m.g, m.RL, m.kappa, m.GL: D, g, R_L, kappa, Gamma_L of section 1.4
    fa, fb, fe, fh1+i fh2   the fraktur letters a, b, e, h (the tide)
    C, S                    cos(phi), sin(phi); in Outer.direct and Outer.neck cos(psi), sin(psi); in shoot and rays phi = -2s,
                            there C, S are cos(2s), sin(2s), and -S is handed over to field and ray
    cx, sx                  cos(chi), sin(chi)
    u1, u2                  real and imaginary part of u/k; in Outer.neck of u"""

import math
import sys
import time
from collections import namedtuple
from functools import lru_cache
from multiprocessing import Pool

import flint
from flint import arb

flint.ctx.prec = 53                                     # bits of the midpoints
PI, NAN = arb.pi(), arb("nan")
UNIT = arb(0, 1)                                        # the interval [-1, 1]
T1, T2, CUT = arb(3)/10, arb(6)/10, arb("1.5149")       # section 4: t_1, t_2 and the bound for |sigma'|


def ball(a):
    """a ball that contains the interval a = (a0, a1) and is hardly larger (the radius is rounded up, so the ball for
    D in [0, 1/64] contains also very small negative numbers)"""
    return arb((a[0]+a[1])/2, (a[1]-a[0])/2)


def halves(a):
    h = (a[0]+a[1])/2
    if h-a[0] <= 2**-40:
        raise ArithmeticError("interval too short")     # so all end points and midpoints are exact
    return (a[0], h), (h, a[1])


def cut(v, bound):
    """enclosure of a number that lies in v and is known to satisfy |number| <= bound"""
    if abs(v) < bound:
        return v
    b = bound.upper()*UNIT
    return v.intersection(b) if v.is_finite() and v.overlaps(b) else b


# ------------------------------------------------------------------------- sections 1.4 and 5: parameters and tide
Mass = namedtuple("Mass", "D g c RL kappa GL")
Energy = namedtuple("Energy", "p P delta Gmax")


@lru_cache(maxsize=4096)
def mass(a):
    """(1.5) for D in the interval a"""
    D = ball(a)
    N = (1-D)**2+D**3*(2-D)
    g = (3-3*D+D*D)/N
    RL = (N/(1+D+D*D)).root(3)
    return Mass(D, g, D**3*g, RL, (1-D)/RL, 2*(1/RL+RL*RL*(0.5+D*D*g)))


@lru_cache(maxsize=4096)
def energy(a):
    """p, P = p^3, delta = 24 P^2 for p in the interval a, and the largest value of Gamma = 1/(4p^2)-4p there"""
    p, p0 = ball(a), arb(a[0])
    return Energy(p, p**3, 24*p**6, 1/(4*p0*p0)-4*p0 if p0 > 0 else arb("inf"))


@lru_cache(maxsize=4096)
def trig(a):
    """cos and sin of pi*a"""
    sine, cosine = ball(a).sin_cos_pi()
    return cosine, sine


def tide_a(m, r, C):
    """Delta, its root, and fa by (5.9) with |fa| <= g D^2.
    For R <= R_L we have r <= d_1 = 1-D, hence Delta >= (1-r)^2 >= D^2."""
    Delta = ((1-r)**2+2*r*(1+C)).max(m.D*m.D)
    root, j = Delta.sqrt(), 1-r*C
    return Delta, root, cut(-m.c*(C*C*(3-2*r*C)-j*j)/(root*(1+j*root)), m.g*m.D*m.D)


def tide(m, r, C, S):
    """fa, fb, fe, Q2, E2 by (5.9); |fb|, |fe| <= 2gD by (1.2), (1.6)"""
    Delta, root, fa = tide_a(m, r, C)
    w, bound = 1/(Delta*root), 2*m.g*m.D                # w = Delta^(-3/2)
    Pi = (2*C+r)*(Delta+root+1)*w/(root+1)
    return (fa, cut(-m.c*(C*Pi-w), bound), cut(m.c*S*Pi, bound),
            m.c*(C*Pi+w*(1-3*S*S/Delta)), m.c*S*(Pi+3*(C+r)*w/Delta))


# ------------------------------------------------------------------------- section 6: the outer region, (O)
@lru_cache(maxsize=4096)
def neck_table(D, phi):
    """Lemma 5: entry i is a positive lower bound of g_phi = 1/R+2R^2+R^2 Q2 for z = R/R_L in [i/16, 1], or 0 (none found)"""
    m = mass(D)
    C, S = trig(phi)
    table, low = [arb(0)]*16, None
    for i in range(15, 0, -1):
        z = ball((i/16, (i+1)/16))
        R, r = z*m.RL, z*(1-m.D)
        v = (1/R+R*R*(2+tide(m, r, C, S)[3])).lower()
        if 5*r > 4:                                     # after (5.10): Q2 >= C(c-w)/r-0.35g, 0 <= w = c Delta^(-3/2) <= g
            Delta, root, _ = tide_a(m, r, C)
            h = m.g.upper()/2
            w = h+cut(m.c/(Delta*root)-h, h)
            v2 = (1/R+R*R*(2+C*(m.c-w)/r-7*m.g/20)).lower()
            if v2.is_finite() and not v > v2:
                v = v2
        if not v > 0:
            break                                       # the entries for smaller z stay 0
        low = v if low is None or v < low else low
        table[i] = low
    return table


class Outer:
    """F_W/(8p^2) and (4/k)G_W at the points of L with |u| >= t_1 k whose (D, p, x, phi/pi) lies in a box.  By (5.1) the box
    determines an interval [Y0, Y0+DY] that contains Y = sqrt(R) y.  The plane of v = u-i kbar = y e^{i psi} is covered by
    cells; a cell is a pair of intervals for w and psi/pi, where Y = Y0+w DY."""

    def __init__(self, D, p, x, phi):
        p_low, m, (p, P, delta, Gmax), x = p[0], mass(D), energy(p), ball(x)
        C, S = trig(phi)
        x2 = x*x
        x4, R = x2*x2, x2*p*p
        x5, x6 = x4*x, x4*x2
        self.empty = Gmax < m.GL or R > m.RL            # rule 1 of section 6
        if self.empty:
            return
        fa, fb, fe, _, _ = tide(m, m.kappa*R, C, S)
        Y2 = 8-x2*(1-16*P)+4*x6*P*P*(1-2*fa)            # (5.1)
        self.empty = Y2 < 0
        if self.empty:
            return
        low = Y2.lower()
        self.Y0 = low.sqrt() if low > 0 else arb(0)
        self.DY = Y2.upper().sqrt()-self.Y0
        ell, n = 1/(1+2*x2*P), 1-(fb+2*fa)/2
        self.fh1, self.fh2 = fb+ell*fa, fe
        self.X, self.x5, self.Umin = x*(1+2*x2*P), x5, T1*T1*x2
        self.tmax = x4*(abs(self.fh1)+abs(fe))/T1
        # (5.2) is F0 + F1 Y sin(psi) + F2 tau and (5.3) is G0 + G1 Y sin(psi) + G2 tau with tau = x^5 Im(fh conj U)/|U|^2;
        # the collision points Z = 0 are the points x = 0, where the two functions are 1/2-3P/4 and 1-16P
        self.F0 = 0.5+P*(2*x2-(1-delta)*x6*(1-fb)/32+x6*P*n)-0.75*P
        self.F1, self.F2 = x*(ell/16-(1-delta)*x2/64+x2*P/2), P/4
        self.G0 = 1-16*P-64*P*P*x2-32*x6*P**3*n
        self.G1, self.G2 = -2*x*P*(ell+8*x2*P), -8*P*P
        self.theta, z = arb(0), (R/m.RL).lower()
        if p_low >= 0.05 and z > 0.25:                  # Lemma 5: q > theta y
            self.theta = neck_table(D, phi)[max(i for i in range(16) if z >= i/16)].sqrt()/2
            k, self.beta, self.R, self.y_Y = 1/p, 2*p*p, R, 1/(x*p)
            self.kbar, self.omega, self.chphi = k+2*R, k*(1-delta)/4, R*R*fe
            self.K = (k-6*R)*self.kbar/4

    def direct(self, w, psi):
        """enclosures of F_W/(8p^2) and (4/k)G_W by (5.2), (5.3); None if |u| < t_1 k in the whole cell"""
        (C, S), Y = trig(psi), self.Y0+self.DY*ball(w)
        U1, U2 = Y*C, Y*S+self.X
        UU = U1*U1+U2*U2
        if UU < self.Umin:
            return None
        tau = cut(self.x5*(self.fh2*U1-self.fh1*U2)/UU, self.tmax)                # |U| >= t_1 x gives |tau| <= tmax
        return self.F0+self.F1*Y*S+self.F2*tau, self.G0+self.G1*Y*S+self.G2*tau

    def neck(self, w, psi):
        """lower bounds of |u|^2 F_W/y and |u|^2 G_W/y by (12.1), or nan.  With v_1 = yC, v_2 = yS, n = |u|^2, u_2 = kbar+yS,
        K = (k-6R)kbar/4 and rest = 2c h_phi C + Ry(1+S^2) - S(K-y^2/4), (6.1) and (6.2) say (q is the function of section 6)
            n F_W/y = (q/y) A  - S(omega/2-2 beta)R^2 n + beta R y n/2 + rest,     A  = (omega-2 beta)R n - 2u_2,
            n G_W/y = (q/y) A' - 2 beta S R^2 n         - beta R y n/2 - rest,     A' = 2u_2 + 2 beta R n.
        If A > 0 and A' > 0, then q/y may be replaced by theta (Lemma 5).  For y = 0: n F_W = qA > 0 and n G_W = qA' > 0."""
        C, S = trig(psi)
        y = (self.Y0+self.DY*ball(w))*self.y_Y
        R, beta, omega, theta = self.R, self.beta, self.omega, self.theta
        u2 = self.kbar+y*S
        n, b = y*y*C*C+u2*u2, beta*R*y/2
        rest = 2*self.chphi*C+R*y*(1+S*S)-S*(self.K-y*y/4)
        F = n*(theta*(omega-2*beta)*R-S*(omega/2-2*beta)*R*R+b)-2*theta*u2+rest
        G = n*(2*beta*R*(theta-S*R)-b)+2*theta*u2-rest
        return F if (omega-2*beta)*R*n > 2*u2 else NAN, G if u2+beta*R*n > 0 else NAN

    def check(self, w, psi):
        """Are F_W > 0 and G_W > 0 proved in the cell?  The second value (a float) tells how far we are from it."""
        values = self.direct(w, psi)
        if values is None:
            return True, 9.
        proved, lows = [v > 0 for v in values], [float(v.lower()) for v in values]
        if not all(proved) and self.theta > 0:
            for i, v in enumerate(self.neck(w, psi)):
                proved[i] = proved[i] or v > 0
                if v.is_finite():
                    lows[i] = max(lows[i], float(v.lower())/10)
        return all(proved), min(.5 if proved[i] else lows[i] for i in (0, 1))


CELLS = [((0., 1.), (i/8, (i+1)/8)) for i in range(16)]  # 0 <= w <= 1, 0 <= psi <= 2 pi


def outer(D, p):
    """proves (O) for the parameters in D x p (0 <= x <= 4 by Lemma 1, 0 <= phi <= pi by symmetry)"""
    stack, accepted, empty, halved = [((D, p, (0., 4.), (0., 1.)), None)], 0, 0, 0
    while stack:
        box, hint = stack.pop()
        f = Outer(*box)
        if f.empty:
            empty += 1
            continue
        cells, bad = CELLS+[hint] if hint else CELLS[:], None                      # hint: the cell that failed before
        DY, Y1 = float(f.DY.upper()), float((f.Y0+f.DY).upper())
        while cells and not bad:
            w, psi = cells.pop()
            if not f.check(w, psi)[0]:                  # divide the cell or, if it is small already, the box
                height, arc = DY*(w[1]-w[0]), 3*Y1*(psi[1]-psi[0])
                if max(height, arc) < 0.1:
                    bad = w, psi
                elif arc > height:
                    cells += [(w, h) for h in halves(psi)]
                else:
                    cells += [(h, psi) for h in halves(w)]
        if not bad:                                     # F_W > 0 and G_W > 0 in all cells
            accepted += 1
            continue
        halved += 1                                     # halve the side that helps most when it is replaced by its midpoint
        gain = []
        for i, weight in enumerate((1., 4., .25, 1.)):
            mid = sum(box[i])/2
            g = Outer(*box[:i], (mid, mid), *box[i+1:])
            gain.append(min(.5, .5 if g.empty else g.check(*bad)[1])+1e-3*weight*(box[i][1]-box[i][0]))
        i = gain.index(max(gain))
        stack += [((*box[:i], h, *box[i+1:]), bad) for h in halves(box[i])]
    return accepted, empty, halved


# ------------------------------------------------------------------------- section 7: the orbit B, (E) and (T)
def level(m, e, C, u2, n):
    """rho and ell at the point of L with Im(u/k) = u2, |u/k|^2 = n: iteration of (5.4) from 0 <= rho <= 16 (Lemma 1(c)).
    The point exists and is unique for Im(u/k) < 1 (Lemma 1(b))."""
    if not u2 < 1:
        return NAN, NAN
    rho = arb(8, 8)
    for i in range(4):
        ell = 1/(1+2*rho*e.P)
        fa = tide_a(m, m.kappa*e.p*e.p*rho, C)[2]
        new = 4/(1-u2+ell*n/2+4*e.P**2*rho*rho*ell*fa)
        if i > 0 and not new.rad() < 0.8*rho.rad():
            break                                       # no progress; rho is an enclosure in any case
        rho = new.intersection(rho)
    return rho, 1/(1+2*rho*e.P)


def tide_rest(c, r, C, S, M=8):
    """fa, fb, fe without their values at r = 0.  By section 1.2, fa = -c sum (-r)^(n-2) P_n, fb = -c sum n (-r)^(n-2) P_n and
    fe = c S sum (-r)^(n-2) P_n' with the Legendre polynomials P_n(C), n = 2, 3, ...; here the sums run over n = 3, ..., M, and
    the terms with n > M are estimated by |P_n| <= 1, |S P_n'| <= n."""
    P0, P1, dP0, dP1 = C, (3*C*C-1)/2, arb(1), 3*C      # P_(n-1), P_n and their derivatives for n = 2
    a, b, e, power = arb(0), arb(0), arb(0), arb(1)
    for n in range(2, M):
        P0, P1, dP0, dP1 = P1, ((2*n+1)*C*P1-n*P0)/(n+1), dP1, dP0+(2*n+1)*P1
        power *= -r
        a, b, e = a+power*P1, b+(n+1)*power*P1, e+power*dP1
    t = r**(M-1)/(1-r)                                  # sum of r^(n-2) over n > M
    t2 = t*(M+1-M*r)/(1-r)                              # sum of n r^(n-2) over n > M
    return -c*(a+t*UNIT), -c*(b+t2*UNIT), c*(S*e+t2*UNIT)


def field(m, e, nu, C, S, b1, b2):
    """For b = b1+i b2: real and imaginary part (12.3) of G-g0 with G from (7.1) and g0 = -64 nu ((2+l0) a0 + i e0), where
    l0 = 1/(1+8P) = nu/2 and a0, 2 a0, e0 are the values of fa, fb, fe at r = 0 (g0 is G for rho = 4, r = 0, b = 0);
    then rho ell |b|^2/8 + rho^3 ell fa and rho1 = (rho-4)/P for (7.3)."""
    c, P, l0, bb = m.c, e.P, nu/2, b1*b1+b2*b2
    rho, ell = level(m, e, C, P*b2, P*P*bb)
    da, db, de = tide_rest(c, m.kappa*e.p*e.p*rho, C, S)
    a0, e0, r2 = -c*(3*C*C-1)/2, 3*c*S*C, rho*rho
    w = ell*P*bb/2+4*P*r2*ell*(a0+da)
    rho1 = 4*(b2-w)/(1-P*b2+P*w)                        # the formula after (7.1)
    d = 1/(1+2*rho*P-P*b2)                              # the denominator of (7.1) is 1/(4d)
    f0, v = 8*r2*d, nu*(2*P*rho1-b2)                    # the tide term of (7.1) is -f0 fh
    f1 = P*d*(8*rho1*(8+P*rho1)-64*nu*(2*P*rho1-b2))    # f0-64 nu
    G1 = d*(b2*v-b1*b1+b2*b2+2*rho*P*ell*bb)-f0*(db+ell*da)-a0*(f0*(ell-l0)+(2+l0)*f1)
    G2 = -d*b1*(v+2*b2)-f0*de-e0*f1
    return G1, G2, rho*ell*(bb/8+r2*(a0+da)), rho1


STEPS, PARTS = 256, 32                                  # steps of the integration; parts of [0, pi/2] for the enclosures


def shoot(m, e, alpha):
    """Section 7 with b = b0 + e^{i nu s}(i alpha + P I), I(0) = 0, where b0 is the periodic solution of b0' = i nu b0 + P g0:
        b0 = (Ap+Am) sin 4s + i(A0 - (Ap-Am) cos 4s),     I' = e^{-i nu s}(G-g0).
    (So alpha and I are not the same numbers as in section 7.)  b0(0) and b0(pi/2) are imaginary; therefore the closing
    condition is again f(alpha) = 0 with f from (7.2).  The result is f(alpha), the mean < > in the last form of (7.3), and
    enclosures of Re b, Im b, Re b', Im b' on the parts of [0, pi/2], valid for all admissible parameters and all numbers in
    the ball alpha; or None, if a step fails."""
    P, c = e.P, m.c
    nu = 2/(1+8*P)
    l0, eta, h = nu/2, 4*PI*P*nu, PI/2/STEPS
    A0, Ap, Am = 16*c*P*(2+l0), 24*nu*c*P*(4+l0)/(4-nu), 24*nu*c*P*l0/(4+nu)
    I1 = I2 = mean = arb(0)
    E1 = E2 = 60*UNIT                                   # a guess for I'
    parts = []
    for i in range(STEPS):
        a = i/STEPS, (i+1)/STEPS                        # s = a pi/2
        (C, S), (C4, S4) = trig(a), trig((2*a[0], 2*a[1]))                         # angles 2s = -phi and 4s
        sn, cn = (nu*PI/2*ball(a)).sin_cos()                                       # angle nu s
        for attempt in range(5):                        # Picard: if I' lies in E for I in Y = I+[0, h]E, then I stays in Y
            x, y = P*(I1+h*(1+UNIT)/2*E1), alpha+P*(I2+h*(1+UNIT)/2*E2)
            x1, x2 = cn*x-sn*y, sn*x+cn*y               # b-b0
            b1, b2 = (Ap+Am)*S4+x1, A0-(Ap-Am)*C4+x2
            G1, G2, t, rho1 = field(m, e, nu, C, -S, b1, b2)
            F1, F2 = cn*G1+sn*G2, cn*G2-sn*G1
            done = F1.is_finite() and F2.is_finite() and E1.contains(F1) and E2.contains(F2)
            E1, E2 = F1+(1+F1.rad()/16)*UNIT, F2+(1+F2.rad()/16)*UNIT               # the next guess
            if done:
                break
        else:
            return None
        I1, I2 = I1+h*F1, I2+h*F2
        new = b1, b2, 4*(Ap+Am)*C4+P*G1-nu*x2, 4*(Ap-Am)*S4+P*G2+nu*x1              # b' = b0' + i nu(b-b0) + P(G-g0)
        mean += (t+rho1*new[2]/8)/STEPS
        if i % (STEPS//PARTS) == 0:
            parts.append(new)
        else:
            parts[-1] = tuple(u.union(v) for u, v in zip(parts[-1], new))
    return 4*PI*nu*eta.sinc()*alpha+I1*eta.cos()+I2*eta.sin(), mean, parts         # (sin eta)/P = 4 pi nu sinc(eta)


def orbit(m, e):
    """finds alpha_- and alpha_+ with f(alpha_-) < 0 < f(alpha_+) and returns shoot for all alpha between them, or None.
    This last run shows that the solution exists for all these alpha, so f is continuous there and has a zero for each
    admissible parameter; by the reflections of section 7 the solution with this alpha has period pi and is u_B."""
    alpha = arb(0)
    for i in range(2):                                  # two steps of a simplified Newton iteration; whether they and the margin
                                                        # below are enough is checked by the signs (if not, the box is halved)
        run = shoot(m, e, alpha)
        if run is None:
            return None
        alpha -= run[0]/(8*PI)
        rad, alpha = alpha.rad(), alpha.mid()
    low, high = alpha-1.3*rad-0.004, alpha+1.3*rad+0.004
    run0, run1 = shoot(m, e, low), shoot(m, e, high)
    return shoot(m, e, low.union(high)) if run0 and run1 and run0[0] < 0 and run1[0] > 0 else None


# ------------------------------------------------------------------------- section 8: inner region and annulus, (I) and (A)
def grid(nodes, N):
    """cells of t with the given end points (divided by N), and the intervals of t and t^2"""
    return [(a, b, ball((a/N, b/N)), ball((a*a/N**2, b*b/N**2))) for a, b in zip(nodes, nodes[1:])]


# two grids for 0 <= t <= 3/4, a coarse and a fine one; |u| <= t_2 k = 0.6k and |u_B| < 0.03k imply t <= 0.63
GRIDS = (grid([0, 2, 4, 6, *range(8, 19), 20, 22, 24], 32),
         grid([*range(0, 18, 2), *range(17, 37), *range(38, 50, 2)], 64))


def ray(m, e, C, S, part, chi, cells, record=None):
    """Are (I) and (A) proved at all points u/k = u_B/k + t e^{i chi} with |u| <= t_2 k, where s lies in a part of [0, pi/2],
    C+iS = e^{-2is}, and chi/pi lies in the given interval?
    The derivatives (5.8) are enclosed on one cell of t after the other; mean is their mean over [0, t0].  For t in [t0, t1] the
    difference quotient DQ is the mean over [0, t], so by (12.4) it is a convex combination of the mean over [0, t0] and of a number
    in the enclosure on [t0, t1]; hence it lies between the means over [0, t0] and [0, t1] (the latter formed with this number).
    The first cell contains t = 0, where the quotient is the derivative; this is the second half of (I)."""
    (p, P, delta, _), (b1, b2, d1, d2), (cx, sx) = e, part, trig(chi)
    PP, x1, x2 = P*P, P*b1, P*b2                        # x1 + i x2 = u_B/k
    along, xx = x1*cx+x2*sx, x1*x1+x2*x2                # Re(e^{-i chi} u_B/k), |u_B/k|^2
    db = d2*cx-d1*sx                                    # Im(e^{-i chi} b_B')
    bmax = (b1*b1+b2*b2).upper().sqrt()                 # |b_B| <= bmax
    for t0, t1, t, tt in cells:
        nu, n, u1, u2 = t+along, tt+2*t*along+xx, x1+t*cx, x2+t*sx                 # nu of (5.8), |u/k|^2, u/k
        if n > T2*T2:
            return True                                 # also |u| > t_2 k for all larger t: |u| increases for t >= |u_B|/k
        rho, ell = level(m, e, C, u2, n)
        fa, fb, fe, Q2, E2 = tide(m, m.kappa*p*p*rho, C, S)
        r2, rl, ln = rho*rho, rho*ell, ell*n
        d = rho*(sx-ell*nu)/(1-u2+ell*ln/2+4*PP*r2*ell*(fa+fb-2*P*rl*fa))
        D = d, ell*ln*d+2*rl*nu, rho*d*(ell*fb-Q2-2*P*rl*ell*fa), rho*d*E2         # (5.8)
        if t0 == 0:
            DQ = mean = D
        else:
            new = [(t0*u+(t1-t0)*v)/t1 for u, v in zip(mean, D)]
            DQ, mean = [u.union(v) for u, v in zip(mean, new)], new
        fh1, y, z = fb+ell*fa, PP*r2*rho*(2*fa+fb), PP*r2*r2*ell*fa
        com = (0.5-r2*ln*((1-delta)/128-P/4)-0.75*P-1.5*PP*rho+(1-delta)*P*r2*rho*fb/32
               - y/2-(1-delta)*z/16+2*P*z)
        gcom = 1+2*rho*P-16*P-8*r2*PP*ln-64*PP*z+16*P*y
        dh, w = P*(DQ[3]*cx-DQ[2]*sx), db*(2*P*DQ[0]-sx)
        F = Fg = com+b2/32+sx*DQ[1]/16+dh/4+w/32                                   # (5.5)
        G = Gg = gcom-P*b2-2*P*sx*DQ[1]-8*P*dh-P*w                                 # (5.6)
        if not n < T1*T1:
            # The cell may contain points of the annulus: rule 3 of section 8.  Points with |u| < t_1 k in the cell are covered too,
            # because the cost is not negative.  cost is the cost for F/(8p^2), with |b_B| replaced by bmax (it increases with
            # |b_B|), since |u/k| sqrt(1-zeta^2) = sqrt(|u/k|^2-P^2|b_B|^2).
            v = P*r2/(t+2*along+xx/t)                   # P rho^2 t/|u/k|^2
            im = v*(fe*cx-fh1*sx+(fe*x1-fh1*x2)/t)      # P rho^2 Im(fh conj(u/k))/|u/k|^2
            re = v*(fh1*cx+fe*sx+(fh1*x1+fe*x2)/t)      # P rho^2 Re(fh conj(u/k))/|u/k|^2
            FW, GW, Re = com+rl*u2/16+im/4, gcom-2*P*rl*u2-8*P*im, u1*(rl*P/2-0.25)-2*P*re     # (5.7)
            cost = CUT/8*abs(Re)*bmax/(n-PP*bmax*bmax).sqrt()
            F, G = Fg.min(FW)-cost, Gg.min(GW)-32*P*cost
            if record is not None:                      # (used by test_theorem4.py)
                record.append((t0, t1, Fg, Gg, FW, GW, Re))
        elif record is not None:
            record.append((t0, t1, Fg, Gg))
        if not (F > 0 and G > 0):
            return False
    return True


def rays(m, e, parts):
    """(I) and (A) for all s in [0, pi/2] and all directions chi in [0, 2 pi]"""
    todo = [(j, (i/8, (i+1)/8)) for j in range(PARTS) for i in range(16)]
    while todo:
        j, chi = todo.pop()
        C, S = trig((j/PARTS, (j+1)/PARTS))             # angle 2s = -phi
        if not any(ray(m, e, C, -S, parts[j], chi, cells) for cells in GRIDS):
            if chi[1]-chi[0] < 0.05:
                return False                            # no success: the parameter box will be halved
            todo += [(j, h) for h in halves(chi)]
    return True


def inner(D, p):
    """proves (E), (T), (I), (A) for the parameters in D x p; also returns the largest upper bounds that were found for
    (k T_B/(8 pi)-1)/P^2, |u_B|/k and |u_B'|/k"""
    stack, accepted, empty, halved, largest = [(D, p)], 0, 0, 0, [0., 0., 0.]
    while stack:
        D, p = stack.pop()
        m, e = mass(D), energy(p)
        if e.Gmax < m.GL:                               # no energy with Gamma > Gamma_L
            empty += 1
            continue
        run = orbit(m, e)
        if run and all(v.is_finite() for part in run[2] for v in part):
            f, mean, parts = run
            uB, duB = ((e.P**2*max((x[i]*x[i]+x[i+1]*x[i+1]).upper() for x in parts)).upper().sqrt().upper() for i in (0, 2))
            if -mean < 24 and 100*uB < 3 and 10*duB < 1 and rays(m, e, parts):     # (T) by (7.3); (E); (I) and (A)
                accepted += 1
                largest = [max(x, float(y)) for x, y in zip(largest, (-mean.lower(), uB, duB))]
                continue
        halved += 1
        stack += [(h, p) for h in halves(D)] if D[1]-D[0] >= 4*(p[1]-p[0]) else [(D, h) for h in halves(p)]
    return accepted, empty, halved, largest


# ------------------------------------------------------------------------- all parameters: 0 <= D <= 1, 0 <= p <= 1/4
def job(task):
    start = time.process_time()
    return task[0](*task[1:]), time.process_time()-start


def main(processes):
    start = time.time()
    print("Theorem 4 with python-flint %s (FLINT %s)" % (flint.__version__, flint.__FLINT_VERSION__))
    with Pool(processes) as pool:
        for function, ND, text in (
                (outer, 64, "(O): boxes accepted, without a point of the region, halved"),
                (inner, 32, "(E), (T), (I), (A): parameter boxes accepted, without admissible energy, halved")):
            print(text)
            slabs = [(j/128, (j+1)/128) for j in reversed(range(32))]
            results = pool.imap(job, [(function, (i/ND, (i+1)/ND), p) for p in slabs for i in range(ND)])
            total, cpu, largest = [0, 0, 0], 0., [0., 0., 0.]
            for p in slabs:
                group = [next(results) for i in range(ND)]                         # an error in a process is raised here (if a
                                                        # process is killed from outside, the program waits for ever)
                numbers = [sum(r[i] for r, _ in group) for i in range(3)]
                total, cpu = [x+y for x, y in zip(total, numbers)], cpu+sum(t for _, t in group)
                if function is inner:
                    largest = [max(x) for x in zip(largest, *(r[3] for r, _ in group))]
                print("  p in [%.7f, %.7f], D in [0, 1]:" % p, *numbers, flush=True)
            print("PROVED for all D in [0, 1] and p in [0, 1/4]; sums:", *total)
            if function is inner:
                print("largest certified values (rounded up): (k T_B/(8 pi)-1)/P^2 <= %.3f, |u_B|/k <= %.5f, |u_B'|/k <= %.5f"
                      % tuple(math.ceil(x*10**n)/10**n for x, n in zip(largest, (3, 5, 5))))
            print("CPU time %.0f s, time since the start %.0f s" % (cpu, time.time()-start), flush=True)


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else None)
