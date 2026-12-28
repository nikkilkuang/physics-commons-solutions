#!/usr/bin/env python3
"""Checks for Theorem 6 (Section 10.5): trapped surfaces inside a slice, critical norm and physical H^2 norm.

Cartesian coordinates X = R*omega, R = 1/(1+z), z = 1/r, on slices {t = h(X)} of Schwarzschild-AdS.
U_xi = r_* - h + <xi, omega>.

Part 1 (40 digits): the level sets of U_0 are sections of outgoing light cones, and their outward future null
        expansion is theta[U_0] = 2/(r |grad U_0|), formula (10.5), for generic slices; the spheres r = const of the
        same slices can have negative expansion (this is why cones are used).
Part 2 (double precision): for closed surfaces S (large, small, thin, not star-shaped, a torus, close to infinity)
        and random xi: at the points where U_xi|_S is maximal
          theta_0(S) - theta[U_xi] = tr_S( -Hess(U_xi|_S) ) / |grad U_xi|,          formula (10.11)
        -Hess >= 0, theta[U_xi] > 0, the contact set is a graph over the sphere, and
        det Q <= C z^-2 theta_0(S)^2 with a constant C that does not depend on the size of S.
Part 3: for the same surfaces, with the complete contact set S_+: the area formula
          int int det Q dtau domega = (4 pi/3) c1^3  over all contact pairs,          formula (10.10),
        and the lower bound (10.8) for the integral of theta_0^2 over S_+, for sizes from 1e-4 to 1.
Part 4: the trace estimate (10.14): L^2 norm on rough graphs of a function with frequencies ~ 2^k, divided by
        2^(k/2) * (L^2 norm on R^3), is bounded for all graphs; and the one-dimensional inequality behind (10.13).
Part 5: Step 3: |theta - theta_0| <= C|h|(1 + |Hess U|/|dU|) + C(|grad h| + |k|), and the weights (10.15), for random
        perturbations of any wavelength, with constants that do not grow as z -> 0.
Prints PASS if everything holds."""
import sys
import numpy as np, sympy as sp, mpmath as mp

rng = np.random.default_rng(6)
ok = True
def check(name, cond, info=''):
    global ok
    ok = ok and bool(cond)
    print(('  ok   ' if cond else '  FAIL ') + name + ('   ' + info if info else ''))

X = sp.symbols('X1:4', real=True)            # not x1, x2, x3: lambdify(..., cse=True) of older sympy versions (1.12) overwrites these names
t = sp.Symbol('t', real=True)
Mval = sp.Rational(1)                       # M = 1, r_+ = 1
R = sp.sqrt(sum(x**2 for x in X)); om = [x/R for x in X]
z = 1/R - 1
F = 1 + z**2 - 2*Mval*z**3
dz = [sp.diff(z, x) for x in X]
sig = [[(sp.KroneckerDelta(i, j) - om[i]*om[j])/R**2 for j in range(3)] for i in range(3)]

def slice_data(h):
    """gamma_0, K_0 (rates of expansion along the future normal) of {t = h(X)}, and Christoffel symbols of gamma_0"""
    co = (t,)+X
    g = sp.zeros(4, 4)
    g[0, 0] = -F/z**2
    for i in range(3):
        for j in range(3):
            g[i+1, j+1] = (dz[i]*dz[j]/F + sig[i][j])/z**2
    dh = [sp.diff(h, x) for x in X]
    # inverse of the static spatial metric: use the block structure numerically later; here lambdify the ingredients
    gam = sp.Matrix(3, 3, lambda i, j: g[i+1, j+1] + g[0, 0]*dh[i]*dh[j])
    return g, dh, gam

def lam(expr):
    return sp.lambdify(X, expr, modules='mpmath', cse=True)

