#!/usr/bin/env python3
"""Check for part (b) of Theorem 6 (later slices): structure of the set J^+(S) cap {t = T} at its outermost points.

Exact Schwarzschild-AdS, M = 1 (F = 1 + z^2 - 2 z^3, horizon z = 1).  Null geodesics of g_M are unit speed geodesics of the optical metric
g_o = dz^2/F^2 + sigma/F.  S is a closed surface in {t = 0}; K = J^+(S) cap {t = T} consists of the points at optical distance <= T from S.
Outside the horizon of g_M no surface is trapped.  What is tested here are the statements about contact points in the proof of (b); they
do not use the sign of the expansions, only the last step does: the expansion decreases along the generators, so it stays negative if it is
negative on S.  For random xi, |xi| <= 0.3, let q be the maximum point of U_xi = r_* + <xi, omega> on K.  Claims:
  (1) q is the end point of a null geodesic that starts orthogonally to S and has no focal point of S up to and including q,
      although a considerable part of the wave front has passed focal points before the time T;
  (2) at q this geodesic has the direction of the gradient of U_xi (the outward null normal of the touching level set);
  (3) the expansion of the wave front at q is >= that of the level set of U_xi (so it is bounded below, and q cannot be a focal point);
  (4) along the geodesic the expansion decreases with respect to an affine parameter of g_M (Raychaudhuri).
As a check of the maxima K is also sampled directly: the end points of 60000 random geodesics of length <= T, which start at random points of S in
random directions (not orthogonal to S), never have a larger value of U_xi than q.
Prints PASS if everything holds."""
import sys, time
import numpy as np
t00 = time.time(); rng = np.random.default_rng(3); ok = True
F = lambda z: 1+z*z-2*z**3
Fp = lambda z: 2*z-6*z*z
S7 = np.sqrt(7.0)
def rstar(z):                                                                      # - int_0^z dz/F for z < 1
    return 0.25*np.log1p(-z)-0.125*np.log(2*z*z+z+1)-(5/8)*(2/S7)*(np.arctan((4*z+1)/S7)-np.arctan(1/S7))
def check(name, cond, info=''):
    global ok; ok = ok and bool(cond); print(('  ok   ' if cond else '  FAIL ')+name+('   '+info if info else ''), flush=True)

def flow(y, n, T, steps):
    """y = omega/z in R^3 (shape 3,N), n = direction (any length, as a vector in y-space).  Returns the path [(z, w, pz, pw)] of unit speed geodesics"""
    r = np.sqrt((y**2).sum(0)); z = 1/r; w = y/r; nr = (n*w).sum(0); dz = -z*z*nr; dw = (n-nr*w)*z
    sp = np.sqrt(dz**2/F(z)**2+(dw**2).sum(0)/F(z)); pz = dz/sp/F(z)**2; pw = dw/sp/F(z)
    def rhs(s):
        z, w, pz, pw = s; f = F(z); q = (pw**2).sum(0)
        return (f*f*pz, f*pw, -(f*Fp(z)*pz**2+0.5*Fp(z)*q), -f*q*w)
    s = (z, w, pz, pw); out = [s]; h = T/steps
    for _ in range(steps):
        k1 = rhs(s); k2 = rhs(tuple(a+h/2*b for a, b in zip(s, k1))); k3 = rhs(tuple(a+h/2*b for a, b in zip(s, k2))); k4 = rhs(tuple(a+h*b for a, b in zip(s, k3)))
        s = tuple(a+h/6*(p+2*q+2*r_+u) for a, p, q, r_, u in zip(s, k1, k2, k3, k4)); out.append(s)
    return out

def normal(Y, a, b, sign, e=1e-5):
    """optical unit normal direction (as a vector in y-space) of the surface Y(a,b): orthogonal in the metric dy_r^2/f^2-type; computed from the covector"""
    ya = (Y(a+e, b)-Y(a-e, b))/(2*e); yb = (Y(a, b+e)-Y(a, b-e))/(2*e); y = Y(a, b)
    cov = np.cross(ya.T, yb.T).T*sign                                             # covector annihilating the tangent vectors
    r = np.sqrt((y**2).sum(0)); w = y/r; f = r*r*F(1/r)                            # g_o = dr^2/f^2 + (r^2/f) sigma; inverse: f^2 radial, f/r^2 * r^2 tangential
    cr = (cov*w).sum(0); return f*f*cr*w+f*(cov-cr*w)

