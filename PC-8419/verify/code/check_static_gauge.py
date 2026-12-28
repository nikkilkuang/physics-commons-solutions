#!/usr/bin/env python3
"""Section B.4: the static observers of Schwarzschild-AdS define a gauge of the reduced system
(arXiv:2507.20661, (4.42)) that covers all times, with an arbitrary origin h(q) of the parameter.

g_M = -f dt^2 + dr^2/f + r^2 sigma,  phi(r) = (-1 + 4M/r + M^2/r^4)/2,
T = T(phi,tau) solves T' = 1 - phi T^2/2, T(0)=0;  y^0 = T(phi(r), t-h(r,theta)).
Claim: with Theta = f^{-1/2} T',  e_0 = (1/T') d_t, static frame e_i, and the Weyl connection given by
beta = -d(log f)/2 + (T''/T') dt, all conditions of the conformal Gauss gauge and (4.42e-m) hold.

All derivatives are nested central differences with step 1e-16 in 80-digit arithmetic
(truncation error ~1e-30), so residuals must be ~1e-28 or smaller.
Part 1: gauge conditions, transport equations (4.42e-m), Bianchi equation (CVE.1), (4.33) in general form.
Part 2: change of the origin h: the new unknowns are the stated ALGEBRAIC functions of the old ones.
Part 3: a Moebius change m of the parameter solves the conformal geodesic equations (computer algebra).
Part 4: f(q)/f(q_c) and its derivatives in r_* are bounded uniformly down to the horizon.
Part 5: slices that cross the future horizon, h = V(r,theta) - r_*: formula (B.11); size of the boost between the
        slice and the static frame; f >= c exp(-2 kappa sigma) on {h <= sigma}; with a negative control.
"""
import itertools, sys
import mpmath as mp
import sympy as sp

mp.mp.dps = 80
STEP = mp.mpf(10)**(-16)
eta = [-1, 1, 1, 1]
TOL = mp.mpf(10)**(-24)
ok = True

def report(name, val, tol=TOL):
    global ok
    good = abs(val) < tol
    ok = ok and good
    print(f"  {name:68s} {mp.nstr(abs(val), 3):>10s}  {'ok' if good else 'FAIL'}")

