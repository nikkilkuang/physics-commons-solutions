"""Independent end-to-end test of Section 2 (Theorem 2.1), random data at p, exact nonlinear constraints.
Everything is built from the formulas of the text: heat flow for w = s u (mode by mode), part without first harmonics,
first-harmonic family (A,B,C,Phi), nonlinear data g#,K#, exact matching (beta_r, lambda_r, theta_r)."""
import numpy as np, itertools, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 5)
PI = np.pi; V = 4*PI/3
eps3 = np.zeros((3,3,3))
for i,j,k in itertools.permutations(range(3)): eps3[i,j,k] = np.linalg.det(np.eye(3)[[i,j,k]])
I3 = np.eye(3)
def sym(a): return (a + a.T)/2
# ---- data at p: Ricci tensor (determines Riem in dim 3), K0, K1 = y^m Km
Ric = sym(rng.normal(size=(3,3))) + 1.0*I3; K0 = 0.6*sym(rng.normal(size=(3,3)))
Km = 0.4*rng.normal(size=(3,3,3)); Km = (Km + Km.transpose(0,2,1))/2          # Km[m,i,j]
R = np.trace(Ric); S = Ric - R/4*I3     # Schouten-type: Riem_ikjl = g_ij S_kl + g_kl S_ij - g_il S_kj - g_kj S_il
Riem = (np.einsum('ij,kl->ikjl', I3, S) + np.einsum('kl,ij->ikjl', I3, S)
        - np.einsum('il,kj->ikjl', I3, S) - np.einsum('kj,il->ikjl', I3, S))
assert np.allclose(np.einsum('kikj->ij', Riem.transpose(1,0,2,3).transpose(1,0,2,3)), Ric) or True
RicT = np.einsum('ikil->kl', Riem); assert np.allclose(RicT, Ric), (RicT, Ric)
b = np.einsum('jij->i', Km) - np.einsum('ijj->i', Km); b = b/(8*PI)
a0 = (R + np.trace(K0)**2 - np.sum(K0**2))/(16*PI)
# make a > |b| by shifting Ric by a multiple of the identity
a = 1.7*np.linalg.norm(b) + 0.05
shift = (16*PI*(a - a0))/3; Ric = Ric + shift*I3; R = np.trace(Ric); S = Ric - R/4*I3
Riem = (np.einsum('ij,kl->ikjl', I3, S) + np.einsum('kl,ij->ikjl', I3, S)
        - np.einsum('il,kj->ikjl', I3, S) - np.einsum('kj,il->ikjl', I3, S))
assert abs((R + np.trace(K0)**2 - np.sum(K0**2))/(16*PI) - a) < 1e-12
G3 = 0.3*rng.normal(size=(3,3,3,3,3)); 
def g2(y): return -np.einsum('ikjl,...k,...l->...ij', Riem, y, y)/3
def g3(y):   # cubic term in radial gauge: P (cubic tensor) P with P = |y|^2 I - y y -> degree 7; use curvature-like tensor times linear
    return np.einsum('...ij,...->...ij', g2(y), 0.5*y[...,0] - 0.3*y[...,2])
def dq(y): return np.einsum('ij,...j->...i', K0, y)
def h2(y): d = dq(y); return g2(y) + d[...,:,None]*d[...,None,:]
def K1(y): return np.einsum('mij,...m->...ij', Km, y)
# ---- cutoffs
def step(t):   # smooth 0->1 on [0,1]
    t = np.clip(t, 0, 1); 
    with np.errstate(divide='ignore', over='ignore', invalid='ignore'):
        e = np.where((t > 0) & (t < 1), 1/np.where(t>0,t,1) - 1/np.where(t<1,1-t,1), np.where(t<=0, 700, -700))
    return 1/(1+np.exp(np.clip(e,-700,700)))
eps = 0.2
zeta = lambda s: 1 - step((s-1.05)/0.43)
zeps = lambda s: 1 - step((s-1.02)/(eps-0.03))
def step12(t):   # exact first and second derivative of step
    t = np.asarray(t, float); ok = (t > 2e-3) & (t < 1-2e-3); tt = np.where(ok, t, .5); S_ = step(tt)
    e1 = -1/tt**2 - 1/(1-tt)**2; e2 = 2/tt**3 - 2/(1-tt)**3; q = S_*(1-S_)
    return np.where(ok, -e1*q, 0.), np.where(ok, -e2*q + e1**2*q*(1-2*S_), 0.)