def jac(Y, a, b, sign, T, steps, e=2e-4):
    """wave front and volume element det(dX/da, dX/db, dX/ds) in the optical metric at all steps, by central differences of neighbouring geodesics"""
    P = [flow(Y(a+i*e, b+j*e), normal(Y, a+i*e, b+j*e, sign), T, steps) for i, j in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1))]
    V = []
    for k in range(steps+1):
        c, p1, m1, p2, m2 = [p[k] for p in P]; z, w, pz, pw = c; f = F(z)
        d1 = ((p1[0]-m1[0])/(2*e), (p1[1]-m1[1])/(2*e)); d2 = ((p2[0]-m2[0])/(2*e), (p2[1]-m2[1])/(2*e)); d3 = (f*f*pz, f*pw)
        t1 = np.cross(w.T, np.where(np.abs(w[0]) < 0.7, np.array([[1.], [0], [0]]), np.array([[0.], [1], [0]])).T).T; t1 = t1/np.sqrt((t1**2).sum(0)); t2 = np.cross(w.T, t1.T).T
        M = np.array([[d[0]/f, (d[1]*t1).sum(0)/np.sqrt(f), (d[1]*t2).sum(0)/np.sqrt(f)] for d in (d1, d2, d3)])
        V.append(np.linalg.det(np.moveaxis(M, -1, 0)))
    return P[0], np.array(V)

c_ = lambda x: np.cos(x); s_ = lambda x: np.sin(x)
def sph(a, b): return np.array([s_(a)*c_(b), s_(a)*s_(b), c_(a)])
ctr = np.array([[0.3], [0.2], [2.3]])
SURF = {
 'ellipsoid': (lambda a, b: ctr+np.array([[0.5], [0.22], [0.7]])*sph(a, b), 'S2', 0.12),
 'peanut': (lambda a, b: ctr+0.45*(1+0.75*c_(2*a))*sph(a, b), 'S2', 0.10),
 'corrugated sphere': (lambda a, b: ctr+0.5*(1+0.10*c_(6*a)*s_(a)**2*c_(4*b))*sph(a, b), 'S2', 0.10),
 'torus': (lambda a, b: ctr+np.array([(0.5+0.16*c_(a))*c_(b), 0.16*s_(a), (0.5+0.16*c_(a))*s_(b)]), 'T2', 0.08),
 'tube around a limacon (immersed)': (lambda a, b: (lambda x, y, dx, dy: ctr+0.35*np.array([x-dy/np.hypot(dx, dy)*0.2*c_(a), 0.2*s_(a), y+dx/np.hypot(dx, dy)*0.2*c_(a)]))(
        (1+2*c_(b))*c_(b), (1+2*c_(b))*s_(b), -2*s_(b)*c_(b)-(1+2*c_(b))*s_(b), -2*s_(b)**2+(1+2*c_(b))*c_(b)), 'T2', 0.06),
}
gradU = lambda z, w, xi: (-F(z), F(z)*(xi-(xi*w).sum(0)*w))                        # optical gradient of U_xi: (z-component, omega-component)
def Hlevel(z, w, xi, h=1e-4):
    """optical mean curvature of the level set of U_xi: divergence of the unit gradient, by central differences in y-space with volume element"""
    y = w/z
    def unit(y):
        r = np.sqrt((y**2).sum(0)); z = 1/r; w = y/r; gz, gw = gradU(z, w, xi); nn = np.sqrt(gz**2/F(z)**2+(gw**2).sum(0)/F(z))
        f = r*r*F(z); vol = (1/f)*(1/f)                                            # sqrt(det g_o) in y-space: (1/f)*(r^2/f)/r^2
        return ((-gz/z**2)*w+gw/z)/nn*vol, vol
    d = 0
    for i in range(3):
        e = np.zeros((3, 1)); e[i] = h; d = d+(unit(y+e)[0][i]-unit(y-e)[0][i])/(2*h)
    return d/unit(y)[1]

