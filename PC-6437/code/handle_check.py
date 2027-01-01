#!/usr/bin/env python3
"""Checks for case (c) of Theorem 6 (one end and an elliptic cap; formulas (4.10k), (4.10l) and the smoothing), Section 4.11 of solution.md.
 (Part (3) belongs to an earlier version of the text, in which convex ends were treated separately; it is not needed for the present text.)
 (1) exact (sympy): for w = z(r) + v(r,theta), z = 2 sqrt(a(r-a)), P = grad w:  (1+|P|^2) Lap w - D^2w(P,P) = I_z + I_v,
     I_z = z''(1+v_th^2) + (z'/r)(1+(z'+v_r)^2), I_v = Lap v + D^2v(P^perp,P^perp), v_th = (1/r) dv/dtheta;  and z'' + (z'/r)(1+z'^2) = sqrt(a) (r-a)^{-3/2}/2
 (2) numerical: the wall t = w(x) at an elliptic point with k_1/k_2 = 6 and cubic terms, tube radius from the formula of the lemma: H > 0, w <= u, C^1 at r = r_2, limit at r = a
 (3) numerical: tilted ellipsoid K, hull K + R_+ e: up to the lowest silhouette point its sections are those of K; smoothed radius function r_+: H > 0, d_t r_+ >= 0, r_+ >= r
 (4) numerical: the C^{1,1} smoothing at the entrance for a cap with kappa'/kappa < 2 (so that all scales can be resolved)
 (5) the numbers of the example (cap of height 0.2 of a round ball)
"""
import numpy as np, sympy as sp, sys
ok = True
def report(name, cond):
    global ok
    ok &= bool(cond); print(('PASS ' if cond else 'FAIL ') + name)

# ---------------------------------------------------------------- (1)
r, th_, a = sp.symbols('r theta a', positive=True)
v = sp.Function('v')(r, th_); z = 2*sp.sqrt(a*(r - a)); w = z + v
Pr, Pt = sp.diff(w, r), sp.diff(w, th_)/r
def hess(f):    # Hessian of f in the orthonormal polar frame
    return sp.Matrix([[sp.diff(f, r, 2), sp.diff(sp.diff(f, th_)/r, r)], [sp.diff(sp.diff(f, th_)/r, r), sp.diff(f, th_, 2)/r**2 + sp.diff(f, r)/r]])
P = sp.Matrix([Pr, Pt]); Pp = sp.Matrix([-Pt, Pr]); M = hess(w); Mv = hess(v)
lhs = (1 + Pr**2 + Pt**2)*M.trace() - (P.T*M*P)[0]
Iz = sp.diff(z, r, 2)*(1 + Pt**2) + sp.diff(z, r)/r*(1 + Pr**2); Iv = Mv.trace() + (Pp.T*Mv*Pp)[0]
report('(1) (1+|P|^2) Lap w - D^2w(P,P) = I_z + I_v', sp.simplify(sp.expand(lhs - Iz - Iv)) == 0)
report("(1) z'' + (z'/r)(1+z'^2) = sqrt(a)(r-a)^(-3/2)/2", sp.simplify(sp.diff(z, r, 2) + sp.diff(z, r)/r*(1 + sp.diff(z, r)**2) - sp.sqrt(a)*(r - a)**sp.Rational(-3, 2)/2) == 0)

