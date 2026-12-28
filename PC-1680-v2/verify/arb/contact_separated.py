"""Second proof of (S5)(a) (sec. 5.8): the null contact from the separated form (6.2) of P.  Only functions of one variable; about 1 s.
The program starts from the metric functions F, G, H, J of [PS, (1)-(3)] below.  It reads no file and imports no other program.

(I)  Exact, in Z[x, y, u, w] with u and w = sqrt t independent.  k = 2 dphi - dpsi annihilates d/dt, so P = k^T B^-1 k, where B is the (phi, psi) block
     of the metric without the square of (dt + omega).  With k_PS = 1 this gives P = PN (x-y)^2 / (4 G(x) |G(y)| H(x,y)),  PN = 4 b22 + 4 b12 + b11,
     b = (x-y)^2 (1-nu)^2 H(y,x) B  (mostly plus).  With Durkee's polynomials alpha, beta, gamma put
         U0 = beta - 4 gamma - 4 alpha,   V0 = -alpha - 4 gamma + 4 beta,   G(z) = (1-z^2)(1+uz)(1+utz),   y = -1-cj,  c = (1-u)/u.
     Then PN = 2 [ U0(x) |G(y)| + V0(y) G(x) ], and
         u^4 V0(-1/u) = -u^2 (1-u^2)(1-u^2 t^2) (2u(1+t) - w(1+u^2))^2,  which is 0 on the curve of the seeds.
     So there V0(y) = (1+uy) V1(y) with a cubic V1, and at all points with |x| < 1, 0 < j <= 1 the function P is a positive multiple of the
     following sum.  (Positive because H(x,y) > 0; this is part of (S1), proved by ../verify/verify_seed_positivity.py and not checked here.)
         f_t(x) + g_t(j),    f = U0(x)/((1-x^2)(1+ux)(1+utx)),    g = V1(y)/(cj(2+cj)(1+uty)).
(II) Ball arithmetic, for all t in That = [t0-.57/4096-1e-29, t0+1e-29], with x0, j0, t0 as below (in the text: T, x, j, t with a hat):
     (a) f_t(x) > f_t(x0) if |x-x0| >= .02 (|x| < 1),  g_t(j) > g_t(j0) if |j-j0| >= .03 (0 < j <= 1);
     (b) f_t'' > 0 on |x-x0| <= .02,  g_t'' > 0 on |j-j0| <= .03;
     (c) d_t f_t(x) + d_t g_t(j) < 0 for all these x, j;
     (d) m(t) = min f_t + min g_t is positive at t0-1e-29 and negative at t0+1e-29.
     By (a), (b) each function has exactly one minimum point, and it is nondegenerate.  By (c) m decreases.  So m has exactly one zero t_* in That, |t_*-t0| < 1e-29.
The idea and a first program are due to reviewer F (../../reviews/review_full_F_final.md, K5); reviewer C had used the separated form before for everything except
the existence of the contact (../../reviews/review_changes_C_round2.md, Section 2).  This program is written anew."""
import sys, time
if not __debug__: sys.exit("contact_separated.py: assertions are switched off (python -O or PYTHONOPTIMIZE); the checks would be meaningless")
import flint
from flint import arb, arb_series, fmpz_mpoly_ctx
X0, J0, T_0 = "-0.266270940680475234471623757", "0.634977326662404954176291670", "0.945850540797048463206139246798"
DX, DJ, EPS = "0.02", "0.03", "1e-29"

def alpha(la, nu, one):                                    # coefficients of z^0 ... z^4 (Durkee, arXiv:0812.0235, sec. 2.1)
    a = [-(one+la*la)-nu*(one-nu), la*(2-3*nu), -(one-la*la)]; return [nu*c for c in (a[0], a[1], a[2]-a[0], -a[1], -a[2])]
def beta(la, nu, one):
    return [one+la*la, la*(one+(one-nu)*(one-nu)), -nu*(2*la*la+nu*(one-nu)), -la*nu*nu*(3-2*nu), -nu*nu*(one-la*la+nu*(one-nu))]