class Gauge:
    """All fields of the static gauge with origin h, as functions of x=(t,r,theta,varphi)."""
    def __init__(self, M, h, shift=0):
        self.M, self.h, self.shift = mp.mpf(M), h, mp.mpf(shift)      # shift != 0: negative control
        self.cache = {}
    def f(self, r): return 1 - 2*self.M/r + r*r
    def phi(self, r): return (-1 + 4*self.M/r + self.M**2/r**4)/2 + self.shift
    def T(self, x):
        w = mp.sqrt(mp.mpc(-self.phi(x[1])/2))
        return mp.re(mp.tan(w*(x[0]-self.h(x[1], x[2])))/w)
    def T1(self, x):                      # dT/dt
        return 1 - self.phi(x[1])*self.T(x)**2/2
    def T2(self, x):                      # d^2T/dt^2
        return -self.phi(x[1])*self.T(x)*self.T1(x)
    def Theta(self, x): return self.T1(x)/mp.sqrt(self.f(x[1]))
    def y(self, x): return [self.T(x), x[2], x[3], 1/x[1]]      # y^3 = z = 1/r
    def metric(self, x):
        Th2 = self.Theta(x)**2; r = x[1]; f = self.f(r)
        return [-Th2*f, Th2/f, Th2*r*r, Th2*(r*mp.sin(x[2]))**2]
    def frame(self, x):                   # e_a^mu ; e_3 points towards scri
        Th = self.Theta(x); r = x[1]
        return [[1/self.T1(x), 0, 0, 0], [0, 0, 1/(Th*r), 0],
                [0, 0, 0, 1/(Th*r*mp.sin(x[2]))], [0, mp.sqrt(self.f(r))/Th, 0, 0]]
    def beta(self, x):                    # covector (w.r.t. the Levi-Civita connection of g_M)
        r = x[1]
        return [self.T2(x)/self.T1(x), -(2*self.M/r**2 + 2*r)/(2*self.f(r)), 0, 0]
    def kappa(self, x):                   # w.r.t. Theta^2 g_M
        b = self.beta(x)
        return [b[m] - d(lambda y: mp.log(self.Theta(y)), x, m) for m in range(4)]
    def christ(self, x):                  # Gamma^c_{ab} of the Weyl connection, coordinate components
        key = ('G', tuple(x))
        if key in self.cache: return self.cache[key]
        g = self.metric(x)
        dg = [[d(lambda y, m=m: self.metric(y)[m], x, n) for n in range(4)] for m in range(4)]
        k = self.kappa(x)
        G = [[[mp.mpf(0)]*4 for _ in range(4)] for _ in range(4)]
        for c in range(4):
            for a in range(4):
                for b in range(4):
                    s = mp.mpf(0)
                    if c == b: s += dg[c][a]
                    if c == a: s += dg[c][b]
                    if a == b: s -= dg[a][c]
                    s = s/(2*g[c])
                    if a == c: s += k[b]
                    if b == c: s += k[a]
                    if a == b: s -= g[a]*k[c]/g[c]
                    G[c][a][b] = s
        self.cache[key] = G
        return G
    def riem(self, x):                    # R^a_{bcd} of the Weyl connection
        key = ('R', tuple(x))
        if key in self.cache: return self.cache[key]
        G = self.christ(x)
        dG = [dall(lambda y: flat(self.christ(y)), x, n) for n in range(4)]
        ix = lambda c, a, b: 16*c + 4*a + b
        R = [[[[dG[c][ix(a, dd, b)] - dG[dd][ix(a, c, b)]
                + sum(G[a][c][e]*G[e][dd][b] - G[a][dd][e]*G[e][c][b] for e in range(4))
                for dd in range(4)] for c in range(4)] for b in range(4)] for a in range(4)]
        self.cache[key] = R
        return R
    def schouten(self, x):
        """L_{mn} from the contraction of R^a_{bcd} = W + 2 S_{b[c}^{ae} L_{d]e} (N=4):
        R_{bd} := R^a_{bad} = 3 L_{db} - L_{bd} + g_{bd} tr L  (verified by selftest_schouten)."""
        R = self.riem(x); g = self.metric(x)
        Ric = [[sum(R[a][b][a][dd] for a in range(4)) for dd in range(4)] for b in range(4)]
        tr = sum(Ric[a][a]/g[a] for a in range(4))/6
        L = [[mp.mpf(0)]*4 for _ in range(4)]
        for a in range(4):
            for b in range(4):
                # A_{bd} = Ric_{bd} - g_{bd} tr = 3 L_{db} - L_{bd}
                A1 = Ric[b][a] - (g[a]*tr if a == b else 0)      # 3 L_{ab} - L_{ba}
                A2 = Ric[a][b] - (g[a]*tr if a == b else 0)      # 3 L_{ba} - L_{ab}
                L[a][b] = (3*A1 + A2)/8
        return L

def flat(G): return [G[c][a][b] for c in range(4) for a in range(4) for b in range(4)]

def d(F, x, n):
    if n == 3: return mp.mpf(0)           # axisymmetry
    xp = list(x); xm = list(x); xp[n] += STEP; xm[n] -= STEP
    return (F(xp) - F(xm))/(2*STEP)

def dall(F, x, n):
    if n == 3: return [mp.mpf(0)]*len(F(x))
    xp = list(x); xm = list(x); xp[n] += STEP; xm[n] -= STEP
    A, B = F(xp), F(xm)
    return [(u-v)/(2*STEP) for u, v in zip(A, B)]

def S(b, c, a, e, g):
    return (1 if (b == a and c == e) else 0) + (1 if (c == a and b == e) else 0) - ((g[b]/g[a]) if (b == c and a == e) else 0)

