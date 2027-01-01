"""Tests every bound of Section 5.1 and 5.2 on real periodic orbits."""
import numpy as np, sys
from dde import *
kappa, lam, d1, eta1, eta2 = .06, .616, .07, .0054, .0081
c, c1 = np.exp(kappa), np.exp(d1)
def quad(pw, lo, hi, f=lambda t, v: v, n=4000):
    """Gauss quadrature of f(t, pw(t)) on [lo, hi]"""
    x, w = np.polynomial.legendre.leggauss(12); e = np.linspace(lo, hi, n+1); h = np.diff(e)/2; m = (e[1:]+e[:-1])/2
    t = m[:, None]+h[:, None]*x; return float((h[:, None]*w*f(t, pw(t))).sum())
def ok(name, lhs, rhs, rel='<='):
    good = lhs <= rhs+1e-11 if rel == '<=' else lhs >= rhs-1e-11
    print('   %-46s %14.8g %s %-14.8g %s' % (name, lhs, rel, rhs, 'ok' if good else '*** FAILS ***')); return good
def variational(x, P, a, M=80, theta=1, iters=60):
    """solves (5.8): xi on [-a, ...], Pi1"""
    H = a/M; t = -a+H*(np.arange(M)[:, None]+(nodes+1)/2); nst = x.n; F = np.exp(x.v)            # x on [-a, ...]: step i covers [-a+iH, ...]
    Fma = np.exp(x(np.array([-a]))[0]); xp0 = 1-Fma; hist = np.zeros((M, K)); Pi_old = None
    # x' on [-3a, ...] from periodicity: x'(s) = 1 - F(s-a)
    def xprime(s): return 1-np.exp(x(np.where(s-a < -a, s-a+P, s-a)))
    for it in range(iters):
        vals = [hist[i] for i in range(M)]; acc = 0.0
        for j in range(nst):
            g = F[j]*vals[j]; w = H/2*(INT@g); I = acc+w; acc = I[-1]; vals.append(theta*(F[j]-Fma)-I)
        xi = PW(-a, H, vals); xiP = xi(np.array([P]))[0]; Pi = -xiP/xp0
        new = xi(P+t)+Pi*xprime(P+t); err = np.abs(new-hist).max(); hist = new
        if err < 1e-12*max(1, abs(Pi)): break
    return xi, Pi, err
