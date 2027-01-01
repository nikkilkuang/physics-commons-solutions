"""P'(alpha), L'(alpha) along the slow curve by the referee's time-domain solver; junction values; limit at the Hopf point."""
import numpy as np
from dde import *
def P(a): x, p, z, e = orbit(a, M=60, iters=3000, tol=1e-15); return p, e, x
print('  alpha      L            dL/dalpha   dP/dalpha   conv')
for a in [1.62, 1.7, 1.8, 2.0, 2.3, 2.6, 2.9, 3.0076313, 3.2]:
    h = 2e-3; p0, e, x = P(a); pp, pm = P(a+h)[0], P(a-h)[0]; dP = (pp-pm)/(2*h); L = p0/a; print('%9.6f %12.8f %11.6f %11.6f   %.0e' % (a, L, (dP-L)/a, dP, e))
p = np.pi/2; print('limits at the Hopf point: L -> 4, dL/dalpha -> %.6f, dP/dalpha -> %.6f' % (4/(p*(3*p-1)), 4+4/(3*p-1)))
# frequency 0.885: alpha_* by solving L(alpha) = 2 pi/0.885
lo, hi = 3.0, 3.02
for _ in range(40):
    m = (lo+hi)/2; q = P(m)[0]/m
    if q > 2*np.pi/.885: hi = m
    else: lo = m
print('a_* = %.9f (text: 3.00763134),  X(-1)+a_* = %.7f (text: 0.04941 +- 1e-5)' % (lo, P(lo)[2](np.array([-lo]))[0]+lo))