class Slice:
    """all quantities by exact differentiation (sympy) and evaluation in the given arithmetic"""
    def __init__(self, h, mod):
        self.mod = mod
        g, dh, gam = slice_data(h)
        gs = sp.Matrix(3, 3, lambda i, j: g[i+1, j+1])
        dgs = [[[sp.diff(gs[i, j], X[k]) for k in range(3)] for j in range(3)] for i in range(3)]
        dgam = [[[sp.diff(gam[i, j], X[k]) for k in range(3)] for j in range(3)] for i in range(3)]
        dg00 = [sp.diff(g[0, 0], x) for x in X]
        d2h = [[sp.diff(h, a, b) for b in X] for a in X]
        zz = sp.Symbol('zz', positive=True)
        # r_* = - int_0^z dz'/F ; derivatives are explicit, the value by quadrature
        drs = [-dz[i]/F for i in range(3)]
        d2rs = [[sp.diff(drs[i], X[j]) for j in range(3)] for i in range(3)]
        dU = [drs[i]-dh[i] for i in range(3)]
        d2U = [[d2rs[i][j]-d2h[i][j] for j in range(3)] for i in range(3)]
        do = [[sp.diff(om[a], X[i]) for i in range(3)] for a in range(3)]
        d2o = [[[sp.diff(om[a], X[i], X[j]) for j in range(3)] for i in range(3)] for a in range(3)]
        dr = [sp.diff(1/z, x) for x in X]
        d2r = [[sp.diff(1/z, a, b) for b in X] for a in X]
        self.f = sp.lambdify(X, [z, F, g[0, 0], gs.tolist(), gam.tolist(), dgs, dgam, dg00, dh, d2h, dU, d2U, do, d2o, h, dr, d2r],
                             modules=mod, cse=True)
    def at(self, x):
        return self.f(*x)

def inv3(A, mpm):
    return (mp.matrix(A)**-1) if mpm else np.linalg.inv(np.array(A, float))

def geometry(sl, x, mpm=False):
    q = sl.at(x)
    zv, Fv, g00, gs, gam, dgs, dgam, dg00, dh, d2h, dU, d2U, do, d2o, hv, dr, d2r = q
    I = range(3)
    gi = inv3(gam, mpm); gsi = inv3(gs, mpm)
    # Christoffel symbols of gamma_0
    Gl = [[[ (dgam[l][i][j]+dgam[l][j][i]-dgam[i][j][l])/2 for j in I] for i in I] for l in I]
    G = [[[ sum(gi[k, l]*Gl[l][i][j] for l in I) for j in I] for i in I] for k in I]
    # static 4-metric: Gamma^0_{0k} = d_k g00/(2 g00), Gamma^m_{00} = - g^{mk} d_k g00/2, Gamma^m_{ij} of gs
    Gs = [[[ sum(gsi[m, l]*(dgs[l][i][j]+dgs[l][j][i]-dgs[i][j][l])/2 for l in I) for j in I] for i in I] for m in I]
    sq = mp.sqrt if mpm else np.sqrt
    # n_mu = -alpha d_mu (t-h)
    nrm = -(1/g00 + sum(gsi[i, j]*dh[i]*dh[j] for i in I for j in I))
    al = 1/sq(nrm)
    n0 = -al; ni = [al*dh[i] for i in I]
    K = [[0]*3 for _ in I]
    for i in I:
        for j in I:
            # second derivatives of the embedding (h, X) plus Christoffel terms, E_i = d_i + h_i d_t
            up0 = d2h[i][j] + dh[i]*dg00[j]/(2*g00) + dh[j]*dg00[i]/(2*g00)
            ups = [Gs[m][i][j] - dh[i]*dh[j]*sum(gsi[m, k]*dg00[k] for k in I)/2 for m in I]
            K[i][j] = -(n0*up0 + sum(ni[m]*ups[m] for m in I))
    return dict(z=zv, F=Fv, gam=gam, gi=gi, G=G, K=K, dU=dU, d2U=d2U, do=do, d2o=d2o, h=hv, nrm=nrm, dr=dr, d2r=d2r)

def level_expansion(ge, dU, d2U, mpm=False):
    I = range(3); gi, G, K = ge['gi'], ge['G'], ge['K']
    sq = mp.sqrt if mpm else np.sqrt
    n2 = sum(gi[i, j]*dU[i]*dU[j] for i in I for j in I); nn = sq(n2)
    nu = [sum(gi[i, j]*dU[j] for j in I)/nn for i in I]
    th = 0
    for i in I:
        for j in I:
            H = d2U[i][j]-sum(G[k][i][j]*dU[k] for k in I)
            th += (gi[i, j]-nu[i]*nu[j])*(H/nn + K[i][j])
    return th, nn, nu

def binv(A):                                             # inverse of (3,3,N) symmetric arrays
    return np.moveaxis(np.linalg.inv(np.moveaxis(A, -1, 0)), 0, -1)

def full(q, shape, N):                                   # nested lists with scalars/arrays -> array shape+(N,)
    out = np.empty(shape+(N,))
    for idx in np.ndindex(*shape):
        e = q
        for i in idx: e = e[i]
        out[idx] = e
    return out

