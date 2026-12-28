"""The conformal maps in the proofs of Theorems 1(c), 2 and 3 and of Proposition 1, and in Appendix D.5 (computer algebra and numbers with 40 to 60 digits).
 1. The map (2.7) that removes the bath, for an interval (F = [z - (z^2+eps^2)^(1/2)]/2) and for a circle (F = [z + (z^2+eps^2)^(1/2)]/2 on two sheets): asymptotics, F' at the twist field, gluing, stress tensor of the pulse.
 2. Lemma 1 and Step 2 of the proof of Theorem 2: the folded strip.  Near a fold w = cosh(kz), stress tensor (pi/beta)^2 (1 + 3/sinh^2 kz).  Exact map w = nd(a z|m) of the strip with two folds;
    Q_B and Q_R of (2.11) for the region A, with the cut opposite to the link, against (beta/pi) sinh(pi t/beta) and (beta/pi) cosh(pi (t+2t_w)/beta), for t <= t_1.  The coefficients in (2.15) and (2.15b).
 3. Wall of an interval: stress tensor (pi/beta)^2 (1 - 3 sech^2 kx) and the solution of Hill's equation that starts at the wall.
 4. Growth of a solution through one joint: u = (2/eps) g(D) g(D').
 5. Exact map of the rectangle (elliptic functions): u for the regions in the proof of Proposition 1 against exp(pi (d2-d1)/beta) beta/(2 pi).
 6. Theorem 3: exact map w of the disc bath | interval | interval | bath with three slits; Q_B, Q_R of (2.11) against (2.19), g(L/2) = y(L/4), and chi/(1-chi) = (Q_B/Q_R)^2.
 7. Proof of Proposition 1(b): y(z) y(W-z) = y(W/2)^2 on the rectangle, the cross-ratio (2.22), and -log(1-chi) = (4 pi/beta)(d2 - W/2) + O(1).

Usage: python3 check_maps.py      writes ../data/maps.json  (a few seconds)
"""
import json, random
import mpmath as mp, sympy as sp
mp.mp.dps = 40; out = {}; random.seed(1)
z, e = sp.symbols('z epsilon', positive=True); r = sp.sqrt(z**2 + e**2)
hole, bath = (-z - r)/2, (z - r)/2                                      # F at the point -z in the hole and at the point z in the bath
dF = sp.diff(bath, z); S = lambda g, x: sp.simplify(sp.diff(g, x, 3)/sp.diff(g, x) - sp.Rational(3, 2)*(sp.diff(g, x, 2)/sp.diff(g, x))**2)
assert sp.limit((hole + z)*z/e**2, z, sp.oo) == -sp.Rational(1, 4) and sp.limit(bath*z/e**2, z, sp.oo) == -sp.Rational(1, 4) and sp.limit(dF*z**2/e**2, z, sp.oo) == sp.Rational(1, 4)
assert sp.simplify(-S(bath, z)/2 - sp.Rational(3, 4)*e**2/(z**2 + e**2)**2) == 0
def F(w):
    q = mp.sqrt(w*w + 1); return (w - (q if mp.re(q) >= 0 else -q))/2   # cuts on the walls x = 0, |tau| > eps = 1
out['largest Re F on 20000 points'] = float(max(mp.re(F(mp.mpc(random.gauss(0, 3), random.gauss(0, 3)))) for _ in range(20000))); assert out['largest Re F on 20000 points'] < 0
print("1. F(-z) = -z - eps^2/4z, F(z) = -eps^2/4z, F'(z) = eps^2/4z^2 for z >> eps; -(1/2){F,z} = (3/4) eps^2/(z^2+eps^2)^2; F maps hole + slit + bath into the left half-plane: checked")
def sheets(w): q = w*mp.sqrt(1 + 1/w**2); return (w + q)/2, (w - q)/2     # circle: F in the plane of the hole and in the plane of the bath, both cut along x = 0, |tau| < eps = 1
assert all(abs(h) > .5 > abs(b) for h, b in (sheets(mp.mpc(random.gauss(0, 3), random.gauss(0, 3))) for _ in range(20000)))
for _ in range(500):                                                      # crosswise: the left side of the cut in one plane continues to the right side of the cut in the other
    y_ = random.uniform(-.99, .99); (h1, b1), (h2, b2) = sheets(mp.mpc('-1e-25', y_)), sheets(mp.mpc('1e-25', y_)); assert abs(h1 - b2) < 1e-20 and abs(h2 - b1) < 1e-20 and abs(h1 - h2) > .1
