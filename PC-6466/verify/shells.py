"""Null shells collapsing into empty AdS4: numerics for null_shells.md.

AdS4 = {X.X = -1} in R^{3,2}, metric diag(-,-,+,+,+), X = (X^-1, X^0, x, y, z).  K = d_t + d_phi.
Sigma: closed spacelike surface that is marginally outer trapped just outside the shell.
P: past directed outward null normal with K.P = 1;  k: other null normal with k.P = 1.
Charges of the shell: 8 pi G Q_xi = int theta_k (xi.P) dA  (xi = K gives E - J).
(*) for shells:  N = 8 pi G (E-J) / sqrt(A (A + 4 pi)) >= 1.

usage: shells.py check                                      formulas and theorems of null_shells.md (1 min)
       shells.py minimise bar|free|graph|mM L1,L2,.. s1,s2,.. seed out.jsonl [l0]    smallest N near given areas (m4: 4-fold ridges)
       shells.py table data/shells/*.jsonl                  smallest N per area, made strictly admissible on a finer grid
       shells.py tube M                                     infinitely long tubes (s -> infinity)
       shells.py cell                                       wrinkles on very small shells (s -> 0)
"""
import os, sys, json, time
os.environ.setdefault("XLA_FLAGS", "--xla_cpu_multi_thread_eigen=false intra_op_parallelism_threads=1")
import numpy as np, jax, jax.numpy as jnp
jax.config.update("jax_enable_x64", True)
PI = np.pi

# ---------------------------------------------------------------- geometry of a surface in AdS4
ETA = jnp.array([-1., -1., 1., 1., 1.])
def dot(a, b): return jnp.sum(ETA * a * b)
def rotation(i, j):
    m = np.zeros((5, 5)); m[i, j] = -1; m[j, i] = 1; return jnp.array(m)
KT, KPHI = rotation(0, 1), rotation(2, 3)                    # d_t and d_phi act as X -> KT X, X -> KPHI X
K = KT + KPHI
_IDX = np.array([[j for j in range(5) if j != i] for i in range(5)]); _SGN = jnp.array([(-1.)**i for i in range(5)])
def det4(m):
    a = lambda i, j: m[0, i]*m[1, j] - m[0, j]*m[1, i]
    b = lambda i, j: m[2, i]*m[3, j] - m[2, j]*m[3, i]
    return a(0,1)*b(2,3) - a(0,2)*b(1,3) + a(0,3)*b(1,2) + a(1,2)*b(0,3) - a(1,3)*b(0,2) + a(2,3)*b(0,1)
def orthogonal(a, b, c, d):                                  # vector orthogonal to four vectors of R^{3,2}
    m = jnp.stack([a, b, c, d]); return ETA * _SGN * jnp.array([det4(m[:, _IDX[i]]) for i in range(5)])

def densities(X, dX, ddX, orient, K=K):
    """Local quantities at a point; dX has shape (2,5), ddX (2,2,5).  orient = +-1 makes nu point outwards.  K: generator of the Killing field, K.P = 1."""
    KX = K @ X; g = (dX*ETA) @ dX.T; det = g[0,0]*g[1,1] - g[0,1]**2
    ginv = jnp.array([[g[1,1], -g[0,1]], [-g[0,1], g[0,0]]]) / det
    nu = orthogonal(X, dX[0], dX[1], KX); nu = orient * nu / jnp.sqrt(dot(nu, nu))       # unit, orthogonal to Sigma and to K
    V = (ginv @ ((dX*ETA) @ KX)) @ dX                                                    # tangential part of K
    psi = jnp.sqrt(-dot(KX - V, KX - V)); n = (KX - V)/psi                               # psi^2 = N^2 + |V|^2
    P = (nu - n)/psi; k = psi*(nu + n)/2                                                 # K.P = 1, k.P = 1
    chi_P = -ddX @ (ETA*P); chi_k = -ddX @ (ETA*k)                                       # second fundamental forms
    theta_P, theta_k = jnp.sum(ginv*chi_P), jnp.sum(ginv*chi_k)
    det_P = (chi_P[0,0]*chi_P[1,1] - chi_P[0,1]**2)/det
    dA = jnp.sqrt(det); c = ginv @ ((dX*ETA) @ (K @ P))                                  # tangential part of K P (upper index)
    return dict(dA=dA, theta_P=theta_P, det_P=det_P, theta_k=theta_k, X=X, P=P, metric=det,
                EmJ=theta_k*dA, V2=dot(V, V), N2=-dot(KX, KX),
                cCV=(theta_P*c - ginv @ chi_P @ c) @ ((dX*ETA) @ V), c2=c @ ((dX*ETA) @ (K @ P)), chi_cc=c @ chi_P @ c,      # <cof(chi_P) c, V>, |c|^2, chi_P(c,c)
                PKKP=dot(P, K @ (K @ P)), PKKX=dot(P, K @ (K @ X)))
def kappa_max(d): return d['theta_P']/2 + jnp.sqrt(jnp.maximum(d['theta_P']**2/4 - d['det_P'], 0.))      # larger eigenvalue of chi_P

# ---------------------------------------------------------------- families of surfaces: two functions rho, T on the sphere
def harmonics(y, L):
    """real spherical harmonics with mean square 1, order (l,m), l <= L"""
    from math import factorial
    x, s = jnp.cos(y[0]), jnp.sin(y[0]); leg = {}
    for m in range(L+1):
        leg[m, m] = 1. if m == 0 else leg[m-1, m-1]*(2*m-1)*s
        if m < L: leg[m+1, m] = x*(2*m+1)*leg[m, m]
        for l in range(m+2, L+1): leg[l, m] = (x*(2*l-1)*leg[l-1, m] - (l+m-1)*leg[l-2, m])/(l-m)
    f = lambda l, m: np.sqrt((2*l+1)*factorial(l-abs(m))/factorial(l+abs(m))*(1 if m == 0 else 2))*leg[l, abs(m)]*(jnp.cos(m*y[1]) if m >= 0 else jnp.sin(-m*y[1]))
    return jnp.array([f(l, m) for l in range(L+1) for m in range(-l, l+1)])
def boost(u, W):                                             # exp(uD): boost along x that commutes with K
    c, s = jnp.cosh(u), jnp.sinh(u); return jnp.array([c*W[0]+s*W[2], c*W[1]+s*W[3], s*W[0]+c*W[2], s*W[1]+c*W[3], W[4]])
def point_graph(y, d, rho, T, ell):
    """r = exp(rho) as a function of the direction n, global time T"""
    th, ph = y + d; r = jnp.exp(rho); q = jnp.sqrt(1 + r*r); s = jnp.sin(th)
    return jnp.array([q*jnp.cos(T), q*jnp.sin(T), r*s*jnp.cos(ph), r*s*jnp.sin(ph), r*jnp.cos(th)])