def gamma(la, nu, rn, one):                                # rn = sqrt(nu)
    a = [la, -(one-nu*nu), -la*nu]; return [la*rn*c for c in (a[0], a[1], a[2]-a[0], -a[1], -a[2])]
def potentials(u, w, one):
    t = w*w; la = u*(one+t); nu = u*u*t; a, b, g = alpha(la, nu, one), beta(la, nu, one), gamma(la, nu, u*w, one)
    return [b[i]-4*g[i]-4*a[i] for i in range(5)], [-a[i]-4*g[i]+4*b[i] for i in range(5)]
def horner(c, z):
    s = c[-1]
    for a in reversed(c[:-1]): s = s*z+a
    return s

def exact_part():
    ctx = fmpz_mpoly_ctx.get(['x', 'y', 'u', 'w'], 'degrevlex'); x, y, u, w = ctx.gens(); one = ctx.constant(1); t = w*w; la = u*(1+t); nu = u*u*t
    def G(z): return (1-z*z)*(1+la*z+nu*z*z)                # = (1-z^2)(1+uz)(1+utz)
    def H(a, b): return 1+la**2-nu**2+2*la*nu*(1-a*a)*b+2*a*la*(1-b*b*nu*nu)+a*a*b*b*nu*(1-la**2-nu**2)
    def J(a, b): return (1-a*a)*(1-b*b)*la*u*w*(1+la**2-nu**2+2*(a+b)*la*nu-a*b*nu*(1-la**2-nu**2))                                         # without 1/((x-y)(1-nu)^2)
    def F(a, b):                                            # without 1/((x-y)^2(1-nu)^2)
        return (G(a)*(1-b*b)*(((1-nu)**2-la**2)*(1+nu)+b*la*(1-la**2+2*nu-3*nu**2))
                + G(b)*(2*la**2+a*la*((1-nu)**2+la**2)+a*a*((1-nu)**2-la**2)*(1+nu)+a**3*la*(1-la**2-3*nu**2+2*nu**3)-a**4*(1-nu)*nu*(-1+la**2+nu**2)))
    b11, b22, b12 = -2*F(x, y), 2*F(y, x), -2*(x-y)*J(x, y); PN = 4*b22+4*b12+b11
    assert b11*b22-b12*b12 == -4*(1-nu)**2*G(x)*G(y)*H(x, y)*H(y, x), "determinant of the angular block"
    U0, V0 = potentials(u, w, one); first = PN == 2*(horner(V0, y)*G(x)-horner(U0, x)*G(y))
    second = sum((V0[k]*(-1)**k*u**(4-k) for k in range(5)), ctx.constant(0)) == -u*u*(1-u*u)*(1-u*u*t*t)*(2*u*(1+t)-w*(1+u*u))**2
    return bool(first), bool(second)

def hull(a, b): m = ((a+b)/2).mid(); return m+arb(0, arb.max(abs(b-m), abs(a-m)).upper())
class Curve:
    """f_t and g_t for t in a ball (or a series in t): numerators and denominators"""
    def __init__(self, t, one):
        w = t.sqrt(); q = 2*(one+t); self.u = u = 2*w/(q+(q*q-4*t).sqrt()); self.ut = u*t; self.c = (one-u)/u; self.U0, V0 = potentials(u, w, one); self.one = one
        v = [V0[0]]                                         # division of V0 by 1+uy; the remainder is exactly 0 by (I)
        for i in range(1, 4): v.append(V0[i]-u*v[-1])
        self.V1 = v; self.rem = V0[4]-u*v[3]
    def f(self, x): return horner(self.U0, x), (self.one-x*x)*(self.one+self.u*x)*(self.one+self.ut*x)
    def g(self, j): cj = self.c*j; y = -self.one-cj; return horner(self.V1, y), cj*(2+cj)*(self.one+self.ut*y)
