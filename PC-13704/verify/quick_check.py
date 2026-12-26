#!/usr/bin/env python3
"""START HERE: the main result and the coefficient table of README.md from scratch, by numerical integration and a linear fit.

usage: python3 quick_check.py [|u| b]     default: 4 5      (about 12 seconds)
       |u| = (R2/L)^2 is the size of the final sphere, b = R1/R2 >= 2 pi/sqrt(3) = 3.6276 the length of the circle. The table holds for
       |u| > 4/3; this script needs in addition that the fifth saddle is lighter than the end points (true for |u| >= 2).

Every size. With the measure of arXiv:2112.00919, (1+u n^2) n^-2 (1-n/n_p)^(-3/2), the main result holds for every R2>0. The first lines test it at R2=1/sqrt(Lambda), |u|=1/3,
        the size at which that paper selects its contour. No contour has to be moved: this measure changes its sign on a turn around n_p, so the two halves of DHL's real
        cycle cancel beyond n_p, and the cycle is half of a loop: from n=0 (along -i) out to |n|=2|n_p|, once around, and back. For l -> iL the point n_p turns through Re n<0
        and does not meet the loop if its straight part is at arg n > -pi/2. So one fixed loop gives the integral in AdS and in dS.

Step 1. Each AdS integral  Z(u) = int dn exp[kappa F(n,u)],  u = R2^2/l^2 > 0,  is continued to  u = -|u|  by turning the phase of u
        from 0 to -pi in small steps. At every step the old and the new contour are both evaluated at the new u. If the two values
        agree, no singularity has been crossed, and the new value is the analytic continuation along l -> iL.
        The other path, l -> -iL, is its mirror image: F(-n*,u*)=F(n,u)*, so Z(l->-iL) = -[Z(l->iL)]* with the two halves of DHL's cycle exchanged.
        Main result (Theorem 1(b)): Z(l->iL)-Z(l->-iL) equals the integral over a closed contour around n=0, the no-boundary integral. With Z_AdS=i Z,
        which is real in AdS for DHL's real cycle, this reads  Psi_NB = 2 Im Z_AdS  after continuation along l -> iL.
Step 2. In dS the contour is replaced by one on which the integrand is never large. The integral is again shown to be the same.
        It is then evaluated at 24 values of K = L^2/(G hbar)  (kappa = K |u|/8).
Step 3. The 24 numbers are fitted by  c_1 S_1(K) + c_2 S_2(K) + c_3 S_3(K) + c_4 S_4(K),  where S_i is the contribution of the i-th complex
        saddle,  S = exp[kappa F] sqrt(2 pi/(-kappa F'')) (1 + a_1/K + a_2/K^2 + ... ),  with the known a_1, a_2, ... up to the smallest term.
        |c_i| is the coefficient in the table.
        Two rows are not in that table: the sum of the two paths, 2 Re Z_AdS, which contains all four saddles, and a control, a contour that
        returns to n=0 instead of running to infinite lapse (Section 2, remark on finite boundaries).
The trace T of (4i) needs no step 1: it is an integral over 0<=r_+<=R2 of a function that is entire in u, so its continuation is found by inserting u=-|u|.
        It is fitted to the saddles of the lapse integral with the measure (1/n)(1-n/n_p)^(-1/2), for which |c_i| is again the coefficient in the table.
Not used: steepest-descent contours, intersection numbers, Stokes lines, Airy functions, or any other file of this directory."""
import sys, time
import numpy as np
import mpmath as mp

U, b = (float(sys.argv[1]), float(sys.argv[2])) if len(sys.argv) > 2 else (4.0, 5.0)
assert U > 4/3 and b >= 2*np.pi/np.sqrt(3), 'outside the region of the theorem'
T0 = time.time(); pi = np.pi; mp.mp.dps = 50


# ================================================================ the integrals
def F(n, u, pi=mp.pi):
    """exponent of the lapse integral, equation (1); n is the lapse divided by R2"""
    return 1j*b*((3*u+4)*u*b*n**4-8j*pi*(u+1)*n**3-6*u*b*n**2+8j*pi*n-b)/(n**2*(u*b*n-2j*pi))


def radius(n, u):
    """horizon radius r_+/R2 of the geometry with lapse n, equation (2e)"""
    return -b*(1+u*n**2)/(2*n*(u*b*n-2j*mp.pi))