def fields(G, x):
    """frame components of all unknowns at x"""
    e = G.frame(x); g = G.metric(x)
    co = [[g[m]*e[a][m]*eta[a] for m in range(4)] for a in range(4)]      # dual coframe
    Ch = G.christ(x)
    def nab(a, b):                        # nabla_{e_a} e_b, coordinate components
        de = [sum(e[a][n]*d(lambda y: G.frame(y)[b][m], x, n) for n in range(4)) for m in range(4)]
        return [de[m] + sum(Ch[m][n][k]*e[a][n]*e[b][k] for n in range(4) for k in range(4)) for m in range(4)]
    Gam = [[None]*4 for _ in range(4)]
    for a in range(4):
        for b in range(4):
            v = nab(a, b)
            Gam[a][b] = [sum(co[c][m]*v[m] for m in range(4)) for c in range(4)]   # Gam[a][b][c] = Gamma_a^c_b
    L = G.schouten(x)
    Lf = [[sum(e[a][m]*e[b][n]*L[m][n] for m in range(4) for n in range(4)) for b in range(4)] for a in range(4)]
    k = G.kappa(x); kf = [sum(e[a][m]*k[m] for m in range(4)) for a in range(4)]
    Th = G.Theta(x); be = G.beta(x)
    ze = [Th*sum(e[a][m]*be[m] for m in range(4)) for a in range(4)]
    s = (sum(eta[a]*ze[a]**2 for a in range(4)) - 1)/(2*Th)
    R = G.riem(x)
    # rescaled Weyl candidate V = Theta^{-1} (R - 2 S L)
    V = [[[[mp.mpf(0)]*4 for _ in range(4)] for _ in range(4)] for _ in range(4)]
    for a, b, c, dd in itertools.product(range(4), repeat=4):
        W = R[a][b][c][dd] - sum(S(b, c, a, q, g)*L[dd][q] - S(b, dd, a, q, g)*L[c][q] for q in range(4))
        V[a][b][c][dd] = W/Th
    Vf = [[[[sum(co[a][m]*e[b][n]*e[c][p]*e[dd][q]*V[m][n][p][q]
                 for m in range(4) if co[a][m] != 0 for n in range(4) if e[b][n] != 0
                 for p in range(4) if e[c][p] != 0 for q in range(4) if e[dd][q] != 0)
              for dd in range(4)] for c in range(4)] for b in range(4)] for a in range(4)]
    E = [[Vf[0][i][0][j] for j in range(4)] for i in range(4)]
    def eps(i, j, k): return int(sp.LeviCivita(i, j, k))
    H = [[sum(eps(j, k, l)*Vf[0][i][k][l] for k in range(1, 4) for l in range(1, 4))/2 for j in range(4)] for i in range(4)]
    ey = [[sum(e[a][n]*d(lambda y: G.y(y)[m], x, n) for n in range(4)) for m in range(4)] for a in range(4)]
    ey[2][2] = e[2][3]                    # d(varphi)/d(varphi) = 1
    return dict(e=e, Gam=Gam, L=Lf, kap=kf, Th=Th, ze=ze, s=s, E=E, H=H, V=Vf, ey=ey)

def selftest_schouten():
    """trace formula used in schouten(): contract 2 S_{b[c}^{ae} L_{d]e} symbolically"""
    L = sp.Matrix(4, 4, lambda i, j: sp.Symbol(f'l{i}{j}'))
    g = [-1, 1, 1, 1]
    tr = sum(L[a, a]*g[a] for a in range(4))
    for b in range(4):
        for dd in range(4):
            v = sum(S(b, a, a, q, g)*L[dd, q] - S(b, dd, a, q, g)*L[a, q] for a in range(4) for q in range(4))
            w = 3*L[dd, b] - L[b, dd] + (g[b]*tr if b == dd else 0)
            if sp.expand(v - w) != 0: return False
    return True