print('   circle: F maps the plane of the hole to |F| > eps/2 and that of the bath to |F| < eps/2, joined crosswise along the slit: checked')
E = sp.exp; k, X, n = sp.symbols('k x n', positive=True); assert sp.simplify((-S(sp.cosh(k*X), X)/2 - k**2/4*(1 + 3/sp.sinh(k*X)**2)).rewrite(E)) == 0 and sp.simplify(1 + 1/(2*n - 1) - 2/n - 2*(n - 1)**2/(n*(2*n - 1))) == 0
eta, l_, w_ = (n - 1)/(2*n), *sp.symbols('l w', positive=True)                # Step 6: circles in Tr pi'^n minus n circles of length beta, plus the normalization; l_ is the length of G', w_ = t_w; unit s/2
circles = 2*w_/(n*(1 - eta)) + (2*l_ - 2*w_)/n + 2*w_*n/(1 - eta) - n*(2*l_ + 2*w_) + n*eta*4*w_
assert sp.simplify(circles/2 + (n - 1)*(1 + 1/n)*l_ - (n - 1)*(1 + (n**2 + 1)/(n*(n + 1)))*w_) == 0
assert sp.simplify(circles - n*4*w_*(1/(1 - eta) - 1 + eta) + (n - 1)*(1 + 1/n)*(2*l_ + 2*w_*eta/(1 - eta))) == 0      # the same from (2.12): n log Tr pi' - (n-1) S_n, where log w grows at the rate 2 pi/b
mp.mp.dps = 50; out['folded strip'] = []
for L, tw in ((6, 0), (6, .5), (12, 0), (12, .5), (12, 2), (24, .5)):    # beta = 1, y = 1/2, z = distance from the first fold; 1 - m = 16 exp(-4 pi M) needs many digits
    mp.mp.dps = 50 + 6*L; M = L - mp.mpf(1)/2; m = mp.mfrom(q=mp.exp(-mp.pi/(4*M))); a_ = mp.ellipk(m)/M; w = lambda v: 1/mp.ellipfun('dn', a_*v, m=m)
    assert max(abs(mp.re(x)/x) for x in (w(mp.mpc(v, .25)) for v in (.3, 1.7, M - .4))) < 1e-30 and max(abs(w(mp.mpc(v, t))/w(mp.mpc(v, -t)) - 1) for v in (0, M) for t in (.05, .2)) < 1e-30      # edge -> imaginary axis; the two halves of an end are glued
    for f in range(1, 20):
        t = (mp.mpf(L - 1)/2 - mp.mpf(tw))*f/19; R1, R2, L1, L2 = M/2 - mp.mpf(tw) - t, M/2 - mp.mpf(tw), M/2 + mp.mpf(tw), M/2 + mp.mpf(tw) + t; D = mp.sqrt(mp.fprod(mp.diff(w, v, h=mp.mpf(10)**-18) for v in (R1, R2, L1, L2)))
        QB, QR = mp.sqrt((w(R2) - w(R1))*(w(L2) - w(L1))/D), mp.sqrt((w(R1) + w(L1))*(w(R2) + w(L2))/D); out['folded strip'].append([L, tw, float(t), float(QB/(mp.sinh(mp.pi*t)/mp.pi)), float(QR/(mp.cosh(mp.pi*(t + 2*mp.mpf(tw)))/mp.pi))])
print('2. folded strip: w = cosh(kz) has (12 pi/c)T = (k^2/4)(1 + 3/sinh^2 kz); exact map: Q_B/[sinh(pi t/beta) beta/pi] between ' + ' and '.join(f'{f(v[3] for v in out["folded strip"]):.3f}' for f in (min, max)) + ', Q_R/[cosh(pi (t+2t_w)/beta) beta/pi] between '
      + ' and '.join(f'{f(v[4] for v in out["folded strip"]):.3f}' for f in (min, max)) + '; coefficients in (2.15) and (2.15b): checked'); mp.mp.dps = 40