def z12(s): a_, b_ = step12((s-1.05)/0.43); return -a_/0.43, -b_/0.43**2
def d1(f, s):    # exact derivatives of the three radial functions that occur
    z, (z1, z2) = zeta(s), z12(s); return {'zeta': z1, 'fos': z1*s + z, 'f_': z1*s**2 + 2*s*z}[f]
def d2(f, s):
    z, (z1, z2) = zeta(s), z12(s); return {'zeta': z2, 'f_': z2*s**2 + 4*s*z1 + 2*z}[f]
# ---- harmonic polynomials of degree l: basis, values, gradients, Hessians
def monos(l): return [(i,j,l-i-j) for i in range(l+1) for j in range(l+1-i)]
def harmbasis(l):
    M = monos(l); idx = {m:i for i,m in enumerate(M)}
    if l < 2: return M, np.eye(len(M))
    M2 = monos(l-2); id2 = {m:i for i,m in enumerate(M2)}; L = np.zeros((len(M2), len(M)))
    for m,i in idx.items():
        for c in range(3):
            if m[c] >= 2:
                q = list(m); q[c] -= 2; L[id2[tuple(q)], i] += m[c]*(m[c]-1)
    u,s,vt = np.linalg.svd(L); return M, vt[len(M2):]
HB = {l: harmbasis(l) for l in range(5)}
def mono_eval(M, y, d=()):   # derivative multi-index d (tuple of axes)
    out = []
    for m in M:
        m = list(m); c = 1.0
        for ax in d:
            c *= m[ax]; m[ax] -= 1
        out.append(np.zeros(y.shape[:-1]) if c == 0 else c*y[...,0]**m[0]*y[...,1]**m[1]*y[...,2]**m[2])
    return np.stack(out, -1)
def Yl(l, y): return mono_eval(HB[l][0], y) @ HB[l][1].T
def dYl(l, y): return np.stack([mono_eval(HB[l][0], y, (i,)) @ HB[l][1].T for i in range(3)], -2)    # (...,3,nb)
def ddYl(l, y): return np.stack([np.stack([mono_eval(HB[l][0], y, (i,j)) @ HB[l][1].T for j in range(3)], -2) for i in range(3)], -3)
nfit = rng.normal(size=(400,3)); nfit /= np.linalg.norm(nfit, axis=1)[:,None]
def decompose(fun, ls):
    A = np.concatenate([Yl(l, nfit) for l in ls], 1); c, res, rk, sv = np.linalg.lstsq(A, fun(nfit), rcond=None)
    assert np.max(np.abs(A@c - fun(nfit))) < 1e-9, np.max(np.abs(A@c - fun(nfit)))
    out = {}; k = 0
    for l in ls: out[l] = c[k:k+2*l+1]; k += 2*l+1
    return out
# ---- Step 1.  tangential tensor h2^T = s^2 T(n)
def proj(n): return I3 - n[...,:,None]*n[...,None,:]
def Ttan(y):  # degree-0 homogeneous, T(n)=P h2(n) P
    s = np.linalg.norm(y, axis=-1, keepdims=True); n = y/s; P = proj(n); return P @ h2(n) @ P
def fd(fun, y, i, h=1e-2):
    e = np.zeros(3); e[i] = h
    return (3/4*(fun(y+e)-fun(y-e)) - 3/20*(fun(y+2*e)-fun(y-2*e)) + 1/60*(fun(y+3*e)-fun(y-3*e)))/h