quot = lambda nd: nd[0]/nd[1]
def outside(F, lo, hi, z0, d, ref):
    """num - ref*den > 0 on [lo, hi] without the open interval |z-z0| < d.  Since den > 0 off the end points, num/den > ref there."""
    st = [(arb(lo), arb(hi), 0)]; n = 0
    while st:
        a, b, k = st.pop()
        if a > z0-d and b < z0+d: continue
        num, den = F(hull(a, b))
        if num-ref*den > 0: n += 1; continue
        assert k < 50, "no proof near %s" % a.str(10); m = ((a+b)/2).mid(); st += [(a, m, k+1), (m, b, k+1)]
    return n
def jet(F, z): s = quot(F(arb_series([z, 1], prec=3))); return s[0], s[1], 2*s[2]
def minimum(F, z):
    """the critical point of the function F near z (interval Newton step on a ball of radius 1e-20) and the value there"""
    z0 = z
    for _ in range(6): _, d1, d2 = jet(F, z); z = (z-d1/d2).mid()
    r = arb("1e-20"); d1 = jet(F, z)[1]; d2 = jet(F, z+arb(0, r))[2]; N = z-d1/d2; assert bool(abs(N-z) < r) and bool(abs(N-z0) < arb("0.01")); return N, quot(F(N))

def ball_part(pieces=24, cells=40, verbose=True):
    flint.ctx.prec = 160; flint.ctx.cap = 3; one = arb(1); x0, j0, t0, dx, dj, eps = (arb(s) for s in (X0, J0, T_0, DX, DJ, EPS)); ta, tb = t0-arb("0.57")/4096-eps, t0+eps; n = 0; worst = None
    for q in range(pieces):
        T = hull(ta+(tb-ta)*q/pieces, ta+(tb-ta)*(q+1)/pieces); C = Curve(T, one); assert C.rem.contains(0)
        n += outside(C.f, -1, 1, x0, dx, quot(C.f(x0)).upper())+outside(C.g, 0, 1, j0, dj, quot(C.g(j0)).upper())                         # (a)
        Ct = Curve(arb_series([T, 1], prec=2), arb_series([1], prec=2)); top = []
        for F, Ft, z0, d in ((C.f, Ct.f, x0, dx), (C.g, Ct.g, j0, dj)):
            cs = [hull(z0-d+2*d*i/cells, z0-d+2*d*(i+1)/cells) for i in range(cells)]
            assert all(jet(F, z)[2] > 0 for z in cs), "(b)"
            dt = [quot(Ft(arb_series([z], prec=2)))[1].upper() for z in cs]; m = dt[0]
            for v in dt: m = arb.max(m, v)
            top.append(m)
        s = top[0]+top[1]; assert s < 0, "(c)"; worst = s if worst is None else arb.max(worst, s)
    m = []
    for t in (t0-eps, t0+eps): C = Curve(t, one); m.append(minimum(C.f, x0)[1]+minimum(C.g, j0)[1])
    assert m[0] > 0 and m[1] < 0, "(d)"
    C = Curve(t0+arb(0, eps), one); xs, js = minimum(C.f, x0)[0], minimum(C.g, j0)[0]                                                      # contact point, for t_* in the ball
    assert abs(xs-x0) < arb("1e-26") and abs(js-j0) < arb("1e-26")
    if verbose:
        print("(a) f > f(x0) for |x-x0| >= %s and g > g(j0) for |j-j0| >= %s, all t in That: proved (%d intervals)\n(b) f'' > 0 and g'' > 0 in between: proved" % (DX, DJ, n))
        print("(c) d_t f + d_t g < %s for these x, j: proved\n(d) m(t0-1e-29) = %s > 0 > m(t0+1e-29) = %s: proved" % (worst.str(4), m[0].str(4), m[1].str(4)))
        print("=> (S5)(a) with t_* = %s +- 1e-29, x_* = %s +- 1e-26, j_* = %s +- 1e-26" % (T_0, X0, J0))
    return True
if __name__ == "__main__":
    s = time.time(); e = exact_part(); print("(I) PN = 2[U0(x)|G(y)| + V0(y)G(x)]: %s;  V0(-1/u) = 0 on the curve: %s" % e); assert all(e); ball_part(); print("contact_separated: passed (%.1f s)" % (time.time()-s))
