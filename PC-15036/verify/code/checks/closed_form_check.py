"""Reader's check of ../../data/closed_form.json with Gamma functions only (no reduction code, no loop code).
   F(d) = N(d) [ cT(d) T^3 + cK(d) K3 ],   T = Gamma(1-d/2),   N = (4 pi^(d/2)/Gamma(d/2-1))^3 pi^(3d/2)/(2 pi)^(3d),
   K3 = Gamma(2-d/2) Gamma(d/2-1)^2 Gamma(3-d)^2 Gamma(4-3d/2) / ( Gamma(d/2) Gamma(6-2d) ).
prints F at eps = +-1e-6 (d = 3-2 eps), F at eps = 1e-30, the exact limit stored in the file, and the difference to the stored near-zone data.
Limit by hand: with x = d-3, N T^3 -> -1 and K3/T^3 = -1/x + 1 + O(x).  Write cT = t_{-1}/x + t_0 + ..., cK = k_0 + k_1 x + ... .  The pole cancels if t_{-1} = k_0, and then F(3) = -t_0 + k_1 - k_0."""
import json, os, glob, sympy as sp, mpmath as mp
mp.mp.dps = 120; H = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(H, '..', '..', 'data'); d = sp.Symbol('d'); G = mp.gamma
C = json.load(open(os.path.join(DATA, 'closed_form.json'))); names = {'0': 'scalar', '12': 'Weyl', '1': 'photon', '3': '2-form', '2': 'graviton'}
def F(cT, cK, x):
    h = x/2; N = (4*mp.pi**h/G(h-1))**3*mp.pi**(3*h)/(2*mp.pi)**(3*x)
    return N*(cT(x)*G(1-h)**3+cK(x)*G(2-h)*G(h-1)**2*G(3-x)**2*G(4-3*h)/(G(h)*G(6-2*x)))
def stored(tide, s, sign):
    """value printed by the loop code at eps = +-1e-6 (first background gauge)"""
    e = '1' if sign > 0 else '-1'; pat = {'E': 'F32_s%s_eps%so1000000_*g0.json', 'B': 'magF32_s%s_eps%so1000000_g0_0_0.json'}[tide] % (s, e)
    f = sorted(glob.glob(os.path.join(DATA, pat))); return mp.mpf(json.load(open(f[0]))['F']) if f and 'F' in json.load(open(f[0])) else None
def laurent(expr, n=6):
    """expansion of a rational function at d = 3 + x: lowest power p and n exact coefficients"""
    x = sp.Symbol('x'); A, B = (sp.Poly(sp.expand(q.subs(d, 3+x)), x).all_coeffs()[::-1] for q in sp.fraction(sp.together(expr))); p = 0
    while A[0] == 0: A = A[1:]; p += 1
    while B[0] == 0: B = B[1:]; p -= 1
    A += [sp.Integer(0)]*n; B += [sp.Integer(0)]*n; c = []
    for i in range(n): c.append((A[i]-sum(c[j]*B[i-j] for j in range(i)))/B[0])
    return lambda k: c[k-p] if k >= p else sp.Integer(0)
x = mp.mpf(10)**-40; R = lambda x: x*G(2-(3+x)/2)*G((3+x)/2-1)**2*G(-x)**2*G(4-3*(3+x)/2)/(G((3+x)/2)*G(-2*x))/G(1-(3+x)/2)**3
assert abs(R(x)+1) < 1e-30 and abs((R(x)-R(-x))/(2*x)-1) < 1e-30 and abs((4*mp.pi**1.5/G(0.5))**3*mp.pi**4.5/(2*mp.pi)**9*G(-0.5)**3+1) < 1e-30     # the two expansions quoted above
bad = 0
for key, v in C.items():
    tide, s = key.split('_s'); cT, cK = (sp.lambdify(d, sp.sympify(v[c]), 'mpmath') for c in ('cT', 'cK')); p, m = F(cT, cK, 3-mp.mpf(2)/10**6), F(cT, cK, 3+mp.mpf(2)/10**6); z = F(cT, cK, 3-2*mp.mpf(10)**-30)
    lim = mp.mpf(sp.Rational(v['limit']).p)/sp.Rational(v['limit']).q; sp_, sm = stored(tide, s, 1), stored(tide, s, -1); dif = [mp.nstr(abs(a-b), 2) if b is not None else 'n/a' for a, b in ((p, sp_), (m, sm))]; bad += abs(z-lim) > mp.mpf(10)**-25
    print('%s %-8s eps=+1e-6 %-24s eps=-1e-6 %-24s eps=1e-30: |F-limit| = %-9s limit %-8s |difference to loop data| %s %s' % (tide, names[s], mp.nstr(p, 18), mp.nstr(m, 18), mp.nstr(abs(z-lim), 2), v['limit'], *dif))
print('limit by hand:')
for key, v in C.items():
    tide, s = key.split('_s'); t, k = laurent(sp.sympify(v['cT'])), laurent(sp.sympify(v['cK'])); r = -t(0)+k(1)-k(0); ok = t(-1) == k(0) and t(-2) == 0 and k(-1) == 0 and r == sp.Rational(v['limit']); bad += not ok
    print('%s %-8s t_-1 = k_0 = %-8s t_0 = %-14s k_1 = %-14s F(3) = -t_0 + k_1 - k_0 = %s  %s' % (tide, names[s], k(0), t(0), k(1), r, 'ok' if ok else 'FAILED'))
print('all limits confirmed' if not bad else 'FAILED: %d' % bad); raise SystemExit(bad > 0)