def part1(M, x, h, label):
    print(f"Part 1: M={M}, x=(t,r,theta)=({mp.nstr(x[0],4)},{mp.nstr(x[1],4)},{mp.nstr(x[2],4)}), {label}")
    G = Gauge(M, h); u = fields(G, x)
    r3 = range(1, 4); r4 = range(4)
    report("Gamma_0^c_b = 0 (frame parallel, curves are conformal geodesics)", max(abs(u['Gam'][0][b][c]) for b in r4 for c in r4))
    report("L_{0a} = 0", max(abs(u['L'][0][a]) for a in r4))
    report("kappa_0 = 0", u['kap'][0])
    def D0(F):                            # derivative along e_0
        xp = list(x); xm = list(x); xp[0] += STEP; xm[0] -= STEP
        A, B = fields(G, xp), fields(G, xm)
        return A, B
    A, B = D0(None); c0 = u['e'][0][0]/(2*STEP)
    dt = lambda get: (get(A) - get(B))*c0
    Ga = lambda i, j, k: u['Gam'][i][k][j]        # Gamma_i^j_k
    def eps(i, j, k): return int(sp.LeviCivita(i, j, k))
    Th, L, E, H, ze, kap = u['Th'], u['L'], u['E'], u['H'], u['ze'], u['kap']
    de = lambda i, j: 1 if i == j else 0
    report("(4.42e)", max(abs(dt(lambda w: w['Gam'][i][j][k]) + sum(Ga(i, l, 0)*Ga(l, k, j) for l in r3)
           - Th*sum(eps(j, k, l)*H[l][i] for l in r3) - de(j, k)*L[i][0]) for i in r3 for j in r3 for k in r3))
    report("(4.42f)", max(abs(dt(lambda w: w['Gam'][i][0][j]) + sum(Ga(i, l, 0)*Ga(l, j, 0) for l in r3) - Th*E[i][j] - L[i][j]) for i in r3 for j in r3))
    report("(4.42g)", max(abs(dt(lambda w: w['Gam'][i][j][0]) + sum(Ga(i, l, 0)*Ga(l, 0, j) for l in r3) - Th*E[i][j] - L[i][j]) for i in r3 for j in r3))
    report("(4.42h)", max(abs(dt(lambda w: w['Gam'][i][0][0]) + sum(Ga(i, j, 0)*Ga(j, 0, 0) for j in r3) - L[i][0]) for i in r3))
    report("(4.42i)", max(abs(dt(lambda w: w['kap'][i]) + sum(Ga(i, j, 0)*kap[j] for j in r3) - L[i][0]) for i in r3))
    report("(4.42j)", max(abs(dt(lambda w: w['L'][i][j]) + sum(Ga(i, k, 0)*L[k][j] for k in r3)
           - sum(eps(j, k, l)*ze[k]*H[l][i] for k in r3 for l in r3) - ze[0]*E[i][j]) for i in r3 for j in r3))
    report("(4.42k)", max(abs(dt(lambda w: w['L'][i][0]) + sum(Ga(i, k, 0)*L[k][0] for k in r3) - sum(ze[l]*E[l][i] for l in r3)) for i in r3))
    report("(4.42l)  zeta_i constant along the curves", max(abs(dt(lambda w: w['ze'][i])) for i in r3))
    report("(4.42m)", max(abs(dt(lambda w: w['ey'][i][m]) + sum(Ga(i, j, 0)*u['ey'][j][m] for j in r3) + Ga(i, 0, 0)*de(m, 0)) for i in r3 for m in r4))
    report("e_0(Theta)=zeta_0, e_0(zeta_0)=-s, e_0(s)=0", max(abs(dt(lambda w: w['Th']) - ze[0]), abs(dt(lambda w: w['ze'][0]) + u['s']), abs(dt(lambda w: w['s']))))
    report("s = f^{-1/2} phi", u['s'] - G.phi(x[1])/mp.sqrt(G.f(x[1])))
    # Bianchi equation (CVE.1): nabla_a V^a_{bcd} = kappa_a V^a_{bcd}
    dV = []
    for n in range(3):
        xp = list(x); xm = list(x); xp[n] += STEP; xm[n] -= STEP
        P, Q = fields(G, xp)['V'], fields(G, xm)['V']
        dV.append([[[[(P[a][b][c][q]-Q[a][b][c][q])/(2*STEP) for q in r4] for c in r4] for b in r4] for a in r4])
    V = u['V']; Gm = u['Gam']; e = u['e']
    worst = mp.mpf(0)
    for b, c, q in itertools.product(r4, repeat=3):
        v = mp.mpf(0)
        for a in r4:
            v += sum(e[a][n]*dV[n][a][b][c][q] for n in range(3))
            v += sum(Gm[a][p][a]*V[p][b][c][q] - Gm[a][b][p]*V[a][p][c][q] - Gm[a][c][p]*V[a][b][p][q] - Gm[a][q][p]*V[a][b][c][p] for p in r4)
            v -= kap[a]*V[a][b][c][q]
        worst = max(worst, abs(v))
    report("(CVE.1) complete Bianchi equation", worst)
    print(f"     (sizes: E_33={mp.nstr(E[3][3],5)}, max|e_i^0|={mp.nstr(max(abs(u['ey'][i][0]) for i in r3),5)}, max|kappa_i|={mp.nstr(max(abs(kap[i]) for i in r3),5)})")

