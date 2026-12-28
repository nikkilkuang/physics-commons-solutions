"""(C4), (C6), (C8) and the arithmetic of the constants m_1, m_2, m_3.
(C6) is proved in exact rational arithmetic: T_i(a) is a polynomial in tau=2 s_D-1 on [0,1]
(sqrt(H_i) replaced by a rational upper bound); no root in [0,1] by Sturm's theorem, and independently
all Bernstein coefficients on a subdivision are positive.   usage: python3 c468.py [control]"""
import sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from fractions import Fraction as Fr
from math import comb
from rig import *
from data import *
import sympy as sp
set_prec(120)
fr = lambda q: Fr(int(q.p), int(q.q))
# ---------------- constants claimed in the text
mT, p0, e0, K0 = Fr(537, 10**4), Fr(3700, 10**4), Fr(9750, 10**4), Fr(4220, 10**4)
Hs = [Fr(1175, 1000), Fr(10045, 10**4)]; Cn = [Fr(233, 100), Fr(483, 100)]
cM, beta, delta = Fr(5, 100), Fr(11, 10), fr(DELTA)
if 'control' in sys.argv: cM = Fr(10, 100)        # negative control: (C6) is false for this value
cT, cV = Fr(-3285, 10**4), Fr(-570, 10**4)
w = [fr(W1), fr(W2)]; l = [fr(L1), fr(L2)]; al = [fr(AL1), fr(AL2)]; eta = fr(ETA); gam = fr(GAMMA)

# ---------------- (C4)
A = [arb(fmpq(48, 100))*arb(q)*(N*arb(ww)).sqrt() for q, ww in ((L1, W1), (L2, W2))]
s = sum((a.erfc() for a in A), arb(0))
eps = up(s.sqrt())
# cross-check of erfc by the enveloping asymptotic series: erfc(x) < e^{-x^2}/(x sqrt(pi)) (1-1/(2x^2)+3/(4x^4))
s2 = sum(((-a*a).exp()/(a*arb.pi().sqrt())*(1-1/(2*a*a)+3/(4*a**4)) for a in A), arb(0))
print('(C4) %s: eps <= %s < 0.0181   (with the asymptotic upper bound for erfc: %s)' % ('PROVED' if eps < fmpq(181, 10**4) else 'NOT PROVED', dec_hi(eps, 7), dec_hi(s2.sqrt(), 7)))

# ---------------- constants m_i
o = sum((a-delta)*b for a, b in zip(al, w))
gap = 2*min((a-delta)*b for a, b in zip(al, w))
m1 = cT+o+eta-2*eta*Fr(181, 10**4); m2 = cT+p0+o; m3 = cV+o
print('ground energy o = %.8f, gap %.6f > eta %s, gamma>=eta %s; m1 = %.6f > 0.0537 %s; m2 = %.6f > 0.288 %s; m3 = %.6f > 0.190 %s' % (
    float(o), float(gap), gap > eta, gam >= eta, float(m1), m1 > mT, float(m2), m2 > Fr(288, 1000), float(m3), m3 > Fr(190, 1000)))

# ---------------- (C6)
def psub(p, q): return padd(p, [-c for c in q])
def padd(p, q):
    n = max(len(p), len(q)); return [(p[i] if i < len(p) else 0)+(q[i] if i < len(q) else 0) for i in range(n)]
def pmul(p, q):
    r = [Fr(0)]*(len(p)+len(q)-1)
    for i, a in enumerate(p):
        for j, b in enumerate(q): r[i+j] += a*b
    return r
def sc(c, p): return [c*a for a in p]
def sqrt_up(q):
    r = Fr(int(float(q)**0.5*10**6)+2, 10**6)
    assert r*r >= q and r > 0
    return r
one = [Fr(1)]; tau = [Fr(0), Fr(1)]
psi = pmul(tau, tau); chi = psub(one, psi); p_ = sc(4, tau); sD = [Fr(1, 2), Fr(1, 2)]
def Tpoly(i, a, const):
    m, pp, e, K, H, C = const
    v = sc(N*w[i]**2*l[i]**2, pmul(sD, sD))
    kap = sc(H[i]/(N*l[i]**2), pmul(p_, p_))
    I = psub(psub(pmul(pmul(chi, chi), padd([m], sc(delta, v))), kap), sc(C[i]/(N*l[i]), pmul(p_, chi)))
    O = psub(psub(pmul(pmul(psi, psi), padd([pp-e], sc(al[i], v))), kap), sc(4*K*sqrt_up(H[i])/(N*l[i]), pmul(p_, psi)))
    q = padd(pmul(chi, chi), sc(a, pmul(psi, psi)))
    return psub(padd(I, sc(a, O)), sc(cM, pmul(q, q)))
def bern(poly, a, b):
    """Bernstein coefficients on [a,b]"""
    n = len(poly)-1
    # shift: x = a+(b-a) y
    q = [Fr(0)]*(n+1)
    for k, c in enumerate(poly):
        for r in range(k+1): q[r] += c*comb(k, r)*a**(k-r)*(b-a)**r
    return [sum(Fr(comb(i, r), comb(n, r))*q[r] for r in range(i+1)) for i in range(n+1)]
def minimum(poly, parts=64):
    return min(min(bern(poly, Fr(k, parts), Fr(k+1, parts))) for k in range(parts))
ok = True
x = sp.symbols('x')
const = (mT, p0, e0, K0, Hs, Cn)
for i in (0, 1):
    for nm, a in (('1.1*0.0456', beta*Fr(456, 10**4)), ('1.1*8.9', beta*Fr(89, 10))):
        P = Tpoly(i, a, const)
        assert len(P) == 9
        S = sp.Poly(sum(sp.Rational(c.numerator, c.denominator)*x**k for k, c in enumerate(P)), x)
        roots = S.count_roots(0, 1)
        mb = minimum(P, 256)
        num = min(float(sum(c*Fr(k, 2000)**r for r, c in enumerate(P))) for k in range(2001))
        good = roots == 0 and P[0] > 0 and mb > 0
        ok &= good
        print('   (C6) i=%d a=%-10s Sturm roots in [0,1]: %d, value at 0: %.6f, exact lower bound (Bernstein) %.6f, sampled minimum %.6f' % (i+1, nm, roots, float(P[0]), float(mb), num))
print('(C6) %s' % ('PROVED' if ok else 'NOT PROVED'))
# ---------------- (C8)
pk = load_packets()
lam = {sd: Fr(pk[sd][0], 2**40) for sd in (-1, 1)}
thr = eta*Fr(125, 10**5)/cM
c8 = all(abs(v) > thr for v in lam.values())
print('(C8) %s: |lambda| = %.9f (sigma=.54, sign %+d), %.9f (sigma=.57, sign %+d) > %s = eta*0.00125/c_M' % (
    'PROVED' if c8 else 'NOT PROVED', abs(float(lam[-1])), 1 if lam[-1] > 0 else -1, float(lam[1]), 1 if lam[1] > 0 else -1, float(thr)))
sys.exit(0 if ok and c8 and eps < fmpq(181, 10**4) and gap > eta and gam >= eta and m1 > mT and m2 > Fr(288, 1000) and m3 > Fr(190, 1000) else 1)
