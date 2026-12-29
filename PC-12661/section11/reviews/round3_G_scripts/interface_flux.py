"""Independent test of B3, items 4 and 5: flux of X at a critical point ON the interface r = R, with a jump of qbar there.
Exterior: flat R^3 (U_g = 0, b = rho), gbar = A(r) dr^2 + r^2 dOmega^2 for a<r<R (A = 1+f'(r)^2), flat for r>R.
rhobar = (r + gam/r) sin(th) outside; inside the solution of the transmission problem.  gam = R^2 puts the critical point on r = R.
Balance:  flux(inf) - flux(a) = Int divX dx + 2 oint_{r=R} e^U (H_in - H_out) dA + 8 pi^2 k rhobar(x_1),
          divX dx = e^U Rbar dV + 2 |dU|^2 dx.
"""
import numpy as np
from scipy.integrate import quad
R, a = 1.0, 0.35
def run(gam, slope):
    fp  = lambda r: slope*(r-a)/(R-a)*(1+0.3*np.sin(5*r))     # f'(R) != 0
    A   = lambda r: 1+fp(r)**2
    dA  = lambda r, h=1e-5: (A(r+h)-A(r-h))/(2*h)
    tau = lambda r: -quad(lambda x: np.sqrt(A(x))/x, r, R, epsabs=1e-13, epsrel=1e-13)[0]   # conformal log radius, 0 at r=R
    # outside: g(s) = R(e^s + (gam/R^2) e^-s), s = log(r/R); inside the same function of tau (value and tau-derivative continuous)
    c = gam/R**2
    G  = lambda t: R*(np.exp(t)+c*np.exp(-t)); Gp = lambda t: R*(np.exp(t)-c*np.exp(-t))
    # rhobar = G sin th ; U = log(G/r), dU/dt = G'/G - (dr/dt)/r ; dr/dt = r/sqrt(A) inside, r outside
    def flux(t, r, sA):
        g, gp = G(t), Gp(t); Ut = gp/g-1/sA
        # |grad rhobar|_qbar^2 = (gp^2 sin^2 + g^2 cos^2)/r^2 ; alpha = U - log|grad rhobar|
        gpp = g
        def integrand(th):
            s2, c2 = np.sin(th)**2, np.cos(th)**2; D = gp*gp*s2+g*g*c2
            al = np.log(g)-.5*np.log(D); alt = gp/g-(gp*gpp*s2+g*gp*c2)/D
            return g*np.sin(th)*(4*Ut-2*alt+2*al*gp/g)
        return 2*np.pi*(quad(integrand, 0, np.pi/2, epsabs=1e-12, epsrel=1e-12, limit=400)[0]*2)
    ta = tau(a)
    F_a = flux(ta, a, np.sqrt(A(a)))
    rbig = 1e4; F_inf = flux(np.log(rbig/R), rbig, 1.)
    # volume terms: 2|dU|^2 dx = 2*2pi*rhobar*U_t^2 dt dth
    def dens_in(r):
        t = tau(r); sA = np.sqrt(A(r)); Ut = Gp(t)/G(t)-1/sA
        Rb = 2/r**2*(1-1/A(r))+2*dA(r)/(r*A(r)**2)
        eU = G(t)/r
        return eU*Rb*sA*r**2*4*np.pi + 2*2*np.pi*G(t)*2*Ut**2*sA/r
    V_in = quad(dens_in, a, R, epsabs=1e-11, epsrel=1e-11, limit=300)[0]
    V_out = quad(lambda t: 2*2*np.pi*G(t)*2*(Gp(t)/G(t)-1)**2, 0, 40, epsabs=1e-12, epsrel=1e-12, limit=400)[0]
    eUR = G(0)/R
    J = 2*eUR*(2/(R*np.sqrt(A(R)))-2/R)*4*np.pi*R**2
    lhs = F_inf-F_a-V_in-V_out-J
    # critical points: G'(t)=0 at th = pi/2 -> t* = log(c)/2 ; in the domain if t* > ta
    ts = .5*np.log(c); exp = 8*np.pi**2*G(ts) if ts > ta else 0.
    where = 'on r=R' if abs(ts) < 1e-12 else ('outside' if ts > 0 else 'inside')
    print(f"gam={gam:.3f} slope={slope:4.1f}  x_1 {where:8s}: residual flux {lhs:.8f}   8 pi^2 k rhobar(x_1) = {exp:.8f}   diff {lhs-exp:.1e};  jump term {J:.4f}")
for gam in (1.0, 1.3, .8):
    for sl in (0., 1., 2.5): run(gam, sl)