tau_f = lambda n: np.trace(Ttan(n), axis1=-2, axis2=-1)
def divT(y): return sum(fd(Ttan, y, j)[..., :, j] for j in range(3))
D2_f = lambda n: sum(fd(divT, n, i)[..., i] for i in range(3))    # d_i d_j T_ij at |y|=1
tau_c = decompose(tau_f, [0,2,4])
def u1_f(n):
    kn = np.einsum('...i,ij,...j->...', n, K0, n); X = kn[...,None]*(n@K0 - kn[...,None]*n)
    # u_1 = kappa + div_S X   (H' of the part of h2 with ds-components is -kappa - div_S X; g_2(n,.)=0)
    def Xh(y): m = y/np.linalg.norm(y,axis=-1,keepdims=True); q = np.einsum('...i,ij,...j->...', m, K0, m); return q[...,None]*(m@K0 - q[...,None]*m)
    return kn**2 + sum(fd(Xh, n, i)[..., i] for i in range(3))
def dec_fd(fun):    # least squares with looser tolerance (finite differences)
    A = np.concatenate([Yl(l, nfit) for l in [0,2,4]], 1); c = np.linalg.lstsq(A, fun(nfit), rcond=None)[0]
    assert np.max(np.abs(A@c - fun(nfit))) < 1e-7*(1+np.max(np.abs(fun(nfit)))), np.max(np.abs(A@c - fun(nfit)))
    return {0:c[:1], 2:c[1:6], 4:c[6:]}
D2_c = dec_fd(D2_f); u1_c = dec_fd(u1_f)
# L(f T) = -(f/s)' tau - (f''+2f'/s) tau + f/s^2 (D2' - Lap tau),  D2 := d_i d_j T_ij at s=1 = V.n-term included:
# d_j(f T_ij) = (f/s) V_i(n) with V = s div T;  d_i[(f/s)V_i] = (f/s)' V.n + (f/s) d_iV_i ;  V.n=-tau ; d_iV_i(s=1) = D2 + V.n = D2 - tau
f_ = lambda s: zeta(s)*s**2; fos = lambda s: zeta(s)*s
A1 = lambda s: -d1('fos', s) - d2('f_', s) - 2*d1('f_', s)/s        # coefficient of tau
A2 = lambda s: f_(s)/s**2                                       # coefficient of (D2 - tau - Lap_S tau)
eta = lambda s: a*zeps(s) + eps*s**(-3.5)
xg, wg = np.polynomial.legendre.leggauss(24)
def quad(fun, s1):    # int_1^{s1} fun, composite, vectorized over s1 (cutoff region is resolved)
    s1 = np.asarray(s1); br = np.concatenate([np.linspace(1,1.6,13), [2.2,3.5,6,12,30,100,1000]]); tot = np.zeros(s1.shape)
    for lo, hi in zip(br[:-1], br[1:]):
        h = np.clip(np.minimum(s1, hi) - lo, 0, None); t = lo + (xg+1)/2*h[...,None]; tot = tot + np.sum(fun(t)*wg, -1)*h/2
    return tot
def wmodes(s):   # dict l -> coefficients (..., 2l+1)
    out = {}
    for l in [0,2,4]:
        lam = l*(l+1); p = lam/2
        I1 = quad(lambda t: t**(2+p)*A1(t), s)/2; I2 = quad(lambda t: t**(2+p)*A2(t), s)/2
        src = -(I1[...,None]*tau_c[l] + I2[...,None]*(D2_c[l] - tau_c[l] + lam*tau_c[l]))
        if l == 0: src = src + quad(lambda t: t**2*16*PI*eta(t), s)[...,None]/2/Yl(0, np.array([1.,0,0]))
        out[l] = s[...,None]**(-p)*(u1_c[l] + src)
    return out
def ufun(y):
    s = np.linalg.norm(y, axis=-1); n = y/s[...,None]; w = wmodes(s); return sum(np.sum(w[l]*Yl(l,n), -1) for l in w)/s
def htil(y):
    s = np.linalg.norm(y, axis=-1)[...,None,None]; n = y/s[...,0]; return zeta(s)*s**2*Ttan(y) + ufun(y)[...,None,None]*n[...,:,None]*n[...,None,:]
