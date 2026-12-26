"""Exact rational re-check of the joining inequalities (F1) [physical-finite.md]
and the N>=4096 analogue [harmonics-4096.md], as stated in the text."""
from fractions import Fraction as Fr
import sympy as sp
s = sp.symbols('s')
R = lambda x: sp.Rational(str(x))

def minimum_on(poly, lo, hi):
    poly = sp.Poly(sp.expand(poly), s)
    crit = [r for r in sp.real_roots(poly.diff(s)) if lo <= r <= hi]
    cands = [sp.Rational(lo), sp.Rational(hi)] + crit
    vals = [poly.eval(c) for c in cands]
    m = min(vals)
    nroots = len([r for r in sp.real_roots(poly) if lo <= r <= hi])
    return sp.N(m, 12), nroots

print('=== (F1), N=32768')
chi = 2*(1-s); psi = 2*s-1
cT = R('.0403') - R('.018')*(R('.23284483')+R('.08356263')+2*R('.08356263')) - 2*R('.14')*R('.00014')
cV = R('.0209') - R('.018')*(R('.23284483')+R('.08356263'))
print('c_T =', sp.N(cT, 12), '(text .03155721104)  c_V =', sp.N(cV, 12), '(text .01520466572)')
for (c0, c, name) in [(cT, R('.0315'), 'tensor'), (cV, R('.015'), 'covector')]:
    for a in [R('.00575'), R('3.25')]:
        F1 = (chi**2*(c0 + R('.018')*R('5.85')*s**2) - R('.00554') - R('.00184')*chi
              + a*(R('.34')*psi**2*(R('.373') + R('.78')*R('5.85')*s**2) - R('.00554') - R('.00068')*psi)
              - c*(chi**2 + a*psi**2)**2)
        print(name, 'a=', a, 'min on [1/2,1], #roots:', minimum_on(F1, sp.Rational(1, 2), 1))

print('=== N>=4096 joining')
N0 = 4096
psi = (2*s-1)**2; chi = 1-psi; p = 4*(2*s-1)
w = [R('.23284483'), R('.08356263')]; l = [R('.18'), R('.30')]; al = [R('.78'), R('.90')]
h = [R('1.18'), R('1.01')]; dd = [R('2.61'), R('5.06')]; q = [R('1.087'), R('1.005')]
m = R('.04726') - R('.045')*(w[0]+w[1]) - 2*R('.14')*R('.019')
print('m =', sp.N(m, 12), '(text .0277016643)')
for i in range(2):
    v = N0*(w[i]*l[i]*s)**2
    k = h[i]*p**2/(N0*l[i]**2)
    I = chi**2*(m + R('.045')*v) - k - dd[i]*p*chi/(N0*l[i])
    O = psi**2*(R('.36118') + al[i]*v - R('.976')) - k - 4*R('.431')*q[i]*p*psi/(N0*l[i])
    for a in [R('.044'), R('18.15')]:
        expr = I + a*O - R('.025')*(chi**2 + a*psi**2)**2
        print('i=%d a=%s' % (i+1, a), 'min on [1/2,1], #roots:', minimum_on(expr, sp.Rational(1, 2), 1))