def vgeo(sl, P):
    """vectorised geometry at the points P (3,N)"""
    N = P.shape[1]; q = sl.at(P)
    zv, Fv, g00, gs, gam, dgs, dgam, dg00, dh, d2h, dU, d2U, do, d2o, hv, dr, d2r = q
    zv = np.broadcast_to(zv, N); g00 = np.broadcast_to(g00, N)
    gs, gam, d2h, d2U = (full(a, (3, 3), N) for a in (gs, gam, d2h, d2U))
    dgs, dgam = full(dgs, (3, 3, 3), N), full(dgam, (3, 3, 3), N)
    dg00, dh, dU = full(dg00, (3,), N), full(dh, (3,), N), full(dU, (3,), N)
    do, d2o = full(do, (3, 3), N), full(d2o, (3, 3, 3), N)
    gi, gsi = binv(gam), binv(gs)
    def chr_(dg, inv):
        Gl = 0.5*(np.einsum('lijn->lijn', dg)+np.einsum('ljin->lijn', dg)-np.einsum('ijln->lijn', dg))
        return np.einsum('kln,lijn->kijn', inv, Gl)
    G, Gs = chr_(dgam, gi), chr_(dgs, gsi)
    nrm = -(1/g00+np.einsum('ijn,in,jn->n', gsi, dh, dh)); lap = 1/np.sqrt(nrm)
    up0 = d2h+(np.einsum('in,jn->ijn', dh, dg00)+np.einsum('jn,in->ijn', dh, dg00))/(2*g00)
    ups = Gs-0.5*np.einsum('in,jn,mkn,kn->mijn', dh, dh, gsi, dg00)
    K = -(-lap*up0+np.einsum('n,mn,mijn->ijn', lap, dh, ups))
    return dict(z=zv, gam=gam, gi=gi, G=G, K=K, dU=dU, d2U=d2U, do=do, d2o=d2o, dgam=dgam, nrm=nrm)

def vlevel(gi, G, K, dU, d2U):
    n2 = np.einsum('ijn,in,jn->n', gi, dU, dU); nn = np.sqrt(n2); nu = np.einsum('ijn,jn->in', gi, dU)/nn
    H = d2U-np.einsum('kijn,kn->ijn', G, dU)
    pr = gi-np.einsum('in,jn->ijn', nu, nu)
    return np.einsum('ijn,ijn->n', pr, H/nn+K), nn, nu, H


print('Part 1: expansion of the sections of outgoing cones (40 digits)')
mp.mp.dps = 40
x1, x2, x3 = X
slices = {'static': sp.Integer(0)*x1,
          'generic 1': z**2*(sp.Rational(3, 10)*om[2] + sp.Rational(1, 5)*om[0]*om[1]) + sp.Rational(1, 10)*om[2]**2,
          'generic 2': sp.Rational(1, 4)*om[0]*om[1] + sp.Rational(1, 6)*om[2] + z**2*sp.Rational(1, 7)*sp.cos(3*om[1])}
worst = mp.mpf(0); minr = mp.mpf(10); mint = mp.mpf(10); minsp = mp.mpf(10)
SLm = {k: Slice(h, 'mpmath') for k, h in slices.items()}
for name, sl in SLm.items():
    for _ in range(40):
        w = rng.normal(size=3); w /= np.linalg.norm(w)
        zv = rng.uniform(0.02, 0.9); x = [mp.mpf(float(c))/(1+mp.mpf(float(zv))) for c in w]
        ge = geometry(sl, x, True)
        if ge['nrm'] <= 0: raise SystemExit('slice not spacelike')
        th, nn, nu = level_expansion(ge, ge['dU'], ge['d2U'], True)
        rr = 1/ge['z']
        worst = max(worst, abs(th*rr*nn/2-1)); mint = min(mint, th)
        thr, _, _ = level_expansion(ge, ge['dr'], ge['d2r'], True)
        minr = min(minr, thr)
check('theta[U_0] = 2/(r|grad U_0|)', worst < mp.mpf(10)**-30, 'largest relative deviation %s' % mp.nstr(worst, 3))
print('  minimum of theta[U_0] on the samples: %s' % mp.nstr(mint, 6))
# a spacelike slice on which a sphere r = const has negative expansion somewhere
hneg = sp.Rational(1, 100)*sp.cos(24*om[2])
sln = Slice(hneg, 'mpmath'); mn = mp.mpf(10); mu = mp.mpf(10); sp_ok = True
for c in np.linspace(-0.95, 0.95, 39):
    w = np.array([np.sqrt(1-c*c), 0, c]); zv = 0.75
    x = [mp.mpf(float(q))/(1+mp.mpf(zv)) for q in w]
    ge = geometry(sln, x, True); sp_ok = sp_ok and ge['nrm'] > 0
    mn = min(mn, level_expansion(ge, ge['dr'], ge['d2r'], True)[0]); mu = min(mu, level_expansion(ge, ge['dU'], ge['d2U'], True)[0])
