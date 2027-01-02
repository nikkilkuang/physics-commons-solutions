"""Test of theorem4.py (not part of the proof).

    python3 test_theorem4.py [points] [seed] [runs]       comparison with direct evaluation, coverage of the domain; runs (default 1)
                                                          runs with the seeds seed, seed+1, ... in parallel, results added up
    python3 test_theorem4.py mutate [points] [seed]       the same test for copies of the program with one planted error each

Values of F_W, G_W, F_g, G_g, Re(Xu/(ku)), of the tide and of the orbit B are computed without the formulas of sections 5-8, and they must lie in the
enclosures that the functions of theorem4.py return for boxes that contain the point.  The functions (2.1) come from the Hamiltonian (1.1) by numerical
differentiation in the variables (Z, w) with 30 digits, the orbit B from the Runge-Kutta integration in ../num/scan1.py.  Every point is tested with a tiny
box and with two boxes with random sides.  For the coverage, the boxes and cells accepted by outer and inner on some parameter slabs are recorded; random
points of the region must lie in one of them."""
import os
import signal
import sys
import types
from multiprocessing import Pool

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")       # otherwise every process may start one thread per processor
import numpy as np  # noqa: E402
from flint import arb  # noqa: E402
from mpmath import findroot, mp, mpc, mpf  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "num"))
from rtbp import crit  # noqa: E402
from scan1 import find_B, uB_fourier  # noqa: E402

mp.dps = 30
LIMITS = ((0., 1.), (0., .25), (0., 4.), (0., 1.))       # D, p, x, phi/pi


# ---------------------------------------------------------------- direct evaluation from (1.1) and (2.1)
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


def outer_point(rng, near):
    """a random point of L with |u| >= t_1 k: D, p, x, phi/pi, psi/pi, y; near: close to L_1 and to the critical energy"""
    while True:
        D, p, x, phi, psi = rng.random(), rng.random()/4, 4*rng.random(), rng.random(), 2*rng.random()
        c, kap, RL = par(D)
        if near:
            p = 1/(crit(float(1-c))[2]*(1+10**(-1-5*rng.random())))
            phi, x = 1-0.5*rng.random()**2, float(mp.sqrt(RL*(1-0.4*rng.random()**2))/p)
        k = 1/mpf(p)
        R, Gam = (x/k)**2, k*k/4-4/k
        if p < 0.01 or x > 4 or R >= RL or Gam <= 2*(1/RL+RL**2/2+c*RL**2/(1-kap*RL)):
            continue
        y2 = 8*(1/R+R*R/2-c*tide_h(R*mp.cos(mp.pi*phi), R*mp.sin(mp.pi*phi), kap)-Gam/2)
        if y2 >= 0 and abs(1j*(k+2*R)+mp.sqrt(y2)*mp.expj(mp.pi*psi)) >= 0.3*k:
            return D, p, x, phi, psi, mp.sqrt(y2)


# ---------------------------------------------------------------- intervals around a point
def tiny(v, lo, hi):
    n = 2.0**-30
    a = np.floor(v/n)*n
    return max(lo, float(a)), min(hi, float(a+n))


def side(rng, v, level, lo, hi):
    """a random dyadic interval of length 2^-level or less in [lo, hi] that contains v, in half of the cases with v close to an end point"""
    n = 2.0**-int(rng.integers(level, level+8))
    a = np.floor((v-lo)/n)*n+lo
    if rng.random() < .5:
        n2 = n/2**int(rng.integers(0, 20))
        a = np.floor((v-lo)/n2)*n2+lo-(n-n2)*rng.integers(0, 2)
    return max(lo, float(a)), min(hi, float(a+n))


def choose(rng, kind, v, level, lo, hi):
    """kind 0: tiny, 1: random side, 2: one of the two"""
    return tiny(v, lo, hi) if kind == 0 or kind == 2 and rng.random() < .5 else side(rng, v, level, lo, hi)


def inside(ball, v, tol):
    """tol: allowance for the errors of the reference values"""
    tol *= 1+abs(float(v))
    return bool(ball.is_finite()) and float(ball.lower())-tol <= float(v) <= float(ball.upper())+tol


class Count(dict):
    def put(self, name, good):
        n, wrong = self.get(name, (0, 0))
        self[name] = n+1, wrong+(not good)


