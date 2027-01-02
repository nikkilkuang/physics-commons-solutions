"""Checks for Appendix D (direct reduction to an open quantum map). Used nowhere in the proofs.

Part 1. Sign of Im p_omega over |x| > R (Lemma D.1), for a symbol p = <A xi,xi>+<b,xi>+c0 with coefficients that are holomorphic near
  infinity, depend on the direction and converge slowly (like 1/|x|): contour adapted to p (Z = phi' A x) and, for comparison, radial (Z = phi' x).
Part 2. Proposition D in a model with a fractal trapped set: X = S^1 x R, P = hD_t+H(t,y,hD_y), H of period 2 pi in t, such that the
  evolution over one period is the quantum Henon map F_h = R exp(-i v(y)/h), v = y^3/3-a0 y, R = rotation by -pi/2, i.e.
  F(y,eta) = (eta-y^2+a0,-y), a0 = 6; the set of bounded orbits of F lies in the square |y|,|eta| <= 1+sqrt(1+a0) = 3.65 (if |y| >= |eta| and
  |y| > 3.65, the same holds for the image, and |y| increases to infinity).  P_omega = P-iA, A >= 0 absorbs for |(y,eta)| > 7.8.  z = h zeta is an eigenvalue of P_omega iff exp(-2 pi i zeta) is an eigenvalue of D^(1/2) F_h D^(1/2), D = exp(-A/h); the zeros of
  det(I-M) are given by the eigenvalues of Op(a) F_h Op(at), a = 1 on |y|,|eta| <= 4.4, at = 1 near supp a. Their distance must be O(h^infinity).
  Also: the resolvent with an absorbing operator W near K is bounded (Lemma D.2 (i)), and what the cutoff a removes never returns to W
  (Lemmas D.3, D.2 (ii), D.5: the norm of W R_W (1-Op(a)) F_h Op(at) is O(h^infinity)).
Part 3. The identities (D.8), (D.9) for random matrices, and the equation for (1-psibar)u in the proof of Lemma D.4."""
import sys
import numpy as np
import sympy as sp

fail = []


def check(name, ok):
    print(('PASS' if ok else 'FAIL') + ': ' + name)
    if not ok:
        fail.append(name)


def step(s):
    e = lambda v: np.where(v > 0, np.exp(-1/np.maximum(v, 1e-300)), 0.0)
    s = np.clip(s, 0, 1)
    return e(s)/(e(s)+e(1-s))


# ---------------------------------------------------------------- part 1
print('part 1: Im p_omega / (omega (phi\'\' (H_p|x|^2)^2 + phi\' (1+|xi|^2))) over |x| > R, |xi|^2 >= 1/2')
rng = np.random.default_rng(1)
x1, x2 = sp.symbols('x1 x2')
q = sp.sqrt(1+x1**2+x2**2)
Q = sp.Rational
A11, A22, A12 = 1+Q(7, 10)*x1/q**2+Q(1, 2)*x2**2/q**3, 1-Q(3, 5)*x2/q**2, Q(4, 5)*(x1-x2)/q**2
b1, b2, c0 = Q(3, 2)*x2/q**2, -Q(6, 5)*x1/q**2+1/q, -1+2/q
Ax = (A11*x1+A12*x2, A12*x1+A22*x2)
bx = b1*x1+b2*x2
coef = sp.lambdify((x1, x2), [A11, A12, A22, b1, b2, c0], 'numpy')
Axf = sp.lambdify((x1, x2), [Ax[0], Ax[1], bx], 'numpy')
dAx = sp.lambdify((x1, x2), [sp.diff(f, t) for f in (Ax[0], Ax[1], bx) for t in (x1, x2)], 'numpy')


def phi_der(s):
    """phi'(t) and R^2 phi''(t) for s = t/R^2: step from 0 (s <= 1) to 1 (s >= 4)"""
    u = np.clip((s-1)/3, 0, 1)
    e = lambda v: np.where(v > 0, np.exp(-1/np.maximum(v, 1e-300)), 0.0)
    de = lambda v: np.where(v > 0, np.exp(-1/np.maximum(v, 1e-300))/np.maximum(v, 1e-150)**2, 0.0)
    f, g = e(u), e(1-u)
    return f/(f+g), (de(u)*g+f*de(1-u))/(f+g)**2/3