def part2(M, x, h1, h2, label):
    print(f"Part 2: change of the origin, M={M}, {label}")
    G1, G2 = Gauge(M, h1), Gauge(M, h2)
    u, v = fields(G1, x), fields(G2, x)
    r4 = range(4)
    mp1 = lambda y: G2.T1(y)/G1.T1(y)                                            # m' = dy0_new/dy0_old
    mpp = lambda y: d(mp1, y, 0)/G1.T1(y)                                        # m''
    m1 = mp1(x); fh = mpp(x)/m1                                                  # hat phi = m''/m'
    e = u['e']
    dlog = [sum(e[a][n]*d(lambda y: mp.log(mp1(y)), x, n) for n in range(3)) for a in r4]
    dfh = [sum(e[a][n]*d(lambda y: mpp(y)/mp1(y), x, n) for n in range(3)) for a in r4]
    # m is a Moebius function of y0_old: explicit formula
    q = lambda y: mp.re(mp.tan(mp.sqrt(mp.mpc(-G1.phi(y[1])/2))*(h2(y[1], y[2])-h1(y[1], y[2])))/mp.sqrt(mp.mpc(-G1.phi(y[1])/2)))
    report("y0_new = (y0-q)/(1-phi q y0/2)", G2.T(x) - (G1.T(x)-q(x))/(1 - G1.phi(x[1])*q(x)*G1.T(x)/2))
    om = [fh, 0, 0, 0]                                                           # omega_a = (m''/m') delta_a^0
    Gn = [[[(u['Gam'][a][b][c] + ((om[a]-dlog[a]) if b == c else 0) + (om[b] if a == c else 0)
             - ((eta[a]*eta[c]*om[c]) if a == b else 0))/m1 for c in r4] for b in r4] for a in r4]
    report("Gamma_new = algebraic function of Gamma_old, e_old", max(abs(Gn[a][b][c]-v['Gam'][a][b][c]) for a in r4 for b in r4 for c in r4))
    om2 = -fh**2
    Ln = [[(u['L'][a][b] - ((dfh[a] if b == 0 else 0) - u['Gam'][a][b][0]*fh) + om[a]*om[b] - (eta[a]*om2/2 if a == b else 0))/m1**2 for b in r4] for a in r4]
    report("L_new = algebraic function of L_old, Gamma_old, e_old", max(abs(Ln[a][b]-v['L'][a][b]) for a in r4 for b in r4))
    report("kappa_new", max(abs((u['kap'][a]+om[a]-dlog[a])/m1 - v['kap'][a]) for a in r4))
    report("zeta_new = zeta_old + Theta omega", max(abs(u['ze'][a] + u['Th']*om[a] - v['ze'][a]) for a in r4))
    report("Theta_new = m' Theta_old", u['Th']*m1 - v['Th'])
    report("s_new = (s - (m''/m') zeta_0 - Theta (m''/m')^2/2)/m'", (u['s'] - fh*u['ze'][0] - u['Th']*fh**2/2)/m1 - v['s'])
    report("E_new = E_old/m'^3", max(abs(u['E'][i][j]/m1**3 - v['E'][i][j]) for i in range(1, 4) for j in range(1, 4)))
    # e_new^0 = e_old(y0_new)/m' = (e_old^0 m' + e_old^j d_j m)/m'
    en0 = [sum(e[a][n]*d(lambda y: G2.T(y), x, n) for n in range(3))/m1 for a in r4]
    report("e_new = e_old/m' (components in the new coordinates)", max(max(abs(en0[a]-v['ey'][a][0]) for a in r4), max(abs(u['ey'][a][j]/m1 - v['ey'][a][j]) for a in r4 for j in range(1, 4))))

def control(M, x, h):
    """with a wrong function phi the curves are not conformal geodesics for this parameter: L_{0a} != 0"""
    global ok
    G = Gauge(M, h, shift='0.01'); u = fields(G, x)
    v = max(abs(u['L'][0][a]) for a in range(4))
    good = v > mp.mpf('1e-3'); ok = ok and good
    print(f"Negative control: phi replaced by phi+0.01 gives max|L_0a| = {mp.nstr(v,4)} ({'detected' if good else 'NOT detected'})")

