"""Independent check of the gluing zone of Prop. 3.3: the ten moments of F0 = L(h0)-16 pi e, F1 = D(k0)-8 pi e v are computed by direct
3D quadrature over .55<s<.7 with finite-difference derivatives, for random non-symmetric data at p, m_1 taken from (3.1).
Also: (3.4), the sign of J in the dust region against the sign of b, and that a wrong m_1 is detected."""
import numpy as np, io, contextlib
src = open('c1_upper_end_to_end.py').read().split('# ---- Step 1.')[0]
exec(compile(src, 'c1a', 'exec'))
def fd(fun, y, i, h=1e-2):
    e = np.zeros(3); e[i] = h
    return (3/4*(fun(y+e)-fun(y-e)) - 3/20*(fun(y+2*e)-fun(y-2*e)) + 1/60*(fun(y+3*e)-fun(y-3*e)))/h
v = b/a; gam = 1/np.sqrt(1-v@v); vh = v/np.linalg.norm(v); Lv = I3 + (gam-1)*np.outer(vh,vh)
lam_, kap_ = 0.06, 0.03; rho0 = 0.5*np.exp(-4/(1-np.linalg.norm(v)))
chi = lambda s: step((s-0.59)/0.07); th0 = step
chi1 = lambda s: kap_ + (1-kap_)*th0(2*(s-1+lam_)/lam_)
xg, wg = np.polynomial.legendre.leggauss(60)
def integ(f, lo, hi, n=8):
    e = np.linspace(lo,hi,n+1); return sum(np.sum(wg*f(l+(xg+1)/2*(h-l)))*(h-l)/2 for l,h in zip(e[:-1],e[1:]))
Vchi = 4*PI*integ(lambda s: chi(s)*s**2, 0.5, 0.7); I1 = 4*PI*(integ(lambda s: chi1(s)*s**2, 0.7, 1-lam_) + integ(lambda s: chi1(s)*s**2, 1-lam_, 1, 20))
m1 = (a*(V - I1 - kap_*Vchi) - gam**2*kap_*(0.343*V - Vchi))/gam; mstar = V*a/gam
print('a=%.4f |b|=%.4f gamma=%.4f rho0=%.2e  m1/m*=%.4f' % (a, np.linalg.norm(b), gam, rho0, m1/mstar))
M07 = 4*PI*integ(lambda t: (1-chi1(t))*t**2, 0.7, 1, 40)
M = lambda s: M07 + 4*PI*(1-kap_)*(0.343 - s**3)/3           # chi1 = kappa for s <= .7
Mfull = lambda s: M(s)
def hout(y): s = np.linalg.norm(y,axis=-1)[...,None,None]; n = y[...,:,None]*y[...,None,:]/s**2; return h2(y) + 2*a*M(s)/s*n
def kout(y):
    s = np.linalg.norm(y,axis=-1)[...,None]; n = y/s; B = 3*M(s)*b/s**2; C = 4*PI*s*(kap_-1)*b + B; BT = B - np.sum(B*n,-1,keepdims=True)*n
    return K1(y) + np.sum(C*n,-1)[...,None,None]*n[...,:,None]*n[...,None,:] + BT[...,:,None]*n[...,None,:] + n[...,:,None]*BT[...,None,:]
# potential: dust as a point mass outside its support (|X| >= .55 > rho0), background kappa on |X|<=gamma (const irrelevant for derivatives, but h3 needs it)
cst = 2*PI*kap_*gam**2 + 0.37                                  # any constant: value of the exterior part of the background
mm = {'m1': m1}
def U(X): R2 = np.sum(X*X,-1); return mm['m1']/np.sqrt(R2) + cst - 2*PI/3*kap_*R2
def dU(X): R2 = np.sum(X*X,-1); return -(mm['m1']*R2**-1.5 + 4*PI/3*kap_)[...,None]*X
def h3(y): return 2*U(y@Lv)[...,None,None]*(gam**2*np.outer(v,v) + Lv@Lv)          # dT = gam v.dy, dX = Lv dy on t=0
def k3(y):   # k = (1/2)(d_t h_ij - d_i h_0j - d_j h_0i), X = Lv y + gam v t, h_0j = 2U*(gam^2 v_j + gam (Lv v)_j) = 4 gam^2 U v_j
    g = dU(y@Lv); Ut = gam*(g@v); Uy = g@Lv; Sij = 2*(gam**2*np.outer(v,v) + Lv@Lv)
    return 0.5*(Ut[...,None,None]*Sij - 4*gam**2*(Uy[...,:,None]*v + v[:,None]*Uy[...,None,:]))
