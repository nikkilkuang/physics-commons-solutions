"""Continuation of c1: exact matching (beta_r, lambda_r, theta_r) on S_1 and strict DEC with the exact constraints."""
import io, contextlib, sys
src = open('c1_upper_end_to_end.py').read()
with contextlib.redirect_stdout(io.StringIO()): exec(compile(src, 'c1', 'exec'))
def inv(g): return np.linalg.inv(g)
def frame(n):
    t = np.cross(n, np.array([0.3,0.5,0.81])); t /= np.linalg.norm(t,axis=-1,keepdims=True); return np.stack([t, np.cross(n,t)], -1)
# ---------- exact matching at points of S_1
r = 0.1; n = rnd(1.0, 10); T = frame(n); TT = np.swapaxes(T,-1,-2)
gr, Hr, Pr, omr, nur, _ = data(lambda z: g_r(z,r), lambda z: K_r(z,r), n)
P0 = proj(n)
def tanpart(M, y): Q = proj(y/np.linalg.norm(y,axis=-1,keepdims=True)); return Q@M@Q
def Gam_ext(y):     # (gamma_r - gamma#) extended without ds, independent of s
    s = np.linalg.norm(y,axis=-1); m = y/s[...,None]; return (tanpart(g_r(m,r),m) - tanpart(gsharp(m,r),m))/(s**2)[...,None,None]
def gt(y, beta):    # beta frozen at the point (its tangential derivatives multiply (s-1)=0 on S_1)
    s = np.linalg.norm(y,axis=-1); m = y/s[...,None]
    return gsharp(y,r) + zeta(s)[...,None,None]*(Gam_ext(y) + ((s-1)*beta/s**2)[...,None,None]*proj(m))
nu0, H0 = surf(lambda y: gt(y, 0*Hr), n); g0 = gt(n, 0*Hr); gi = inv(g0)
Nl = 1/np.sqrt(np.einsum('ni,nij,nj->n', n, gi, n)); gamT = TT@g0@T
slope = np.trace(inv(gamT),axis1=-2,axis2=-1)/(2*Nl); bet_r = (Hr - H0)/slope
nu1, H1 = surf(lambda y: gt(y, bet_r), n)
print('exact matching: max|H-H_r| before', np.max(np.abs(H0-Hr)), ' after', np.max(np.abs(H1-Hr)), ' max|beta|/r^3', np.max(np.abs(bet_r))/r**3)
assert np.max(np.abs(H1-Hr)) < 1e-8
# second form: K~ = K# + zeta[ lam gamma_r/2 + theta (x) ds + ds (x) theta ]
gm = TT@g_r(n,r)@T; assert np.max(np.abs(gm-gamT)) < 1e-12
Ks = Ksharp(n,r); lam = Pr - np.einsum('nab,nab->n', inv(gm), TT@Ks@T)
gs_A = np.einsum('nij,ni,nja->na', g0, n, T)                 # g(d_s, d_A) = X_A (lower)
XA = np.einsum('nab,nb->na', inv(gm), gs_A)                 # shift vector (upper)
omK = np.einsum('ni,nij,nja->na', nu0, Ks, T)
theta = Nl[:,None]*(omr - omK) + 0.5*lam[:,None]*np.einsum('nab,nb->na', gm, XA)
thC = np.einsum('nia,na->ni', T, theta)
gmC = np.einsum('nia,nab,njb->nij', T, gm, T)                # gamma_r extended without ds component (Cartesian, at s=1)
Kt = Ks + 0.5*lam[:,None,None]*gmC + thC[:,:,None]*n[:,None,:] + n[:,:,None]*thC[:,None,:]
Pt = np.einsum('nab,nab->n', inv(gm), TT@Kt@T); omt = np.einsum('ni,nij,nja->na', nu1, Kt, T)
print('                max|P-P_r|', np.max(np.abs(Pt-Pr)), ' max|omega-omega_r|', np.max(np.abs(omt-omr)), ' |lam|/r^3', np.max(np.abs(lam))/r**3, ' |theta|/r^3', np.max(np.abs(theta))/r**3)
assert max(np.max(np.abs(Pt-Pr)), np.max(np.abs(omt-omr))) < 1e-10
# ---------- fast evaluation: piecewise Chebyshev interpolation (in s) of all radial integrals
class PC:
    def __init__(self, F, br, deg=22):
        self.br = np.asarray(br); k = np.arange(deg+1); self.x = np.cos(PI*k/deg); self.wb = np.where((k==0)|(k==deg), .5, 1.)*(-1.)**k
        lo, hi = self.br[:-1,None], self.br[1:,None]; self.v = F((lo+hi)/2 + (hi-lo)/2*self.x)
    def __call__(self, s):
        s = np.asarray(s, float); i = np.clip(np.searchsorted(self.br, s, side='right')-1, 0, len(self.br)-2); lo, hi = self.br[i], self.br[i+1]
        t = (2*s-lo-hi)/(hi-lo); d = t[...,None]-self.x; z = d == 0; d = np.where(z, 1, d); c = self.wb/d; v = self.v[i]
        r = np.sum(c*v,-1)/np.sum(c,-1); return np.where(z.any(-1), np.sum(np.where(z, v, 0),-1), r)
