"""d2: parts (a), (b) of the proof of Prop. 4.6 on a true minimizer that touches S, in a collar that satisfies the new (4.13) but VIOLATES the dropped bound gamma_d <= Lam gamma_0.

Collar: g = dd^2 + a(d)^2 dx^2 + b(d)^2 dy^2, a^2 = Lam^t(d) exp(2 Lam d), b^2 = Lam^(-t(d)), t = smooth step from 0 to 1 on [0,d1].  So gamma_0 = I, J = a b = exp(Lam d), H_d = Lam exactly,
b^2 >= 1/Lam (sharp for d >= d1), a^2 = Lam exp(2 Lam d) > Lam for d >= d1.
T: the minimal surface d = u(x) that touches S = {d=0} along x = 0: conserved quantity b a^2/sqrt(u'^2+a^2) = 1, i.e. x(u) = int_0^u dd/(a sqrt(J^2-1)).
    area density of T over the (x,y)-plane: J(u)^2;  <n,d_d> = 1/J(u);  |grad^T d| = sqrt(1-1/J^2).
    T is calibrated: the surfaces with lowest height c, x_c(u) = int_c^u dd/(a sqrt(J^2/J_c^2-1)), foliate the region above T, because x_c(u) decreases in c when a is nondecreasing (checked below).
Tests: (4.14), (4.15), (4.16), (4.17), (4.18) for random Lipschitz phi(x,y) with phi <= 1/(4 Lam), without symmetry; then the quantities of part (b) for j = 0..4 with the constants C recomputed in d1."""
import numpy as np, sys
ok = True
def rep(name, good, extra=''):
    global ok; ok &= bool(good); print(('ok   ' if good else 'FAIL ')+name+('   '+extra if extra else ''))