# ---------------------------------------------------------------- (2)
k1, k2 = 0.5, 3.0                                              # principal curvatures at p_-
def U(X, Y): return 0.5*(k1*X**2 + k2*Y**2) + 0.3*X**3 - 0.4*X*Y**2 + 0.2*Y**3
def dU(X, Y): return (k1*X + 0.9*X**2 - 0.4*Y**2, k2*Y - 0.8*X*Y + 0.6*Y**2, k1 + 1.8*X, -0.8*Y, k2 - 0.8*X + 1.2*Y)
R0 = 0.13                                                      # radius of the disc on which D^2u >= kap and |grad u| < 1
RR, TT = np.meshgrid(np.linspace(0, R0, 200), np.linspace(0, 2*np.pi, 361), indexing='ij'); X, Y = RR*np.cos(TT), RR*np.sin(TT); d1, d2, hxx, hxy, hyy = dU(X, Y)
lo = 0.5*(hxx + hyy) - np.sqrt(0.25*(hxx - hyy)**2 + hxy**2); hi = 0.5*(hxx + hyy) + np.sqrt(0.25*(hxx - hyy)**2 + hxy**2)
kap, kap2, gmax = lo.min(), hi.max(), np.sqrt(d1**2 + d2**2).max()
r2 = R0*np.sqrt(kap/(2*kap2)); aa = kap**2*r2**3/5
beta = np.sqrt(aa/(r2 - aa))/r2; c0 = 2*np.sqrt(aa*(r2 - aa)) - beta*r2**2/2
print(f'    kappa = {kap:.4f}, kappa\' = {kap2:.4f}, max |grad u| = {gmax:.3f}, r_2 = {r2:.4f}, tube radius a = {aa:.3e}, beta/kappa = {beta/kap:.3f}')
report('(2) hypotheses: kappa > 0, |grad u| < 1, beta <= kappa/2', kap > 0 and gmax < 1 and beta <= kap/2)
rad = aa + (r2 - aa)*np.logspace(-14, 0, 1500); RR, TT = np.meshgrid(rad, np.linspace(0, 2*np.pi, 361), indexing='ij'); X, Y = RR*np.cos(TT), RR*np.sin(TT)
ra_ = (r2 - aa)*np.logspace(-14, 0, 1500)[:, None]             # r - a without cancellation
d1, d2, hxx, hxy, hyy = dU(X, Y); zp = np.sqrt(aa/ra_); zpp = -0.5*np.sqrt(aa)*ra_**-1.5
cx, cy = np.cos(TT), np.sin(TT); wx = d1 - beta*X + zp*cx; wy = d2 - beta*Y + zp*cy
wxx = hxx - beta + zpp*cx**2 + zp/RR*cy**2; wyy = hyy - beta + zpp*cy**2 + zp/RR*cx**2; wxy = hxy + (zpp - zp/RR)*cx*cy
H = ((1 + wy**2)*wxx - 2*wx*wy*wxy + (1 + wx**2)*wyy)/(1 + wx**2 + wy**2)**1.5
ww = 2*np.sqrt(aa*ra_) - c0 + U(X, Y) - beta*RR**2/2
uth = -d1*cy + d2*cx
print(f'    min H on the graph a < r < r_2: {H.min():.4f};  at r -> a: 2 a H in [{(2*aa*H[0]).min():.6f}, {(2*aa*H[0]).max():.6f}], 1 - u_theta^2 >= {(1-uth[0]**2).min():.6f}')
report('(2) H > 0 on the wall, w <= u, C^1 at r = r_2', H.min() > 0 and (ww - U(X, Y)).max() < 1e-15 and abs(zp[-1, 0] - beta*r2) < 1e-12 and abs((ww - U(X, Y))[-1]).max() < 1e-15)
lev = np.linspace(kap*R0**2/4, kap*R0**2/2, 9); t3 = np.linspace(0, 2*np.pi, 361)
report('(2) levels kappa R^2/4 < t < kappa R^2/2 of u lie in r_2 < |x| < R', U(r2*np.cos(t3), r2*np.sin(t3)).max() <= lev[0] and U(R0*np.cos(t3), R0*np.sin(t3)).min() >= lev[-1])
th = np.linspace(0, 2*np.pi, 181)