def run(a, M=80):
    x, P, z, err = orbit(a, M); eps = np.exp(-a); print('a = %.7f   P = %.10f   z = %.8f' % (a, P, z)); allok = True
    ts = np.linspace(-a, P, 400001); v = x(ts); F = np.exp(v)
    xper = lambda s: x(np.where(np.asarray(s) < -a, np.asarray(s)+P, s))
    Mass = quad(x, -a, 2*a, lambda t, v: np.exp(v)); res = []
    res += [ok('a < z', a, z), ok('z < 2a', z, 2*a), ok('M < P', Mass, P), ok('P < M+delta1', P, Mass+d1), ok('6.3a <= M', 6.3*a, Mass), ok('M <= c+e^a/lam', Mass, c+np.exp(a)/lam)]
    res += [ok('(5.3) x(-a)+a <= c1 eps(1-eps)', xper(-a)+a, c1*eps*(1-eps))]
    s3 = np.linspace(-3*a, 0, 200001); v3 = xper(s3); res += [ok('x increasing on [-3a,0]: min diff >= 0', np.diff(v3).min(), 0, '>=')]
    q = np.linspace(z+1e-9, P-1e-9, 200001); res += [ok('F<1 on (z,P)', np.exp(x(q)).max(), 1)]
    res += [ok('int_{-2a}^{-a} F', quad(xper, -2*a, -a, lambda t, v: np.exp(v)), c1*eps), ok('int_{-3a}^{-2a} F', quad(xper, -3*a, -2*a, lambda t, v: np.exp(v)), c1*eps**2)]
    res += [ok('int_{2a}^{P-2a} F', quad(x, 2*a, P-2*a, lambda t, v: np.exp(v)), eta2), ok('int_{2a}^{3a} F <= eta1', quad(x, 2*a, 3*a, lambda t, v: np.exp(v)), eta1), ok('sup F', F.max(), np.exp(-1+eps)/eps)]
    res += [ok('eps <= F(-a)', eps, np.exp(xper(-a))), ok('F(-a) <= c eps', np.exp(xper(-a)), c*eps)]
    s = np.linspace(3*a, P, 100001); res += [ok('(5.7) sup x(s)-(s-M) on [3a,P]', (x(s)-(s-Mass)).max(), 0)]
    # (5.6): I(u) = s - x(s), u = e^{s-a}, 0 <= s <= 2a
    s = np.linspace(0, 2*a, 100001); u = np.exp(s-a); I = s-x(s)
    res += [ok('(5.6) lower: min I-lam(u-eps)', (I-lam*(u-eps)).min(), 0, '>='), ok('(5.6) upper: max I-c(u-eps)', (I-c*(u-eps)).max(), 0), ok('(5.6) I >= u-eps for u<=1', (I-(u-eps))[u <= 1].min(), 0, '>=')]
    # Lemma 5.5: min over s of max(|x(s)|,|x(s-a)|)
    s = np.linspace(0, P, 400001); print('   min_s max(|x(s)|,|x(s-a)|) = %.6f' % np.maximum(abs(xper(s)), abs(xper(s-a))).min())
    # linearised problem
    xi, Pi, e = variational(x, P, a, M); xiper = lambda s: xi(np.where(np.asarray(s) < -a, np.asarray(s)+P, s))+np.where(np.asarray(s) < -a, Pi*(1-np.exp(xper(np.asarray(s)-a))), 0)
    N1 = abs(xiper(np.linspace(-a, 0, 50001))).max(); N2 = abs(xiper(np.linspace(-2*a, -a, 50001))).max(); N3 = abs(xiper(np.linspace(-3*a, -2*a, 50001))).max()
    both = lambda t, v: np.exp(x(t))*abs(xi(t)); B = quad(x, -a, P-a, both)
    res += [ok('N1 <= .079', N1, .079), ok('N2 <= .45+.2501 N1', N2, .45+.2501*N1), ok('eps N3 <= 6.92+4.43 N1', eps*N3, 6.92+4.43*N1), ok('eps B <= 3.34+2.15 N1', eps*B, 3.34+2.15*N1)]
    res += [ok('(5.10) N1', N1, c*eps+c1*eps*N2), ok('(5.10) N2', N2, c*eps+c1*eps*N2+c1*eps**2*N3), ok('(5.11) N3', N3, 1+B*(1+1/(1-c*eps)))]
    res += [ok('Pi1 >= .33 e^a', Pi, .33*np.exp(a), '>=')]
    lhs = quad(x, -a, P-a, lambda t, v: np.exp(x(t))*xi(t)); print('   (5.9) first: %.8f = %.8f' % (Pi*(1-np.exp(xper(-a))), lhs)); lhs2 = lhs-quad(x, P-2*a, P-a, lambda t, v: np.exp(x(t))*xi(t))+quad(xper, -2*a, -a, lambda t, v: np.exp(v)*xiper(t))
    print('   (5.9) second: %.8f = %.8f' % (Pi*(1-np.exp(xper(-2*a))), lhs2))
    # (5.12), (5.13) pointwise
    s = np.linspace(0, a, 20001); u = np.exp(s-a); X = xi(s); res += [ok('(5.12) upper', (abs(X)-c*(1+N1)*u).max(), 0), ok('(5.12) lower', (X-(u-c*eps-c*N1*u)).min(), 0, '>=')]
    s = np.linspace(a, 2*a, 20001); u = np.exp(s-a); X = xi(s); res += [ok('(5.13) upper', (abs(X)-(u+c*N1+c*(1+N1)*eps*u*u/2)).max(), 0), ok('(5.13) lower', (X-(u*np.exp(-c*eps*(u-1))-c*eps-c*N1-c*(1+N1)*eps*u*u/2)).min(), 0, '>=')]
    dh = 1e-3; Pp = orbit(a+dh, M)[1]; Pm = orbit(a-dh, M)[1]; print('   Pi1 = %.8f, central difference of P: %.8f, eps*Pi1 = %.5f, conv %.1e' % (Pi, (Pp-Pm)/(2*dh), eps*Pi, e))
    print('   ALL OK' if all(res) else '   SOME BOUND FAILS'); return all(res)
if __name__ == '__main__':
    r = [run(float(q)) for q in (sys.argv[1:] or ['3.0', '3.0076313', '3.25', '3.5', '4.0', '5.0'])]
    print(r)