def redshift(x, sqrt=mp.sqrt):
    """v=sqrt(f(R2)) for a black hole with r_+/R2=x in dS, equation (2c), on the branch v=-i sigma for 0<x<1, continued to Im x>0"""
    return -1j*sqrt(1-x)*sqrt(U*(1+x+x*x)-1)


class Lapse:                                                # int dn exp(kappa F)
    def __init__(self, u): self.u = u; self.singular = (0, 2j*pi/(u*b))
    def exponent(self, n, exact): return F(n, self.u, mp.pi if exact else pi)
    def measure(self, n, exact): return 1


class Energy:                                               # int dsigma exp{k(pi x^2+b v)}, k=K|u|, sigma=i v: the first half of the energy form (2d), (4c)
    singular = (1, -.5+1j*np.sqrt(.75-1/U+0j), -.5-1j*np.sqrt(.75-1/U+0j))
    def exponent(self, x, exact): return (mp.pi if exact else pi)*x*x+b*redshift(x, mp.sqrt if exact else np.sqrt)
    def measure(self, x, exact): return 1j*(1-3*U*x*x)/(2*redshift(x, mp.sqrt if exact else np.sqrt))


def trace(k):
    """the trace (4i) in dS from its definition, 2 pi sqrt(k) int_0^1 dx exp(pi k x^2) I_0(k b v), k=R2^2/(G hbar); x=1-y^2 and I_0(-i s)=J_0(s)"""
    y = (1+NODES)/2; return 2*pi*k**.5*np.sum(WEIGHTS*y*np.exp(pi*k*(1-y*y)**2)*[float(mp.besselj(0, k*b*t*np.sqrt(U*(3-3*t*t+t**4)-1))) for t in y])


def K0(w):
    """exp(w) K_0(w), double precision: asymptotic series up to the term 13 for |w|>70, mpmath otherwise"""
    if min(abs(w)) < 70:
        with mp.workdps(18): return np.array([complex(mp.exp(z)*mp.besselk(0, z)) for z in map(mp.mpmathify, w)])
    t = total = np.ones_like(w)
    for m in range(1, 14): t = -t*(2*m-1)**2/(8*m*w); total = total+t
    return total*np.sqrt(pi/(2*w))


def trace_over_saddle(C, ks):
    """the same trace as twice the real part of 2 i sqrt(k) int dx exp(pi k x^2) K_0(-k b v) over a contour C from x=0 to a point x>1 on which the integrand is never large
    (I_0(z)=(i/pi)[K_0(-z)-K_0(z)]; for x>1 the integrand is imaginary); double precision is enough here"""
    total = np.zeros(len(ks)); I = Energy()
    for p, q, a, c in panels(C, I, max(ks), 45):
        x, dx = point(p, q, a+(c-a)*(1+NODES)/2); v = redshift(x, np.sqrt)
        total += [2*np.sum(WEIGHTS*(c-a)/2*dx*2j*k**.5*np.exp(k*(pi*x*x+b*v))*K0(-k*b*v)).real for k in ks]
    return total


# ================================================================ integration along a contour, given as a list of points (modulus, argument)
def point(p, q, t, expi=lambda a: np.exp(1j*a)):
    """point and derivative on the line from p to q in the variables (modulus, argument), 0<=t<=1"""
    r, e = p[0]+(q[0]-p[0])*t, expi(p[1]+(q[1]-p[1])*t)
    return r*e, ((q[0]-p[0])+1j*r*(q[1]-p[1]))*e


def panels(C, I, k, cut):
    """divide a contour into panels on which the exponent changes by less than 12 and which are short compared with the distance to a singularity"""
    out = []; value = lambda z: k*complex(I.exponent(z, False)) if z != 0 or 0 not in I.singular else -np.inf        # the lapse integrand vanishes at n=0
    for p, q in zip(C[:-1], C[1:]):
        todo = [(0., 1.)]
        while todo:
            assert len(todo) < 200, 'the integrand is not continuous on this contour'
            a, c = todo.pop(); z = [complex(point(p, q, t)[0]) for t in (a, (a+c)/2, c)]; g = [value(x) for x in z]; zero = -np.inf in g
            if (not zero and abs(z[2]-z[0]) > .5*min(abs(z[1]-s) for s in I.singular)) or (max(np.real(g)) >= -cut and (zero or abs(g[1]-g[0])+abs(g[2]-g[1]) > 12)):
                todo += [((a+c)/2, c), (a, (a+c)/2)]
            elif max(np.real(g)) >= -cut:                   # otherwise negligible: the integrand decays towards n=0 and towards infinity
                out.append((p, q, a, c))
    return out


