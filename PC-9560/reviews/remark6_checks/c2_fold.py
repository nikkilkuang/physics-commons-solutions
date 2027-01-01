"""Independent check of step (ii): the complete construction on S_{s0} minus the closed polar cap, in ONE stereographic chart (pole of projection in
the centre of the cap, so U is a disc in the chart), grid squares as Q_j, curved metric, tube around S_{s0} in Gaussian normal form
g~ = dd^2 + gamma^(d), g_t = g~ + 2 t K~ + t^2/2 g2.  Tests: disjointness from the cap, the two-sided norm bound, |df|_{g_t} < 1 in the tube (t = f(y)),
lower bound (1+eta)^-3 off a set of area <= C_1 eta, and the area of S' against the bound in the text."""
import numpy as np, math, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
def step(x):
    x = np.clip(x, 0, 1)
    with np.errstate(divide='ignore', over='ignore', invalid='ignore'):
        a = np.where(x > 0, np.exp(-1/np.where(x > 0, x, 1)), 0.); b = np.where(x < 1, np.exp(-1/np.where(x < 1, 1-x, 1)), 0.)
    return a/(a+b)
def dstep(x):
    e = 1e-6; return (step(x+e)-step(x-e))/(2*e)
r = 0.1                                   # size of the perturbation: g~ = flat + r^2, K~ = r
def point(x, s0):
    """inverse stereographic projection from the point (0,0,+s0): chart disc |x| < X0 is the complement of the cap"""
    q = (x**2).sum(-1); return np.stack([2*x[...,0]/(1+q), 2*x[...,1]/(1+q), -(1-q)/(1+q)], -1)*s0
def frames(x, s0):
    q = (x**2).sum(-1); D = (1+q)
    a = np.stack([2/D-4*x[...,0]**2/D**2, -4*x[...,0]*x[...,1]/D**2, 4*x[...,0]/D**2], -1)*s0
    b = np.stack([-4*x[...,0]*x[...,1]/D**2, 2/D-4*x[...,1]**2/D**2, 4*x[...,1]/D**2], -1)*s0
    return a, b
M = rng.normal(size=(4,3,3)); M = (M+M.transpose(0,2,1))/2
def amb(y, k):                            # ambient smooth symmetric tensor fields
    return M[k]+0.5*np.sin(y[...,0]+2*y[...,2])[...,None,None]*M[(k+1)%4]+0.3*y[...,1][...,None,None]*M[(k+2)%4]
def pull(T, a, b):
    f = lambda u, v: np.einsum('...i,...ij,...j->...', u, T, v); return f(a,a), f(a,b), f(b,b)
def gamma(x, s0, d=0., t=0.):
    """tangential metric at distance d from S_{s0} and time t"""
    y = point(x, s0); a, b = frames(x, s0)
    T = np.eye(3)*((1+d/s0)**2)[...,None,None] + r**2*amb(y,0) + (r**2*d)[...,None,None]*amb(y,3) + (2*t*r)[...,None,None]*amb(y,1) + (t**2/2)[...,None,None]*amb(y,2)
    return pull(T, a, b)
def dual(E, F, G, p, q):                  # norm of the covector (p,q)
    return np.sqrt((G*p*p-2*F*p*q+E*q*q)/(E*G-F*F))