def p_omega(X, XI, R, om, adapted):
    X1, X2 = X
    fp, fpp = phi_der((X1**2+X2**2)/R**2)
    fpp = fpp/R**2
    o, e = 0*X1, 1+0*X1
    if adapted:
        (a1, a2, bxv), (d11, d12, d21, d22, db1, db2) = Axf(X1, X2), dAx(X1, X2)
    else:
        (a1, a2, bxv), (d11, d12, d21, d22, db1, db2) = (X1, X2, o), (e, o, o, e, o, o)
    t = 1j*om
    dZ11, dZ12 = 2*fpp*a1*X1+fp*d11, 2*fpp*a1*X2+fp*d12          # dZ_ij = derivative of Z_i in x_j
    dZ21, dZ22 = 2*fpp*a2*X1+fp*d21, 2*fpp*a2*X2+fp*d22
    e1 = XI[0]-t*(fpp*X1*bxv+fp*db1/2)                           # xi - tau dc, c = phi' <b,x>/2
    e2 = XI[1]-t*(fpp*X2*bxv+fp*db2/2)
    M11, M12, M21, M22 = 1+t*dZ11, t*dZ21, t*dZ12, 1+t*dZ22      # I + tau B, B = dZ^T
    det = M11*M22-M12*M21
    k1, k2 = (M22*e1-M12*e2)/det, (M11*e2-M21*e1)/det
    a11, a12, a22, bb1, bb2, cc = coef(X1+t*fp*a1, X2+t*fp*a2)
    return a11*k1**2+2*a12*k1*k2+a22*k2**2+bb1*k1+bb2*k2+cc


n = 300_000
worst, bad_radial, re_ok = -9.0, 0.0, True
for R in (30., 100., 300.):
    for om in (0.1, 0.03):
        r = R*np.sqrt(1+3.6*rng.random(n)**3)                    # many points close to |x| = R
        th = 2*np.pi*rng.random(n)
        X = (r*np.cos(th), r*np.sin(th))
        s = np.sqrt(0.5+2*rng.random(n))
        al = np.where(rng.random(n) < .5, np.pi/2+.2*rng.standard_normal(n)*rng.random(n), 2*np.pi*rng.random(n))   # half nearly tangential
        XI = (s*np.cos(th+al), s*np.sin(th+al))
        fp, fpp = phi_der((r/R)**2)
        A = coef(*X)
        Hp = 4*((A[0]*X[0]+A[1]*X[1])*XI[0]+(A[1]*X[0]+A[2]*X[1])*XI[1])+2*(A[3]*X[0]+A[4]*X[1])
        size = om*(fpp/R**2*Hp**2+fp*(1+s**2))
        ok = size > 1e-250
        ra = [(p_omega(X, XI, R, om, ad).imag[ok]/size[ok]) for ad in (True, False)]
        small = tuple(c*np.sqrt(.5*rng.random(n))/s for c in XI)
        re_max = p_omega(X, small, R, om, True).real.max()
        print(f'  R = {R:4.0f}, omega = {om:4.2f}: adapted contour: largest value {ra[0].max():+.3f};  radial contour: positive at {100*(ra[1] > 0).mean():.3f} % of the '
              f'points;  max Re p_omega for |xi|^2 <= 1/2 (adapted): {re_max:+.3f}')
        worst, bad_radial, re_ok = max(worst, ra[0].max()), max(bad_radial, (ra[1] > 0).mean()), re_ok and re_max <= -.25
check('adapted contour: Im p_omega <= -(omega/8)(...) at all points, and Re p_omega <= -1/4 for |xi|^2 <= 1/2', worst <= -1/8 and re_ok)
print('  (the radial contour has the wrong sign at some points: ' + ('yes' if bad_radial > 0 else 'no') + ')')

