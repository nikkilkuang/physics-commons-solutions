"""Proposition 4.6 of solution.md without Arb (python-flint is not imported).

Step 1.  The contraction criterion at omega_0 = double(0.885).  The function verify() of the referee's program review1_computer_code/ind_midrad.py (own
         midpoint-radius arithmetic on doubles with a-priori rounding bounds, exponentials from mpmath) is applied to a very short cell [omega_0, omega_0+2^-30].
         Its left centre is the centre of node 0 of data/centers.json, its right centre is moved along the slope of the first cell.  At t = 0 this gives a ball of
         radius r about the centre of node 0 that contains exactly one zero of H(.; omega_0).  The ball of the first cell of the mesh at omega_0, which
         ind_midrad.py verifies too, has the same centre and a larger radius, so it contains the same zero x(omega_0) = (tau, s, z).
Step 2.  With the interval arithmetic of mpmath (mpmath.iv, 40 digits): |tau-tau_0| <= r/16, |s-s_0| <= r/8, and for 0 < s < 1 and fixed s replacing z by the centre
         changes y(theta) by at most max(sqrt s, s) sum|u_k| <= r/2, see (4.9).  A change of sign of y from - to + encloses the upward zero theta_0, and
         X(-1)+a_* = a_*+log(1+y(theta_0-omega_0)),  a_* = omega_0/tau.
usage: python3 junction_without_arb.py <centers.json> <folder of ind_midrad.py>"""
import sys
sys.path.insert(0, sys.argv[2])
import ind_midrad as R
from mpmath import mp, mpf, iv
assert 'flint' not in sys.modules
mp.prec = 150; iv.dps = 40
nodes, Ns = R.load(sys.argv[1]); (oa, ta, sa, za), (ob, tb, sb, zb) = nodes[0], nodes[1]
assert oa == mpf(0.885)                                                      # the double-precision number
# --- Step 1
first = R.verify(nodes[0], nodes[1], Ns[0], False); assert first['okC'] and first['okD'] and first['okS']
delta = mpf(2)**-30; q = float(delta/(ob-oa)); m = max(len(za), len(zb)); za_, zb_ = [list(z)+[0j]*(m-len(z)) for z in (za, zb)]
right = (oa+delta, ta+q*(tb-ta), sa+q*(sb-sa), [complex(1)]+[a+q*(b-a) for a, b in zip(za_[1:], zb_[1:])])
tiny = R.verify(nodes[0], right, Ns[0], False); assert tiny['okC'] and tiny['okS']
r = tiny['r']; assert 0 < r < first['r']
print('first cell of the mesh: Z = %.4f, radius %.3e;   short cell: Z = %.4f, Y0 = %.3e, radius r = %.3e' % (first['Z'], first['r'], tiny['Z'], tiny['Y0'], r))
# --- Step 2
I = iv.mpf; rr = I(r); om = I(oa); ball = lambda c, e: I(c)+I([-1, 1])*e
tau, s = ball(ta, rr/16), ball(sa, rr/8); assert tau.a > 0 and s.a > 0 and s.b < 1
a = om/tau
def y(theta):
    """enclosure of y(theta) for all points theta of the interval and all points of the ball"""
    odd, even = I(0), I(0)
    for k, z in enumerate(za, 1):
        term = 2*(I(z.real)*iv.cos(k*theta)-I(z.imag)*iv.sin(k*theta))
        if k % 2: odd += term
        else: even += term
    return iv.sqrt(s)*odd+s*even+I([-1, 1])*rr/2
lo, hi = mpf(5), mpf(6)                                                      # bisection with the midpoints, only to find a candidate
assert y(I(lo)).b < 0 < y(I(hi)).a
for _ in range(60):
    c = (lo+hi)/2; v = y(I(c))
    if v.mid < 0: lo = c
    else: hi = c
h = mpf(2)*r; left, rightpt = lo-h, hi+h; yl, yr = y(I(left)), y(I(rightpt)); assert yl.b < 0 < yr.a
theta = I([left, rightpt]); w = 1+y(theta-om); assert w.a > 0
X1 = iv.log(w)+a
f = lambda v, d=12: '[%s, %s]' % (mp.nstr(mpf(v.a), d), mp.nstr(mpf(v.b), d))
print('y(left end) =', f(yl, 4), '< 0 <', f(yr, 4), '= y(right end)')
print('tau      in', f(tau)); print('s        in', f(s)); print('a_*      in', f(a)); print('theta_0  in', f(theta)); print('X(-1)+a_* in', f(X1, 8))
assert a.a > 3 and mpf(X1.b) < mpf('0.0495') and mpf(X1.a) > 0
assert 'flint' not in sys.modules
print('VERIFIED without Arb: a_* > 3 and 0 < X(-1)+a_* < 0.0495')