def part3():
    """x'=e_0/m', beta_new = phi*e_0^flat; equations (2.30) reduce to phi=-m''/m' and phi' = -phi^2/2."""
    print("Part 3: Moebius change of the parameter (computer algebra)")
    global ok
    y, a, b, c, dd = sp.symbols('y a b c d')
    m = (a*y+b)/(c*y+dd)
    ph = -sp.diff(m, y, 2)/sp.diff(m, y)
    r = sp.simplify(sp.diff(ph, y) + ph**2/2)
    good = (r == 0)
    f = sp.Function('m')(y); p = -f.diff(y, 2)/f.diff(y)
    schw = f.diff(y, 3)/f.diff(y) - sp.Rational(3, 2)*(f.diff(y, 2)/f.diff(y))**2
    good2 = sp.simplify(p.diff(y) + p**2/2 + schw) == 0
    print(f"  phi'+phi^2/2 = -Schwarzian(m): {good2};  vanishes for Moebius m: {good}")
    ok = ok and good and good2

def part4():
    """bounded geometry of the optical metric at the horizon end: with F(s)=log f as a function of r_*,
    F' = f'(r), F'' = f f'' etc.; all derivatives are polynomials in f, f', f'', ... and stay bounded."""
    print("Part 4: derivatives of log f with respect to r_* for r_+ < r < infinity (sup over a grid reaching f=1e-12)")
    global ok
    r, M = sp.symbols('r M', positive=True)
    f = 1 - 2*M/r + r**2
    F = sp.log(f); D = []
    G = sp.diff(F, r)*f
    for k in range(1, 7):
        D.append(sp.simplify(G)); G = sp.diff(G, r)*f
    for M0 in (0.05, 1.0, 20.0):
        fn = [sp.lambdify(r, e.subs(M, sp.Float(M0)), 'mpmath') for e in D]
        rp = mp.findroot(lambda q: 1 - 2*M0/q + q*q, max(M0**(1/3.), 2*M0/(1+4*M0*M0)))
        kap = (1+3*rp**2)/(2*rp)
        sup = [mp.mpf(0)]*6
        for j in range(-12*4, 1):
            q = rp + mp.mpf(10)**(mp.mpf(j)/4)
            for k in range(6): sup[k] = max(sup[k], abs(fn[k](q)))
        lim = [fn[k](rp + mp.mpf(10)**(-20)) for k in range(3)]
        print(f"  M={M0}: r_+={mp.nstr(rp,8)}, 2*kappa_H={mp.nstr(2*kap,8)}, limits of the first 3 derivatives at the horizon: {[mp.nstr(l,8) for l in lim]}; sup on r-r_+<=1: {[mp.nstr(s,4) for s in sup]}")
        ok = ok and abs(lim[0]-2*kap) < 1e-15 and all(abs(l) < 1e-15 for l in lim[1:])