# ---------------------------------------------------------------- part 2
print('part 2: quantum Henon map; kappa = exp(-2 pi i zeta)')
a0 = 6.0
ra0, ra1, rt0, rt1, RA0, RA1, alpha0 = 4.4, 5.4, 5.4, 6.4, 7.8, 10.0, 12.0
v = lambda y: y**3/3-a0*y
cut = lambda y, r0, r1: 1-step((np.abs(y)-r0)/(r1-r0))


def hermite(N, y, h):
    x = y/np.sqrt(h)
    ph = np.zeros((N, len(y)))
    ph[0] = (np.pi*h)**-.25*np.exp(-x*x/2)
    ph[1] = np.sqrt(2)*x*ph[0]
    for k in range(1, N-1):
        ph[k+1] = np.sqrt(2/(k+1))*x*ph[k]-np.sqrt(k/(k+1))*ph[k-1]
    return ph


def model(h):
    """F_h, D^(1/2) and multiplication operators in the basis of eigenfunctions of the harmonic oscillator"""
    k = np.arange(int(RA1**2/(2*h)))
    al = alpha0*step((np.sqrt(h*(2*k+1))-RA0)/(RA1-RA0))
    k = k[al < 60*h]
    N = len(k)
    L = np.sqrt(h*(2*N+1))+5*np.sqrt(h)
    y = np.linspace(-L, L, int(2*L*(L*L-a0+3*L)/(2*np.pi*h)*1.1)+1)
    ph, dy, rot = hermite(N, y, h), y[1]-y[0], np.exp(-1j*np.pi/2*(k+.5))
    mult = lambda f: (ph*(f(y)*dy))@ph.T
    return rot[:, None]*mult(lambda y: np.exp(-1j*v(y)/h)), np.exp(-al[:N]/(2*h)), rot, mult


def cutmap(h):
    """Op(a) F_h Op(at) on a grid; Op(a) = a1(y)a1(hD), Op(at) = at1(hD)at1(y); a1(hD)F_h = F_h a1(y)"""
    L = rt1+2.0
    M = 2*(int(1.1*L*(ra1**2-a0+ra1+2*rt1)/(2*np.pi*h))+1)
    y, dy = -L+2*L*np.arange(M)/M, 2*L/M
    i1, i2, j = np.abs(y) < ra1, np.abs(y) < rt1, np.arange(M)
    Fh = np.exp(-1j*np.pi/4)*(2*np.pi*h)**-.5*np.exp(-1j*(np.outer(y[i2], y[i1])+v(y[i1])[None, :])/h)*dy
    ker = np.fft.ifft(cut(2*np.pi*h*np.fft.fftfreq(M, dy), rt0, rt1))
    return (cut(y[i2], ra0, ra1)[:, None]*Fh*cut(y[i1], ra0, ra1)[None, :]) @ (ker[(j[i1][:, None]-j[i2][None, :]) % M]*cut(y[i2], rt0, rt1)[None, :])


res = []
for h in (0.2, 0.14, 0.1, 0.07, 0.05):
    Fh, D, rot, mult = model(h)
    N = len(D)
    mom = lambda B: (rot[:, None]*B)*np.conj(rot)[None, :]       # f(y) -> f(hD), f even
    e1 = np.linalg.eigvals(D[:, None]*Fh*D[None, :])
    e2 = np.linalg.eigvals(cutmap(h))
    dist = []
    for rmin in (0.3, 0.1):
        k1, k2 = e1[np.abs(e1) > rmin], e2[np.abs(e2) > rmin]
        dist.append((len(k1), len(k2), max([np.abs(e2-k).min() for k in k1]+[np.abs(e1-k).min() for k in k2])))
    Sy = mult(lambda y: cut(y, 3.8, 4.3))
    Wop = Sy@mom(Sy)@mom(Sy)@Sy
    lam, U = np.linalg.eigh((Wop+Wop.conj().T)/2)
    EW = (U*np.exp(-3*np.clip(lam, 0, None)/h))@U.conj().T       # absorption by W near K
    Aa, At = mult(lambda y: cut(y, ra0, ra1)), mult(lambda y: cut(y, rt0, rt1))
    lost = D[:, None]*((np.eye(N)-Aa@mom(Aa))@(Fh@(mom(At)@At)))
    R = np.linalg.inv(np.eye(N)-(D[:, None]*Fh*D[None, :])@EW/0.3)   # |kappa| = 0.3, i.e. Im zeta < 0
    res.append((h, dist[0][2], dist[1][2], np.linalg.norm(R, 2), np.linalg.norm(Wop@R@lost, 2), dist[0][0] == dist[0][1]))
    print(f'  h = {h:4.2f}: eigenvalues with |kappa| > 0.3: {dist[0][0]} / {dist[0][1]}, largest distance {dist[0][2]:.1e};  > 0.1: {dist[1][0]} / {dist[1][1]}, {dist[1][2]:.1e};  '
          f'norm of R_W {res[-1][3]:.1f};  norm of W R_W (1-Op(a)) F_h Op(at) {res[-1][4]:.1e}')