NODES, WEIGHTS = np.polynomial.legendre.leggauss(30)
def gauss():
    """the same nodes and weights on [0,1] with 50 digits"""
    out = []
    for x in map(mp.mpf, NODES):
        for _ in range(6):
            p0, p1 = mp.mpf(1), x
            for j in range(2, 31): p0, p1 = p1, ((2*j-1)*x*p1-(j-1)*p0)/j
            d = 30*(x*p1-p0)/(x*x-1); x -= p1/d
        out.append(((1+x)/2, 1/((1-x*x)*d*d)))
    return out
NODES50 = gauss()


def integral(C, I, k):
    """the integral at one k in double precision"""
    total = 0
    for p, q, a, c in panels(C, I, k, 45):
        z, dz = point(p, q, a+(c-a)*(1+NODES)/2); total += np.sum(WEIGHTS*(c-a)/2*dz*I.measure(z, False)*np.exp(k*I.exponent(z, False)))
    return total


def integrals(C, I, kmin, dk, nk):
    """the integral at k=kmin+j dk, j=0..nk-1, with 50 digits"""
    total = [mp.mpc(0)]*nk
    for p, q, a, c in panels(C, I, kmin+dk*(nk-1), 70):
        for x, w in NODES50:
            z, dz = point(p, q, a+(c-a)*x, mp.expj); v = I.exponent(z, True); e = mp.exp(kmin*v)*dz*I.measure(z, True)*w*(c-a); s = mp.exp(dk*v)
            for j in range(nk):
                total[j] += e; e *= s
    return total


# ================================================================ the five saddles in dS: zeros of F'
u = mp.mpf(-U)
P, Q = [(3*u+4)*u*b, -8j*mp.pi*(u+1), -6*u*b, 8j*mp.pi, -b], [u*b, -2j*mp.pi, 0, 0]
mul = lambda A, B: [sum(A[i]*B[k-i] for i in range(len(A)) if 0 <= k-i < len(B)) for k in range(len(A)+len(B)-1)]
der = lambda A: [c*(len(A)-1-i) for i, c in enumerate(A[:-1])]
numerator = [x-y for x, y in zip(mul(der(P), Q), mul(P, der(Q)))]
saddle = {}
for n in mp.polyroots(numerator[:-1], maxsteps=500, extraprec=400):
    z = radius(n, u)*mp.sqrt(U)                             # r_+/L
    saddle['fifth' if abs(z.imag) < 1e-20 else ('N' if z.imag > 0 else 'Nbar')+('+' if z.real > 0 else '-')] = n
names = ['N+', 'N-', 'Nbar-', 'Nbar+']; weight = {s: mp.re(F(n, u))*U/8 for s, n in saddle.items()}
print(f'final S1 x S2 with |u|=(R2/L)^2={U:g}, b=R1/R2={b:g}. Saddles: horizon radius, and growth rate of log|Psi| with K=L^2/(G hbar):')
for s in names+['fifth']:
    print(f'   {s:6s} r_+/L = {mp.nstr(radius(saddle[s], u)*mp.sqrt(U), 7):26s} {mp.nstr(weight[s], 6)}')
if weight['fifth'] > 0:
    sys.exit('here the fifth saddle is heavier than the end points; use larger |u| or b (this point is covered by check_canonical_finite.py and check_no_boundary.py)')
Kmin = 26/float(weight['N+'])

# ================================================================ contours
eps, rp = U**-0.5, 2*pi/(U*b)                               # |n| at the point r_+=0, and at the singularity n_p=2 pi i/(u b)
r1, off = min(eps, rp)/2, 0.6                               # a radius below both, and the angle by which contours keep clear of n_p