# ---------------------------------------------------------------- (3)
rng = np.random.default_rng(3)
Q = np.linalg.qr(rng.normal(size=(3, 3)))[0]; M = Q @ np.diag([1/1.0**2, 1/1.3**2, 1/0.7**2]) @ Q.T        # K = {y.My <= 1}, e = e_3
M3 = np.linalg.inv(M)                                             # support function h(n) = sqrt(n.M3 n); silhouette for direction e: points with n.e = 0
# height of the silhouette points; lowest of them
nh = np.stack([np.cos(th), np.sin(th), 0*th]); pts = M3 @ nh/np.sqrt((nh*(M3 @ nh)).sum(0)); zmin, zmax = pts[2].min(), pts[2].max(); ztop = np.sqrt(M3[2, 2])
print(f'    silhouette heights {zmin:.3f}..{zmax:.3f}, top {ztop:.3f}')
nT, nZ = 720, 1600
TH = np.arange(nT)*2*np.pi/nT; Z = np.linspace(-0.9*ztop, ztop + 0.3, nZ); dZ = Z[1] - Z[0]
# section of K at height Z: ellipse; radius function about an interior point (projection of the centre line is not constant, use the origin of the section at the zone)
def section_radius(zv, org):
    # points org + r (cos,sin) at height zv: quadratic a r^2 + 2 b r + c0 = 0
    d = np.stack([np.cos(TH), np.sin(TH), 0*TH]); p0 = np.array([org[0], org[1], zv])
    a = (d*(M @ d)).sum(0); b = (d*(M @ p0)[:, None]).sum(0); c0 = p0 @ M @ p0 - 1
    disc = b*b - a*c0
    return np.where(disc >= 0, (-b + np.sqrt(np.maximum(disc, 0)))/a, -np.inf)
zone = zmin - 0.25*(zmin + ztop)                                  # zone level, below the silhouette
co = -np.linalg.solve(M[:2, :2], M[:2, 2])*zone                   # centre of the section at the zone level
i0 = np.searchsorted(Z, zone - 0.1)
sec = np.array([section_radius(zv, co) for zv in Z[i0:]])
hull = np.maximum.accumulate(np.where(np.isfinite(sec), sec, -np.inf), axis=0)   # radius function of K + R_+ e about co (sections from level i0 on)
# compare with the exact sections of the hull (projection of K n {z <= t}): support function test on a few directions
test = True
for zv in np.linspace(zone, ztop, 7):
    ph = np.linspace(0, 2*np.pi, 73)
    # polar radius from the support function: r(theta) = min over normals of (h_t(phi) - <co,n>)/cos(theta-phi); h_t(phi) = max over y in K, y_3 <= zv
    phf = np.linspace(0, 2*np.pi, 7201)[:-1]; n2 = np.stack([np.cos(phf), np.sin(phf)])
    n3 = np.stack([n2[0], n2[1], 0*phf]); yy = M3 @ n3/np.sqrt((n3*(M3 @ n3)).sum(0)); hfree = np.sqrt((n3*(M3 @ n3)).sum(0))
    cs = -np.linalg.solve(M[:2, :2], M[:2, 2])*zv; rem = 1 - (M[2, 2] - M[2, :2] @ np.linalg.solve(M[:2, :2], M[:2, 2]))*zv**2
    hsec = cs @ n2 + np.sqrt(np.maximum(rem, 0)*(n2*np.linalg.solve(M[:2, :2], n2)).sum(0)); ht = np.where(yy[2] <= zv, hfree, hsec) - co @ n2
    j = min(np.searchsorted(Z[i0:], zv), hull.shape[0] - 1)
    for a in ph[:-1]:
        cd = np.cos(a - phf); m = cd > 1e-3; rr = (ht[m]/cd[m]).min(); ra = np.interp(a, np.append(TH, 2*np.pi), np.append(hull[j], hull[j][0]))
        test &= abs(rr - ra) < 5e-3
