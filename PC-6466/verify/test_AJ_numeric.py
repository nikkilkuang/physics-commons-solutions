"""Attack on Theorem B: look for an axisymmetric stable horizon that carries more spin than the bound allows.

Horizon metric c(dx^2/B + B dphi^2) with B = (1-x^2) exp((1-x^2) h(x)), rotation form Omega_phi = mu B exp(p(x)),
h and p random polynomials of degree 4. mu is raised to marginal stability, i.e. to the largest value for which
    int (B a'^2 - B'' a^2/2 + lam a^2) dx >= int Omega_phi^2 a^2/B dx   for ALL functions a (22 Legendre modes),
lam = -Lambda A/4pi. Then 4GJ/c = int Omega_phi dx is compared with the bound 2 sqrt((1+lam)(1+lam/3)).
The ratio must stay <= 1. It is maximised over h and p.          usage: test_AJ_numeric.py [seed]"""
import sys
import numpy as np
from numpy.polynomial import legendre as Leg, polynomial as Pol
from scipy.linalg import eigh
from scipy.optimize import minimize

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
x, w = Leg.leggauss(120)
NB, n = 22, 5
I = np.eye(NB)
Phi = np.array([Leg.legval(x, I[k]) for k in range(NB)])
dPhi = np.array([Leg.legval(x, Leg.legder(I[k])) for k in range(NB)])


def metric(h):
    """B and B''"""
    v, v1, v2 = Pol.polyval(x, h), Pol.polyval(x, Pol.polyder(h)), Pol.polyval(x, Pol.polyder(h, 2))
    y = 1-x*x
    e, e1, e2 = y*v, -2*x*v+y*v1, -2*v-4*x*v1+y*v2
    return y*np.exp(e), (-2-4*x*e1+y*(e2+e1**2))*np.exp(e)


def ratio(par, lam):
    B, B2 = metric(par[:n])
    prof = np.exp(Pol.polyval(x, par[n:]))
    prof /= prof.max()
    Q = (dPhi*(w*B))@dPhi.T+(Phi*(w*(-B2/2+lam)))@Phi.T
    if np.linalg.eigvalsh(Q)[0] <= 0:
        return 0.                                            # unstable even without rotation
    M = (Phi*(w*B*prof**2))@Phi.T
    mu = 1/np.sqrt(eigh(M, Q, eigvals_only=True)[-1])
    return mu*np.sum(w*B*prof)/(2*np.sqrt((1+lam)*(1+lam/3)))


ok = True
for lam in (-.5, 0., .3, 1., 3., 10., 60.):
    r0 = max(ratio(rng.normal(size=2*n)*s, lam) for s in (.1, .5, 1, 2) for _ in range(60))
    best = max(-minimize(lambda p: -ratio(p, lam), rng.normal(size=2*n)*.5, method='BFGS', options={'maxiter': 150}).fun for _ in range(3))
    ok &= max(r0, best) < 1+1e-9
    print('lambda = -Lambda A/4pi = %5.1f   largest J/bound: random %.6f, after maximisation %.8f' % (lam, r0, best))
print('PASS' if ok else 'FAIL')