def rotating(name, phi, k):
    """contours at u=|u| exp(-i phi); phi=0 is AdS, phi=pi is dS. n_p sits at the angle pi/2+phi."""
    def from_zero(start, end):                              # leave n=0 in the direction `start`, turn to the angle `end`, stop at |n|=eps
        if abs(end-start) <= off:
            return [(0, start), (r1, start), (r1, end), (eps, end)]
        s = start+np.copysign(off, end-start); return [(0, start), (r1, start), (r1, s), (eps, s), (eps, end)]
    if name == 'canonical':                                 # from n=0 (along -i) to the point r_+=0, n_s=-i/sqrt(u)
        return from_zero(-pi/2, -pi/2+phi/2)
    left = name == 'DHL, left'                              # from n=0 (along -i) to infinity, passing n_p on its left or right in AdS
    start, turn = (3*pi/2 if left else -pi/2), pi/2+phi+(off if left else -off)
    q = 4+3*U*np.exp(-1j*phi); valley = pi/2-np.angle(q) if phi < pi else 3*pi/2     # F ~ i b q n at infinity
    R = 2*max(eps, rp); return from_zero(start, turn)+[(R, turn), (2*R, valley), (2*R+130/(k*b*abs(q)), valley)]


pol = lambda n: (abs(complex(n)), float(np.angle(complex(n)))); mirror = lambda C: [(r, pi-t) for r, t in C]            # n -> -conj(n)
def in_dS(name, k):
    """contours in dS on which the integrand is never large, given by the points that they visit"""
    Np, Nm = complex(saddle['N+']), complex(saddle['N-']); far = Nm+(eps+60/(k*b*(3*U-4)))*(1-1j)
    if name == 'energy form':                               # in the plane of x=r_+/R2, from 0 to a point x>1 where the exponent is lowest
        return [(0, pol(radius(Np, u))[1]), pol(radius(Np, u)), pol(1+.5j), (float(abs(radius(saddle["fifth"], u))), 1e-9)]        # end just above the real axis, where v<0
    start = [(0, -pi/2), (abs(complex(saddle['fifth'])), -pi/2)]+([(2.5*rp, -pi/6)] if 2.5*rp < .6*eps else [])+[pol(Np-.2*eps*np.exp(.25j*pi)), pol(Np)]
    if name == 'canonical':
        return start+[(eps, 0)]
    if name == 'no-boundary':
        half = in_dS('bent', k); return half+mirror(half)[::-1]
    if name == 'bent':                                      # from n=0 (along -i) through Re n>0 back to n=0 (along +i)
        return start+[(eps, 0), (eps, pi/2), (0, pi/2)]
    if name == 'DHL, left':
        return start+[pol((Np+Nm)/2+.5j*abs(Nm-Np)), pol(Nm), pol(far)]
    return start+[(eps, 0), (eps, pi)]+mirror([pol(Nm), pol(far)])


# ================================================================ the main result for every size, with the measure of arXiv:2112.00919
class Paper(Lapse):
    def measure(self, n, exact): return (1+self.u*n*n)/(n*n)*(1-n*self.u*b/(2j*pi))**-1.5             # principal branch: the sign changes where n/n_p > 1 is crossed
def half_loop(I, k, cross):
    """half of the loop integral; `cross` is the angle at which the circle crosses the cut of the principal branch, and from there on the sign is reversed (the way back counts as +)"""
    r = pi/(abs(I.u)*b); s = -pi/2+off; leg = integral([(0, -pi/2), (r, -pi/2), (r, s), (4*r, s)], I, k)
    return leg+(integral([(4*r, s), (4*r, cross)], I, k)-(integral([(4*r, cross), (4*r, s+2*pi)], I, k)))/2
U1, k1 = 1/3, .125; ads, ds = 1j*half_loop(Paper(U1), k1, pi/2), 1j*half_loop(Paper(-U1), k1, 3*pi/2); r = pi/(U1*b); ring = integral([(r, -pi/2), (r, 3*pi/2)], Paper(-U1), k1)
print(f'every size: R2=1/sqrt(Lambda) (|u|=1/3), b={b:g}, K={8*k1/U1:g}, measure of arXiv:2112.00919 on both sides: 2 Im Z_AdS = {2*ds.imag:.12g}; closed contour around n=0: {ring.real:.12g}; relative difference {abs(2*ds.imag-ring)/abs(ring):.1e}   (Im/Re of Z_AdS in AdS: {abs(ads.imag/ads.real):.1e})')