def part5():
    """ingredients of case (B) of Proposition B.4"""
    print("Part 5: slices crossing the future horizon, h = V(r,theta) - r_*")
    global ok
    r, th, M = sp.symbols('r theta M', positive=True); f = 1 - 2*M/r + r**2; V = sp.Function('V')(r, th)
    hr = f*sp.diff(V, r) - 1                                                   # dh/dr_*
    b = 2*sp.diff(V, r) - f*sp.diff(V, r)**2 - sp.diff(V, th)**2/r**2          # (B.11)
    id1 = sp.simplify(1 - hr**2 - f/r**2*sp.diff(V, th)**2 - f*b) == 0
    tr, tt = sp.diff(V, r) - 1/f, sp.diff(V, th)                               # dt on the slice
    det = (1/f - f*tr**2)*(r**2 - f*tt**2) - (f*tr*tt)**2                      # induced metric, (r,theta) block
    id2 = sp.simplify(det - r**2*b) == 0
    print("  1-|dh|^2 = f*b:", id1, "   det of the induced (r,theta) metric = r^2*b (so b>0 iff spacelike, also at r=r_+):", id2)
    ok = ok and id1 and id2
    D = lambda e, F: F*sp.diff(e, r)
    with mp.workdps(50):
        for M0, V0, good in ((1, r/(1+r) + sp.cos(th)/(10*(1+r)), True), (5, 2*r/(1+r) - sp.cos(th)/(4*(1+r)), True),
                             (1, r/(20*(1+r)) + sp.cos(th), False)):
            F = f.subs(M, M0)
            rp = mp.findroot(lambda q: 1 - 2*M0/q + q*q, 1.0 if M0 == 1 else 1.9); kap = (1+3*rp**2)/(2*rp)
            b0 = b.subs(V, V0).doit().subs(M, M0); bh = sp.lambdify((r, th), b0, 'mpmath')(rp, mp.mpf('0.7'))
            if not good:
                print(f"  negative control: V=1/20*r/(1+r)+cos(theta), b at the horizon = {mp.nstr(bh, 5)} < 0: not spacelike, detected: {bh < 0}")
                ok = ok and bh < 0; continue
            quant = {'dh/dr_*': D(V0, F) - 1, 'angular derivative of h': sp.sqrt(F)/r*sp.diff(V0, th), 'sqrt(f)*boost': 1/sp.sqrt(b0),
                     'boost (control)': 1/sp.sqrt(F*b0)}
            for name, q in quant.items():
                fns, e = [], q
                for k in range(4): fns.append(sp.lambdify((r, th), e, 'mpmath')); e = D(e, F)
                near = [[abs(fn(rp + mp.mpf(10)**(-n), mp.mpf('0.7'))) for n in (2, 6, 12, 20)] for fn in fns]
                bounded = all(max(v) < 100 and v[-1] <= v[-2]*(1 + 1e-6) + 1e-8 for v in near)      # no growth towards the horizon
                print(f"  M={M0}: {name:24s} and its first 3 r_*-derivatives, sup for r-r_+=1e-2..1e-20: {[mp.nstr(max(v), 4) for v in near]}  bounded: {bounded}")
                ok = ok and bounded == ('control' not in name)                 # the boost without sqrt(f) must be found unbounded
            Vf = sp.lambdify((r, th), V0, 'mpmath'); vals = []
            for n in (4, 6, 8):
                q = rp + mp.mpf(10)**(-n)
                rs = -mp.quad(lambda z: 1/(1 + z*z - 2*M0*z**3), [0, 1/q/2, 1/q*(1-mp.mpf(10)**(-3)), 1/q])
                vals.append((1 - 2*M0/q + q*q)*mp.exp(2*kap*(Vf(q, mp.mpf('0.7')) - rs)))
            conv = abs(vals[2]/vals[1] - 1) < 1e-4
            print(f"  M={M0}: b(r_+)={mp.nstr(bh, 5)}; f*exp(2*kappa*h) at r-r_+=1e-4,1e-6,1e-8: {[mp.nstr(v, 7) for v in vals]}  converges: {conv}")
            ok = ok and bh > 0 and conv

if __name__ == '__main__':
    good = selftest_schouten(); ok = ok and good
    print("trace formula for the Schouten tensor of a Weyl connection:", good)
    h0 = lambda r, th: mp.mpf(0)
    h1 = lambda r, th: mp.mpf('0.1') + mp.cos(th)/(5+r) + mp.sin(r)/20
    h2 = lambda r, th: mp.mpf('0.6') + mp.sin(th)**2/(3+r*r)
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'
    X1 = [mp.mpf('0.83'), mp.mpf('2.7'), mp.mpf('1.1'), mp.mpf(0)]     # phi<0: tan
    X2 = [mp.mpf('0.41'), mp.mpf('1.3'), mp.mpf('0.7'), mp.mpf(0)]     # phi>0: tanh (M=1, r_+=1)
    if which in ('all', '1a'): part1(1, X1, h0, "h=0")
    if which in ('all', '1b'): part1(1, X2, h1, "h(r,theta) generic"); control(1, X2, h1)
    if which in ('all', '2'):
        part2(1, X1, h0, h2, "h_old=0, h_new generic")
        part2(1, X2, h1, h2, "both generic")
    if which in ('all', '3'): part3()
    if which in ('all', '4'): part4()
    if which in ('all', '5'): part5()
    print("PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)