report('(3) running maximum of the sections = section of K + R_+ e (tolerance 5e-3)', test)
report('(3) up to the lowest silhouette point the hull has the sections of K', np.allclose(hull[:np.searchsorted(Z, zmin) - i0], sec[:np.searchsorted(Z, zmin) - i0]))
# mollify (compact kernel of radius em) and glue below the silhouette
from numpy.fft import rfft2, irfft2
em = 0.03; kz = int(em/dZ); kt = int(em/(2*np.pi/nT))
az = np.arange(-kz, kz + 1)*dZ/em; at = np.arange(-kt, kt + 1)*(2*np.pi/nT)/em; KK = np.zeros((2*kz + 1, 2*kt + 1)); rr2 = az[:, None]**2 + at[None, :]**2
mk = rr2 < 1; KK[mk] = np.exp(-1/(1 - rr2[mk])); KK /= KK.sum()
pad = np.pad(hull, ((kz, kz), (kt, kt)), mode='edge'); pad[:, :kt] = np.pad(hull, ((kz, kz), (0, 0)), mode='edge')[:, -kt:]; pad[:, -kt:] = np.pad(hull, ((kz, kz), (0, 0)), mode='edge')[:, :kt]
sh = (pad.shape[0] + 2*kz, pad.shape[1] + 2*kt); conv = irfft2(rfft2(pad, sh)*rfft2(KK, sh), sh)[2*kz:-2*kz if kz else None, 2*kt:-2*kt if kt else None]
conv = conv[:hull.shape[0], :nT]; Zs = Z[i0:]
diff = np.abs(conv - hull)[kz + 2:-kz - 2]; C1e2 = diff.max()*1.01
za, zb = zone + 0.05, zmin - 0.05; xx_ = np.clip((Zs - za)/(zb - za), 0, 1); chi = np.where(xx_ <= 0, 0, np.where(xx_ >= 1, 1, 1/(1 + np.exp(np.clip(1/np.maximum(xx_, 1e-9) - 1/np.maximum(1 - xx_, 1e-9), -500, 500)))))[:, None]
rp = (1 - chi)*hull + chi*(conv + C1e2)
rp = rp[5:-kz - 5]; Zq = Zs[5:-kz - 5]; hq = hull[5:-kz - 5]
def d_th(f): return (np.roll(f, -1, 1) - np.roll(f, 1, 1))/(4*np.pi/nT)
def d_z(f): return np.gradient(f, dZ, axis=0)
rt, rz = d_th(rp), d_z(rp); rtt = (np.roll(rp, -1, 1) - 2*rp + np.roll(rp, 1, 1))/(2*np.pi/nT)**2; rzz = np.zeros_like(rp); rzz[1:-1] = (rp[2:] - 2*rp[1:-1] + rp[:-2])/dZ**2; rtz = d_z(rt)
# mean curvature of r = r(theta,z) (outer normal), Phi = r - r(theta,z)
W = np.sqrt(1 + rz**2 + (rt/rp)**2)
E, Ff, Gg = rt**2 + rp**2, rt*rz, 1 + rz**2                       # first fundamental form in (theta,z)
L = (rp**2 + 2*rt**2 - rp*rtt)/np.sqrt(rp**2*(1 + rz**2) + rt**2); Mm = (rt*rz - rp*rtz)/np.sqrt(rp**2*(1 + rz**2) + rt**2); Nn = -rp*rzz/np.sqrt(rp**2*(1 + rz**2) + rt**2)
Hh = (E*Nn - 2*Ff*Mm + Gg*L)/(E*Gg - Ff**2)
inner = slice(3, -3)
print(f'    smoothing radius {em}, shift C eps^2 = {C1e2:.2e}: min H = {Hh[inner].min():.3f}, min d_t r = {rz[inner].min():.2e}, min (r_+ - r) = {(rp - hq)[inner].min():.2e}')
report('(3) smoothed hull: H > 0, d_t r_+ >= 0, r_+ >= r', Hh[inner].min() > 0 and rz[inner].min() > -1e-9 and (rp - hq)[inner].min() > -1e-12)