# ================================================================ step 1. The deformation does not depend on K, so K is taken so small that the integrand stays below e^12
STEPS = 40; phis = [pi*(1-(1-j/STEPS)**1.5) for j in range(STEPS+1)]; dS = Lapse(-U); original = {}; cycles = ('canonical', 'DHL, left', 'DHL, right')
circle = [(r1, j*pi/4) for j in range(-2, 7)]               # around n=0, with n_p outside
top = lambda C, v: max(np.max(np.real(F(point(p, q, np.linspace(.01, 1, 50))[0], v, pi))) for p, q in zip(C[:-1], C[1:]))
k0 = 12/max([top(rotating(name, f, 1), U*np.exp(-1j*f)) for name in cycles for f in phis]+[top(circle, -U)])
for name in cycles:
    worst = 0
    for old, new in zip(phis[:-1], phis[1:]):
        I = Lapse(U*np.exp(-1j*new)) if new < pi else dS; A, B = rotating(name, old, k0), rotating(name, new, k0)
        if name == 'canonical':
            A = A+[B[-1]]                                   # the end point r_+=0 moves with u
        x, y = integral(A, I, k0), integral(B, I, k0); worst = max(worst, abs(x-y)/abs(y))
    original[name] = y; print(f'step 1: {name:12s} from AdS to dS in {STEPS} steps, largest relative mismatch of neighbouring contours {worst:.1e}')
# For the energy form nothing has to be deformed: its contour 0<=r_+<=R2 never meets a singularity. In dS it is the elementary real integral (4c),
# 2 int_0^R2 dr (-dsigma/dr) exp(pi r^2/(G hbar)) cos(R1 R2 sigma/(G hbar)), sigma=sqrt|f(R2)|. Here r=R2(1-y^2):
y = (1+NODES)/2; root = np.sqrt(U*(3-3*y*y+y**4)-1); dsigma = root+y*y*U*(2*y*y-3)/root
original['energy form'] = np.sum(WEIGHTS*dsigma*np.exp(8*k0*pi*(1-y*y)**2)*np.cos(8*k0*b*y*root))
original['no-boundary'] = integral(circle, dS, k0); original['bent'] = integral([(0, -pi/2), (r1, -pi/2), (r1, 0), (r1, pi/2), (0, pi/2)], dS, k0); L, R, zero = original['DHL, left'], original['DHL, right'], original['no-boundary']; mirrored = [abs(integral([(r, pi-t) for r, t in rotating(p, 0, k0)], Lapse(U), k0)/integral(rotating(q, 0, k0), Lapse(U), k0)-1) for p, q in (cycles[1:], cycles[:0:-1])]
real = [(integral(rotating('DHL, left', f, k0), I, k0)+integral(rotating('DHL, right', f, k0), I, k0))*.5j for f, I in ((0, Lapse(U)), (pi, dS))]
print(f'main result at K={8*k0/U:.3g}: Z(l->iL)-Z(l->-iL) = {(L+R.conjugate()).real:.12g} (left half), {(R+L.conjugate()).real:.12g} (right half); 2 Im Z_AdS = {2*real[1].imag:.12g}; closed contour around n=0: {zero.real:.12g}; relative difference {max(abs(L+R.conjugate()-zero), abs(R+L.conjugate()-zero))/abs(zero):.1e}')
print(f'   (in AdS the mirror image of each half gives the other half: {max(mirrored):.1e}; Im/Re of Z_AdS in AdS: {abs(real[0].imag/real[0].real):.1e})')

# ================================================================ step 2
nK = 24; dK = Kmin/(nK-1); Ks = [Kmin+j*dK for j in range(nK)]; Z = {}
for name in original:
    en = name == 'energy form'; I, f = (Energy(), U) if en else (dS, U/8); small = integral(in_dS(name, 8*k0/U*f), I, 8*k0/U*f); small = 2*small.real if en else small
    print(f'step 2: {name:12s} contour over the saddles against the original one: relative difference {abs(small-original[name])/abs(original[name]):.1e}')
    Z[name] = integrals(in_dS(name, Kmin*f), I, Kmin*f, dK*f, nK)
    if en: Z[name] = [2*z.real for z in Z[name]]
small = trace_over_saddle(in_dS('energy form', 8*k0), [8*k0])[0]; print(f'step 2: {"trace T":12s} contour over the saddles against the definition: relative difference {float(abs(small/trace(8*k0)-1)):.1e}')
Z['trace'] = trace_over_saddle(in_dS('energy form', Kmin*U), [K*U for K in Ks])
Z['DHL, real'] = [(x+y)/2 for x, y in zip(Z['DHL, left'], Z['DHL, right'])]; Z['DHL, both'] = [2*z.real for z in Z['DHL, real']]; Z['DHL, sum'] = [2j*z.imag for z in Z['DHL, real']]; Z['canonical, both'] = [2*z.real for z in Z['canonical']]; Z['bent, real'] = [1j*z.imag for z in Z['bent']]