check('negative control: spheres r=const of a wavy spacelike slice', sp_ok and mn < 0 and mu > 0,
      'min theta[r] = %s, min theta[U_0] = %s' % (mp.nstr(mn, 4), mp.nstr(mu, 4)))

print('Part 2: contact points of closed surfaces')
al, be = sp.symbols('al be', real=True)
def surf(kind, X0, rho):
    s, c, S, C = sp.sin(al), sp.cos(al), sp.sin(be), sp.cos(be)
    if kind == 'sphere':   G = [s*C, s*S, c]
    if kind == 'ellipsoid': G = [s*C, sp.Rational(1, 3)*s*S, sp.Rational(1, 10)*c]
    if kind == 'peanut':   q = sp.Rational(1, 4)+c**2; G = [q*s*C, q*s*S, q*c]
    if kind == 'bumpy':    q = 1+sp.Rational(3, 10)*sp.cos(3*al)*sp.cos(2*be)*s**2; G = [q*s*C, q*s*S, q*c]
    if kind == 'torus':    G = [(1+sp.Rational(3, 10)*C)*sp.cos(2*al), (1+sp.Rational(3, 10)*C)*sp.sin(2*al), sp.Rational(3, 10)*S]
    return [sp.Float(X0[i])+rho*G[i] for i in range(3)]
surfaces = [('sphere', (0, 0, 0), 0.8), ('bumpy', (0, 0, 0), 0.75), ('ellipsoid', (0.1, 0.65, 0.2), 0.2), ('peanut', (0.6, 0.2, 0.3), 0.1),
            ('torus', (0.3, 0.3, 0.65), 0.1), ('sphere', (0.2, 0.7, 0.1), 1e-3), ('peanut', (0.2, 0.7, 0.1), 1e-5),
            ('ellipsoid', (0.0, 0.6, 0.79), 5e-3), ('bumpy', (0.57735, 0.57735, 0.57), 2e-3)]
