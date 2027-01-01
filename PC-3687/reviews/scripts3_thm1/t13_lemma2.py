"""T13: Lemma 2 for t in (-1/2,0): number of zeros of N_I(.,t) in |s|<R (argument principle, N_I itself, fine initial mesh)
   = number of real zeros found by sign changes; smallest zero < -1/2-1/tau;  bound (2.9) for f_0;
   and resultant / R_1,R_2 of 2.2 (exact)."""
import cmath, math
from flint import acb, arb, ctx, fmpq_poly, fmpq
from nz import NI
from fast import real_zeros, f0_real, H
ctx.prec = 200
def wind(t, R, n=700):
    tot = 0; bad = 0
    pts = [cmath.rect(R, 2*math.pi*(i+0.37)/n) for i in range(n+1)]
    f = lambda s: NI(acb(s.real, s.imag), acb(t))
    prev = f(pts[0])
    for p in pts[1:]:
        c = f(p); d = cmath.phase(complex(c/prev)); tot += d
        if abs(d) > 1.5: bad += 1
        prev = c
    return tot/(2*math.pi), bad
for t in (-0.46, -0.4, -0.3, -0.1):
    tau = t+0.5
    R = max(1.4/tau, 14) + 0.013
    # choose R with distance >=0.3 from the lattice points k-t
    k = round(R + t); R = k - t + 0.5
    z = real_zeros(t, R, ds=0.01)
    z = [x for x in z if abs(x) < R]
    w, bad = wind(t, R)
    h = 1e-4
    d0 = (f0_real(t+h) - f0_real(t-h))/(2*h) if t+h < 0 else float('nan')
    print(f"t={t}: zeros in |s|<{R:.2f}: winding {w:.6f} (steps with |dphase|>1.5: {bad}); real zeros found: {len(z)}; f_0={z[0]:.5f} < -1/2-1/tau={-0.5-1/tau:.5f}: {z[0] < -0.5-1/tau}; f_0'={d0:.3f} <= {3*(max(1,tau**-2)+0.5*tau**-1.5):.3f}")
R1 = fmpq_poly([-4, 7, 6])*fmpq(3, 16); R2 = fmpq_poly([-4, 33, 77, 30])*fmpq(3, 64)
# resultant through sympy (exact)
import sympy as sp
x = sp.symbols('x')
r1 = sp.Rational(3, 16)*(6*x**2+7*x-4); r2 = sp.Rational(3, 64)*(30*x**3+77*x**2+33*x-4)
print('resultant', sp.resultant(r1, r2, x))
# direct derivation of R_n
v = sp.symbols('v'); tt = x
hser = sp.series(((1-v/4)/(1-v))**tt, v, 0, 4).removeO()
an = [sp.expand(sp.simplify(hser.coeff(v, n))) for n in range(4)]
hb = sp.series(((1-v/4)/(1-v))**tt/(1-v/4), v, 0, 4).removeO()
bn = lambda n: sp.Rational(3, 4)*sp.simplify(hb.coeff(v, n-1))
for n, r in ((1, r1), (2, r2)):
    Rn = sp.expand(((n+sp.Rational(1, 2))*(tt+sp.Rational(1, 2))+1)*n*an[n]-bn(n))
    print('R_%d matches:' % n, sp.simplify(Rn - r) == 0)