u = sp.sinh(k*X)/(k*sp.sqrt(sp.cosh(k*X))); q = -S(sp.sinh(k*X), X)/2
assert sp.simplify((q - k**2/4*(1 - 3/sp.cosh(k*X)**2)).rewrite(E)) == 0 and sp.simplify((sp.diff(u, X, 2) - q*u).rewrite(E)) == 0 and u.subs(X, 0) == 0 and sp.limit(sp.diff(u, X), X, 0) == 1
print("3. (12 pi/c)T = (k^2/4)(1 - 3 sech^2 kx) for y = sinh(kx), and u = sinh(kx)/(k cosh(kx)^(1/2)) solves u'' = (12 pi/c)T u, u(0) = 0, u'(0) = 1: checked")
K = 2*mp.pi; sh = lambda d: mp.sinh(K*d)/K; g = lambda x: mp.sinh(K*x)/(K*mp.sqrt(mp.cosh(K*x)))      # beta = 1
def Y(x, eps): y = mp.sign(x)*sh(abs(x)); s = mp.sqrt(y*y + eps*eps); return y + s if y >= 0 else eps**2/(s - y)
out['growth'] = []
for eps in ('1e-3', '1e-6'):
    for D, D2 in ((.3, .2), (3, 2), (.05, 4)):
        ee = mp.mpf(eps); f = lambda x: Y(x, ee); A, B = -mp.mpf(D), mp.mpf(D2); v = (f(B) - f(A))/mp.sqrt(mp.diff(f, A)*mp.diff(f, B)); out['growth'].append(float(v/(2*g(D)*g(D2)/ee) - 1))
print(f'4. growth through one joint / [(2/eps) g(D) g(D\')] - 1: at most {max(map(abs, out["growth"][:3])):.1e} for eps = 0.001 beta, {max(map(abs, out["growth"][3:])):.1e} for eps = 1e-6 beta')
mp.mp.dps = 60; out['rectangle'] = []
for W in (3, 6):                                                          # interval of length W (beta = 1); y = sc(a z|m)/a with a W = K(m), a beta/4 = K'(m)
    m = mp.mfrom(q=mp.exp(-mp.pi/(4*mp.mpf(W)))); a_ = mp.ellipk(m)/W; ell = lambda n, x: mp.ellipfun(n, a_*x, m=m); y = lambda x: ell('sn', x)/ell('cn', x)/a_; dy = lambda x: ell('dn', x)/ell('cn', x)**2
    assert max(abs(mp.re(y(mp.mpc(x, .25)))) for x in (.2, 1.3, 2.5)) < 1e-20 and max(abs(mp.re(1/y(mp.mpc(W, t)))) for t in (.05, .15, .2)) < 1e-20                     # the edge goes to the imaginary axis
    for d1, d2 in ((0, W - mp.mpf('1e-4')), (mp.mpf('1e-3'), W - mp.mpf('1e-4')), (1, W - mp.mpf('1e-4')), (W - 1, W - mp.mpf('1e-4')), (mp.mpf('.5'), 2)):
        out['rectangle'].append([W, float(d1), float(d2), float((y(d2) - y(d1))/mp.sqrt(dy(d1)*dy(d2))*K/mp.exp(K*(d2 - d1)/2))])
