"""At t=n odd the zeros of N(.,n) are the integers k>=1 and the zeros of R_n(s)=P(n)P(s) n g_n(s)+Q(n)Q(s) r_n(s/2): distance d of s=2 to the next zero, exact speed, |f'| min(1,d).
Double precision, R_n scaled by n^s; zeros by secant from several starts.   usage: pie_odd3.py"""
import cmath, numpy as np
from scipy.special import loggamma
P = lambda x: (x-1.5)**2*(x-2.5)**2; Q = lambda x: (x+.5)**4
def R(n, s):
    """R_n(s) n^{-s}/(P(n) n) for odd n, array s"""
    s = np.atleast_1d(np.asarray(s, complex)); a, b = np.ones_like(s), 2*s
    for j in range(1, n): a, b = b, (2*s*b+(j-1)*a)/(j+1)
    return P(s)*b*np.exp(-s*np.log(n))+Q(n)/P(n)*Q(s)*np.exp(loggamma(s/2+n)-loggamma(s/2)-loggamma(n)-s*np.log(n))/n
R2 = lambda t: t/64*(16*t*P(t)+625*(t+10)*Q(t))
for n in (7, 15, 41, 81, 101, 201, 401, 1001, 10001, 100001):
    v = R2(float(n))/(R(n, 2.)[0].real*n**2*P(n)*n)
    s = np.array([complex(x, y) for x in np.arange(1.2, 3., .1) for y in (.02, .15, .3, .5, .8)]); h = 1e-5
    for _ in range(40): q = R(n, np.concatenate([s, s+h, s-h])).reshape(3, -1); d = q[0]*2*h/(q[1]-q[2]); d *= np.minimum(1, .1/np.maximum(abs(d), 1e-300)); s = s-d
    ok = s[abs(d) < 1e-9]; Z = []
    for z in ok:
        if abs(z-2) > 1e-6 and all(abs(z-o) > 1e-5 for o in Z): Z.append(z)
    Z.sort(key=lambda z: abs(z-2)); dd = min([abs(z-2) for z in Z]+[1.])
    print('n=%d: |f\'(n)| at s=2: %.3f; next zeros %s; d=%.3f; |f\'| min(1,d)=%.3f' % (n, v, ', '.join('%.4f%+.4fi' % (z.real, z.imag) for z in Z[:2]), dd, v*min(1, dd)), flush=True)
print('limit n->infinity: |f\'| = p(2)/(4 P(2)) = %.4f, d=1/2 (double zeros at 3/2, 5/2), product %.2f' % ((4*P(2.)+Q(2.)/4)/(4*P(2.)), .5*(4*P(2.)+Q(2.)/4)/(4*P(2.))))