r = np.array([t[:5] for t in res])
slope = lambda c: np.log(r[-3, c]/r[-1, c])/np.log(r[-3, 0]/r[-1, 0])
print('  exponents between h = 0.1 and h = 0.05: %.1f (|kappa| > 0.3), %.1f (> 0.1), %.1f (last column)' % (slope(1), slope(2), slope(4)))
check('eigenvalues of P_omega and zeros of det(I-M) agree, distance <= 1e-5 (|kappa| > 0.3) at h = 0.05, decreasing faster than h^4',
      r[-1, 1] < 1e-5 and min(slope(1), slope(2)) > 4 and res[-1][5])
check('resolvent with absorption near K bounded; the part removed by the cutoff does not return', r[:, 3].max() < 10 and r[-1, 4] < 1e-3 and slope(4) > 3)

# ---------------------------------------------------------------- part 3
print('part 3: identities')
m, k = 60, 7
cplx = lambda *s: rng.standard_normal(s)+1j*rng.standard_normal(s)
Pz, S, L0, MM, E1, E2, Im, Ik = cplx(m, m), cplx(m, k), cplx(k, m), cplx(k, k)/5, 1e-3*cplx(m, m), 1e-3*cplx(m, k), np.eye(m), np.eye(k)
Y0, Y1 = np.linalg.solve(Pz, Im-S@L0+E1), np.linalg.solve(Pz, S@(Ik-MM)+E2)
inv = np.linalg.inv(Im+E1)
Y0p, L0p = Y0@inv, L0@inv
Y1p, bM = Y1-Y0p@E2, MM-L0p@E2
err = [np.abs(Pz@Y0p-(Im-S@L0p)).max(), np.abs(Pz@Y1p-S@(Ik-bM)).max(),
       np.abs(np.linalg.inv(Pz)-(Y0p+Y1p@np.linalg.solve(Ik-bM, L0p))).max()]
print('  (D.8), (D.9), random matrices: errors %.1e %.1e %.1e' % tuple(err))
x, t_ = sp.symbols('x s', real=True)
h_, ze = sp.symbols('h zeta')
g, ps, pb, u = sp.Function('g'), sp.Function('psi'), sp.Function('Psi'), sp.Function('u')(x)
I_ = sp.Integral(sp.exp(sp.I*ze*(x-t_))*g(t_), (t_, -sp.oo, x))*sp.I/h_
d1 = sp.simplify(sp.diff(I_, x).doit()-(sp.I/h_*g(x)+sp.I*ze*I_))
d2 = sp.simplify((h_/sp.I)*(-ps(x)*u+(1-pb(x))*(sp.I/h_*g(x)+sp.I*ze*u))-h_*ze*(1-pb(x))*u-((1-pb(x))*g(x)-(h_/sp.I)*ps(x)*u))
print('  (hD-h zeta)u = g for the integral in D.5:', d1, ';  (hD-h zeta)((1-psibar)u) = (1-psibar)g-(h/i)psi u:', d2)
check('identities', max(err) < 1e-9 and d1 == 0 and d2 == 0)
print('ALL PASSED' if not fail else 'FAILED: '+'; '.join(fail))
sys.exit(1 if fail else 0)
