"""Direct check of the summation formulas of Step 2: (M23) (both), and Re[n(z,t) conj n(z,t-1)] = Re[n(z,tau0) conj n(z,tau0-1)] + 2 Re z sum |n|^2/tau (line 737),
with independent values of m, n at every tau (closed forms checked against quadrature in pie_m11.py / pie_axis.py), derivatives by central differences in 400-bit arithmetic."""
import sys, math, random
sys.argv = ['x', '12.6']
import pie_axis as A
from flint import acb, arb, ctx
ctx.prec = 400; I = acb(0, 1); pi = acb.pi(); R = random.Random(2); h = arb(2)**-90
def m(y, tau): z = I*y; return ((I*pi*tau/2).exp()*A.bcl(z, tau)-(-I*pi*tau/2).exp()*A.bcl(-z, tau))/(2*I)
def n(z, t): return (1+z).gamma()*t.rgamma()*acb(-1).hypgeom_2f1(z, -t, 1+z-t, regularized=True)        # = sin(pi t)A_-(-z,t)/pi
w = [0]*4
for _ in range(12):
    t = R.uniform(5, 30); y = acb(R.uniform(1, 1.1*t)); tau0 = t-math.ceil(t-2); K = int(round(t-tau0)); taus = [acb(tau0)+k for k in range(K)]
    mu = lambda x: m(y, x); dy = lambda x: (m(y+h, x)-m(y-h, x))/(2*h); dt = lambda x: (m(y, x+h)-m(y, x-h))/(2*h); T = acb(tau0)+K
    br = lambda d, x: d(x)*mu(x-1)-d(x-1)*mu(x)
    S1 = sum((mu(x)**2/x for x in taus), acb(0)); S2 = sum((mu(x)**2/x**2 for x in taus), acb(0)); rel = lambda a, b: float(abs(a-b)/(abs(a)+abs(b)))
    w[0] = max(w[0], rel(br(dy, T)-br(dy, acb(tau0)), 2*S1)); w[1] = max(w[1], rel(br(dt, T)-br(dt, acb(tau0)), -2*y*S2))
    w[2] = max(w[2], rel(mu(T)+mu(T-2), 2*y/(T-1)*mu(T-1)))
    z = acb(R.uniform(0, 3), R.uniform(-15, 15)); s = sum((abs(n(z, x))**2/x for x in taus), acb(0)); L = (n(z, T)*n(z, T-1).conjugate()).real-(n(z, acb(tau0))*n(z, acb(tau0)-1).conjugate()).real
    w[3] = max(w[3], float(abs(L-2*z.real*s.real)/(abs(L)+abs(2*z.real*s.real))))
print('12 random (t,y), (t,z): relative defect of (M23) first %.1e, second %.1e; recurrence (M9) %.1e; identity of line 737: %.1e' % tuple(w))