print(f'5. exact rectangle: u/[exp(pi (d2-d1)/beta) beta/2pi] between {min(q[3] for q in out["rectangle"]):.3f} and {max(q[3] for q in out["rectangle"]):.3f} for all regions tested'); mp.mp.dps = 40
mp.mp.dps = 50; out['three slits'] = []
for W in (3, 6):                                                          # W = L/2, beta = 1
    m = mp.mfrom(q=mp.exp(-mp.pi/(4*mp.mpf(W)))); a_ = mp.ellipk(m)/W; ell = lambda n, x: mp.ellipfun(n, a_*x, m=m); y = lambda x: ell('sn', x)/ell('cn', x)/a_; g = lambda x: y(x)*ell('cn', x)/mp.sqrt(ell('dn', x)); C = y(mp.mpf(W)/2)
    gW = 1/(a_*mp.sqrt(ell('dn', mp.mpf(W)))); assert abs(gW/C - 1) < 1e-30         # g(x) = y/y'^(1/2) = sn/(a dn^(1/2)); at the far end g(L/2) = y(L/4)
    for eps in ('1e-3', '1e-5'):
        ee = mp.mpf(eps); J = lambda v: v + mp.sqrt(v*v + ee*ee) if v > 0 else ee*ee/(mp.sqrt(v*v + ee*ee) - v)      # maps two half-planes that are connected through a slit to one
        def w(x):                                                         # slice tau = 0: baths x < -W and x > W, intervals (-W, 0) and (0, W); a joint at infinity of a coordinate Y is seen in -2C^2/Y
            a = y(x) if 0 <= x < W else -2*C*C/J(y(x + W) if x > -W else x + W)
            return J(x - W if x > W else -2*C*C/J(a))
        for t_ in map(mp.mpf, (W*.21, W*.7, W*.95, W*1.05, W*1.4, W*1.9)):
            q = [w(x) for x in (-W - t_, W - t_, -W + t_, W + t_)]; D = mp.sqrt(mp.sqrt(mp.fprod(mp.diff(w, x, h=mp.mpf(10)**-18) for x in (-W - t_, W - t_, -W + t_, W + t_))))
            QB, QR = mp.sqrt((q[1] - q[0])*(q[3] - q[2]))/D, mp.sqrt((q[0] + q[2])*(q[1] + q[3]))/D; x = (q[1] - q[0])*(q[3] - q[2])/((q[0] + q[3])*(q[1] + q[2])); assert abs(x/(1 - x)/(QB/QR)**2 - 1) < 1e-12
            small, large = 2*t_*g(min(t_, 2*W - t_))/ee, (2/ee)**2*t_*gW*g(abs(W - t_)); out['three slits'].append([W, float(ee), float(t_), float((QR if t_ < W else QB)/small - 1), float((QB if t_ < W else QR)/large - 1), float(x)])
print('6. three slits: Q_B and Q_R against (2.19), largest relative difference ' + ', '.join(f'{max(max(abs(q[3]), abs(q[4])) for q in out["three slits"] if q[1] == ee):.1e} for eps = {ee:g} beta' for ee in (1e-3, 1e-5)) + '; chi -> 1 before and 0 after L/2; chi/(1-chi) = (Q_B/Q_R)^2: checked')
mp.mp.dps = 60; out['one interval'] = []
for W in (3, 6):
    m = mp.mfrom(q=mp.exp(-mp.pi/(4*mp.mpf(W)))); a_ = mp.ellipk(m)/W; y = lambda x: mp.ellipfun('sn', a_*x, m=m)/mp.ellipfun('cn', a_*x, m=m)/a_; C = y(mp.mpf(W)/2)
    assert max(abs(y(W - x)*y(x)/C**2 - 1) for x in map(mp.mpf, ('.1', '.7', '1.2'))) < 1e-40
    for d1 in map(mp.mpf, ('.001', '.01')):
        for d2 in (mp.mpf('.8'), mp.mpf(W)/2, mp.mpf(W)*3/4, W - mp.mpf('.3')):
            r1, r2, l1, l2 = y(W - d2), y(W - d1), y(d1), y(d2); x = (r1 - r2)*(l1 - l2)/((r1 + l2)*(l1 + r2)); assert abs(x*(C**2 + l1**2)*(C**2 + l2**2)/(C**2*(l2 - l1)**2) - 1) < 1e-40
            assert (x <= mp.mpf(1)/2) == (d2 <= mp.mpf(W)/2); out['one interval'].append([W, float(d1), float(d2), float(x), float(-mp.log(1 - x) - (4*mp.pi*(d2 - mp.mpf(W)/2) if d2 > mp.mpf(W)/2 else 0))])
print(f'7. one interval: (2.22) holds, chi <= 1/2 for d2 <= W/2, and for d2 > W/2 |-log(1-chi) - (4 pi/beta)(d2-W/2)| <= {max(abs(q[4]) for q in out["one interval"] if q[2] > q[0]/2):.3f}'); mp.mp.dps = 40
json.dump(out, open('../data/maps.json', 'w'), indent=0)