from scipy.integrate import quad
def rstar(zv): return -quad(lambda q: 1/(1+q*q-2*q**3), 0, zv, epsabs=1e-13, epsrel=1e-13)[0]
zg = np.linspace(0, 0.97, 4001); rsg = np.concatenate([[0], np.cumsum([-quad(lambda q: 1/(1+q*q-2*q**3), zg[i], zg[i+1])[0] for i in range(4000)])])
from scipy.interpolate import CubicSpline
rs_spl = CubicSpline(zg, rsg)
c1 = 0.15
worst_id = 0; min_eig = 1e9; min_th = 1e9; max_ratio = 0; graph_ok = True; ntot = 0; worst_nrm = 0
for sname in ('static', 'generic 1', 'generic 2'):
    sl = Slice(slices[sname], 'numpy'); hf = sp.lambdify(X, slices[sname], 'numpy')
    for kind, X0, rho in surfaces:
        E = surf(kind, X0, rho)
        Ef = sp.lambdify((al, be), E, 'numpy')
        Ed = sp.lambdify((al, be), [[sp.diff(e, a) for a in (al, be)] for e in E], 'numpy')
        Edd = sp.lambdify((al, be), [[[sp.diff(e, a, b) for b in (al, be)] for a in (al, be)] for e in E], 'numpy')
        A, B = np.meshgrid(np.linspace(1e-3, np.pi-1e-3, 121), np.linspace(0, 2*np.pi, 240, endpoint=False), indexing='ij')
        P = np.array([np.broadcast_to(c, A.shape) for c in Ef(A, B)]).reshape(3, -1)
        Rm = np.sqrt((P**2).sum(0)); W = P/Rm; Z = 1/Rm-1
        if Z.min() <= 0 or Z.max() >= 0.97: raise SystemExit('surface leaves the domain')
        U0 = rs_spl(Z)-hf(*P)*np.ones(P.shape[1])
        for _ in range(12):
            xi = rng.normal(size=3); xi *= c1*rng.uniform()**(1/3)/np.linalg.norm(xi)
            j = int(np.argmax(U0+xi@W)); a, b = A.ravel()[j], B.ravel()[j]
            good = False
            for it in range(40):                              # Newton iteration for the critical point of U_xi on S
                x = [float(q) for q in Ef(a, b)]; ge = geometry(sl, x)
                dU = np.array(ge['dU'], float)+np.einsum('a,ai->i', xi, np.array(ge['do'], float))
                d2U = np.array(ge['d2U'], float)+np.einsum('a,aij->ij', xi, np.array(ge['d2o'], float))
                T = np.array(Ed(a, b), float); T2 = np.array(Edd(a, b), float)
                gr = dU@T; He = np.einsum('ij,ia,jb->ab', d2U, T, T)+np.einsum('i,iab->ab', dU, T2)
                if np.linalg.norm(gr) < 1e-12*rho: good = True; break
                st = np.linalg.solve(He, gr); st *= min(1, 0.1/np.linalg.norm(st)); a, b = a-st[0], b-st[1]
            if not good: continue
            gam = np.array(ge['gam'], float); G = np.array(ge['G'], float); K = np.array(ge['K'], float)
            thb, nn, nu = level_expansion(ge, dU, d2U); nu = np.array(nu, float)
            gS = T.T@gam@T; gSi = np.linalg.inv(gS)
            nul = gam@nu
            II = -(np.einsum('i,iab->ab', nul, T2)+np.einsum('k,kij,ia,jb->ab', nul, G, T, T))
            thS = np.sum(gSi*II)+np.sum(gSi*(T.T@K@T))
            rhs = np.sum(gSi*(-He))/nn
            worst_id = max(worst_id, abs(thS-thb-rhs)/(1+abs(thS)))
            worst_nrm = max(worst_nrm, np.abs(nul@T).max()/rho)
            wo = np.array(ge['do'], float)@T; sS = wo.T@wo                 # sigma on T_pS
            min_eig = min(min_eig, np.linalg.eigvals(np.linalg.solve(sS, -He)).real.min()*rho)
            min_th = min(min_th, thb)
            detQ = np.linalg.det(-He)/np.linalg.det(sS)
            max_ratio = max(max_ratio, detQ*ge['z']**2/thS**2)
            om0 = np.array(x)/np.linalg.norm(x)                          # graph property: no point of S above the contact point,
            dist = np.linalg.norm(W-om0[:, None], axis=0)                 # and slope at most 1 as seen from it
            graph_ok = graph_ok and np.all(Z >= ge['z']-1.0*dist-1e-9)
            ntot += 1
check('identity (10.11)', worst_id < 1e-7, 'largest relative error %.1e at %d contact points' % (worst_id, ntot))
check('normals agree', worst_nrm < 1e-6)
check('-Hess(U_xi|_S) >= 0', min_eig > -1e-6)
check('theta[U_xi] > 0 for |xi| <= %.2f' % c1, min_th > 0, 'minimum %.4f' % min_th)
check('contact set is a graph over the sphere, slope <= 1', graph_ok)
check('det Q <= C z^-2 theta_0^2', max_ratio < 5, 'largest ratio %.3f (surfaces of size 1e-5 ... 1)' % max_ratio)