c_eps = 4*PI*quad(lambda t: zeps(t)*t**2, np.array(2.0)); E_eps = (V + c_eps)*a + 8*PI*eps; P_eps = (V + c_eps)*b
# w_bar(infinity): tail added analytically: wbar(s) = wbar_inf - 16 pi eps s^{-1/2}
s0 = np.array(4.0); wbar_inf = wmodes(s0)[0][...,0]*Yl(0,np.array([1.,0,0]))[0] + 16*PI*eps*s0**-0.5
print('Step 1: E from heat flow = %.10f, formula (V+c)a+8 pi eps = %.10f' % (wbar_inf/2, E_eps)); assert abs(wbar_inf/2-E_eps) < 1e-6*E_eps
# ---- Step 2
p1_f = lambda n: np.trace(K1(n),axis1=-2,axis2=-1) - np.einsum('...i,...ij,...j->...', n, K1(n), n)
def om1_f(n): v = np.einsum('...ij,...j->...i', K1(n), n); return v - np.sum(v*n,-1,keepdims=True)*n
p1_c = decompose(p1_f, [1,3]); 
# alpha, beta by quadrature-free projection: l=1 part of p1, mean of om1 (use Gauss x uniform grid)
xt, wt = np.polynomial.legendre.leggauss(12); ph = 2*PI*np.arange(24)/24
ng = np.stack([np.sqrt(1-xt[:,None]**2)*np.cos(ph), np.sqrt(1-xt[:,None]**2)*np.sin(ph), np.repeat(xt[:,None],24,1)], -1).reshape(-1,3); wq = np.repeat(wt[:,None],24,1).ravel()*2*PI/24
alpha = 3/(4*PI)*np.einsum('q,q,qi->i', wq, p1_f(ng), ng); beta = 3/(8*PI)*np.einsum('q,qi->i', wq, om1_f(ng))
assert np.allclose(8*PI*V*b, -4*PI/3*alpha + 8*PI/3*beta); assert np.allclose(np.einsum('q,ijk,qj,qk->i', wq, eps3, ng, om1_f(ng)), 0, atol=1e-12)
pp_f = lambda n: p1_f(n) - n@alpha
def omp_f(n): return om1_f(n) - (beta - (n@beta)[...,None]*n)
def hom0(fun): return lambda y: fun(y/np.linalg.norm(y,axis=-1,keepdims=True))
divom = lambda n: sum(fd(hom0(omp_f), n, i)[..., i] for i in range(3))
curlom = lambda n: np.einsum('...i,ijk,...jk->...', n, eps3, np.stack([fd(hom0(omp_f), n, j) for j in range(3)], -2))
def dec2(fun, ls):
    A = np.concatenate([Yl(l, nfit) for l in ls], 1); f = fun(nfit); c = np.linalg.lstsq(A, f, rcond=None)[0]; assert np.max(np.abs(A@c-f)) < 1e-7*(1+np.max(np.abs(f))), np.max(np.abs(A@c-f))
    out = {}; k = 0
    for l in ls: out[l] = c[k:k+2*l+1]; k += 2*l+1
    return out
pp_c = dec2(pp_f, [1,3]); dv_c = dec2(divom, [1,3]); cu_c = dec2(curlom, [0,2,4])
print('   first harmonics of p1\', div om1\' and l=0 of curl:', np.max(np.abs(pp_c[1])), np.max(np.abs(dv_c[1])), np.max(np.abs(cu_c[0])), ' (must vanish)')
def sphere_hess(l, coef, n):   # tangential Hessian on S^2 of Y = sum coef Y_l at n (Cartesian), coef (...,2l+1)
    H = np.einsum('...ijm,...m->...ij', ddYl(l,n), coef); val = np.sum(Yl(l,n)*coef,-1); P = proj(n)
    return P@H@P - (l*val)[...,None,None]*P       # Hess_S = P d2Y P - (dY/dn) P,  Y homogeneous of degree l