# ---------------------------------------------------------------- (4) smoothing at the entrance
def V0(X, Y): return 0.5*(1.0*X**2 + 1.25*Y**2) + 0.05*X**3 - 0.04*X*Y**2 + 0.03*Y**3        # a cap with less different curvatures, so that all scales can be resolved
def dV(X, Y): return (X + 0.15*X**2 - 0.04*Y**2, 1.25*Y - 0.08*X*Y + 0.09*Y**2, 1 + 0.3*X, -0.08*Y, 1.25 - 0.08*X + 0.18*Y)
R1 = 0.6; RR, TT = np.meshgrid(np.linspace(0, R1, 200), np.linspace(0, 2*np.pi, 361), indexing='ij'); d1, d2, hxx, hxy, hyy = dV(RR*np.cos(TT), RR*np.sin(TT))
rt_ = np.sqrt(0.25*(hxx - hyy)**2 + hxy**2); ka, kb, gm = (0.5*(hxx + hyy) - rt_).min(), (0.5*(hxx + hyy) + rt_).max(), np.sqrt(d1**2 + d2**2).max()
r2 = R1*np.sqrt(ka/(2*kb)); aa = ka**2*r2**3/5; beta = np.sqrt(aa/(r2 - aa))/r2; c0 = 2*np.sqrt(aa*(r2 - aa)) - beta*r2**2/2
nT, dZ, em = 4096, 3e-4, 0.0035; TH = np.arange(nT)*2*np.pi/nT; top = 0.5*ka*R1**2
sg = np.sqrt(np.concatenate([[0], (R1 - aa)*np.logspace(-10, 0, 3000)]))                    # sg = sqrt(|x| - a); the wall is smooth in sg
def wall(th0):
    rr = aa + sg**2; X, Y = rr*np.cos(th0), rr*np.sin(th0)
    return np.where(rr < r2, 2*np.sqrt(aa)*sg - c0 + V0(X, Y) - beta*rr**2/2, V0(X, Y))
t3 = min(wall(t)[0] for t in TH[::16]); Z = np.arange(t3 - 0.02, top - 1e-3, dZ); rad = np.empty((len(Z), nT)); mono = True
for j, t in enumerate(TH):
    wj = wall(t); mono &= (np.diff(wj) > 0).all(); rad[:, j] = np.interp(Z, wj, sg)           # start values for sg; 0, i.e. |x| = a, below the graph
C, S = np.cos(TH), np.sin(TH); on = rad > 0; sj = np.where(on, rad, 1.0)
for _ in range(6):                                                                           # Newton's method for w(r) = t in the variable sg (linear interpolation is too rough for second derivatives)
    rr = aa + sj**2; X, Y = rr*C, rr*S; g = dV(X, Y); inside = rr < r2
    f = np.where(inside, 2*np.sqrt(aa)*sj - c0 - beta*rr**2/2, 0) + V0(X, Y) - Z[:, None]
    df = np.where(inside, 2*np.sqrt(aa) - 2*beta*rr*sj, 0) + 2*sj*(g[0]*C + g[1]*S); sj = np.where(on, np.maximum(sj - f/df, 0), 1.0)
