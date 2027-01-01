# Independent check of the normalisation used in A.4, Step 6 (HKK Theorem 1.2, k = 0):
#   16 pi m = int ( |Hess u|^2/|grad u| + R |grad u| ) dV     (equality when all level sets are discs)
# on (R^3, psi^4 delta), psi = 1 + m/(2 sqrt(r^2+1)), u = g(r) cos(theta) harmonic, u ~ Y^3.
# Also: constants of A.2 and A.5, recomputed from scratch.
import numpy as np
from scipy.integrate import solve_ivp, quad
m = 0.7
psi  = lambda r: 1 + m/(2*np.sqrt(r*r+1))
dpsi = lambda r: -m*r/(2*(r*r+1)**1.5)
lap  = lambda r: -1.5*m*(r*r+1)**-2.5
def rhs(r, y):           # (r^2 psi^2 g')' = 2 psi^2 g
    g, h = y; return [h, 2*g/r**2 - (2/r + 2*dpsi(r)/psi(r))*h]
r0, r1 = 1e-4, 4000.
s = solve_ivp(rhs, (r0, r1), [r0, 1.0], rtol=1e-11, atol=1e-13, dense_output=True)
c = s.y[1, -1]           # normalise g' -> 1
def integrand(r):
    g, h = s.sol(r)/c; p, dp = psi(r), dpsi(r)
    h2 = 2*g/r**2 - (2/r + 2*dp/p)*h
    x, w = np.polynomial.legendre.leggauss(60); st = np.sqrt(1-x*x)
    # flat Hessian of g(r)cos in the frame (e_r,e_th,e_ph), then conformal correction with phi = 2 log psi
    Hrr = h2*x; Hrt = -(h/r - g/r**2)*st; Htt = (h/r - g/r**2)*x; Hpp = Htt
    ur, ut = h*x, -g/r*st; f = 2*dp/p
    Grr = Hrr - 2*f*ur + f*ur; Grt = Hrt - f*ut; Gtt = Htt + f*ur; Gpp = Hpp + f*ur
    hess2 = (Grr**2 + 2*Grt**2 + Gtt**2 + Gpp**2)/p**8
    grad = np.sqrt(ur**2+ut**2)/p**2
    R = -8*lap(r)/p**5
    return 2*np.pi*np.sum(w*(hess2/grad + R*grad))*p**6*r*r
val = sum(quad(integrand, a, b, limit=400, epsrel=1e-9)[0] for a, b in [(r0,1),(1,10),(10,100),(100,r1*0.99)])
print('int / (16 pi m) =', val/(16*np.pi*m), ' (tail ~ O(m/r1))')
I = quad(lambda t: t*t, 0.45, 0.9)[0]
print('bound for |c|/(8 pi) with psi_i <= 1:', 32*np.pi*I/(8*np.pi))
print('A.5: (4*(5/8)^3) =', 4*(5/8)**3, '; 2*27^1.5*(24000 pi)^2 = %.4e' % (2*27**1.5*(24000*np.pi)**2))
# sum of squares in Step 6: 2a^2+3/4 b^2+6c^2-2ab-4ac = 2(a-(b+2c)/2)^2+(b/2-2c)^2
rng = np.random.default_rng(1); a,b,cc = rng.normal(size=(3,1000))
print('squares residual', np.abs(2*a**2+.75*b**2+6*cc**2-2*a*b-4*a*cc-2*(a-(b+2*cc)/2)**2-(b/2-2*cc)**2).max())
