"""c3: exact outward minimizers.
 A. S = unit sphere in flat space, collar metric dd^2+(1+d)^2 sigma.  E_0 n collar = region below u, u = 0 on the cap theta <= t0 (contact set of positive area if t0 > 0),
    u = catenoid leaving the sphere tangentially at theta = t0 (c = sin(t0)^2), respectively the tangent plane if t0 = 0.  The dilations of T foliate the outside with H >= 0,
    so |T| cannot be decreased by enlarging E_0 (calibration).  This is the situation "q in T n S" of Prop. 4.6 (locally).
    Test (4.14)-(4.18) for many Lipschitz phi without symmetry, also phi with graph(phi) = T on an open set.
 B. one pass of part (b): b_j, choice of tau, |T n V|, excess, int Per, |U_sigma|, b_{j+1}, each compared with the explicit bound of the text (Lam = 3).
 C. two sheets: E_0 = {d <= 0} u {d >= b} in flat space, tested in D_s with s <= 0.8 b (there E_0 is outward minimizing).
"""
import numpy as np, sys
ok = True; rng = np.random.default_rng(5)
def rep(name, c):
    global ok; ok &= bool(c); print(('ok   ' if c else 'FAIL ')+name)
def ufun(t0, tmax=0.75):
    """u(theta) and u'(theta) on [0,tmax] (table)"""
    if t0 == 0: th = np.linspace(0, tmax, 20001); return th, 1/np.cos(th)-1
    c = np.sin(t0)**2; r = np.sin(t0)+np.linspace(0, 1, 200001)**2*2.0; z = np.cos(t0)-c*(np.arccosh(r/c)-np.arccosh(np.sin(t0)/c))
    th = np.arctan2(r, z); d = np.hypot(r, z)-1; T = np.concatenate([[0, t0*(1-1e-12)], th[1:]]); D = np.concatenate([[0, 0], d[1:]]); m = T <= tmax*1.05; return T[m], D[m]
def geom(X, Y):
    th = np.hypot(X, Y); sn = np.where(th > 1e-9, np.sin(th)/np.maximum(th, 1e-9), 1.); return th, sn
def grad2(F, X, Y, sn, d, e):                                            # |dF|^2 in gamma_d = (1+d)^2 (dr^2 + sin^2 r dphi^2), F on the grid
    Fx, Fy = np.gradient(F, e, e); th = np.maximum(np.hypot(X, Y), 1e-12); fr = (Fx*X+Fy*Y)/th; ft = (-Fx*Y+Fy*X)/th
    return (fr**2+(ft/sn)**2)/(1+d)**2
n = 801; worst = 9.; Lam = 3.
for t0 in (0.0, 0.1, 0.3):
    tt, dd = ufun(t0)
    for trial in range(14):
        s = rng.uniform(0.15, 0.5); g = np.linspace(-s, s, n); e = g[1]-g[0]; X, Y = np.meshgrid(g, g, indexing='ij'); th, sn = geom(X, Y)
        x0, y0 = (0, 0) if trial % 2 == 0 else tuple(rng.uniform(-.1, .1, 2)); u = np.interp(np.hypot(X-0, Y-0), tt, dd)
        ph = np.zeros_like(X)
        for _ in range(4):
            k1, k2, a = rng.uniform(2, 14, 2)/s*.5, rng.uniform(0, 6.3, 2), rng.uniform(0, 1); ph += a*np.sin(k1[0]*X+k2[0])*np.cos(k1[1]*Y+k2[1])
        amp = rng.uniform(0.02, 0.6)*s; cut = np.clip((0.97*s-np.hypot(X-x0*s, Y-y0*s))/(0.4*s), 0, 1)*(np.hypot(X, Y) < 0.985*s)
        cut = np.minimum(cut, np.clip((0.985*s-np.hypot(X, Y))/(0.1*s), 0, 1))
        P = np.maximum(0, amp*(0.5+0.35*ph))*cut
        if trial % 3 == 2: P = np.where(P > u, np.maximum(u, P-0.35*amp), P)      # graph(phi) = T on the open set {u < P < u+0.35 amp}
        V = (P > u+1e-13) & (P > 0); da = e*e; J = lambda d: (1+d)**2*sn
        gu, gp = grad2(u, X, Y, sn, u, e), grad2(P, X, Y, sn, P, e)
        TV = np.sum((J(u)*np.sqrt(1+gu))[V])*da; GR = np.sum((J(P)*np.sqrt(1+gp))[V])*da
        nd = np.sum(J(u)[V])*da; flat = np.sum(J(P)[V])*da; volH = np.sum((sn*((1+P)**2-(1+u)**2))[V])*da; vol = np.sum((sn*((1+P)**3-(1+u)**3)/3)[V])*da
        Exc = TV-nd; gT = np.sum((J(u)*np.sqrt(gu))[V])*da
        if TV == 0: continue
        c1 = TV <= GR*(1+3e-3); c2 = abs(nd-(flat-volH)) < 1e-9; c3 = Exc <= .5*np.sum((J(P)*gp)[V])*da+Lam*vol+3e-3*TV; c4 = gT <= np.sqrt(2*TV*Exc)*(1+1e-6)
        worst = min(worst, GR/TV); ok &= bool(c1 and c2 and c3 and c4)
        if not (c1 and c2 and c3 and c4): print('FAIL', t0, trial, TV, GR, c1, c2, c3, c4)