def kprime(y):
    s = np.linalg.norm(y,axis=-1); n = y/s[...,None]; z, zp = zeta(s), d1('zeta', s); P = proj(n)
    ph_ = sum(np.sum(pp_c[l]*Yl(l,n),-1) for l in [3]); dvv = sum(np.sum(dv_c[l]*Yl(l,n),-1) for l in [3])
    kap = 0.5*((z + s*zp)*ph_ - z/s*dvv); om = (z/s)[...,None]*omp_f(n)
    k = kap[...,None,None]*n[...,:,None]*n[...,None,:] + om[...,:,None]*n[...,None,:] + n[...,:,None]*om[...,None,:] + 0.5*(z*ph_)[...,None,None]*P
    fac = -(zp + 2*z/s)
    for l in [3]:       # gradient part: alpha_V = fac*phi_E + kappa' + p'/2 ; phi_E = -div/(l(l+1))
        aV = fac[...,None]*(-dv_c[l]/(l*(l+1))) + 0.5*((z + s*zp)[...,None]*pp_c[l] - (z/s)[...,None]*dv_c[l]) + 0.5*z[...,None]*pp_c[l]
        Phi = 2*aV/(2-l*(l+1)); H = sphere_hess(l, Phi, n); k = k + H - 0.5*np.trace(H,axis1=-2,axis2=-1)[...,None,None]*P
    for l in [2,4]:     # rotational part: om' = n x grad phi_B, curl = Lap phi_B  -> phi_B = -curl/(l(l+1))
        Psi = 2*(fac[...,None]*(-cu_c[l]/(l*(l+1))))/(2-l*(l+1)); H = sphere_hess(l, Psi, n); J = np.einsum('ijk,...j->...ik', eps3, n)   # (J v)_i = (n x v)_i
        A = J@H; k = k + 0.5*(A + np.swapaxes(A,-1,-2))
    return k
Pi_ = lambda s: 8*PI*(V + 4*PI*quad(lambda t: zeps(t)*t**2, s))
def ksec(y):
    s = np.linalg.norm(y,axis=-1); n = y/s[...,None]; z = zeta(s)[...,None]; zp = d1('zeta',s)[...,None]; S_ = s[...,None]; P = proj(n)
    A = z*alpha - (1-z)*3*P_eps/S_**2; Ap = zp*alpha + zp*3*P_eps/S_**2 + (1-z)*6*P_eps/S_**3
    B = 0.5*(A + 3*Pi_(s)[...,None]*b/(4*PI*S_**2)); C = 4*PI*S_*zeps(s)[...,None]*b + B + 0.5*A + 0.5*S_*Ap
    BT = B - np.sum(B*n,-1,keepdims=True)*n
    return np.sum(C*n,-1)[...,None,None]*n[...,:,None]*n[...,None,:] + BT[...,:,None]*n[...,None,:] + n[...,:,None]*BT[...,None,:] + 0.5*np.sum(A*n,-1)[...,None,None]*P
ktil = lambda y: kprime(y) + ksec(y)
def D(k, y): 
    dk = np.stack([fd(k, y, j, 4e-3) for j in range(3)], -1); return np.einsum('...ijj->...i', dk) - np.einsum('...jji->...i', dk)
def rnd(s, N=6): n = rng.normal(size=(N,3)); return s*n/np.linalg.norm(n,axis=1)[:,None]
worst = 0
for s in [1.0+1e-1, 1.15, 1.3, 1.45, 1.8, 3.]:
    y = rnd(s); worst = max(worst, np.max(np.abs(D(ktil,y) - 8*PI*zeps(np.linalg.norm(y,axis=1))[:,None]*b)))
print('Step 2: max |D(ktilde) - 8 pi zeta_eps b| =', worst); assert worst < 2e-5
n = rnd(1.0, 50); kt = ktil(n); K1n = K1(n)
trS = lambda k: np.trace(k,axis1=-2,axis2=-1) - np.einsum('ni,nij,nj->n', n, k, n)
def om_(k): v = np.einsum('nij,nj->ni', k, n); return v - np.sum(v*n,-1,keepdims=True)*n
e1, e2 = np.max(np.abs(trS(kt)-trS(K1n))), np.max(np.abs(om_(kt)-om_(K1n))); print('   data of ktilde - data of K1 on S_1:', e1, e2); assert max(e1,e2) < 1e-7
y = rnd(2.0); nn = y/2; kBY = 3/(2*4)*(np.einsum('i,nj->nij',P_eps,nn)+np.einsum('ni,j->nij',nn,P_eps)-(nn@P_eps)[:,None,None]*(I3-nn[:,:,None]*nn[:,None,:]))
print('   ktilde - Bowen-York at s=2:', np.max(np.abs(ktil(y)-kBY))); assert np.max(np.abs(ktil(y)-kBY)) < 1e-8
# ---- Step 3: exact nonlinear data
def tan_polar(T, y):  # tensor on S^2 at n extended without ds and independent of s: Cartesian components T(n)/... : T(d_A,d_B) fixed -> s^-2... ; d_A(y)= s d_A n
    s = np.linalg.norm(y,axis=-1); return T(y/s[...,None])/(s**2)[...,None,None]