# ---------------------------------------------------------------- the tests
def test_outer(T, n, rng, count):
    for i in range(n):
        D, p, x, phi, psi, y = outer_point(rng, i % 2)
        (c, kap, RL), k = par(D), 1/mpf(p)
        R = (x/k)**2
        Z = mp.sqrt(R)*mp.expj(mp.pi*phi/2)
        u = 1j*(k+2*R)+y*mp.expj(mp.pi*psi)
        F, G, _, _ = direct(Z, Z*(u-1j*k), k, c, kap)
        for kind in (0, 1, 2):
            f = T.Outer(*(choose(rng, kind, v, level, *lim) for v, level, lim in zip((D, p, x, phi), (4, 5, 1, 2), LIMITS)))
            count.put("outer box not empty", not f.empty)
            if f.empty:
                continue
            DY = float(f.DY.mid())
            w = (float(y*mp.sqrt(R))-float(f.Y0.mid()))/DY if DY > 1e-7 else .5
            count.put("(5.1)", -1e-7 < w < 1+1e-7)
            w = min(1., max(0., w))
            cell = (tiny(w, 0., 1.), tiny(psi, 0., 2.)) if kind == 0 and DY > 1e-5 else (side(rng, w, 0, 0., 1.), side(rng, psi, 3, 0., 2.))
            values = f.direct(*cell)
            count.put("|u| >= t_1 k", values is not None)
            if values is None:
                continue
            count.put("(5.2)", inside(values[0], F/(8*mpf(p)**2), 1e-6))
            count.put("(5.3)", inside(values[1], 4*G/k, 1e-6))
            if f.theta > 0 and y*mp.sqrt(R) > 1e-6:
                for name, low, value in zip("FG", f.neck(*cell), (F, G)):
                    if low.is_finite():
                        value *= abs(u)**2/y
                        count.put("neck "+name, float(low.lower()) <= value+1e-6*(1+abs(value)))


def test_tide(T, n, rng, count):
    mp.dps = 60
    for i in range(n):
        D = rng.random()**(1+i % 3)
        z = 1-10**(-5*rng.random()) if i % 2 else rng.random()
        phi = 1-10**(-4*rng.random()) if i % 4 > 1 else rng.random()
        (c, kap, RL), e, angle = par(D), mpf(10)**-14, mp.pi*mpf(phi)
        R = z*RL
        h = lambda a, b: c*tide_h(R*mp.exp(a*e)*mp.cos(angle+b*e), R*mp.exp(a*e)*mp.sin(angle+b*e), kap)/R**2
        fa, fb, fe, Q2 = h(0, 0), (h(1, 0)-h(-1, 0))/(2*e), (h(0, 1)-h(0, -1))/(2*e), -(h(1, 0)-2*h(0, 0)+h(-1, 0))/e**2
        E2 = (h(1, 1)-h(1, -1)-h(-1, 1)+h(-1, -1))/(4*e*e)
        for kind in (0, 1, 2):
            a, b, f = (choose(rng, kind, v, level, 0., 1.) for v, level in zip((D, z, phi), (4, 4, 2)))
            m, (C, S) = T.mass(a), T.trig(f)
            r = (1-m.D)*T.ball(b)
            for name, ball, v in zip(("fa", "fb", "fe", "Q2", "E2"), T.tide(m, r, C, S), (fa, fb, fe, Q2, E2)):
                if ball.is_finite():
                    count.put("tide "+name, inside(ball, v, 1e-9))
            GL = 2*(1/RL+RL**2/2+c*RL**2/(1-kap*RL))
            count.put("(1.5)", all(inside(x, v, 1e-12) for x, v in zip(m, (D, c/mpf(D)**3, c, RL, kap, GL))))
            if z >= 1/16:
                count.put("Lemma 5, g_phi", float(T.neck_table(a, f)[min(15, int(z*16))]) <= 1/R+2*R*R+R*R*Q2+1e-9)
            if z*(1-D) < 0.5:
                a0, e0 = -c*(3*mp.cos(angle)**2-1)/2, 3*c*mp.sin(angle)*mp.cos(angle)
                for name, ball, v in zip(("fa", "fb", "fe"), T.tide_rest(m.c, r, C, S), (fa-a0, fb-2*a0, fe-e0)):
                    count.put("tide_rest "+name, inside(ball, v, 1e-9))
    mp.dps = 30


ORBITS = ((1e-4, 1.0003), (.01, 1.02), (.1, 1.1), (.3, 1.4), (.5, 2), (.7, 1.0003), (.9, 1.05), (.99, 1.0003), (.999, 1.2), (.2, 1.0003), (.05, 1.6), (.6, 1.3))


