"""High-accuracy K=2 check for xi=t^4 (reviewer's own code). D(lam) is computed directly
from the Bellman form (3) by adaptive quadrature with breakpoints; the inner maximiser is
found by dense grid search + bounded refinement (not by the first-order condition)."""
import numpy as np
from math import sqrt, pi, exp
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
from scipy.special import ndtr
v1, v2 = 0.5, 3.5
s = sqrt(v2)
A = np.linspace(0, 1, 4001)
def H(y): return y*(2*ndtr(y/s)-1) + 2*s*np.exp(-y*y/(2*v2))/np.sqrt(2*np.pi)
def best(xv, lam):
    val = H(xv + lam*A) - lam*A*A/2      # x>=0: a nonnegative maximiser exists (evenness/monotonicity)
    k = int(val.argmax()); lo, hi = A[max(k-1, 0)], A[min(k+1, len(A)-1)]
    r = minimize_scalar(lambda b: -(H(xv+lam*b)-lam*b*b/2), bounds=(lo, hi), method='bounded', options={'xatol': 1e-14})
    return r.x, -r.fun
PTS = [0, 1e-3, 0.01, 0.03, 0.1, 0.3, 1, 2, 4, 8, 12]
def E(fun):   # E over |G1| (half-normal), piecewise adaptive
    g = lambda z: sqrt(2/pi)*exp(-z*z/2)*fun(z)
    return sum(quad(g, a, b, epsabs=1e-13, epsrel=1e-12, limit=200)[0] for a, b in zip(PTS[:-1], PTS[1:]))
def D(lam): return E(lambda z: best(sqrt(v1)*z, lam)[1]) - lam*0.25
r = minimize_scalar(D, bounds=(1.5, 2.3), method='bounded', options={'xatol': 1e-9})
lam = r.x
a = lambda z: best(sqrt(v1)*z, lam)[0]
q1 = E(lambda z: a(z)**2)
m1 = lambda z: 2*ndtr((sqrt(v1)*z + lam*a(z))/s) - 1
gap = E(lambda z: (a(z)-m1(z))**2)
EYG1 = E(lambda z: z*m1(z))
EYG2 = E(lambda z: 2*exp(-(sqrt(v1)*z+lam*a(z))**2/(2*v2))/sqrt(2*pi))
print(f"lam*={lam:.9f}  D_2={r.fun:.9f}  q1={q1:.9f}  E(a-m1)^2={gap:.2e}")
print(f"E[YS]={sqrt(v1)*EYG1+sqrt(v2)*EYG2:.9f}  C_2={sqrt(v1)*EYG2:.9f}")
