"""p2: (4.6), (4.7) for NON-CONSTANT test functions on walls V of revolution of arbitrary intrinsic shape, in Fermi coordinates of V.
Independent of the author's scripts (different construction: the wall is prescribed, the ambient metric is built around it, no volume term).

Ambient metric  g = E(u,t)^2 du^2 + dt^2 + F(u,t)^2 dtheta^2,  W = {t=0},  N = d/dt = normal out of Omega = {t<0}.
   E = 1 - e t + a t^2/2 + a3 t^3,   F = f (1 + e t + b t^2/2 + b3 t^3)      => W is minimal, |A|^2 = 2 e^2, Ric(N,N) = -(a+b),
   R = 2K - 2(a+b) + 2 e^2 on W,  K = -f''/f.     a,b are free functions: R can be made as negative as we like, e.g. only for u > rho0.
Walls:  S: u = cS(t) = u0 + aS t + bS t^2,   T: u = cT(t) = u1 + aT t + bT t^2,   Y = {cS < u < cT}.
   cos gS = -aS/sqrt(1+aS^2),  cos gT = aT/sqrt(1+aT^2)   (angles inside Omega, at t = 0).
F(Omega_tau) = |W_tau| - cos gT * t - cos gS * s,  W_tau = {t = tau phi(u)} between the walls.
Compared: d/dtau F = 0, d^2/dtau^2 F = Q(phi) of (4.7), ds/dtau = (1/sin gS) int_{W cap S} phi of (4.6)."""
import numpy as np, sys
GL = np.polynomial.legendre.leggauss(60)
def quad(fn, a, b, pieces=24):
    xs = np.linspace(a, b, pieces+1); h = (xs[1:]-xs[:-1])/2; m = (xs[1:]+xs[:-1])/2
    X = m[:, None]+h[:, None]*GL[0][None, :]
    return float(np.sum(fn(X)*GL[1][None, :]*h[:, None]))
def d1(fn, x, h=1e-4): return (fn(x-2*h)-8*fn(x-h)+8*fn(x+h)-fn(x+2*h))/(12*h)
def d2(fn, x, h=1e-3): return (-fn(x-2*h)+16*fn(x-h)-30*fn(x)+16*fn(x+h)-fn(x+2*h))/(12*h*h)
def root(fn, x0):                                   # Newton for the intersection parameter
    x = x0
    for _ in range(60):
        dx = fn(x)/d1(fn, x, 1e-5); x -= dx
        if abs(dx) < 1e-15: break
    return x
def case(name, f, e, a, b, a3, b3, u0, aS, bS, u1, aT, bT, phi, brk):
    E = lambda u, t: 1-e(u)*t+a(u)*t*t/2+a3(u)*t**3
    F = lambda u, t: f(u)*(1+e(u)*t+b(u)*t*t/2+b3(u)*t**3)
    cS = lambda t: u0+aS*t+bS*t*t
    cT = lambda t: u1+aT*t+bT*t*t
    cgS, sgS = -aS/np.hypot(1, aS), 1/np.hypot(1, aS)
    cgT, sgT = aT/np.hypot(1, aT), 1/np.hypot(1, aT)
    dphi = lambda u: d1(phi, u)
    def ends(tau):
        tS = root(lambda t: t-tau*phi(cS(t)), tau*phi(u0)); tT = root(lambda t: t-tau*phi(cT(t)), tau*phi(u1))
        return tS, tT
    def wall_area(c, t):                            # area on the wall between height 0 and t
        if t == 0: return 0.0
        return quad(lambda s: 2*np.pi*F(c(s), s)*np.sqrt(E(c(s), s)**2*d1(c, s)**2+1), 0.0, t, 2)
    def parts(tau):
        tS, tT = ends(tau)
        pts = [cS(tS)]+[x for x in brk if cS(tS) < x < cT(tT)]+[cT(tT)]
        A = sum(quad(lambda u: 2*np.pi*F(u, tau*phi(u))*np.sqrt(E(u, tau*phi(u))**2+(tau*dphi(u))**2), p, q)
                for p, q in zip(pts[:-1], pts[1:]))
        return A, wall_area(cS, tS), wall_area(cT, tT)
    def Fun(tau):
        A, s, t = parts(tau); return A-cgT*t-cgS*s
    h = 4e-3
    v = {k: Fun(k*h) for k in (-3, -2, -1, 0, 1, 2, 3)}
    D1 = (-v[-3]+9*v[-2]-45*v[-1]+45*v[1]-9*v[2]+v[3])/(60*h)
    D2 = (2*v[-3]-27*v[-2]+270*v[-1]-490*v[0]+270*v[1]-27*v[2]+2*v[3])/(180*h*h)
    sv = {k: parts(k*h)[1] for k in (-2, -1, 1, 2)}
    dS = (sv[-2]-8*sv[-1]+8*sv[1]-sv[2])/(12*h)
    # formula (4.7)
    pts = [u0]+[x for x in brk if u0 < x < u1]+[u1]
    I = lambda fn: sum(quad(fn, p, q) for p, q in zip(pts[:-1], pts[1:]))
    K = lambda u: -d2(f, u)/f(u)
    R = lambda u: 2*K(u)-2*(a(u)+b(u))+2*e(u)**2
    kg = lambda u, sg: sg*d1(f, u)/f(u)
    JV = I(lambda u: 2*np.pi*f(u)*(dphi(u)**2+K(u)*phi(u)**2)) + 2*np.pi*f(u0)*kg(u0, -1)*phi(u0)**2 + 2*np.pi*f(u1)*kg(u1, 1)*phi(u1)**2
    bulk = I(lambda u: 2*np.pi*f(u)*(R(u)+2*e(u)**2)*phi(u)**2)
    def H(c):                                       # div of grad(u - c(t))/|.| at (c(0),0): normal towards increasing u
        n_u = lambda u, t: E(u, t)**-2/np.sqrt(E(u, t)**-2+d1(c, t)**2)
        n_t = lambda u, t: -d1(c, t)/np.sqrt(E(u, t)**-2+d1(c, t)**2)
        x = c(0.0)
        return (d1(lambda u: E(u, 0.)*F(u, 0.)*n_u(u, 0.), x, 1e-3)+d1(lambda t: E(x, t)*F(x, t)*n_t(x, t), 0., 1e-3))/(E(x, 0.)*F(x, 0.))
    HS, HT = H(cS), H(cT)
    lS, lT = 2*np.pi*f(u0), 2*np.pi*f(u1)
    Q = JV-0.5*bulk+HS*phi(u0)**2*lS/sgS-HT*phi(u1)**2*lT/sgT
    us = np.linspace(u0, u1, 400)
    ok = abs(D1) < 2e-6 and abs(D2-Q) < 2e-5*max(1, abs(Q)) and abs(dS-lS*phi(u0)/sgS) < 1e-6*max(1, lS)
    print(f'{"ok  " if ok else "FAIL"} {name:58s} F\'={D1:9.1e}  F\'\'={D2:14.8f}  (4.7)={Q:14.8f}  ds: {dS:9.6f}/{lS*phi(u0)/sgS:9.6f}  min R={min(R(us)):9.1f}')
    return ok