for name, (Y, top, T) in SURF.items():
    n = 190; a = (np.arange(n)+0.5)*np.pi/n if top == 'S2' else np.arange(n)*2*np.pi/n; b = np.arange(n)*2*np.pi/n
    A, B = [q.ravel() for q in np.meshgrid(a, b, indexing='ij')]; steps = 24; best = []; foc = []
    for sg in (1, -1):
        end, V = jac(Y, A, B, sg, T, steps); f_ = (V*np.sign(V[0]) <= 0).any(0); foc.append(f_); best.append(end[-1])
    zz = np.concatenate([q[0] for q in best]); ww = np.concatenate([q[1] for q in best], axis=1); FO = np.concatenate(foc); sgn = np.r_[np.ones(A.size), -np.ones(A.size)]; AA, BB = np.r_[A, A], np.r_[B, B]
    assert zz.max() < 0.95
    nx = 60; xi = rng.normal(size=(3, nx)); xi *= 0.3*rng.uniform(size=nx)**(1/3)/np.sqrt((xi**2).sum(0)); U0 = rstar(zz)
    j = np.array([np.argmax(U0+x@ww) for x in xi.T]); pa, pb, ps = AA[j].copy(), BB[j].copy(), sgn[j]
    val = lambda a, b: (lambda e: rstar(e[0])+(xi*e[1]).sum(0))(flow(Y(a, b), normal(Y, a, b, ps), T, steps)[-1])
    h = 2e-3
    for it in range(12):                                                          # Newton iteration for the maximum over the wave front
        f0 = val(pa, pb); fa, fA, fb, fB = val(pa+h, pb), val(pa-h, pb), val(pa, pb+h), val(pa, pb-h); fab = (val(pa+h, pb+h)-val(pa+h, pb-h)-val(pa-h, pb+h)+val(pa-h, pb-h))/(4*h*h)
        g1, g2 = (fa-fA)/(2*h), (fb-fB)/(2*h); h1, h2 = (fa-2*f0+fA)/h**2, (fb-2*f0+fB)/h**2; det = h1*h2-fab**2
        d1, d2 = -(h2*g1-fab*g2)/det, -(h1*g2-fab*g1)/det; lim = np.minimum(1, 2*np.pi/n/np.maximum(np.hypot(d1, d2), 1e-300)); pa, pb = pa+lim*d1, pb+lim*d2; h = max(h*0.5, 2e-4)
    good = (h1 < 0) & (det > 0) & (np.hypot(d1, d2) < 1e-5)
    e_ = []; Vs = []
    for sg in (1, -1):
        e, V = jac(Y, pa, pb, sg, T, steps); e_.append(e); Vs.append(V)
    pick = lambda u, v: np.where(ps > 0, u, v); V = pick(Vs[0], Vs[1]); V = V*np.sign(V[0])
    z, w, pz, pw = [pick(e_[0][-1][k], e_[1][-1][k]) for k in range(4)]
    nofocal = (V > 0).all(0); ratio = V[-1]/V[0]
    gz, gw = gradU(z, w, xi); nn = np.sqrt(gz**2/F(z)**2+(gw**2).sum(0)/F(z)); vz, vw = F(z)**2*pz, F(z)*pw
    ddir = np.sqrt((vz-gz/nn)**2/F(z)**2+((vw-gw/nn)**2).sum(0)/F(z))
    hs = T/steps; H = (3*np.log(V[-1])-4*np.log(V[-2])+np.log(V[-3]))/(2*hs); dH = H-Hlevel(z, w, xi)
    # expansion for g_M: area element Omega^2 V, Omega^2 = F/z^2; affine parameter of g_M: d lambda = Omega^2 ds
    zp = np.array([pick(e_[0][k][0], e_[1][k][0]) for k in range(steps+1)]); Om = F(zp)/zp**2; th = np.gradient(np.log(Om*V), hs, axis=0)/Om; mono = (np.diff(th[1:-1], axis=0) < 1e-3*np.abs(th).max()).all(0)
    # second description of K: random geodesics of random length <= T in random directions from random points of S
    m = 60000; i_ = rng.integers(A.size, size=m); lam = rng.uniform(0.3, 1, size=m); y0 = Y(A[i_], B[i_])
    r0 = np.sqrt((y0**2).sum(0)); far = flow(y0, rng.normal(size=(3, m)), T, 12); k_ = rng.integers(1, 13, size=m); zq = np.array([q[0] for q in far])[k_, np.arange(m)]; wq = np.array([q[1] for q in far])[k_, :, np.arange(m)].T
    exc = max((rstar(zq)+x@wq).max()-(rstar(zz_)+x@ww_) for x, zz_, ww_ in zip(xi.T, z, w.T))
    print('%s: T = %.2f; focal points before T on %.0f%% of the wave front; %d of %d maxima converged; volume ratio at contact points %.2f to %.2f' % (name, T, 100*FO.mean(), good.sum(), nx, ratio[good].min(), ratio[good].max()))
    check('(1) no focal point up to q', nofocal[good].all() and good.sum() > 0.9*nx)
    check('(2) direction of the generator = gradient of U_xi', ddir[good].max() < 1e-4, 'largest difference %.1e' % ddir[good].max())
    check('(3) expansion of the wave front >= expansion of the level set', dH[good].min() > -1e-3, 'smallest difference %.3g' % dH[good].min())
    check('(4) expansion decreases along the generator', mono[good].all())
    check('    no point of K has a larger U_xi', exc < 1e-9, 'largest excess %.1e' % exc)
print('PASS' if ok else 'FAIL', '(%.0fs)' % (time.time()-t00)); sys.exit(0 if ok else 1)