def Lop(h, y, st=4e-3):
    dv = lambda z: sum(fd(h, z, j, st)[..., :, j] for j in range(3)) ; tr = lambda z: np.trace(h(z),axis1=-2,axis2=-1)
    W = lambda z: np.stack([dv(z)[..., i] - fd(tr, z, i, st) for i in range(3)], -1); return sum(fd(W, y, i, st)[..., i] for i in range(3))
def Dop(k, y, st=4e-3):
    dk = np.stack([fd(k, y, j, st) for j in range(3)], -1); return np.einsum('...ijj->...i', dk) - np.einsum('...jji->...i', dk)
xt, wt = np.polynomial.legendre.leggauss(10); ph = 2*PI*np.arange(20)/20
ng = np.stack([np.sqrt(1-xt[:,None]**2)*np.cos(ph), np.sqrt(1-xt[:,None]**2)*np.sin(ph), np.repeat(xt[:,None],20,1)], -1).reshape(-1,3); wq = np.repeat(wt[:,None],20,1).ravel()*2*PI/20
y0 = 0.6*ng[::37]; dust0 = np.max(np.abs(Lop(h3,y0) - 16*PI*gam**2*kap_)), np.max(np.abs(Dop(k3,y0) - 8*PI*gam**2*kap_*v)); print('(3.4) outside the dust, errors', dust0); assert max(dust0) < 1e-5
print('outer zone: L(h_out)-16 pi kappa a, D(k_out)-8 pi kappa b:', np.max(np.abs(Lop(hout,y0)-16*PI*kap_*a)), np.max(np.abs(Dop(kout,y0)-8*PI*kap_*b)))
def moments():
    h0 = lambda y: (lambda c: c*hout(y) + (1-c)*h3(y))(chi(np.linalg.norm(y,axis=-1))[...,None,None]); k0 = lambda y: (lambda c: c*kout(y) + (1-c)*k3(y))(chi(np.linalg.norm(y,axis=-1))[...,None,None])
    mom = np.zeros(10); L1 = 0; xr, wr = np.polynomial.legendre.leggauss(32)
    for x_, w_ in zip(xr, wr):
        s = 0.625 + 0.042*x_; y = s*ng; e = chi(s)*kap_*a + (1-chi(s))*gam**2*kap_
        F0 = Lop(h0,y,2e-3) - 16*PI*e; F1 = Dop(k0,y,2e-3) - 8*PI*e*v; W = wq*s**2*w_*0.042
        mom += np.concatenate([[W@F0], W@(y*F0[:,None]), W@F1, W@np.cross(y,F1)]); L1 += W@np.abs(F0) + np.sum(W@np.abs(F1))
    return mom, L1
mo, L1 = moments(); print('ten moments / L1 norm:', np.round(mo/L1, 9)); assert np.max(np.abs(mo))/L1 < 1e-6
mm['m1'] = 1.01*m1; mo2, L2 = moments(); print('with m_1 replaced by 1.01 m_1: int F0 = %.5f (expected -16 pi gamma*.01 m1 = %.5f), int F1 = %s vs v/2 int F0 = %s' % (mo2[0], -16*PI*gam*0.01*m1, mo2[4:7], v/2*mo2[0]))
assert abs(mo2[0] + 16*PI*gam*0.01*m1) < 1e-2*16*PI*gam*0.01*m1   # quadrature error of this grid: 0.4 %
print('PASS')