def point_bar(y, d, rho, T, ell):
    """long bar: exp(uD) applied to (q cosT, q sinT, 0, r cos chi, r sin chi), u = ell cos(al), y = (al, chi).
    The result is given in the frame moved back by exp(-u(y) D); all products are unchanged by that."""
    al, chi = y + d; s = jnp.sin(al); r = s*jnp.sqrt((1+1/ell)/(s*s+1/ell))*jnp.exp(rho); q = jnp.sqrt(1 + r*r)
    du = -ell*(jnp.sin(y[0])*jnp.sin(d[0]) + jnp.cos(y[0])*2*jnp.sin(d[0]/2)**2)
    return boost(du, jnp.array([q*jnp.cos(T), q*jnp.sin(T), 0., r*jnp.cos(chi), r*jnp.sin(chi)]))
def taylor(c, d): return c[0] + c[1]*d[0] + c[2]*d[1] + .5*c[3]*d[0]**2 + c[4]*d[0]*d[1] + .5*c[5]*d[1]**2
class Family:
    """kind 'graph': radial graphs, 'free': long bars, both without symmetry; 'bar': bars symmetric under z -> -z and under the rotation by pi about z;
    'mM': radial graphs symmetric under z -> -z and under the rotation by 2 pi/M about z (M ridges along the meridians)."""
    def __init__(s, kind, L, ntheta, nphi):
        x, w = np.polynomial.legendre.leggauss(ntheta); s.kind = kind; s.orient = 1.
        if kind[0] == 'm': s.ridges(int(kind[1:]), L, ntheta, nphi, x, w); return
        if kind == 'bar': x, w, ph = x[ntheta//2:], 2*w[ntheta//2:], PI*(np.arange(nphi)+.5)/nphi       # quarter of the sphere
        else: ph = 2*PI*(np.arange(nphi)+.37)/nphi
        th, F = np.meshgrid(np.arccos(x), ph, indexing='ij'); s.y = jnp.array(np.stack([th.ravel(), F.ravel()], 1))
        s.w = jnp.array(((w/np.sin(np.arccos(x)))[:, None]*np.ones(nphi)*2*PI/nphi).ravel())            # weights for d theta d phi
        lm = [(l, m) for l in range(L+1) for m in range(-l, l+1)]; keep = [i for i, (l, m) in enumerate(lm) if kind != 'bar' or (l % 2 == 0 and m >= 0)]
        h = lambda y: harmonics(y, L)[jnp.array(keep)]; h1 = jax.jacfwd(h); h2 = jax.jacfwd(h1)
        def jet(y): a, b, c = h(y), h1(y), h2(y); return jnp.stack([a, b[:,0], b[:,1], c[:,0,0], c[:,0,1], c[:,1,1]], 1)
        s.Y = jnp.array(np.array(jax.jit(jax.vmap(jet))(s.y))); s.lm = [lm[i] for i in keep]; s.n = len(keep); s.kind = kind       # (points, harmonics, 6)
        s.point = point_graph if kind == 'graph' else point_bar; s.orient = 1.
        d = s.local(s.start(1., .5)); s.orient = float(np.sign(np.array(d['theta_P']).mean()))
    def ridges(s, M, L, ntheta, nphi, x, w):
        from scipy.special import sph_harm_y
        th, w, ph = np.arccos(x[ntheta//2:]), 2*w[ntheta//2:], 2*PI/M*(np.arange(nphi)+.37)/nphi
        a, b = [q.ravel() for q in np.meshgrid(th, ph, indexing='ij')]; s.y = jnp.array(np.stack([a, b], 1))
        s.w = jnp.array(((w/np.sin(th))[:, None]*np.ones(nphi)*2*PI/nphi).ravel()); Y = {}
        for m in range(0, L+1, M):
            for l in range(m, L+1, 2):                                                                    # l + m even: symmetric under z -> -z
                f, g, h = sph_harm_y(l, m, a, b, diff_n=2); J = np.sqrt(4*PI*(2 if m else 1))*np.stack([f, g[..., 0], g[..., 1], h[..., 0, 0], h[..., 0, 1], h[..., 1, 1]], 1)
                Y[l, m] = J.real
                if m: Y[l, -m] = J.imag
        s.lm = sorted(Y); s.n = len(s.lm); s.Y = jnp.array(np.stack([Y[k] for k in s.lm], 1)); s.point = point_graph
        d = s.local(s.start(1., .5)); s.orient = float(np.sign(np.array(d['theta_P']).mean()))
    def start(s, ell, r): return jnp.zeros(1+2*s.n).at[0].set(np.log(ell)).at[1].set(np.log(r))         # parameters: ln ell, rho_lm, T_lm
    def local(s, c):
        ell = jnp.exp(c[0]); rho = jnp.einsum('pha,h->pa', s.Y, c[1:1+s.n]); T = jnp.einsum('pha,h->pa', s.Y, c[1+s.n:])
        def one(y, r, t):
            f = lambda d: s.point(y, d, taylor(r, d), taylor(t, d), ell); z = jnp.zeros(2)
            q = densities(f(z), jax.jacfwd(f)(z).T, jnp.moveaxis(jax.jacfwd(jax.jacfwd(f))(z), 0, -1), s.orient)
            back = (lambda W: W) if s.kind[0] in 'gm' else (lambda W: boost(ell*jnp.cos(y[0]), W))
            X, P = back(q['X']), back(q['P']); q['E'] = q['theta_k']*dot(KT@X, P)*q['dA']; q['J'] = -q['theta_k']*dot(KPHI@X, P)*q['dA']; return q
        return jax.vmap(one)(s.y, rho, T)
    def charges(s, c):
        """N, s = A/4 pi, GE, GJ, local quantities"""
        d = s.local(c); I = lambda k: jnp.sum(s.w*d[k]); A = I('dA'); return I('EmJ')/jnp.sqrt(A*(A+4*PI)), A/4/PI, I('E')/8/PI, I('J')/8/PI, d

# ---------------------------------------------------------------- minimisation
def grids(kind, L):
    g = (2*((3*L+16)//2), 3*L+16) if kind == 'bar' else (2*((3*L+16)//2), 2*(2*(L//int(kind[1:]))+7)) if kind[0] == 'm' else (2*((3*L+14)//2), 4*((3*L+14)//2))
    return g, tuple(2*(3*n//4) for n in g)
def make_problem(kind, L):
    grid, fine = grids(kind, L)
    F, G = Family(kind, L, *grid), Family(kind, L, *fine)
    def slacks(F, d, s): return (d['metric']/jnp.sin(F.y[:,0])**2/s**2, d['theta_k'], d['theta_P'], d['det_P'])
    def objective(c, nu, target):
        """N + penalty for the area - nu * mean log of: spacelike, shell energy > 0, no caustic (chi_P > 0)"""
        N, s, E, J, d = F.charges(c); sl = slacks(F, d, s); ok = jnp.min(jnp.array([y.min() for y in sl])) > 0
        return N + 3*jnp.log(s/target)**2 - nu*sum(jnp.mean(jnp.log(jnp.where(y > 0, y, 1.))) for y in sl), (ok, N, s)
    def report(c): N, s, E, J, d = G.charges(c); return N, s, E, J, jnp.array([y.min() for y in slacks(G, d, s)[1:]]), kappa_max(d).max()
    return F, jax.jit(jax.value_and_grad(objective, has_aux=True)), jax.jit(objective), jax.jit(report)
def bfgs(vg, val, c, nu, target, itmax=2500):
    (f, a), g = vg(c, nu, target); f, g, H, small = float(f), np.array(g), np.eye(len(c))*.02, 0
    for it in range(itmax):
        d = -H@g
        if d@g > 0: H = np.eye(len(c))*.02; d = -H@g
        t = min(1., .3/np.max(abs(d))); accepted = False
        for _ in range(35):
            f1, a1 = val(c+t*d, nu, target)
            if bool(a1[0]) and np.isfinite(float(f1)) and float(f1) <= f + 1e-4*t*(d@g): accepted = True; break
            t *= .4
        if not accepted: break
        (f1, a1), g1 = vg(c+t*d, nu, target); g1 = np.array(g1); y, p = g1-g, t*d; c = c+p; r = y@p
        if r > 1e-14: Hy = H@y; H = H - (np.outer(p, Hy)+np.outer(Hy, p))/r + ((y@Hy)/r+1)/r*np.outer(p, p)
        small = small+1 if f-float(f1) < 1e-9 else 0; f, a, g = float(f1), a1, g1
        if small > 3: break
    return c, a, it
def minimise(kind, Ls, targets, seed, out, ell0=None):
    rng = np.random.default_rng(seed); t0 = time.time(); previous = None
    for target in targets:
        for L in Ls:
            F, vg, val, report = make_problem(kind, L); n = F.n; c = None
            if previous is not None:                         # start from the last solution, shrunk towards a round shape until admissible
                lm0, c0 = previous; c1 = np.zeros(1+2*n); c1[0] = c0[0]
                for i, lm in enumerate(lm0):
                    if lm in F.lm: j = F.lm.index(lm); c1[1+j] = c0[1+i]; c1[1+n+j] = c0[1+len(lm0)+i]
                for f in (1., .98, .95, .9, .8, .6, .4, .2, 0.):
                    q = f*c1; q[:2] = c1[:2]
                    if bool(val(q, 0., target)[1][0]): c = q; break
            if c is None:                                    # random start
                lev = np.array([l for l, m in F.lm])
                for tries in range(5000):
                    decay = np.exp(-rng.uniform(.5, 1.4)*lev); amp = rng.uniform(.3, 1.)
                    if kind[0] in 'gm': head, r0 = 0., np.sqrt(target)
                    else: head, r0 = (rng.uniform(-1, 1.5) if ell0 is None else np.log(ell0)), (np.exp(rng.uniform(-1.5, .3)) if ell0 is None else .7)
                    c = np.r_[head, rng.normal(size=n)*decay*.4*amp, rng.normal(size=n)*decay*.4*amp*min(1., np.sqrt(target))/(1+target)**.25]; 
                    if kind[0] == 'm':                       # ridges of random amplitude, plus smooth axisymmetric parts
                        M = int(kind[1:]); fac = np.array([np.exp(-((l-abs(m))/6.)**2)*(abs(m) == M)/M**1.5 + .1*np.exp(-l/4.)*(m == 0) for l, m in F.lm])*amp*2*.8**tries
                        c = np.r_[0., rng.normal(size=n)*fac, rng.normal(size=n)*fac*np.sqrt(target)]
                    c[1] = np.log(r0); c[1+n] = 0
                    if bool(val(c, 0., target)[1][0]): break
                else: print('no admissible start'); continue
            N0, its = float(val(c, 0., target)[1][1]), 0
            for nu in (1e-2, 1e-3, 1e-4, 1e-5, 1e-6): c, a, it = bfgs(vg, val, c, nu, target); its += it
            N, s, E, J, sl, kmax = map(np.array, report(c)); previous = (F.lm, c) if kind[0] != 'g' else None
            rec = dict(kind=kind, L=L, target=target, seed=seed, Nstart=N0, N=float(a[1]), Nfine=float(N), s=float(s), E=float(E), J=float(J), min_theta_k=float(sl[0]), min_theta_P=float(sl[1]), min_det=float(sl[2]), kappa_max=float(kmax), its=its, c=[float(x) for x in c])
            open(out, 'a').write(json.dumps(rec)+'\n')
            print('%s L=%d s=%.4g: N %.4f -> %.6f (fine grid %.6f)  E=%.4g J=%.4g J/E=%.3f  min theta_k %.1e theta_P %.1e det %.1e  kappa_max %.2f  its=%d t=%.0f' % (kind, L, s, N0, a[1], N, E, J, J/E, *sl, kmax, its, time.time()-t0), flush=True)

def strict(r):
    """scale the deformation of an end point down until all constraints hold on two finer grids; returns (factor, s, N) or None"""
    c0 = np.array(r['c']); (nt, nf), _ = grids(r['kind'], r['L']); G = [Family(r['kind'], r['L'], 2*nt+6, 2*nf+3), Family(r['kind'], r['L'], 2*(nt+nt//2)+14, 3*nf+4)]
    ev = [jax.jit(lambda c, F=F: (lambda q: (q[0], q[1], jnp.array([(q[4]['metric']/jnp.sin(F.y[:, 0])**2).min(), q[4]['theta_k'].min(), q[4]['theta_P'].min(), q[4]['det_P'].min()])))(F.charges(c))) for F in G]
    for f in (1., .999, .998, .997, .996, .995, .993, .99, .985, .98, .97, .96, .95, .93, .9, .87, .84, .8):
        c = f*c0; c[:2] = c0[:2]; q = [[np.array(x) for x in e(jnp.array(c))] for e in ev]
        if min(x[2].min() for x in q) > 0: return f, float(q[1][1]), float(q[1][0])
def table(files):
    runs = [json.loads(l) for f in files for l in open(f)]; print('%d runs; smallest N on the fine grid %.6f' % (len(runs), min(r['Nfine'] for r in runs)))
    print('   s    runs  smallest N (fine grid)  kind   L   J/E     min theta_k*R  min theta_P*R  min det*R^2 | made strictly admissible: factor, s, N, (N-1)/s')
    for t in sorted(set(r['target'] for r in runs)):
        q = [r for r in runs if r['target'] == t and abs(r['Nfine']/r['N']-1) < 3e-3 and abs(r['s']/t-1) < .1]      # resolved on the grid and near the target area
        for i, b in enumerate(sorted(q, key=lambda r: r['Nfine'])[:3]):                                             # best three runs
            R = np.sqrt(b['s']); z = strict(b)
            print('%6.3g %5d  %.6f (%.6f)    %-5s %3d  %6.3f   %9.1e      %9.1e     %9.1e | %s' % (t, len(q), b['N'], b['Nfine'], b['kind'], b['L'], b['J']/b['E'], b['min_theta_k']*R, b['min_theta_P']*R, b['min_det']*R*R, '%.3f %.5f %.6f %.4f' % (*z, (z[2]-1)/z[1]) if z else 'none'), flush=True)

# ---------------------------------------------------------------- infinitely long tubes: s -> infinity
D = jnp.zeros((5, 5)).at[0, 2].set(1).at[2, 0].set(1).at[1, 3].set(1).at[3, 1].set(1)      # boost commuting with K
def tubes(M, seeds=(1, 2, 3)):
    """Surfaces invariant under exp(eta (D + b K)); cross section (q cosT, q sinT, 0, r cos chi, r sin chi), Fourier series up to order M
    for ln r and T.  Charges and area per unit eta; for s -> infinity (*) reads N = 8 pi G (E-J)' / A' >= 1."""
    n = 2*M+1; k = np.arange(1, M+1); t0 = time.time()
    def grid(m, off): x = 2*PI*(np.arange(m)+off)/m; C, S = np.cos(np.outer(x, k)), np.sin(np.outer(x, k)); return jnp.array(x), jnp.array(np.stack([np.c_[np.ones(m), C, S], np.c_[np.zeros(m), -k*S, k*C], np.c_[np.zeros(m), -k*k*C, -k*k*S]]))
    def point(x, r, t, b, orient):
        pol = lambda c, d: c[0] + c[1]*d + .5*c[2]*d*d
        def f(d): R, T = jnp.exp(pol(r, d)), pol(t, d); q = jnp.sqrt(1+R*R); return jnp.array([q*jnp.cos(T), q*jnp.sin(T), 0., R*jnp.cos(x+d), R*jnp.sin(x+d)])
        X, X1, X2 = f(0.), jax.jacfwd(f)(0.), jax.jacfwd(jax.jacfwd(f))(0.); G = D + b*K
        return densities(X, jnp.stack([G@X, X1]), jnp.stack([jnp.stack([G@(G@X), G@X1]), jnp.stack([G@X1, X2])]), orient)
    orient = float(jnp.sign(point(0., jnp.array([-.5, 0, 0]), jnp.zeros(3), 0., 1.)['theta_P']))
    def local(c, g):
        x, Y = g; d = jax.vmap(lambda x, r, t: point(x, r, t, c[2*n], orient))(x, (Y@c[:n]).T, (Y@c[n:2*n]).T); return d, 2*PI/len(x)
    def objective(c, nu, g):
        d, h = local(c, g); A = h*jnp.sum(d['dA']); a = A/2/PI
        sl = (d['metric']/a**2, d['theta_k']*a, d['theta_P']*a, d['det_P']*a*a); lo = jnp.array([y.min() for y in sl]); N = h*jnp.sum(d['EmJ'])/A
        return N - nu*sum(jnp.mean(jnp.log(jnp.where(y > 0, y, 1.))) for y in sl), (lo.min() > 0, N, lo)
    g1, g2 = grid(6*M+20, .3), grid(24*M+80, .1); val = jax.jit(lambda c, nu, t: objective(c, nu, g1)); vg = jax.jit(jax.value_and_grad(lambda c, nu, t: objective(c, nu, g1), has_aux=True))
    lev = np.r_[0, k, k]
    c = np.zeros(2*n+1); c[0] = np.log(.6); c[n+2] = -.05; c = bfgs(vg, val, c, 1., 0.)[0]                 # round tubes have det chi_P = 0; start from an interior point
    for seed in seeds:
        rng = np.random.default_rng(seed)
        for amp in .3*.8**np.arange(30):
            q = c + rng.normal(size=2*n+1)*np.r_[np.exp(-.5*lev), np.exp(-.5*lev), 1.]*amp
            if bool(val(q, 0., 0.)[1][0]): break
        N0 = float(val(q, 0., 0.)[1][1])
        for nu in 10.**-np.arange(0, 7.5, .5): q, a, it = bfgs(vg, val, q, nu, 0.)
        N, lo = objective(jnp.array(q), 0., g2)[1][1:]; print('tubes, %d Fourier modes, seed %d (amplitude %.3f): N %.3f -> %.6f (fine grid %.6f)  b = %.1e  min theta_k %.1e  min det %.1e  t=%.0f' % (M, seed, amp, N0, float(a[1]), float(N), q[2*n], float(lo[1]), float(lo[3]), time.time()-t0), flush=True)

# ---------------------------------------------------------------- ridges on very small shells: s -> 0
# leading-order functional F for ridges, w = 1: h' = U, tau' = V;  the positive form of small_f reduces to 3/4 + U^2/4 + 3V^2/4 + (V - V^2/2) U' after integration by parts
def cell_F(U, V, dU): return jnp.mean(.75 + U**2/4 + .75*V**2 + (V - V**2/2)*dU)
def cell_piecewise(nmax=480):
    """inf F over periodic h, tau with (h+tau)'' <= 1, (h-tau)'' <= 2; h', tau' piecewise linear on n cells, exact integrals"""
    from scipy.optimize import minimize
    def F(z, n):
        l = jnp.exp(z[0]); h = l/n; dp = h - l*jax.nn.softmax(z[1:n+1]); dq = 2*h - 2*l*jax.nn.softmax(z[n+1:])            # increments of p' = h'+tau' and q' = h'-tau'
        p, q = (jnp.concatenate([jnp.zeros(1), jnp.cumsum(d)]) for d in (dp, dq)); av = lambda y: jnp.mean((y[1:]+y[:-1])/2); p, q = p-av(p), q-av(q); U, V = (p+q)/2, (p-q)/2
        U0, U1, V0, V1 = U[:-1], U[1:], V[:-1], V[1:]; sq = lambda a, b: (a*a+a*b+b*b)/3
        return .75 + jnp.mean(sq(U0, U1)/4 + .75*sq(V0, V1)) + jnp.sum(((V0+V1)/2 - sq(V0, V1)/2)*(U1-U0))/l
    def opt(z, n):
        vg = jax.jit(jax.value_and_grad(lambda z: F(z, n)))
        for k in range(3): r = minimize(lambda z: tuple(np.array(x, dtype=float) for x in vg(z)), z, jac=True, method='L-BFGS-B', options=dict(maxiter=40000, maxfun=80000, ftol=1e-16, gtol=1e-11)); z = r.x
        return r.fun, z
    n = 30; c = []
    for seed in range(20): rng = np.random.default_rng(seed); c.append(opt(np.r_[np.log(rng.uniform(.5, 3)), rng.normal(size=2*n)*rng.uniform(.5, 3)], n))
    c.sort(key=lambda t: t[0]); print('n = 30, 20 random starts, lowest five:', ' '.join('%.6f' % x[0] for x in c[:5])); z = c[0][1]; out = []
    while True:
        f, z = opt(z, n); out.append(f); print('n = %d: min F = %.6f, period %.4f' % (n, f, np.exp(z[0])), flush=True)
        if 2*n > nmax: break
        z = np.r_[z[0], np.repeat(z[1:n+1], 2), np.repeat(z[n+1:], 2)]; n *= 2
    print('extrapolated (error ~ 1/n): min F = %.4f, so N = 1 + (2F/3) s = 1 + %.4f s for s -> 0' % (2*out[-1]-out[-2], 2*(2*out[-1]-out[-2])/3))
def cell_smooth(M=16, seed=0):
    """the same with M Fourier modes and a barrier, so that the constraints hold strictly"""
    k = 2*PI*np.arange(1, M+1); x = np.arange(8*M)/(8*M); C, S = jnp.array(np.cos(np.outer(x, k))), jnp.array(np.sin(np.outer(x, k))); k = jnp.array(k)
    def fields(z): l = jnp.exp(z[0]); a = z[1:].reshape(4, M); f = lambda c, s: (C@c + S@s, (S@(-k*c) + C@(k*s))/l); return (*f(a[0], a[1]), *f(a[2], a[3]))      # U, U', V, V'
    def obj(z, nu, t):
        U, dU, V, dV = fields(z); sl = (1-dU-dV, 2-dU+dV); ok = jnp.minimum(sl[0].min(), sl[1].min()) > 0; F = cell_F(U, V, dU)
        return F - nu*sum(jnp.mean(jnp.log(jnp.where(y > 0, y, 1.))) for y in sl), (ok, F)
    vg, val = jax.jit(jax.value_and_grad(obj, has_aux=True)), jax.jit(obj); best = (9, None)
    for r in range(6):
        rng = np.random.default_rng(seed+r); z = np.r_[np.log(1.6), (rng.normal(size=(4, M))*.1/np.arange(1, M+1)**1.5).ravel()]
        while not bool(val(z, 0., 0.)[1][0]): z[1:] *= .7
        for nu in (3e-2, 1e-2, 3e-3, 1e-3, 3e-4): z, a, it = bfgs(vg, val, z, nu, 0.)
        if float(a[1]) < best[0]: best = (float(a[1]), z)
    return best[0], np.exp(best[1][0]), best[1][1:].reshape(4, M)
def ridged(par, y):
    """r = R (1 + R^2 sin^2(th) h(ph/R)),  T = R^3 sin^2(th) tau(ph/R), h and tau of period l; a: Fourier coefficients of h', tau'"""
    R, l, a = par; k = 2*PI*jnp.arange(1, a.shape[1]+1)/l; C, S = jnp.cos(k*y[1]/R), jnp.sin(k*y[1]/R); h, tau = S@(a[0]/k)-C@(a[1]/k), S@(a[2]/k)-C@(a[3]/k); s2 = jnp.sin(y[0])**2; return at(R*(1+R*R*s2*h), R**3*s2*tau, y)
def ridged_shell(R, l, a, m):
    nphi = 8*a.shape[1]; x, w = np.polynomial.legendre.leggauss(60); th, ph = np.arccos(x), 2*PI/m*np.arange(nphi)/nphi; T, F = np.meshgrid(th, ph, indexing='ij'); W = ((w/np.sin(th))[:, None]*np.ones(nphi)*2*PI/nphi).ravel()
    return integrate(ridged, (R, l, a), np.stack([T.ravel(), F.ravel()], 1), W)
def cells():
    cell_piecewise(); f, l, a = cell_smooth(); print('smooth solution with 16 Fourier modes: F = %.5f, period %.4f' % (f, l))
    for m in (40, 80, 160, 320):                             # the amplitude is lowered by a factor 1 - 9 R^2, so that all constraints hold strictly at finite R
        R = 2*PI/(m*l); d = ridged_shell(R, l, (1-9*R*R)*a, m)
        print('explicit shell with %d ridges: s = %.6f  N = %.7f  (N-1)/s = %.4f  (2F/3 = %.4f)   min theta_k R %.1e  min theta_P R %.2f  min det R^2 %.1e' % (m, d['s'], d['N'], (d['N']-1)/d['s'], 2*f/3, d['min_theta_k']*R, d['min_theta_P']*R, d['min_det']*R*R))

# ---------------------------------------------------------------- the bound A <= 6 pi G (E-J), Theorem E(i)
C0, A0, B0 = 4/3, 5/7, 8/15
def bound_data(X, dX, ddX, orient, sign):
    """Y = phi1 c + phi2 *c + psi *V (times dA, upper index) and <M, chi_P> = (N^2+|V|^2) theta_P/2 - div Y - 4/3 from the formulas of the text.
    *c is defined by Dz = P_z V - z c + *c;  sign = +-1 is the orientation of * and must be the same at all points."""
    d = densities(X, dX, ddX, orient); P, z, p = d['P'], X[4], d['P'][4]; g = (dX*ETA) @ dX.T; ginv = jnp.linalg.inv(g); chi = -ddX @ (ETA*P); up = lambda W: ginv @ ((dX*ETA) @ W)
    V, c, Dz = up(K@X), up(K@P), ginv @ dX[:, 4]; rot = lambda v: sign*jnp.array([[0., 1.], [-1., 0.]]) @ (g@v)/d['dA']
    sc, sV = rot(c), rot(V); a = jnp.abs(p); q = lambda u, v: u @ chi @ v; ip = lambda u, v: u @ g @ v; th = d['theta_P']; cof = lambda u, v: th*ip(u, v) - q(u, v)
    ph1, ph1p = (C0+B0*a)/(1+a), jnp.sign(p)*(B0-C0)/(1+a)**2; ph2, ph2z = p*(B0*p*z-A0)/(1+a)**2, B0*p*p/(1+a)**2; ph2p = (2*B0*p*z-A0)/(1+a)**2 - 2*jnp.sign(p)*ph2/(1+a)
    psi, psip = -B0*p*a/(1+a), -B0*(2*a+a*a)/(1+a)**2; w = -z*c + sc
    M = .5*(d['N2']+d['V2'])*th - p*(z*ph1-ph2)*th - ph1*cof(c, V) - ph2*cof(V, sc) - ph1p*q(w, c) - ph2p*q(w, sc) - psip*q(w, sV)
    return d['dA']*(ph1*c+ph2*sc+psi*sV), M, dict(d, z=z, p=p, dev=Dz-p*V+z*c-sc, div_sc=-p*th+cof(V, sc), div_sV=2*(ip(V, sc)-p), sc=d['dA']*sc, sV=d['dA']*sV)
# ---------------------------------------------------------------- checks
from functools import partial
@partial(jax.jit, static_argnums=0)
def bound_check(X, par, y, orient, sign):
    """divergences by automatic differentiation minus the formulas; <M, chi_P>"""
    def at_y(y): f = lambda y: X(par, y); return bound_data(f(y), jax.jacfwd(f)(y).T, jnp.moveaxis(jax.jacfwd(jax.jacfwd(f))(y), 0, -1), orient, sign)
    def one(y):
        Y, M, d = at_y(y); div = lambda k: jnp.trace(jax.jacfwd(k)(y))/d['dA']
        return dict(err=.5*(d['N2']+d['V2'])*d['theta_P'] - div(lambda y: at_y(y)[0]) - C0 - M, e1=div(lambda y: at_y(y)[2]['sc'])-d['div_sc'], e2=div(lambda y: at_y(y)[2]['sV'])-d['div_sV'], dev=jnp.abs(d['dev']).max(), M=M, size=.5*(d['N2']+d['V2'])*jnp.abs(d['theta_P'])+1)
    return jax.vmap(one)(y)
@partial(jax.jit, static_argnums=0)
def local_quantities(X, par, y, orient, K):
    def one(y):
        f = lambda y: X(par, y); d = densities(f(y), jax.jacfwd(f)(y).T, jnp.moveaxis(jax.jacfwd(jax.jacfwd(f))(y), 0, -1), orient, K); d['kmax'] = kappa_max(d)
        d['e'] = d['theta_k']*dot(KT@d['X'], d['P'])*d['dA']; d['j'] = -d['theta_k']*dot(KPHI@d['X'], d['P'])*d['dA']; return d
    return jax.vmap(one)(y)
def integrate(X, par, y, w, K=K):
    """N, s, E, J and local quantities for the surface y -> X(par, y); w: weights for dy1 dy2"""
    y = jnp.array(y); d = local_quantities(X, par, y, 1., K)
    if float(jnp.mean(d['theta_P'])) < 0: d = local_quantities(X, par, y, -1., K)
    d = {k: np.array(v) for k, v in d.items()}; I = lambda q: float(np.sum(w*q)); A = I(d['dA'])
    return dict(d, A=A, s=A/4/PI, N=I(d['EmJ'])/np.sqrt(A*(A+4*PI)), Q=I(d['EmJ']), E=I(d['e'])/8/PI, J=I(d['j'])/8/PI, I=I,
                min_theta_k=d['theta_k'].min(), min_theta_P=d['theta_P'].min(), min_det=d['det_P'].min(), kappa_max=d['kmax'].max())
def sphere_grid(nth, nph):
    x, w = np.polynomial.legendre.leggauss(nth); th, ph = np.arccos(x), 2*PI*(np.arange(nph)+.3)/nph; T, F = np.meshgrid(th, ph, indexing='ij')
    return np.stack([T.ravel(), F.ravel()], 1), ((w/np.sin(th))[:, None]*np.ones(nph)*2*PI/nph).ravel()
def unit(y): return jnp.array([jnp.sin(y[0])*jnp.cos(y[1]), jnp.sin(y[0])*jnp.sin(y[1]), jnp.cos(y[0])])
def at(r, T, y): return jnp.concatenate([jnp.sqrt(1+r*r)*jnp.array([jnp.cos(T), jnp.sin(T)]), r*unit(y)])
def moved_graph(par, y): g, R, a, b = par; Y = harmonics(y, 4); return g@at(R*jnp.exp(Y@a), Y@b, y)                      # radius R exp(h), time T, moved by the isometry g
def cone_f(R, a, y): return R*jnp.exp(harmonics(y, 4)@a)
def cone_section(par, y): g, R, a = par; return g@(jnp.eye(5)[0] + cone_f(R, a, y)*jnp.concatenate([jnp.array([0., -1.]), unit(y)]))
@jax.jit
@partial(jax.vmap, in_axes=(None, None, 0))
def cone_mass(R, a, y):
    """8 pi G times the momentum density at the vertex: f(1 - Lap ln f) + f^3, and f + f^3 + |df|^2/f, which has the same integral"""
    u = lambda y: jnp.log(cone_f(R, a, y)); f, G, H, s, c = cone_f(R, a, y), jax.grad(u)(y), jax.hessian(u)(y), jnp.sin(y[0]), jnp.cos(y[0])
    return f*(1 - H[0, 0] - c/s*G[0] - H[1, 1]/s**2) + f**3, f + f**3 + f*(G[0]**2 + G[1]**2/s**2), unit(y)
def small_h(par, y): R, m, ah, at_, ph = par; return ah*jnp.exp(m*jnp.log(jnp.sin(y[0]))/8)*jnp.cos(m*y[1])*(1+.6*jnp.cos(m*jnp.cos(y[0])))
def small_tau(par, y): R, m, ah, at_, ph = par; return at_*jnp.exp(m*jnp.log(jnp.sin(y[0]))/8)*jnp.cos(m*y[1]+ph)*(1+.5*jnp.sin(m*jnp.cos(y[0])))
def small_shell(par, y): R = par[0]; return at(R*(1+R*R*small_h(par, y)), R**3*small_tau(par, y), y)
@jax.jit
@partial(jax.vmap, in_axes=(None, 0))
def small_f(par, y):
    """tr(chi)|v|^2/2 + C(v,u)/2 + |u|^2 det(chi)/4 with chi = 1 - D^2 p, C = cof chi, u = dp - w, v = w - dtau, p = h + tau, d = R * (derivative on the unit sphere)"""
    R = par[0]; s, c = jnp.sin(y[0]), jnp.cos(y[0]); w = jnp.array([0., s])
    def dd(f): d, H = jax.grad(f)(y), jax.hessian(f)(y); b = (H[0, 1]-c/s*d[1])/s; return R*jnp.array([d[0], d[1]/s]), R*R*jnp.array([[H[0, 0], b], [b, H[1, 1]/s**2+c/s*d[0]]])
    (dp, Dp), (dt, Dt) = dd(lambda y: small_h(par, y) + small_tau(par, y)), dd(lambda y: small_tau(par, y)); chi = jnp.eye(2) - Dp; tr = chi[0, 0]+chi[1, 1]; u, v = dp - w, w - dt
    return tr*(v@v)/2 + (tr*(u@v) - u@chi@v)/2 + (u@u)*(chi[0, 0]*chi[1, 1] - chi[0, 1]**2)/4
def small_ratio(R, ah, at_, ph):
    m = int(round(3/R)); par = tuple(map(float, (R, m, ah, at_, ph))); x, W = np.polynomial.legendre.leggauss(300); th, f = np.arccos(x), 2*PI/m*np.arange(32)/32; T, F = np.meshgrid(th, f, indexing='ij'); y = np.stack([T.ravel(), F.ravel()], 1)
    W = (W[:, None]*np.ones(32)*2*PI/32).ravel(); d = integrate(small_shell, par, y, W/np.sin(y[:, 0])); return (d['N']-1)/d['s'], float(np.sum(W*np.array(small_f(par, jnp.array(y)))))/4/PI
def cell_identity(rng, n=48):
    """doubly periodic h, tau with random Fourier coefficients, random constant vector w: difference of the two forms of the leading-order functional
    (radial graph form, used in cell_F, and positive form), and <positive form>/|w|^2 if chi >= 0"""
    g = np.arange(n)/n; X, Y = np.meshgrid(g, g, indexing='ij'); l = rng.uniform(.5, 3, 2); f = np.zeros((2, 5, n, n)); w = rng.normal(size=2); m = np.mean; amp = rng.choice([1., .03])
    for j, a, b in np.ndindex(2, 4, 7):
        b -= 3; kx, ky = 2*PI*a/l[0], 2*PI*b/l[1]
        if a == 0 and b <= 0: continue
        A, B = rng.normal(size=2)*amp/(kx*kx+ky*ky); C, S = np.cos(2*PI*(a*X+b*Y)), np.sin(2*PI*(a*X+b*Y)); u, du = A*C+B*S, B*C-A*S; f[j] += [kx*du, ky*du, -kx*kx*u, -kx*ky*u, -ky*ky*u]
    (h1, h2, h11, h12, h22), (t1, t2) = f[0], f[1][:2]; Lh = h11+h22
    F = m((h1**2+h2**2)/4 + .75*(t1**2+t2**2) + (w[0]*t1+w[1]*t2)*Lh - Lh*(h1**2+h2**2)/4 - (h11*t1**2+2*h12*t1*t2+h22*t2**2)/2)
    p = f[0]+f[1]; y, v = (p[0]-w[0], p[1]-w[1]), (w[0]-t1, w[1]-t2); c11, c12, c22 = 1-p[2], -p[3], 1-p[4]; C = lambda a, b: c22*a[0]*b[0] - c12*(a[0]*b[1]+a[1]*b[0]) + c11*a[1]*b[1]
    f = m(.5*((c11+c22)*(v[0]**2+v[1]**2) + C(v, y)) + .25*(y[0]**2+y[1]**2)*(c11*c22-c12**2)); return abs(F + .75*(w@w) - f), f/(w@w) if min(c11.min(), (c11*c22-c12**2).min()) > 0 else 9.
def check():
    from scipy.linalg import expm
    rng = np.random.default_rng(5); y, w = sphere_grid(48, 96); o, e0 = np.eye(5)[0], np.eye(5)[1]; eta = np.array(ETA); passed = []; lev = np.array([l for l in range(5) for m in range(-l, l+1)])
    def isometry(amp): a = rng.normal(size=(5, 5))*amp; return expm(np.diag(eta)@(a-a.T))                                          # element of SO(3,2)
    def coeffs(amp): return rng.normal(size=25)*amp*np.exp(-.6*lev)
    def particle(p, mom): return -float(dot(KT@p, mom)), float(dot(KPHI@p, mom))                                                   # E and J of a particle at p with momentum mom
    def test(name, err, tol): passed.append(bool(err < tol)); print('%-4s %-104s %.1e' % ('ok' if err < tol else 'FAIL', name, err), flush=True)
    err = []
    for R in (.2, 1., 4.):                                   # round spheres moved by arbitrary isometries have the charges of a particle of mass R(1+R^2)/2
        g = isometry(.5); d = integrate(moved_graph, (g, R, coeffs(0), coeffs(0)), y, w); E, J = particle(g@o, g@e0*R*(1+R*R)/2); err += [abs(d['E']/E-1), abs(d['J']-J)/E, abs(d['s']/R**2-1)]; print('     s = %.4f: E = %.6f J = %.6f (particle: %.6f %.6f)' % (d['s'], d['E'], d['J'], E, J))
    test('moved round spheres: E, J, area', max(err), 1e-9)
    err = []
    for R in (.3, 1., 2., 5.):                               # random surfaces moved by random isometries
        d = integrate(moved_graph, (isometry(.2), R, coeffs(.15), coeffs(.15*min(1, R)/(1+R))), y, w); I = d['I']
        err.append([abs(I(.5*(d['N2']+d['V2'])*d['theta_P']*d['dA'])/d['Q']-1), abs(I((d['N2']*d['det_P']+d['cCV'])*d['dA'])/(4*PI+d['A'])-1), abs(I((d['X'][:, 4]*d['P'][:, 4]*d['theta_P']+d['cCV']-d['P'][:, 4]**2)*d['dA'])/d['A']-1),
                    np.max(abs(d['c2']+d['P'][:, 4]**2-1)), abs(d['Q']/8/PI/(d['E']-d['J'])-1)])
    for name, e in zip(('identity (1)', 'identity (2)', 'identity (3)', '|c|^2 = 1 - P_z^2', '8 pi G (E-J) = int theta_k dA'), np.max(err, 0)): test(name, e, 1e-7)
    n = 0; worst = worst2 = low = low2 = 9; err = 0
    for i in range(24):                                      # Theorem E(i): A + int P_z^2 <= 8 pi G (E-J) and A <= 4 pi G E whenever chi_P >= 0
        R = (.3, 1., 3.)[i % 3]; amp = (.03, .12)[i % 2]; par = (isometry(.15*(i % 4)/3), R, coeffs(amp), coeffs(amp*min(1, R)/(1+R))); d = integrate(moved_graph, par, y, w); z, Pz = d['X'][:, 4], d['P'][:, 4]
        if d['min_det'] < 0: continue
        n += 1; low = min(low, np.min(.5*(d['N2']+d['V2'])*d['theta_P'] - z*Pz*d['theta_P'] - d['cCV'])); worst = min(worst, d['Q']/(d['A']+d['I'](Pz**2*d['dA'])))
        d = integrate(moved_graph, par, y, w, KT); p2, beta = d['PKKP'], d['PKKX']; p = np.sqrt(p2)                             # now in the gauge d_t.P = 1
        div = 2/(1+p)*(-(1+p2)+beta*d['theta_P']+d['cCV']) - (2*(1-p2)*p2-2*beta*d['chi_cc'])/(p*(1+p)**2); err = max(err, abs(d['I'](div*d['dA']))/d['A'], abs(d['Q']/8/PI/d['E']-1))
        low2 = min(low2, np.min(.5*(d['N2']+d['V2'])*d['theta_P'] - 2 - div)); worst2 = min(worst2, d['Q']/2/d['A'])
    test('Theorem E(i)(a): %d random shells with chi_P >= 0, smallest 8 pi G (E-J)/(A + int P_z^2) = %.4f' % (n, worst), max(-low, 0)+(worst < 1)+(n == 0), 1e-9)
    test('Theorem E(i)(b): the same shells, smallest G E / (A/4 pi) = %.4f; int div(kappa c) = 0; integrand >= 0' % worst2, max(-low2, 0)+(worst2 < 1)+err, 1e-9)
    n = 0; worst = low = 9; err = np.zeros(4)
    for i in range(12):                                      # Theorem E(i): 8 pi G (E-J) >= 4/3 A
        R = (.4, 1., 2.5)[i % 3]; amp = (.03, .15)[i % 2]; par = (isometry(.1*(i % 4)), R, coeffs(amp), coeffs(amp*min(1, R)/(1+R))); d = integrate(moved_graph, par, y, w)
        yy = jnp.array(y[::7]); o_ = 1. if float(jnp.mean(local_quantities(moved_graph, par, yy, 1., K)['theta_P'])) > 0 else -1.
        b = {k: np.array(v) for k, v in bound_check(moved_graph, par, yy, o_, float(np.sign(-o_))).items()}; err = np.maximum(err, [np.max(abs(b[k])/b['size']) for k in ('err', 'e1', 'e2', 'dev')])
        if d['min_det'] >= 0: n += 1; low = min(low, np.min(b['M'])); worst = min(worst, d['Q']/d['A'])
    test('Theorem E(i)(a): div *c, div *V, Dz, and integrand - 4/3 = <M, chi_P> against automatic differentiation', err.max(), 1e-8)
    test('Theorem E(i)(a): <M, chi_P> >= 0 on %d random shells with chi_P >= 0; smallest 8 pi G (E-J)/A = %.4f (bound 1.3333)' % (n, worst), max(-low, 0)+(worst < 4/3)+(n == 0), 1e-9)
    n = 0; worst = low = 9
    for i in range(30):                                      # Theorem E(ii)
        R = rng.uniform(.3, 6); d = integrate(moved_graph, (np.eye(5), R, coeffs(.05), coeffs(.05*min(1, R)/(1+R))), y, w); c0 = np.sqrt(d['s']/(1+d['s'])); tP, det = d['theta_P'], d['det_P']
        full = .5*(d['N2']+d['V2'])*tP - c0*d['N2']*det - c0*d['cCV']; bound = (tP**2 - 2*c0*tP*det - c0**2*d['kmax']**2)/(2*tP); low = min(low, np.min(np.where((det > 0) & (tP > 0) & (bound > 0), (full-bound)/tP, 9)))
        if d['min_det'] > 0 and d['kappa_max'] <= (4+3*d['s'])/(4*np.sqrt(d['s']*(1+d['s']))): n += 1; worst = min(worst, d['N']); low = min(low, bound.min())
    test('Theorem E(ii): integrand >= bound >= 0; %d random shells with 0 <= chi_P <= k(s), smallest N = %.4f' % (n, worst), max(-low, 0)+(worst < 1)+(n == 0), 1e-9)
    err = []; worst = 9
    for R in (.2, .5, 1., 2., 4.):                           # Theorem E(iii)
        g, a = isometry(.4), coeffs(.5); d = integrate(cone_section, (g, R, a), y, w); m, m2, n_ = map(np.array, cone_mass(R, a, jnp.array(y))); W = w*np.sin(y[:, 0])/8/PI; mom = g@np.r_[0, W@m, -(W*m)@n_]; E, J = particle(g@o, mom); M = np.sqrt(-float(dot(mom, mom)))
        err += [abs(d['E']/E-1), abs(d['J']-J)/E, abs(W@m/(W@m2)-1)]; worst = min(worst, M/(.5*np.sqrt(d['s'])*(1+d['s'])), 8*PI*(d['E']-d['J'])/np.sqrt(1+(g@o)[4]**2)/8/PI/M)
    test('Theorem E(iii): charges of light-cone sections; smallest ratio of the two inequalities = %.4f' % worst, max(*err, float(worst < 1)), 1e-7)
    err = []; worst = 9; n = 0
    for i in range(15):                                      # Theorem E(iv): convex surfaces in a totally geodesic slice
        g, R = isometry((0, .1, .4)[i % 3]), (.2, 1., 3.)[i//5]; d = integrate(moved_graph, (g, R, coeffs(.07), coeffs(0)), y, w)
        if d['min_det'] < 0: continue
        n += 1; T = g@e0; a = d['P']@(eta*T); H = 2*d['theta_k']*a; err.append(abs(.5*d['I'](H*(d['X']@(eta*(np.array(K)@T)))*d['dA'])/d['Q']-1)); worst = min(worst, d['N']/np.sqrt(1+d['s']))         # P = a (nu - T), theta_k = H/2a
    test('Theorem E(iv): %d convex surfaces in a slice; smallest N / sqrt(1+s) = %.4f' % (n, worst), max(err)+(worst < 1), 1e-7)
    out = [small_ratio(R, *p) for p in ((.12, .1, .7), (.1, .1, -PI/2)) for R in (.1, .05, .025)]; e = [abs(a-b) for a, b in out]; print('     small shells: (N-1)/s = %s;  <F> = %s' % (' '.join('%.5f' % a for a, b in out), ' '.join('%.5f' % b for a, b in out)))
    test('Theorem E(v): (N-1)/s - <F> at R = .025; ratios of errors when R is halved: %.2f %.2f %.2f %.2f' % (e[0]/e[1], e[1]/e[2], e[3]/e[4], e[4]/e[5]), max(e[2], e[5])+(abs(e[1]/e[2]-4) > .3), 2e-4)
    c = np.array([cell_identity(rng) for i in range(40)]); test('Theorem E(v): two forms of F on 40 doubly periodic functions; smallest <F>/|w|^2 = %.4f (bound 1/4)' % c[:, 1].min(), c[:, 0].max()+(c[:, 1].min() < .25), 1e-10)
    print('ALL CHECKS PASS' if all(passed) else 'SOME CHECKS FAILED')

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'check'
    if mode == 'check': check()
    elif mode == 'minimise': minimise(sys.argv[2], [int(x) for x in sys.argv[3].split(',')], [float(x) for x in sys.argv[4].split(',')], int(sys.argv[5]), sys.argv[6], float(sys.argv[7]) if len(sys.argv) > 7 else None)
    elif mode == 'table': table(sys.argv[2:])
    elif mode == 'tube': tubes(int(sys.argv[2]))
    elif mode == 'cell': cells()