print(f'A: 42 random phi (14 with graph(phi) = T on an open set), min of (area of graph over U^phi)/|T n V| = {worst:.4f} (should be >= 1 up to discretisation)'); rep('A: (4.14), (4.15), (4.16), (4.17)', ok)
# ---- B
M = 2*Lam
for t0 in (0.0, 0.02, 0.05):
    tt, dd = ufun(t0); rho = 1/(2*Lam); k = Lam*rho**2; n = 1201; g = np.linspace(-rho, rho, n); e = g[1]-g[0]; X, Y = np.meshgrid(g, g, indexing='ij'); r, sn = geom(X, Y); u = np.interp(r, tt, dd); da = e*e
    good = True; line = []
    for j in range(5):
        kj, kn = k*(.5+2.**(-j-1)), k*(.5+2.**(-j-2)); rj, rn = rho*(.5+2.**(-j-1)), rho*(.5+2.**(-j-2))
        bj = np.sum(np.maximum(kj-u, 0)[r < rj])*da; bn = np.sum(np.maximum(kn-u, 0)[r < rn])*da
        z = np.clip((r-rn)/(0.9*(rj-rn)), 0, 1); taus = np.linspace(kn, kj, 41)[1:-1]
        Um = [np.sum((r < rj) & (tau-k*z > 0) & (tau-k*z > u))*da for tau in taus]; tau = taus[int(np.argmin(Um))]; Uph = min(Um)
        P = np.maximum(tau-k*z, 0)*(r < rj); V = (P > u) & (r < rj); J = lambda d: (1+d)**2*sn; gu = grad2(u, X, Y, sn, u, e)
        TV = np.sum((J(u)*np.sqrt(1+gu))[V])*da; Exc = np.sum((J(u)*(np.sqrt(1+gu)-1))[V])*da
        sig = np.linspace(0, kn, 200)[1:]; rad = np.interp(sig, np.maximum.accumulate(np.interp(np.linspace(0, .7, 5000), tt, dd))+np.linspace(0, 1e-12, 5000), np.linspace(0, .7, 5000)); Per = np.where(rad < rn, 2*np.pi*rad, 0)
        intPer = np.mean(Per)*kn; Us = np.pi*np.minimum(rad, rn)**2
        ch = [Uph <= 2**(j+2)*bj/k*(1+1e-2), TV <= M*(1+32*M)*4*8**j*bj/k, Exc <= (M*64*M/2*4+M)*8**j*k/rho**2*bj, intPer <= np.sqrt(M)*np.sqrt(2*TV*Exc)*(1+2e-2), Us.max() <= M*TV*(1+2e-2), abs(np.mean(Us)*kn-bn) < .02*bn]
        good &= all(ch); line.append(bj/(k*rho**2))
    rep(f'B: t0 = {t0}: |U^phi|, |T n V|, excess, int Per, |U_sigma| within the bounds for j = 0..4;  beta_j = '+', '.join(f'{v:.3f}' for v in line)+'  (stays of order 1: contact)', good)
# ---- C
bgap = 0.2; w = 9.; cnt = 0
for trial in range(60):
    s = rng.uniform(.2, .8)*bgap; n = 801; g = np.linspace(-s, s, n); e = g[1]-g[0]; X, Y = np.meshgrid(g, g, indexing='ij'); r = np.hypot(X, Y)
    H0 = rng.uniform(.3, 3)*bgap; P = H0*np.clip((s*rng.uniform(.9, .99)-r)/(s*rng.uniform(.02, .9)), 0, 1)*(1+.3*np.sin(rng.uniform(3, 20)*X/s+1)*np.sin(rng.uniform(3, 20)*Y/s))
    if trial % 3 == 0: P = np.where((P > bgap) & (P < 1.5*bgap), bgap, np.where(P >= 1.5*bgap, P-.5*bgap, P))    # graph = upper sheet on an open set
    Px, Py = np.gradient(P, e, e); U = (P > 0) & (P < bgap-1e-12); TV = (np.sum(P > 0)+np.sum(P > bgap+1e-12))*e*e; GR = np.sum(np.sqrt(1+Px**2+Py**2)[U])*e*e
    if TV > 0: w = min(w, GR/TV); cnt += 1
rep(f'C: two sheets with gap b, s <= 0.8 b: {cnt} random phi, min (4.14) ratio = {w:.4f} >= 1', w >= 1-5e-3)
print('ALL OK' if ok else 'SOME FAIL'); sys.exit(0 if ok else 1)