for rho, eta, nsq in [(0.25, 0.1, 90), (0.1, 0.02, 1500), (0.05, 0.002, 30000)]:
    hh = rho**2/4; s0 = 1+hh*0.6
    # chart radius of the cap boundary |y'| = rho, y_3 > 0
    X0 = brentq = None
    from scipy.optimize import brentq as bq
    X0 = bq(lambda R: 2*R/(1+R*R)*s0-rho, 1.0, 1e4)
    # grid squares of side L in the region |x| < X0.  The chart is large near the cap (conformal factor 2/(1+q)), so use squares adapted to log-radius:
    # coordinates (u,phi) = (log|x|, angle) for |x| > 0.01; the small disc |x| <= 0.01 is left uncovered (area <= pi (0.02 s0)^2 = small)
    u0, u1 = math.log(eta*0.2), math.log(X0)
    nphi = nsq; L = 2*math.pi/nphi; nu = int((u1-u0)/L); u1c = u0+nu*L
    N = 400000
    # sample uniformly w.r.t. the round area on U
    zmax = math.sqrt(s0*s0-rho**2)/s0
    c = rng.uniform(-1, zmax, N); ph = rng.uniform(0, 2*math.pi, N)   # c = cos(polar angle from north)
    R = np.sqrt((1+c)/(1-c)); x = np.stack([R*np.cos(ph), R*np.sin(ph)], -1)   # q=(1+c)/(1-c)
    assert np.allclose(point(x, s0)[...,2]/s0, c)
    def metric_up(u, phi, d, t):
        R = np.exp(u); x = np.stack([R*np.cos(phi), R*np.sin(phi)], -1)
        E, F, G = gamma(x, s0, d, t); cu = np.stack([x[...,0], x[...,1]], -1); cp = np.stack([-x[...,1], x[...,0]], -1)
        f = lambda v, w: E*v[...,0]*w[...,0]+F*(v[...,0]*w[...,1]+v[...,1]*w[...,0])+G*v[...,1]*w[...,1]
        return f(cu,cu), f(cu,cp), f(cp,cp)
    u = np.log(R); zero = np.zeros(N)
    i = np.floor((u-u0)/L); k = np.floor(ph/L); inside = (i >= 0) & (i < nu)
    uc, pc = u0+(i+.5)*L, (k+.5)*L
    g = metric_up(u, ph, zero, zero); gc = metric_up(uc, pc, zero, zero)
    p, q = rng.normal(size=N), rng.normal(size=N)
    n1, n2 = dual(*g, p, q), dual(*gc, p, q); comp = np.max(np.maximum(n1/n2, n2/n1)[inside])
    cj = (1+eta)**-2/dual(*gc, np.ones(N), zero)                 # l_j = cj*(u-u_left)
    m = eta/16
    a_, b_ = (u-u0)/L-i, ph/L-k
    gap = m                                                          # closed squares: shrink by a relative gap so that they are disjoint
    bump = lambda w: step((w-gap)/m)*step((1-gap-w)/m); dbump = lambda w: (dstep((w-gap)/m)*step((1-gap-w)/m)-step((w-gap)/m)*dstep((1-gap-w)/m))/m
    beta = np.where(inside, bump(a_)*bump(b_), 0.); bu = np.where(inside, dbump(a_)*bump(b_), 0.)/L; bp = np.where(inside, bump(a_)*dbump(b_), 0.)/L
    # T: 1-periodic, T' = +1 / -1 with two transitions of length eta/4
    kap = eta/4
    dT = lambda v: 1-2*step((v-(0.25-kap/2))/kap)+2*step((v-(0.75-kap/2))/kap)
    T = lambda v: np.interp(v, [0,.25,.75,1], [0,.25,-.25,0])
    varkappa = 0.02*eta*hh                                          # tube width
    n = 20/(eta*min(m*L, varkappa))                              # large, but n*L < 1e10 so that the phase is accurate in double precision
    assert n*L < 1e10
    phase = np.mod(n*cj*(a_*L), 1.0)
    un = beta*T(phase)/n; pu = beta*dT(phase)*cj+bu*T(phase)/n; pp = bp*T(phase)/n
    # (1) on S_{s0}
    nrm = dual(*g, pu, pp)
    dA = np.sqrt(g[0]*g[2]-g[1]**2)/np.exp(2*u)*(1+np.exp(2*u))**2/4/s0**2   # relative to the round area
    good = nrm >= (1+eta)**-3*(1-1e-9)
    areaU = 2*math.pi*s0**2*(1+zmax)
    bad = areaU*np.mean(dA*~good)
    gf = metric_up(u, ph, zero, un)
    nf = dual(*gf, pu, pp); dAf = np.sqrt(gf[0]*gf[2]-gf[1]**2)/np.exp(2*u)*(1+np.exp(2*u))**2/4/s0**2
    fold = areaU*np.mean(dAf*np.sqrt(np.clip(1-nf**2, 0, None)))
    # cap area in the perturbed metric
    cc = rng.uniform(zmax, 1, 100000); pq = rng.uniform(0, 2*math.pi, 100000); RR = np.sqrt((1+cc)/(1-cc)); uu = np.log(RR)
    gk = metric_up(uu, pq, np.zeros(100000), np.zeros(100000)); cap = 2*math.pi*s0**2*(1-zmax)*np.mean(np.sqrt(gk[0]*gk[2]-gk[1]**2)/np.exp(2*uu)*(1+np.exp(2*uu))**2/4/s0**2)
    C1 = 2+2*areaU
    bound = cap+C1*eta+areaU*(1+5*r*r)*math.sqrt(1-(1+eta)**-6)
    # (2) in the tube: f = beta(d/varkappa) u_n(pi(y)), t = f
    w = rng.uniform(-1, 1, N); B = step((1-np.abs(w))/0.7); dB = -np.sign(w)*dstep((1-np.abs(w))/0.7)/0.7
    f = B*un; fd = dB*un/varkappa
    gd = metric_up(u, ph, w*varkappa, f)
    full = np.sqrt(fd**2+dual(*gd, B*pu, B*pp)**2)
    capfree = np.all(beta[(i == nu-1) & (a_ > 1-gap)] == 0) if np.any(i == nu-1) else True
    print(f'rho={rho} eta={eta}: squares {nu*nphi}, comparability {comp:.5f} <= {1+eta} {comp<=1+eta}; f=0 near cap {capfree}; max|du_n| {nrm.max():.5f} (limit {(1+eta)**-1:.5f}); '
          f'area where |du_n|<(1+eta)^-3: {bad:.4f} <= C1 eta={C1*eta:.4f} {bad<=C1*eta}; max |df|_gt in tube {full.max():.5f} <1 {full.max()<1}; '
          f'cap/rho^2 {cap/rho**2:.4f} <= 4; |S\'| = {cap+fold:.4f} <= bound {bound:.4f} {cap+fold<=bound}')