rng = np.random.default_rng(3); GX, GW = np.polynomial.legendre.leggauss(8)
def step(z): z = np.clip(z, 0, 1); return z**3*(10-15*z+6*z*z)
for Lam, d1 in ((3., 2e-3), (3., 2e-2), (10., 5e-4)):
    a = lambda d: np.exp(.5*np.log(Lam)*step(d/d1)+Lam*d); b = lambda d: np.exp(-.5*np.log(Lam)*step(d/d1)); J = lambda d: np.exp(Lam*d)
    dmax = 1/(4*Lam)
    # x(u) with d = v^2 (removes the square root singularity)
    v = np.linspace(0, np.sqrt(1.3*dmax), 400001); vm = (v[1:]+v[:-1])/2; f = 2*vm/(a(vm**2)*np.sqrt(np.expm1(2*Lam*vm**2))); X = np.concatenate([[0], np.cumsum(f*np.diff(v))]); u = lambda x: np.interp(np.abs(x), X, v)**2
    # foliation: x_c(u) decreasing in c
    def xc(c, U):
        w = np.linspace(0, np.sqrt(U-c), 20001); wm = (w[1:]+w[:-1])/2; dd = c+wm**2; return np.sum(2*wm/(a(dd)*np.sqrt(np.expm1(2*Lam*wm**2)))*np.diff(w))
    fol = all(np.all(np.diff([xc(c, U) for c in np.linspace(0, .97*U, 40)]) < 0) for U in np.linspace(.05, 1, 8)*dmax)
    dd = np.linspace(0, dmax, 2001); viol = (a(dd)**2).max()/Lam; low = min((b(dd)**2).min(), (a(dd)**2).min())*Lam
    rep(f'Lam = {Lam:g}, d1 = {d1:g}: collar satisfies gamma_d >= gamma_0/Lam (min quotient {low:.4f}), H_d = Lam, and violates gamma_d <= Lam gamma_0 by the factor {viol:.4f}; foliation x_c(u) decreasing in c', low >= 1-1e-12 and viol > 1.5 and fol)
    n = 900; good = [True]*5; mr = 9.; cnt = 0
    for trial in range(40):
        s = rng.uniform(.6, 1)*min(.5, 2.2*X[np.searchsorted(v, np.sqrt(dmax))]); g1 = (np.arange(n)+.5)/n*2*s-s; XX, YY = np.meshgrid(g1, g1, indexing='ij'); h = 2*s/n; U0 = u(g1)[:, None]*np.ones((1, n))
        rr = np.hypot(XX, YY)/s; amp = rng.uniform(.1, 1); base = 1+sum(rng.normal()*.35*np.sin(rng.uniform(1, 9)*(np.cos(t0)*XX+np.sin(t0)*YY)/s+rng.uniform(0, 6)) for t0 in rng.uniform(0, 6.3, 4))
        ph = np.clip((.98-rr)/rng.uniform(.2, .9), 0, 1)*np.clip(base, 0, None); ph = np.minimum(ph/max(ph.max(), 1e-9)*amp*dmax*rng.choice([1, .3, .1]), dmax)
        if trial % 4 == 0: ph = np.where(ph > U0, np.maximum(U0, ph-.3*ph.max()), ph)                          # phi = u on an open set
        px = np.zeros_like(ph); py = np.zeros_like(ph); px[1:-1] = (ph[2:]-ph[:-2])/(2*h); py[:, 1:-1] = (ph[:, 2:]-ph[:, :-2])/(2*h); V = ph > U0+1e-13
        if V.sum() < 200: continue
        cnt += 1; I = lambda F: float(np.sum(F[V]))*h*h
        TV = I(J(U0)**2); GR = I(J(ph)*np.sqrt(1+px**2/a(ph)**2+py**2/b(ph)**2)); fl = I(J(ph)); nd = I(J(U0)); vH = I(J(ph)-J(U0)); vol = I((J(ph)-J(U0))/Lam); E = TV-nd; leb = I(ph-U0); area = I(np.ones_like(ph)); sup2 = float((px**2+py**2)[V].max())
        good[0] &= TV <= GR*(1+2e-3); mr = min(mr, GR/TV)                                                       # (4.14)
        good[1] &= abs(nd-(fl-vH)) < 1e-10 and J(ph).max() <= 1.1*np.exp(.25)+1e-12 and abs(vol*Lam-vH) < 1e-10  # (4.15), J
        good[2] &= E <= (2*Lam)**2/2*sup2*area+2*Lam**2*leb                                                       # (4.16) with C = 2 Lam^2 in both terms
        good[3] &= I(J(U0)*np.sqrt(J(U0)**2-1)) <= np.sqrt(2*TV*E)*(1+1e-12)                                     # (4.17)
        good[4] &= area <= 2*Lam*TV                                                                               # (4.18)
    for g, nm in zip(good, ('(4.14)', '(4.15), J <= 1.1 e^(1/4) on V', '(4.16) with C = 2 Lam^2', '(4.17)', '(4.18)')): rep(f'   {cnt} functions phi: {nm}', g, f'smallest quotient right/left {mr:.4f}' if nm == '(4.14)' else '')
    # part (b), j = 0..4
    M = 2*Lam; ca = 4*M*(1+32*M); ce = 128*M**2+M; rho = 1/(2*Lam); k = Lam*rho**2; res = []; gb = True
    def bj(rj, kj):                                                                                              # |U n (D_rj x [0,kj))| = int over the disc of (kj-u)^+
        x = np.linspace(-rj, rj, 200001); return float(np.sum(2*np.sqrt(np.maximum(rj**2-x**2, 0))*np.maximum(kj-u(x), 0))*(x[1]-x[0]))
    for j in range(5):
        kj, k1, rj, r1 = k*(.5+2.**(-j-1)), k*(.5+2.**(-j-2)), rho*(.5+2.**(-j-1)), rho*(.5+2.**(-j-2)); B = bj(rj, kj); m = 700; g1 = (np.arange(m)+.5)/m*2*rj-rj; XX, YY = np.meshgrid(g1, g1, indexing='ij'); R = np.hypot(XX, YY); U0 = u(g1)[:, None]*np.ones((1, m)); h2 = (2*rj/m)**2
        zeta = np.clip((R-r1)/(rho*2.**(-j-3)), 0, 1); zr = np.where((R > r1) & (R < r1+rho*2.**(-j-3)), 2.**(j+3)/rho, 0); best = None; tot = 0; taus = k1+(np.arange(60)+.5)/60*(kj-k1)
        for tau in taus:
            ph = np.maximum(tau-k*zeta, 0)*(R < rj); A = float(np.sum((ph > 0) & (ph > U0)))*h2; tot += A*(kj-k1)/60
            if best is None or A < best[0]: best = (A, tau, ph)
        A, tau, ph = best; V = (ph > U0); TV = float(np.sum(J(U0)[V]**2))*h2; E = float(np.sum((J(U0)**2-J(U0))[V]))*h2; GR = float(np.sum((J(ph)*np.sqrt(1+(k*zr*(ph > 0))**2*((XX/R/a(ph))**2+(YY/R/b(ph))**2)))[V]))*h2
        sg = np.linspace(0, k1, 4001)[1:]; xs = np.minimum(np.interp(np.sqrt(sg), v, X), r1); us = 2*(xs*np.sqrt(np.maximum(r1**2-xs**2, 0))+r1**2*np.arcsin(xs/r1)); per = np.where(xs < r1, 4*np.sqrt(np.maximum(r1**2-xs**2, 0)), 0); IP = float(np.sum(per))*k1/4000
        gb &= tot <= B*(1+1e-2) and A <= 2.**(j+2)*B/k*(1+1e-2) and TV <= GR*(1+5e-3) and TV <= ca*8.**j*B/k and E <= ce*8.**j*k/rho**2*B and IP <= np.sqrt(M)*np.sqrt(2*ca*ce)*8.**j*B/rho and us.max() <= M*ca*8.**j*B/k and A <= 2*Lam*TV and ph.max() <= dmax*(1+1e-12)
        res.append(B/(k*rho**2))
    rep(f'   part (b), j = 0..4, rho = 1/(2 Lam): Fubini, choice of tau, |T n V|, excess, int Per (euclidean lengths), |U_sigma|, phi <= 1/(4 Lam)', gb, 'beta_j = '+', '.join(f'{q:.3f}' for q in res)+'  (order 1: contact)')
print('ALL OK' if ok else 'SOME FAIL'); sys.exit(0 if ok else 1)