# ================================================================ step 3
def series(G, M, z, k, order=20):
    """contribution of the saddle z of int dz M exp(k G): sum over m of Gamma(m+1/2) k^(-m-1/2) [t^2m] M(z+t) h(t)^(-m-1/2), h=(G(z)-G(z+t))/t^2, up to the smallest term"""
    g, mt = mp.taylor(G, z, 2*order+2), mp.taylor(M, z, 2*order); h = [-x for x in g[2:]]; a = []
    for m in range(order):
        s = -m-mp.mpf(1)/2; q = [h[0]**s]                   # q: coefficients of h^s (recursion of Miller)
        for i in range(1, 2*m+1): q.append(sum((s*j-(i-j))*h[j]*q[i-j] for j in range(1, i+1))/(i*h[0]))
        a.append(mp.gamma(m+mp.mpf(1)/2)*sum(mt[i]*q[2*m-i] for i in range(2*m+1)))
    def at(K):
        t = [a[m]/K**m for m in range(order)]; m = min(range(1, order), key=lambda i: abs(t[i])); return mp.exp(K*g[0])*sum(t[:m+1])/mp.sqrt(K)
    return [at(K) for K in k]


def fit(values, S):
    """least squares for the four coefficients, every row divided by the largest saddle; the end points and the fifth saddle are exponentially smaller"""
    A, B, big = mp.matrix(nK, 4), mp.matrix(nK, 1), max(weight.values())
    for i, K in enumerate(Ks):
        B[i] = mp.exp(-K*big)*values[i]
        for j, s in enumerate(names): A[i, j] = mp.exp(-K*big)*S[s][i]
    x = mp.qr_solve(A, B)[0]; return [float(abs(x[j])) for j in range(4)]


def energy_saddle(s):
    """the saddle s in the variable x=r_+/R2, with v on the branch that belongs to it"""
    x = radius(saddle[s], u); v = -1j*(1-x)/saddle[s]; V = lambda X: (lambda q: q if abs(q-v) < abs(q+v) else -q)(mp.sqrt((1-X)*(1+u*(1+X+X*X))))
    return series(lambda X: mp.pi*X*X+b*V(X), lambda X: (1+3*u*X*X)/(2*V(X)), x, [K*U for K in Ks])


lapse = {s: series(lambda n: F(n, u), lambda n: mp.mpf(1), saddle[s], [K*U/8 for K in Ks]) for s in names}; energy = {s: energy_saddle(s) for s in names}
gaussian = {s: series(lambda n: F(n, u), lambda n: 1/(n*mp.sqrt(1-n*u*b/(2j*mp.pi))), saddle[s], [K*U/8 for K in Ks]) for s in names}
table = [('no-boundary (arXiv:2112.00919)', 'no-boundary', (1, 0, 0, 1)), ('DHL, l->iL minus l->-iL', 'DHL, both', (1, 0, 0, 1)), ('canonical, l->iL minus l->-iL', 'canonical, both', (1, 0, 0, 1)), ('DHL, l->iL plus l->-iL', 'DHL, sum', (1, 1, 1, 1)), ('trace T, every path', 'trace', (1, 0, 0, 1)), ('one path, l->iL:', '', ()),
         ('canonical, lapse form', 'canonical', (1, 0, 0, 0)), ('canonical, energy form', 'energy form', (1, 0, 0, 1)), ('DHL, left half', 'DHL, left', (1, 1, 0, 0)), ('DHL, right half', 'DHL, right', (1, 0, 1, 0)),
         ('DHL, real cycle', 'DHL, real', (1, .5, .5, 0)), ('control: contour back to n=0, real', 'bent, real', (.5, 0, 0, .5))]
print(f'step 3: coefficients |c_s| from {nK} values of K between {Ks[0]:.1f} and {Ks[-1]:.1f}\n   {"contour":34s}'+''.join(f'{s:>10s}' for s in names)); dev = 0
for label, name, want in table:
    if not name: print('   '+label); continue
    c = fit(Z[name], {'energy form': energy, 'trace': gaussian}.get(name, lapse)); dev = max([dev]+[abs(x-w) for x, w in zip(c, want)])
    print(f'   {label:34s}'+''.join(f'{x:10.5f}' for x in c))
print(f'SUMMARY quick_check |u|={U:g} b={b:g}: largest deviation from the table of the text {dev:.1e}  [{time.time()-T0:.0f}s]')