print('Part 3: area formula (10.10) and lower bound (10.8) on the whole contact set', flush=True)
c1 = 0.3
surfaces3 = [(k, X0, max(rho, 1e-4)) for k, X0, rho in surfaces]            # sizes 1e-4 ... 1 (double precision)
res = []
for sname in ('generic 1', 'generic 2'):
    sl = Slice(slices[sname], 'numpy'); hf = sp.lambdify(X, slices[sname], 'numpy')
    for kind, X0, rho in surfaces3:
        E = surf(kind, X0, rho)
        Ef = sp.lambdify((al, be), E, 'numpy'); Ed = sp.lambdify((al, be), [[sp.diff(e, a) for a in (al, be)] for e in E], 'numpy')
        Edd = sp.lambdify((al, be), [[[sp.diff(e, a, b) for b in (al, be)] for a in (al, be)] for e in E], 'numpy')
        na, nb = 80, 160
        a = (np.arange(na)+0.5)*np.pi/na; b = np.arange(nb)*2*np.pi/nb
        A, B = np.meshgrid(a, b, indexing='ij'); A, B = A.ravel(), B.ravel(); N = A.size
        P = full(Ef(A, B), (3,), N); T = full(Ed(A, B), (3, 2), N); T2 = full(Edd(A, B), (3, 2, 2), N)
        Rm = np.sqrt((P**2).sum(0)); W = P/Rm; Z = 1/Rm-1
        U0 = rs_spl(Z)-np.broadcast_to(hf(*P), N)
        # candidates: |grad u_S| <= c1
        ge = vgeo(sl, P)
        dUT = np.einsum('in,ian->an', ge['dU'], T); wo = np.einsum('ain,ibn->abn', ge['do'], T); sS = np.einsum('kan,kbn->abn', wo, wo)
        det = sS[0, 0]*sS[1, 1]-sS[0, 1]**2
        good = det > 1e-14*np.einsum('aan->n', sS)**2
        idx = np.nonzero(good)[0]
        sSi = np.moveaxis(np.linalg.inv(np.moveaxis(sS[:, :, idx], -1, 0)), 0, -1)
        gu = np.einsum('kan,abn,bn->kn', wo[:, :, idx], sSi, dUT[:, idx])          # gradient of u_S on the unit sphere
        ok_ = (gu**2).sum(0) < c1**2; idx = idx[ok_]; gu = gu[:, ok_]
        # outward side: z decreases in the direction of grad U automatically at contact points
        g = {k: v[..., idx] for k, v in ge.items()}; t = T[:, :, idx]; t2 = T2[..., idx]; w = W[:, idx]
        ntau = 6; taus = (np.arange(ntau)+0.5)/ntau*2*c1-c1
        sub = np.nonzero(((np.arange(N)//nb) % 2 == 0) & ((np.arange(N) % nb) % 2 == 0))[0]
        U0s = U0[sub]; Ws = W[:, sub]
        contact = np.zeros((ntau, idx.size), bool); dQ = np.zeros((ntau, idx.size))
        base_dU, base_d2U = g['dU'], g['d2U']
        for it, tau in enumerate(taus):
            xi = -gu+tau*w; ins = (xi**2).sum(0) <= c1**2
            sel = np.nonzero(ins)[0]
            if sel.size == 0: continue
            best = np.empty(sel.size)
            for ch in np.array_split(np.arange(sel.size), max(1, sel.size//800)):
                best[ch] = (U0s[None, :]+xi[:, sel[ch]].T@Ws).max(1)
            own = U0[idx[sel]]+(xi[:, sel]*w[:, sel]).sum(0)
            con = own >= best-1e-13*(1+abs(best)); sel = sel[con]; contact[it, sel] = True
            dUx = base_dU[:, sel]+np.einsum('an,ain->in', xi[:, sel], g['do'][..., sel])
            d2Ux = base_d2U[..., sel]+np.einsum('an,aijn->ijn', xi[:, sel], g['d2o'][..., sel])
            He = np.einsum('ijn,ian,jbn->abn', d2Ux, t[..., sel], t[..., sel])+np.einsum('in,iabn->abn', dUx, t2[..., sel])
            dQ[it, sel] = (He[0, 0]*He[1, 1]-He[0, 1]**2)/np.sqrt(det[idx[sel]])
        cell = np.pi/na*2*np.pi/nb*2*c1/ntau
        vol = dQ[contact].sum()*cell/(4*np.pi/3*c1**3)
        any_ = contact.any(0); j = idx[any_]
        # expansion theta_0 of S at the contact points
        gg = {k: v[..., j] for k, v in ge.items()}; t = T[..., j]; t2 = T2[..., j]
        dUx = gg['dU']-np.einsum('an,ain->in', gu[:, any_], gg['do'])                # conormal of S
        nn = np.sqrt(np.einsum('ijn,in,jn->n', gg['gi'], dUx, dUx)); nul = dUx/nn
        gS = np.einsum('ijn,ian,jbn->abn', gg['gam'], t, t); gSi = np.moveaxis(np.linalg.inv(np.moveaxis(gS, -1, 0)), 0, -1)
        II = -(np.einsum('in,iabn->abn', nul, t2)+np.einsum('kn,kijn,ian,jbn->abn', nul, gg['G'], t, t))
        th = np.einsum('abn,abn->n', gSi, II)+np.einsum('abn,ijn,ian,jbn->n', gSi, gg['K'], t, t)
        dA = np.sqrt(gS[0, 0]*gS[1, 1]-gS[0, 1]**2)*np.pi/na*2*np.pi/nb
        I8 = (th**2*dA).sum()
        res.append((vol, I8, th.min(), j.size))
vols = np.array([r[0] for r in res]); I8s = np.array([r[1] for r in res])
check('int int det Q dtau domega = vol(ball)', abs(np.mean(vols)-1) < 0.04 and abs(vols-1).max() < 0.2, 'ratio %.3f on average, %.3f ... %.3f for %d surfaces' % (vols.mean(), vols.min(), vols.max(), len(res)))
check('int theta_0^2 dA over S_+ >= c', I8s.min() > 0.5 and min(r[2] for r in res) > 0, 'smallest value %.3f (|xi| <= %.1f), smallest theta_0 %.3f' % (I8s.min(), c1, min(r[2] for r in res)))

print('Part 4: trace estimates')
N = 64; L = 2*np.pi; k = np.fft.fftfreq(N, 1/N); KX, KY, KZ = np.meshgrid(k, k, k, indexing='ij'); KK = np.sqrt(KX**2+KY**2+KZ**2)
rat = []
for lev in (2, 3, 4):
    mask = (KK >= 2**lev) & (KK < 2**(lev+1))
    for trial in range(6):
        c = (rng.normal(size=(N,)*3)+1j*rng.normal(size=(N,)*3))*mask
        if trial % 2:                                         # concentrate near the plane x3 = 0: extremal for the estimate
            c = mask*np.exp(1j*0)*(rng.normal(size=(N, N, 1))+1j*rng.normal(size=(N, N, 1)))
        f = np.fft.ifftn(c).real; L2 = np.sqrt((f**2).mean()*L**3)
        for graph in range(4):
            idz = {0: np.zeros((N, N), int), 1: rng.integers(0, N, size=(N, N)), 2: np.argmax(np.abs(f), axis=2),
                   3: ((np.add.outer(np.arange(N), 2*np.arange(N)))//3) % N}[graph]
            tr = np.sqrt((np.take_along_axis(f, idz[:, :, None], 2)**2).mean()*L**2)
            rat.append(tr/(2**(lev/2)*L2))
bern = np.sqrt(4/(2*np.pi))      # one-dimensional Bernstein inequality in x3: at most 4*2^k modes, sup|f|^2 <= (4*2^k/2 pi) int |f|^2 dx3
check('trace/(2^(k/2) L2) <= sqrt(2/pi) for all graphs, also for the graph of the maximum of |f|', max(rat) < bern, 'maximum %.3f, bound %.3f' % (max(rat), bern))
mx = 0
for q in range(4000):
    zeta = 10**rng.uniform(-6, 0); y = np.linspace(np.log(zeta/2), np.log(zeta), 801); m = rng.integers(1, 60, 6); c = rng.normal(size=6); p = rng.uniform(0, 6.28, 6)
    f = (c[:, None]*np.cos(m[:, None]*y+p[:, None])).sum(0); fy = (-c[:, None]*m[:, None]*np.sin(m[:, None]*y+p[:, None])).sum(0)
    if q % 4 == 0: f = np.ones_like(y); fy = 0*y
    v = f*f+fy*fy; mx = max(mx, f[-1]**2/((v[1:]+v[:-1])/2*np.diff(y)).sum())
check('phi(zeta)^2 <= 3 int_{zeta/2}^{zeta} (phi^2+z^2 phi_z^2) dz/z', mx < 3, 'largest quotient %.3f' % mx)

print('Part 5: pointwise estimate of Step 3 and the weights (10.15), 10^5 random perturbations')
sl = Slice(slices['generic 1'], 'numpy')
def nrm2(gi, A):    # norm of covariant tensors of rank 1,2,3
    r = A.ndim-1
    if r == 1: return np.sqrt(np.einsum('ijn,in,jn->n', gi, A, A))
    if r == 2: return np.sqrt(np.einsum('ian,jbn,ijn,abn->n', gi, gi, A, A))
    if r == 3: return np.sqrt(np.einsum('ian,jbn,kcn,ijkn,abcn->n', gi, gi, gi, A, A))
allr = []
for lo, hi in ((1e-6, 1e-5), (1e-4, 1e-3), (1e-2, 1e-1), (0.1, 0.5), (0.5, 0.9)):
    N = 20000
    w = rng.normal(size=(3, N)); w /= np.linalg.norm(w, axis=0); zz = np.exp(rng.uniform(np.log(lo), np.log(hi), N)); P = w/(1+zz)
    g = vgeo(sl, P); z_ = g['z']; Rr = np.sqrt((P**2).sum(0))
    # derivative of z in Cartesian coordinates: z = 1/R - 1
    dz_ = -P/Rr**3
    # random perturbations b (conformal size eps, wave number up to 1/z) and kbar
    eps = 10**rng.uniform(-6, -1, N); kk = rng.normal(size=(3, N)); kk *= np.exp(rng.uniform(0, 1, N)*np.log(1/z_+1))/np.linalg.norm(kk, axis=0)
    Bm = rng.normal(size=(3, 3, N)); Bm = (Bm+Bm.transpose(1, 0, 2))/2; ph = rng.uniform(0, 2*np.pi, N)
    # normalise: conformal norm of b equals eps times |cos|
    gbi = g['gi']/z_**2
    Bm /= nrm2(gbi, Bm)
    b = eps*Bm*np.cos(ph); db = -eps*np.einsum('ijn,ln->ijln', Bm, kk)*np.sin(ph)
    kb = rng.normal(size=(3, 3, N)); kb = (kb+kb.transpose(1, 0, 2))/2; kb /= nrm2(gbi, kb); kb *= eps*10**rng.uniform(-1, 1, N)/z_**rng.uniform(0, 1, N)
    h = b/z_**2; dh_ = db/z_**2-2*np.einsum('ijn,ln->ijln', b, dz_)/z_**3; k_ = kb/z_
    # covariant derivatives
    G = g['G']
    gradh = dh_-np.einsum('mlin,mjn->ijln', G, h)-np.einsum('mljn,imn->ijln', G, h)
    dgb = z_**2*g['dgam']+2*z_*np.einsum('ijn,ln->ijln', g['gam'], dz_)
    Glb = 0.5*(dgb+np.einsum('ljin->lijn', dgb)-np.einsum('ijln->lijn', dgb)); Gb = np.einsum('kln,lijn->kijn', gbi, Glb)
    gradb = db-np.einsum('mlin,mjn->ijln', Gb, b)-np.einsum('mljn,imn->ijln', Gb, b)
    # function U_S: gradient like U_xi, Hessian enlarged by q omega^*(sigma) with q up to 1/z^2
    xi = rng.normal(size=(3, N)); xi *= 0.3*rng.uniform(size=N)/np.linalg.norm(xi, axis=0)
    dU = g['dU']+np.einsum('an,ain->in', xi, g['do']); q = 10**rng.uniform(0, 2, N)*np.where(rng.uniform(size=N) < .5, 0, 1/z_**rng.uniform(0, 2, N))
    d2U = g['d2U']+np.einsum('an,aijn->ijn', xi, g['d2o'])+q*np.einsum('ain,ajn->ijn', g['do'], g['do'])
    th0, nn, nu, H = vlevel(g['gi'], g['G'], g['K'], dU, d2U)
    gam1 = g['gam']+h; gi1 = binv(gam1); dgam1 = g['dgam']+dh_
    Gl1 = 0.5*(dgam1+np.einsum('ljin->lijn', dgam1)-np.einsum('ijln->lijn', dgam1)); G1 = np.einsum('kln,lijn->kijn', gi1, Gl1)
    th1, _, _, _ = vlevel(gi1, G1, g['K']+k_, dU, d2U)
    nh, ngh, nk, nb, ngb, nkb = nrm2(g['gi'], h), nrm2(g['gi'], gradh), nrm2(g['gi'], k_), nrm2(gbi, b), nrm2(gbi, gradb), nrm2(gbi, kb)
    bound = nh*(1+nrm2(g['gi'], H)/nn)+ngh+nk
    r1 = (abs(th1-th0)/bound).max(); r2 = ((ngh-z_*ngb)/nb).max(); r3 = (abs(nh-nb)/nb).max(); r4 = (abs(nk-z_*nkb)/(z_*nkb)).max()
    allr.append((r1, r2, r3, r4))
    #print(' [%g, %g]   %.3f   %.3f   %.1e   %.1e     (theta_0 from %.2f to %.1e; |dU|/z in [%.2f, %.2f])' % (lo, hi, r1, r2, r3, r4, th0.min(), th0.max(), (nn/z_).min(), (nn/z_).max()))
allr = np.array(allr)
check('|theta-theta_0| <= C(|h|(1+|Hess U|/|dU|)+|grad h|+|k|)', allr[:, 0].max() < 3, 'largest quotient %s for z in [1e-6,1e-5], [1e-4,1e-3], [1e-2,1e-1], [0.1,0.5], [0.5,0.9]' % ', '.join('%.2f' % q for q in allr[:, 0]))
check('|h| = |b|, |k| = z|kbar|, |grad h| <= z|grad_bar b| + C|b|', allr[:, 2:].max() < 1e-12 and allr[:, 1].max() < 4, 'C = %.2f' % allr[:, 1].max())

print('PASS' if ok else 'FAIL'); sys.exit(0 if ok else 1)