z = lambda u: 0*u
ok = True
bump = lambda u, c, w: np.exp(-((u-c)/w)**2)
# 1-3: phi not constant, nonzero on both walls
ok &= case('annulus, phi = 1+0.3 sin 2u, all terms present', lambda u: 1+0.3*np.cos(u), lambda u: 0.4*np.sin(u+1), lambda u: 0.5*np.cos(u), lambda u: -0.7+0.2*u,
           lambda u: 0.1*u, lambda u: 0.2*np.cos(3*u), 0.0, 0.5, 0.3, 1.5, -0.4, 0.25, lambda u: 1+0.3*np.sin(2*u), [])
ok &= case('annulus, cosgS=-0.45, cosgT=0.5 (as in Step 3)', lambda u: 0.8+0.1*u*u, lambda u: 0.3+0*u, lambda u: 0.2+0*u, lambda u: 0.5*np.sin(u),
           z, z, 0.0, 0.45/np.sqrt(1-0.45**2), -0.2, 1.2, 0.5/np.sqrt(0.75), 0.4, lambda u: np.cos(0.8*u), [])
ok &= case('annulus, cosgS=0.9 (as in Step 4), T free', lambda u: 1+0.2*np.sin(2*u), lambda u: 0.5*np.cos(u), z, lambda u: 0.3*np.cos(u),
           z, z, 0.0, -0.9/np.sqrt(1-0.81), 0.1, 1.0, 0.2, 0.0, lambda u: 1/(1+u*u), [])
# 4-6: long thin wall leaving X(rho0), rho0 = 1; phi = cut-off, 0 for u >= rho0; ambient R hugely negative only for u > rho0
r0 = 1.0
def cut(u): return np.where(u < r0, np.cos(np.pi*np.minimum(u, r0)/(2*r0))**2, 0.0)
neg = lambda u: 4.0e3*np.where(u > r0, (u-r0)**3, 0.0)
thin = lambda u: 0.06*np.exp(-3*u)+0.02+0.01*np.sin(6*u)
ok &= case('finger leaving X(1), R << 0 outside, cut-off phi', thin, lambda u: 0.5*np.cos(4*u), lambda u: neg(u), lambda u: neg(u),
           z, z, 0.0, 0.4, 0.3, 2.5, 0.3, 0.1, cut, [r0])
ok &= case('same, T-wall inside {u<rho0}: phi != 0 on T', thin, lambda u: 0.5*np.cos(4*u), lambda u: 0.3*np.cos(u), lambda u: 0.2+0*u,
           z, z, 0.0, 0.4, 0.3, 0.6, 0.5, 0.1, cut, [])
ok &= case('finger, collar with K_V ~ -1e2 near S, R << 0 outside', lambda u: 0.3*np.exp(-9*u)+0.03, lambda u: 0.2*np.cos(4*u), neg, neg,
           z, z, 0.0, -0.3, 0.3, 2.0, 0.3, 0.1, cut, [r0])
print('ALL PASS' if ok else 'FAILED'); sys.exit(0 if ok else 1)