def test_inner(T, n, rng, count):
    """orbits for 12 values of mu and k (given as multiple of the critical k); n points in the region |u| <= t_2 k"""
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
        P = k**-3
        # the differential equation at single points
        m, e = T.mass((D, D)), T.energy((p, p))
        nu = 2/(1+8*e.P)
        l0 = nu/2
        A0, Ap, Am = 16*m.c*e.P*(2+l0), 24*nu*m.c*e.P*(4+l0)/(4-nu), 24*nu*m.c*e.P*l0/(4+nu)
        for s in np.pi/2*rng.random(20):
            b, db, S4, C4 = uB(s)/p**2, duB(s)/p**2, arb(4*s).sin(), arb(4*s).cos()
            G1, G2, _, _ = T.field(m, e, nu, arb(2*s).cos(), -arb(2*s).sin(), arb(b.real), arb(b.imag))
            d1 = 4*(Ap+Am)*C4+e.P*G1-nu*(b.imag-A0+(Ap-Am)*C4)
            d2 = 4*(Ap-Am)*S4+e.P*G2+nu*(b.real-(Ap+Am)*S4)
            count.put("(7.1)", inside(d1+1e-2*e.P*T.UNIT, db.real, 1e-7) and inside(d2+1e-2*e.P*T.UNIT, db.imag, 1e-7))
        for kind in (0, 1, 2):
            box = (tiny(D, 0., 1.), tiny(p, 0., .25)) if kind == 0 else (side(rng, D, 6, 0., 1.), side(rng, p, 8, 0., .25))
            m, e = T.mass(box[0]), T.energy(box[1])
            run = T.orbit(m, e)
            if kind == 0:
                count.put("orbit found for a tiny box", run is not None)
            if run is None:
                continue
            f, mean, parts = run
            count.put("(7.3)", inside(mean, (1-k*action/(8*mp.pi))/P**2, 1e-6))
            for s in np.pi/2*rng.random(40):
                b, db = uB(s)/p**2, duB(s)/p**2
                for name, ball, v in zip(("Re b", "Im b", "Re b'", "Im b'"), parts[int(s/(np.pi/2)*T.PARTS)], (b.real, b.imag, db.real, db.imag)):
                    count.put("orbit "+name, inside(ball, v, 1e-6))
            for i in range(max(1, n//36)):
                s, t, chi = np.pi/2*rng.random(), 0.65*rng.random(), 2*rng.random()
                u = uB(s)+k*t*mp.expj(mp.pi*mpf(chi))
                if abs(u) > 0.6*k:
                    continue
                level = lambda R: R*(k-u.imag+abs(u)**2/(2*(k+2*R))+4*c*tide_h(R*mp.cos(2*s), -R*mp.sin(2*s), kap)/(k+2*R))-4/k       # (3.1)
                Z = mp.sqrt(findroot(level, 4/k**2))*mp.expj(-mpf(s))
                w = Z*(u-1j*k)
                Fg, Gg, _, _ = direct(Z, w, k, c, kap, mpc(uB(s)), mpc(duB(s)))
                FW, GW, _, Xu = direct(Z, w, k, c, kap)
                j = int(s/(np.pi/2)*T.PARTS)
                C, S = T.trig((j/T.PARTS, (j+1)/T.PARTS))
                if kind == 0:                            # cells of length 1/256 and a tiny cell that contains t
                    N, last = 2**24, int(t*2**24)
                    cells = T.grid([*range(0, last, 2**16), last, last+1], N)
                else:
                    N = (32, 64)[rng.integers(2)]
                    cells = T.GRIDS[N//64]
                record = []
                T.ray(m, e, C, -S, parts[j], choose(rng, kind, chi, 2, 0., 2.), cells, record)
                for q in record:
                    if q[0] <= t*N <= q[1]:
                        count.put("(5.5)", inside(q[2], Fg*k**2/8, 1e-6))
                        count.put("(5.6)", inside(q[3], 4*Gg/k, 1e-6))
                        for name, ball, v in zip("FGR", q[4:], (FW*k**2/8, 4*GW/k, (Xu/u).real/k)):
                            count.put("(5.7) "+name, inside(ball, v, 1e-6))


def test_coverage(T, n, rng, count):
    """records what outer and inner accept on some slabs; changes T, so this must be the last test"""
    boxes, old = [], T.Outer

    class Recorder(old):
        def __init__(self, *box):
            old.__init__(self, *box)
            self.box, self.cells = box, []
            boxes.append(self)

        def check(self, w, psi):
            result = old.check(self, w, psi)
            if result[0]:
                self.cells.append((w, psi))
            return result
    T.Outer = Recorder
    isin = lambda v, a: a[0] <= v <= a[1]
    for D, p in (((.5, .5+1/64), (.203125, .203125+1/128)), ((0., 1/64), (.25-1/128, .25)), ((1-1/64, 1.), (.1875, .1875+1/128))):
        boxes.clear()
        T.outer(D, p)
        found = 0
        while found < n//4:                              # points of the region with parameters in the slab
            q = D[0]+(D[1]-D[0])*rng.random(), p[0]+(p[1]-p[0])*rng.random(), 4*rng.random(), rng.random()
            (c, kap, RL), psi, R = par(q[0]), 2*rng.random(), mpf(q[2]*q[1])**2
            Gam = mpf(1)/(4*q[1]**2)-4*q[1]
            if R >= RL or Gam <= 2*(1/RL+RL**2/2+c*RL**2/(1-kap*RL)):
                continue
            y2 = 8*(1/R+R*R/2-c*tide_h(R*mp.cos(mp.pi*q[3]), R*mp.sin(mp.pi*q[3]), kap)-Gam/2)
            if y2 < 0 or abs(1j*(1/mpf(q[1])+2*R)+mp.sqrt(y2)*mp.expj(mp.pi*psi)) < 0.3/q[1]:
                continue
            found, good, Y = found+1, False, float(mp.sqrt(R*y2))
            for f in boxes:
                if all(isin(v, a) for v, a in zip(q, f.box)) and not f.empty:
                    w = (Y-float(f.Y0.mid()))/float(f.DY.mid())
                    good = good or any(isin(w, a) and isin(psi, b) for a, b in f.cells)
            count.put("coverage, outer region", good)
    rays, old_ray = [], T.ray

    def ray(m, e, C, S, part, chi, cells, record=None):
        result = old_ray(m, e, C, S, part, chi, cells, record)
        if result:
            rays.append((m, e, C, S, chi))
        return result
    T.ray = ray
    for D, p in (((.5, .5+1/32), (.203125, .203125+1/128)), ((1-1/32, 1.), (.2109375, .2109375+1/128))):
        rays.clear()
        T.inner(D, p)
        for i in range(n):
            q = D[0]+(D[1]-D[0])*rng.random(), p[0]+(p[1]-p[0])*rng.random()
            s, chi = rng.random(), 2*rng.random()        # s/(pi/2), chi/pi
            C, S = np.cos(np.pi*s), -np.sin(np.pi*s)
            count.put("coverage, inner region", any(isin(chi, x) and m.D.contains(q[0]) and e.p.contains(q[1]) and inside(c, C, 1e-9) and inside(s_, S, 1e-9)
                                                    for m, e, c, s_, x in rays) or 1/(4*q[1]**2)-4*q[1] <= float(T.mass((q[0], q[0])).GL)+1e-9)


def test(args):
    source, n, seed = args
    T, rng, count = load(source, "program"), np.random.default_rng(seed), Count()
    for part in (test_outer, test_tide, test_inner, test_coverage):
        part(T, n, rng, count)
    return count


# ---------------------------------------------------------------- planted errors: (text in the program, text with the error)
MUTATIONS = (
    ("N = (1-D)**2+D**3*(2-D)", "N = (1-D)**2+D**3*(2+D)"), ("RL*RL*(0.5+D*D*g)", "RL*RL*(0.5+D*g)"), ("bound:\n        return v\n", "bound:\n        return v/2\n"),
    ("b = bound.upper()*UNIT", "b = bound.upper()*UNIT/2"), ("2*r*(1+C)).max", "2*r*(1-C)).max"), ("(3-2*r*C)-j*j", "(3-2*r*C)+j*j"), ("-m.c*(C*Pi-w)", "-m.c*(C*Pi+w)"),
    ("cut(m.c*S*Pi, bound)", "cut(-m.c*S*Pi, bound)"), ("w*(1-3*S*S/Delta)", "w*(1-2*S*S/Delta)"), ("Pi+3*(C+r)*w/Delta", "Pi+3*C*w/Delta"),
    ("(1/R+R*R*(2+tide", "(1/R+R*R*(3+tide"), ("low = v if low is None or v < low else low", "low = v"), ("C*(m.c-w)/r-7*m.g/20", "C*(m.c-w)/r+7*m.g/20"),
    ("x2*(1-16*P)+4*x6", "x2*(1-16*P)+2*x6"), ("-(1-delta)*x6*(1-fb)/32", "-(1-delta)*x6*(1+fb)/32"), ("x2*P/2), P/4", "x2*P/2), P/8"), ("-64*P*P*x2-32", "-32*P*P*x2-32"),
    ("(ell+8*x2*P)", "(ell+4*x2*P)"), ("-8*P*P\n", "8*P*P\n"), ("self.fh2*U1-self.fh1*U2", "self.fh2*U1+self.fh1*U2"), ("T1*T1*x2", "T2*T2*x2"),
    ("R*y*(1+S*S)", "R*y*(2+S*S)"), ("(k-6*R)*self.kbar/4", "(k-2*R)*self.kbar/4"), ("rest = 2*self.chphi*C", "rest = -2*self.chphi*C"),
    ("-S*(omega/2-2*beta)*R*R+b", "-S*(omega/2-beta)*R*R+b"), ("(theta-S*R)-b)", "(theta+S*R)-b)"), ("i/8, (i+1)/8)) for i in range(16)]  #", "i/8, (i+1)/8)) for i in range(15)]  #"),
    ("if max(height, arc) < 0.1:", "if max(height, arc) < 0.5:\n                    continue\n                if max(height, arc) < 0.1:"),
    ("for h in halves(box[i])]", "for h in halves(box[i])[:1]]"), ("for h in halves(psi)]", "for h in halves(psi)[1:]]"),
    ("new = 4/(1-u2+ell*n/2", "new = 4/(1-u2+ell*n"), ("t = r**(M-1)/(1-r)", "t = r**(M+3)/(1-r)"), ("power *= -r", "power *= r"),
    ("a0, e0, r2 = -c*(3*C*C-1)/2", "a0, e0, r2 = -c*(3*C*C-1)/3"), ("-64*nu*(2*P*rho1-b2))", "-64*nu*(2*P*rho1+b2))"), ("G2 = -d*b1*(v+2*b2)", "G2 = -d*b1*(v-2*b2)"),
    ("-b1*b1+b2*b2+2*rho*P", "-b1*b1-b2*b2+2*rho*P"), ("24*nu*c*P*(4+l0)/(4-nu)", "24*nu*c*P*(4+l0)/(4+nu)"), ("I1*eta.cos()+I2*eta.sin()", "I1*eta.cos()-I2*eta.sin()"),
    ("-nu*x2, 4*(Ap-Am)", "+nu*x2, 4*(Ap-Am)"), ("rho*ell*(bb/8+r2*(a0+da))", "rho*ell*(bb/4+r2*(a0+da))"), ("ell*ln*d+2*rl*nu", "ell*ln*d+rl*nu"),
    ("rho*d*(ell*fb-Q2-2*P", "rho*d*(ell*fb+Q2-2*P"), ("(t0*u+(t1-t0)*v)/t1", "(t0*u+t1*v)/(t0+t1)"), ("(1-delta)*P*r2*rho*fb/32", "(1-delta)*P*r2*rho*fb/16"),
    ("-64*PP*z+16*P*y", "-64*PP*z-16*P*y"), ("DQ[3]*cx-DQ[2]*sx", "DQ[3]*cx+DQ[2]*sx"), ("com+b2/32", "com-b2/32"), ("-8*P*dh-P*w", "-8*P*dh+P*w"),
    ("fe*x1-fh1*x2)/t)", "fe*x1+fh1*x2)/t)"), ("com+rl*u2/16+im/4", "com+rl*u2/16+im/8"), ("u1*(rl*P/2-0.25)", "u1*(rl*P/2+0.25)"),
    ("for j in range(PARTS) for i in range(16)]", "for j in range(PARTS) for i in range(15)]"), ("todo += [(j, h) for h in halves(chi)]", "todo += [(j, h) for h in halves(chi)[:1]]"),
    ("stack += [(h, p) for h in halves(D)]", "stack += [(h, p) for h in halves(D)[:1]]"))


def load(source, name):
    module = types.ModuleType(name)
    sys.modules[name] = module
    exec(compile(source, name, "exec"), module.__dict__)
    return module


def mutant(args):
    source, old, new, n, seed = args
    if source.count(old) != 1:
        return None, "this text occurs %d times" % source.count(old)
    signal.signal(signal.SIGALRM, lambda *_: 1/0)        # a program with an error may subdivide for ever
    signal.alarm(300)
    try:
        T, rng, count = load(source.replace(old, new), "mutant"), np.random.default_rng(seed), Count()
        for part in (test_outer, test_tide, test_inner, test_coverage):
            part(T, n, rng, count)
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
    with open(os.path.join(HERE, "theorem4.py"), encoding="utf-8") as file:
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