resid = np.abs(f[on]).max(); rad = np.where(on, aa + sj**2, aa)
report('(4) hypotheses for the second cap, w increases along rays, wall solved to 1e-13', ka > 0 and gm < 1 and beta <= ka/2 and mono and resid < 1e-13)
kz, kt = int(em/dZ), int(em/(2*np.pi/nT)); az, at = np.arange(-kz, kz + 1)*dZ/em, np.arange(-kt, kt + 1)*(2*np.pi/nT)/em; rr2 = az[:, None]**2 + at[None, :]**2
KK = np.where(rr2 < 1, np.exp(-1/np.maximum(1 - rr2, 1e-300)), 0); KK /= KK.sum()
pad = np.pad(np.pad(rad, ((kz, kz), (0, 0)), mode='edge'), ((0, 0), (kt, kt)), mode='wrap'); sh = (pad.shape[0] + 2*kz, pad.shape[1] + 2*kt)
conv = irfft2(rfft2(pad, sh)*rfft2(KK, sh), sh)[2*kz:2*kz + len(Z), 2*kt:2*kt + nT]
z2, z1 = 5*ka*R1**2/16, 3*ka*R1**2/8; keep = Z < z1 + 0.1*ka*R1**2                           # chi = 1 below z2, 0 above z1
q = np.clip((Z - z2)/(z1 - z2), 1e-9, 1 - 1e-9); chi = np.where(Z <= z2, 1, np.where(Z >= z1, 0, 1/(1 + np.exp(np.clip(1/(1 - q) - 1/q, -500, 500)))))[:, None]
sft = np.abs(conv - rad)[keep].max()*1.01; rp = ((1 - chi)*rad + chi*(conv + sft))[keep]; r0 = rad[keep]; Zk = Z[keep]
def curv(rp):
    rt = (np.roll(rp, -1, 1) - np.roll(rp, 1, 1))/(4*np.pi/nT); rtt = (np.roll(rp, -1, 1) - 2*rp + np.roll(rp, 1, 1))/(2*np.pi/nT)**2
    rz = np.gradient(rp, dZ, axis=0); rzz = np.zeros_like(rp); rzz[1:-1] = (rp[2:] - 2*rp[1:-1] + rp[:-2])/dZ**2; rtz = np.gradient(rt, dZ, axis=0)
    W = np.sqrt(rp**2*(1 + rz**2) + rt**2); E, Ff, Gg = rt**2 + rp**2, rt*rz, 1 + rz**2
    return ((E*(-rp*rzz) - 2*Ff*(rt*rz - rp*rtz) + Gg*(rp**2 + 2*rt**2 - rp*rtt))/W/(E*Gg - Ff**2), rz)
Hs, rz = curv(rp); H0 = curv(r0)[0]; inn = slice(3, -3); low = Zk < t3 - em - 2*dZ
print(f"    kappa = {ka:.3f}, kappa' = {kb:.3f}, a = {aa:.5f}, r_2 = {r2:.3f}; smoothing radius {em}, shift {sft:.2e}: min H = {Hs[inn].min():.3f} (before smoothing {H0[inn].min():.3f}), min d_t r = {rz[inn].min():.2e}")
report('(4) smoothed entrance: H > 0, d_t r >= 0, r~ >= r, r~ = r above z1, round cylinder of radius a_+ > a below', Hs[inn].min() > 0 and rz[inn].min() > -1e-9 and (rp - r0).min() > -1e-12
       and np.abs((rp - r0)[Zk >= z1]).max() == 0 and np.ptp(rp[low]) < 1e-12 and rp[low].min() > aa)

# ---------------------------------------------------------------- (5) the example: cap of height 0.2 of the unit ball
R2, kk = sp.Rational(2, 5), sp.Rational(3, 5)**sp.Rational(-3, 2); am = (sp.sqrt(R2/(2*kk)))**3/5
x_ = sp.symbols('x', positive=True); u_ = 1 - sp.sqrt(1 - x_**2)
rad_, tan_ = sp.diff(u_, x_, 2), sp.diff(u_, x_)/x_                                         # principal values of D^2u: (1-x^2)^(-3/2) and (1-x^2)^(-1/2)
print(f'    a_- = {float(am):.7f}, 1/a_- = {float(1/am):.2f}')
report('(5) round cap: kappa = 1, kappa\' = 0.6^(-3/2), |grad u| < 1, height kappa R^2/2 = 0.2, 1/177 < a_- = 0.00566...', sp.simplify(rad_ - (1 - x_**2)**sp.Rational(-3, 2)) == 0
       and sp.simplify(tan_ - (1 - x_**2)**sp.Rational(-1, 2)) == 0 and float(sp.diff(u_, x_).subs(x_, sp.sqrt(R2))) < 1 and R2/2 == sp.Rational(1, 5) and 1/177 < float(am) < 0.00567 and float(am) > 0.00566)
print('ALL PASS' if ok else 'SOME CHECKS FAILED'); sys.exit(0 if ok else 1)
