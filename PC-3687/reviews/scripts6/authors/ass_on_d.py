"""Example of Section 6.6: M_III=(s-3/2)^2(t-3/2)^2 V(s,t)+(s+1/2)^2(t+1/2)^2[V(s,t/2)+V(s/2,t)], V=G(1-s)G(1-t)/G(1-s-t).
Assumptions 1 and 2 hold on D function by function, but square-root branch points accumulate at t=3/2 in [1,2].
Checks: residues (exact), positivity, R_2 where R_1/t=0, the reflection formulas, the large-s form (6.1) and the limit for Re s<=0, the expansion of Phi,
two real zeros around every large odd n, branch points t*_n -> 3/2."""
import sympy as sp, mpmath as mp
mp.mp.dps = 30
q = mp.mpf(1)/2
# residues R_n(t) by exact arithmetic
T = sp.symbols('t')
def r(n, x): return sp.rf(x, n)/sp.factorial(n-1)
def R(n):
    e = (sp.Rational(2*n-3, 2))**2*(T-sp.Rational(3, 2))**2*r(n, T)+(sp.Rational(2*n+1, 2))**2*(T+sp.Rational(1, 2))**2*(r(n, T/2)+(2*r(n//2, T) if n % 2 == 0 else 0))
    return sp.Poly(sp.expand(e), T)
ok = all(R(n).degree() == n+2 and all(c > 0 for c in sp.Poly(R(n).as_expr().subs(T, T+sp.Rational(3, 2)), T).all_coeffs()) for n in range(1, 25))
print('deg R_n = n+2 and all Taylor coefficients of R_n at t=3/2 positive for n<=24:', ok)
b1 = sp.quo(R(1), sp.Poly(T, T)); H = sp.Rational(1, 2)
print('R_1/t = (t-3/2)^2/4+9(t+1/2)^2/8:', sp.expand(b1.as_expr()-(T-3*H)**2/4-sp.Rational(9, 8)*(T+H)**2) == 0,
      '; R_2-t(t+1/2)^2(7t+232)/16 divisible by R_1/t:', sp.rem(R(2)-sp.Poly(T*(T+H)**2*(7*T+232)/16, T), b1).is_zero,
      '; resultant of R_1/t and R_2/t:', sp.resultant(b1, sp.quo(R(2), sp.Poly(T, T))))
x, tau, e = sp.symbols('x tau e'); tt = 3*H+e*tau; qq = (tt+H)**2*2**(-tt); pp = (tt-3*H)**2+qq
Phi = pp*sp.cos(sp.pi*e*(x+tau))-qq*sp.cos(sp.pi*e*tau)
print('expansion of Phi to second order:', sp.simplify(sp.series(Phi, e, 0, 3).removeO()+e**2*sp.pi**2/sp.sqrt(2)*(x**2+2*tau*x-sp.sqrt(2)/sp.pi**2*tau**2)) == 0)
rg = mp.rgamma; g = mp.gamma
def NV(s, t):                                   # entire numerator N=M/(G(1-s)G(1-t))
    a = (s-3*q)**2*(t-3*q)**2*rg(1-s-t)
    b = (s+q)**2*(t+q)**2
    # V(s,t/2)/(G(1-s)G(1-t)) = G(1-t/2)/G(1-t) / G(1-s-t/2); G(1-t/2)/G(1-t)=sqrt(pi) 2^t / G((1-t)/2)
    h = lambda x: mp.sqrt(mp.pi)*mp.mpf(2)**x*rg((1-x)/2)
    return a+b*(h(t)*rg(1-s-t/2)+h(s)*rg(1-t-s/2))
def M(s, t): return NV(s, t)*g(1-s)*g(1-t)
for n in (1, 2, 3, 6):
    t = mp.mpc('0.7', '0.3'); e = mp.mpf(10)**-12
    print('n=%d residue: relative error %s' % (n, mp.nstr(abs((M(n+e, t)-M(n-e, t))*e/2-mp.polyval([mp.mpf(c.p)/c.q for c in R(n).all_coeffs()], t))/abs(mp.polyval([mp.mpf(c.p)/c.q for c in R(n).all_coeffs()], t)), 3)))
def V(s, t): return g(1-s)*g(1-t)*rg(1-s-t)
err = 0
for s, t in ((mp.mpc('3.3', '0.7'), mp.mpc('1.4', '0.3')), (mp.mpc('-2.2', '1.1'), mp.mpc('0.8', '-0.6')), (mp.mpc('7.6', '-0.2'), mp.mpc('2.7', '0.1'))):
    sn = mp.sinpi; f = sn(s)*rg(1-t)
    for a, b in ((f*V(s, t), g(s+t)*rg(s)*sn(s+t)), (f*V(s/2, t), g(s/2+t)*rg(s/2)*(sn(s+t)+sn(t))),
                 (f*V(s, t/2), mp.sqrt(mp.pi)*mp.mpf(2)**t*rg((1-t)/2)*g(s+t/2)*rg(s)*sn(s+t/2))): err = max(err, abs(a/b-1))
print('three formulas before (6.1): relative error', mp.nstr(err, 3))
for S in (50, 200, 800, 3200):
    m = max(abs(NV(s, t)*g(1-s)/((-s)**t*s**2)-((t-3*q)**2+(t+q)**2*mp.mpf(2)**(-t))) for s in (-mp.mpf(S), mp.mpc(0, S), S*mp.expjpi(0.75)) for t in (mp.mpf('1.3'), mp.mpc('1.6', '0.2'), mp.mpf('1.9')))
    print('|s|=%d, Re s<=0: max|M/(G(1-t)(-s)^t s^2)-p|*|s|^(0.65) = %s' % (S, mp.nstr(m*mp.mpf(S)**0.65, 4)))
def E(s, t): return ((t-3*q)**2+(t+q)**2*mp.mpf(2)**(-t))*mp.sin(mp.pi*(s+t))+(t+q)**2*mp.mpf(2)**(-t)*mp.sin(mp.pi*t)
def Z(s, t): return mp.pi*NV(s, t)*rg(s)/s**(t+2)      # = sin(pi s) M/(G(1-t) s^(t+2)), no pole at s=n
for S in (50, 200, 800, 3200):
    m = max(abs(Z(S+x, t)-E(S+x, t)) for x in (mp.mpc('0.3', '0.2'), mp.mpf('0.77')) for t in (mp.mpf('1.3'), mp.mpc('1.6', '0.2'), mp.mpf('1.9')))
    print('Re s=%d: max|Z-E|*|s|^(0.65) = %s' % (S, mp.nstr(m*mp.mpf(S)**0.65, 4)))
def two(n, t):                                  # the two real zeros next to s=n for real t
    f = lambda s: mp.re(Z(s, t))
    return mp.findroot(f, (n-mp.mpf('0.25'), n), solver='anderson', tol=1e-40, verify=False), mp.findroot(f, (mp.mpf(n), n+mp.mpf('0.25')), solver='anderson', tol=1e-40, verify=False)
def branch(n, t0, s0):
    f = Z
    d = mp.mpf(10)**-10
    return mp.findroot(lambda s, t: (f(s, t), (f(s+d, t)-f(s-d, t))/(2*d)), (s0, t0), tol=1e-30, maxsteps=60)
prev = mp.mpc('1.5', '0.25'); ps = mp.mpc(0, 0)
for n in (5, 9, 17, 33, 65, 129, 257, 513, 1025):
    z = two(n, mp.mpf('1.5')); gap = z[1]-z[0]
    sol = branch(n, mp.mpc(1.5, float(gap)/2.14), n+ps); s, t = sol[0], sol[1]
    ps = s-n
    print('n=%5d: zeros at t=3/2: n%+.6f, n%+.6f;  branch point t*=%s, |t*-3/2|=%s, |t*-3/2| n^(3/8)=%s, s*-n=%s' % (n, z[0]-n, z[1]-n, mp.nstr(t, 9), mp.nstr(abs(t-3*q), 5), mp.nstr(abs(t-3*q)*mp.mpf(n)**(mp.mpf(3)/8), 5), mp.nstr(s-n, 5)))