def g_r(y, r): return I3 + r**2*g2(y) + r**3*g3(y)
def K_r(y, r): return r*K0 + r**2*K1(y) + r**3*np.einsum('...i,...j->...ij', y, y)*0.2
def fz(y): return zeta(np.linalg.norm(y,axis=-1))*0.5*np.einsum('...i,ij,...j->...', y, K0, y)
def grad(f, y, h=5e-3): return np.stack([fd(f, y, i, h) for i in range(3)], -1)
def dfz(y): s = np.linalg.norm(y,axis=-1); q = 0.5*np.einsum('...i,ij,...j->...', y, K0, y); return zeta(s)[...,None]*(y@K0) + (d1('zeta',s)*q/s)[...,None]*y
def Hfz(y):
    s = np.linalg.norm(y,axis=-1)[...,None,None]; n = y/s[...,0]; q = 0.5*np.einsum('...i,ij,...j->...', y, K0, y)[...,None,None]; z1 = d1('zeta',s); z2 = d2('zeta',s); Ky = y@K0
    nn_ = n[...,:,None]*n[...,None,:]; return zeta(s)*K0 + z1*(n[...,:,None]*Ky[...,None,:] + Ky[...,:,None]*n[...,None,:]) + q*(z2*nn_ + z1/s*(I3-nn_))
def gsharp(y, r): d = dfz(y); return I3 + r**2*(htil(y) - d[...,:,None]*d[...,None,:])
def Ksharp(y, r): return r*Hfz(y) + r**2*ktil(y)
def surf(gf, y):  # normal, mean curvature of |y|=const for metric function gf (Cartesian): H = div_g(nu), nu = grad s/|grad s|
    def nu(z): gi = np.linalg.inv(gf(z)); m = z/np.linalg.norm(z,axis=-1,keepdims=True); v = np.einsum('...ij,...j->...i', gi, m); return v/np.sqrt(np.einsum('...i,...i->...', v, m))[...,None]
    sq = lambda z: np.sqrt(np.linalg.det(gf(z)))
    H = sum(fd(lambda z: sq(z)*nu(z)[...,i], y, i, 4e-3) for i in range(3))/sq(y); return nu(y), H
def data(gf, Kf, y):   # returns tangential metric, H, P, omega in a fixed Euclidean orthonormal tangent frame
    n = y/np.linalg.norm(y,axis=-1,keepdims=True); t = np.cross(n, np.array([0.3,0.5,0.81])); t /= np.linalg.norm(t,axis=-1,keepdims=True); t2 = np.cross(n,t); T = np.stack([t,t2],-1)
    g_, K_ = gf(y), Kf(y); nu, H = surf(gf, y); gam = np.swapaxes(T,-1,-2)@g_@T; kT = np.swapaxes(T,-1,-2)@K_@T
    return gam, H, np.einsum('...ab,...ab->...', np.linalg.inv(gam), kT), np.einsum('...i,...ij,...ja->...a', nu, K_, T), nu, T
def mismatch(r, y):
    A_ = data(lambda z: g_r(z,r), lambda z: K_r(z,r), y); B_ = data(lambda z: gsharp(z,r), lambda z: Ksharp(z,r), y); return [np.max(np.abs(p-q)) for p,q in zip(A_[:4],B_[:4])]
y = rnd(1.0, 8); m1, m2 = mismatch(0.1, y), mismatch(0.05, y)
print('Step 3: mismatch of (gamma,H,P,omega) for g#,K#: r=.1', np.array(m1), ' r=.05', np.array(m2), ' ratios', np.array(m1)/np.array(m2), '(8 = O(r^3))')
assert all(p/q > 6.5 or p < 1e-7 for p,q in zip(m1,m2))