BR = np.concatenate([np.linspace(1,1.6,25), [1.8,2.2,3,4,5.5,8,12]])
I1c = {l: PC(lambda s, p=l*(l+1)/2: quad(lambda t: t**(2+p)*A1(t), s)/2, BR) for l in [0,2,4]}
I2c = {l: PC(lambda s, p=l*(l+1)/2: quad(lambda t: t**(2+p)*A2(t), s)/2, BR) for l in [0,2,4]}
I0c = PC(lambda s: quad(lambda t: t**2*16*PI*eta(t), s)/2, BR); Zc = PC(lambda s: quad(lambda t: zeps(t)*t**2, s), BR)
def wmodes(s):
    out = {}
    for l in [0,2,4]:
        lam = l*(l+1); src = -(I1c[l](s)[...,None]*tau_c[l] + I2c[l](s)[...,None]*(D2_c[l] - tau_c[l] + lam*tau_c[l]))
        if l == 0: src = src + I0c(s)[...,None]/Yl(0, np.array([1.,0,0]))
        out[l] = s[...,None]**(-lam/2)*(u1_c[l] + src)
    return out
Pi_ = lambda s: 8*PI*(V + 4*PI*Zc(s))
# ---------- constraints with exact nonlinear formulas (finite differences)
def constraints(gf, Kf, y, h=6e-3, hJ=2e-3):
    D1 = lambda F, z: np.stack([fd(F, z, i, h) for i in range(3)], -1)          # (...,comp...,i)
    def Gam(z):
        g = gf(z); dg = D1(gf, z); gi = inv(g)
        return 0.5*np.einsum('...im,...mjk->...ijk', gi, np.einsum('...mjk->...mjk', dg) + np.einsum('...mkj->...mjk', dg) - np.einsum('...jkm->...mjk', dg))
    G = Gam(y); dG = D1(Gam, y); g = gf(y); gi = inv(g)
    Ric_ = np.einsum('...ijki->...jk', dG) - np.einsum('...iijk->...jk', dG) + np.einsum('...iim,...mjk->...jk', G, G) - np.einsum('...ikm,...mij->...jk', G, G)
    Rs = np.einsum('...jk,...jk->...', gi, Ric_)
    K = Kf(y); trK = np.einsum('...ij,...ij->...', gi, K); K2 = np.einsum('...ia,...jb,...ij,...ab->...', gi, gi, K, K)
    pif = lambda z: Kf(z) - np.einsum('...ij,...ij->...', inv(gf(z)), Kf(z))[...,None,None]*gf(z)
    p_ = pif(y); dp = np.stack([fd(pif, y, i, hJ) for i in range(3)], -1)
    div = np.einsum('...jk,...ijk->...i', gi, dp) - np.einsum('...jk,...mjk,...im->...i', gi, G, p_) - np.einsum('...jk,...mik,...mj->...i', gi, G, p_)
    mu = (Rs + trK**2 - K2)/(16*PI); J = div/(8*PI); return mu, np.sqrt(np.einsum('...ij,...i,...j->...', gi, J, J)), J
SS = [1.03, 1.08, 1.13, 1.22, 1.3, 1.4, 1.6, 4.0, 9.0]; Y = {q: rnd(q, 3) for q in SS}; tab = {}
for r in [0.01, 0.005, 0.0025]:
    for q in SS:
        y = Y[q]; mu, Jn, J = constraints(lambda z: gsharp(z,r), lambda z: Ksharp(z,r), y, h=4e-3*max(1,q/2)); e0, z0 = float(eta(np.array(q))), float(zeps(np.array(q)))
        tab[r,q] = (np.min(mu-Jn)/r**2, e0 - z0*np.linalg.norm(b), np.max(np.abs(mu/r**2 - e0))/r, np.max(np.abs(J/r**2 - z0*b))/r)
print('same points for all r;  columns: s | min(mu-|J|)/r^2 at r=.01,.005,.0025 | limit eta-zeta_eps|b| | |mu/r^2-eta|/r (3 values) | |J/r^2-zeta_eps b|/r (3 values)')
for q in SS: print('  %.2f | %8.5f %8.5f %8.5f | %8.5f | %.3f %.3f %.3f | %.3f %.3f %.3f' % ((q,)+tuple(tab[r,q][0] for r in (.01,.005,.0025))+(tab[.01,q][1],)+tuple(tab[r,q][2] for r in (.01,.005,.0025))+tuple(tab[r,q][3] for r in (.01,.005,.0025))))
assert all(tab[.0025,q][0] > 0 for q in SS)
print('PASS')
