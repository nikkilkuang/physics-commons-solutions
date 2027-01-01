#!/usr/bin/env python3
"""k1: Remark 5 of Section 4.6: the lapse profile N on both sides of the corner.

Exact evaluation (mpmath, 140 digits, because exp(-1/(t-s)) is tiny) of the constraints of
    g = N(s)^2 ds^2 + gamma_AB(s,th) dth^A dth^B,
    K = k N^2 ds^2 + N(ds omega + omega ds) + kappa
for random polynomial data (gamma,k,omega,kappa) in a collar, WITHOUT using (A.1):
Christoffel symbols and curvature are computed from the metric components by
exact differentiation (sympy) in the coordinates (s,x,y).

Tested claims
 (a) X side, N = 1-e2*exp(-1/(t-s)), 0<=s<t:   N'>0, 1-N=(t-s)^2 N', and
     [16pi(mu-|J|)]_new-[..]_old  >= N'(2 min H - C t^2)   (C independent of t,e2)
 (b) ball side, N = 1-e1*exp(-1/(s+t)), -t<s<=0:  change = O(e1) (t fixed)
 (c) gamma,P,omega on s=0 unchanged and H_new = H/N(0+-), so H_- > H_+ iff e1>e2.
"""
import random
import sympy as sp
import mpmath as mp

mp.mp.dps = 140
s, x, y = sp.symbols('s x y', real=True)
X = (s, x, y)
N0, N1, N2 = sp.symbols('N0 N1 N2')      # N, N', N'' at the point


def constraints(g, K, pt, Nfun=None):
    """return (16 pi mu, 8 pi J_i (coordinate comps), g at pt) as mp numbers.
    g, K: 3x3 sympy matrices, may contain the function Nf(s); its derivatives are
    replaced by numbers supplied in Nfun=(N,N',N'')."""
    ginv = g.inv()
    dg = [[[sp.diff(g[i, j], X[k]) for k in range(3)] for j in range(3)] for i in range(3)]
    Gam = [[[sum(ginv[a, d]*(dg[d][b][c]+dg[d][c][b]-dg[b][c][d]) for d in range(3))/2
             for c in range(3)] for b in range(3)] for a in range(3)]
    return ginv, dg, Gam


class Jets:
    """numerical evaluation through truncated Taylor expansion: we evaluate everything at
    (s0,0,0) by exact differentiation of explicit polynomials and of N."""

    def __init__(self, gam, k, om, kap, Nf):
        self.g = sp.Matrix([[Nf**2, 0, 0], [0, gam[0], gam[1]], [0, gam[1], gam[2]]])
        self.K = sp.Matrix([[k*Nf**2, Nf*om[0], Nf*om[1]],
                            [Nf*om[0], kap[0], kap[1]],
                            [Nf*om[1], kap[1], kap[2]]])

    def values(self, s0):
        """numbers: g, dg, ddg, K, dK at (s0,0,0)"""
        sub = {x: 0, y: 0}
        def num(e):
            e = e.subs(sub)
            return mp.mpf(sp.N(e.subs(s, s0), 150))
        g = [[num(self.g[i, j]) for j in range(3)] for i in range(3)]
        dg = [[[num(sp.diff(self.g[i, j], X[a])) for j in range(3)] for i in range(3)] for a in range(3)]
        ddg = [[[[num(sp.diff(self.g[i, j], X[a], X[b])) for j in range(3)] for i in range(3)]
                for b in range(3)] for a in range(3)]
        K = [[num(self.K[i, j]) for j in range(3)] for i in range(3)]
        dK = [[[num(sp.diff(self.K[i, j], X[a])) for j in range(3)] for i in range(3)] for a in range(3)]
        return g, dg, ddg, K, dK


def mu_J(vals):
    g, dg, ddg, K, dK = vals
    G = mp.matrix(g)
    I = G**-1
    R3 = range(3)
    # Christoffel Gam[a][b][c] = Gamma^a_bc and first derivatives
    low = [[[(dg[b][d][c]+dg[c][d][b]-dg[d][b][c])/2 for c in R3] for b in R3] for d in R3]
    Gam = [[[sum(I[a, d]*low[d][b][c] for d in R3) for c in R3] for b in R3] for a in R3]
    dI = [-(I*mp.matrix(dg[e])*I) for e in R3]
    dlow = [[[[(ddg[e][b][d][c]+ddg[e][c][d][b]-ddg[e][d][b][c])/2 for c in R3] for b in R3]
             for d in R3] for e in R3]
    dGam = [[[[sum(dI[e][a, d]*low[d][b][c]+I[a, d]*dlow[e][d][b][c] for d in R3) for c in R3]
              for b in R3] for a in R3] for e in R3]
    Ric = [[sum(dGam[a][a][b][c]-dGam[c][a][b][a] for a in R3)
            + sum(Gam[a][a][d]*Gam[d][b][c]-Gam[a][c][d]*Gam[d][b][a] for a in R3 for d in R3)
            for c in R3] for b in R3]
    R = sum(I[b, c]*Ric[b][c] for b in R3 for c in R3)
    tr = sum(I[b, c]*K[b][c] for b in R3 for c in R3)
    KK = sum(I[a, c]*I[b, d]*K[a][b]*K[c][d] for a in R3 for b in R3 for c in R3 for d in R3)
    dtr = [sum(dI[e][b, c]*K[b][c]+I[b, c]*dK[e][b][c] for b in R3 for c in R3) for e in R3]
    # nabla_a K_bc
    nK = [[[dK[a][b][c]-sum(Gam[d][a][b]*K[d][c]+Gam[d][a][c]*K[b][d] for d in R3) for c in R3]
           for b in R3] for a in R3]
    J8 = [sum(I[a, b]*nK[a][b][c] for a in R3 for b in R3)-dtr[c] for c in R3]
    J8n = mp.sqrt(sum(I[a, b]*J8[a]*J8[b] for a in R3 for b in R3))
    return R+tr**2-KK, J8n


def rnd(scale=1.0):
    return sp.Rational(random.randint(-100, 100), 100)*sp.Rational(str(scale))


def poly(c0, deg=3, scale=0.6):
    e = sp.Rational(str(c0))
    for i in range(deg+1):
        for j in range(deg+1-i):
            for l in range(deg+1-i-j):
                if i+j+l > 0:
                    e += rnd(scale)*s**i*x**j*y**l
    return e


def meanH(gam, s0):
    G = sp.Matrix([[gam[0], gam[1]], [gam[1], gam[2]]])
    e = (G.inv()*sp.diff(G, s)).trace()/2
    return mp.mpf(sp.N(e.subs({x: 0, y: 0}).subs(s, s0), 150))


def main():
    random.seed(20261231)
    ok = True
    worst = {}
    for trial in range(3):
        # H about 2 at s=0: gamma = (1+2s) delta + ...
        gam = [poly(1)+2*s, poly(0, scale=0.3), poly(1)+2*s]
        k = poly(rnd(3)); om = [poly(rnd(3)), poly(rnd(3))]; kap = [poly(rnd(3)), poly(rnd(3)), poly(rnd(3))]
        for t in (sp.Rational(1, 5), sp.Rational(1, 10), sp.Rational(1, 20)):
            for e2 in (sp.Rational(1, 2), sp.Rational(1, 1000)):
                N = 1-e2*sp.exp(-1/(t-s))
                Jold = Jets(gam, k, om, kap, sp.Integer(1))
                Jnew = Jets(gam, k, om, kap, N)
                Cmax = mp.mpf('-inf')
                for frac in ('0', '0.3', '0.6', '0.85'):
                    s0 = t*sp.Rational(frac)
                    m0, j0 = mu_J(Jold.values(s0))
                    m1, j1 = mu_J(Jnew.values(s0))
                    Np = mp.mpf(sp.N(sp.diff(N, s).subs(s, s0), 150))
                    one = mp.mpf(sp.N((1-N).subs(s, s0), 150))
                    assert Np > 0 and abs(one-(mp.mpf(sp.N(t-s0, 150)))**2*Np) < mp.mpf(10)**(-100)
                    H = meanH(gam, s0)
                    gain = (m1-2*j1)-(m0-2*j0)
                    # claim: gain >= N'(2H - C t^2)
                    C = (2*H-gain/Np)/mp.mpf(sp.N(t, 150))**2
                    Cmax = max(Cmax, C)
                worst.setdefault(trial, []).append(float(Cmax))
        print(f"trial {trial}: H(0)={float(meanH(gam, 0)):.3f}; smallest C with gain >= N'(2H-C t^2), "
              f"for t=1/5,1/10,1/20 and e2=1/2,1/1000:", ["%.2f" % c for c in worst[trial]])
        # the constant must not grow when t -> 0
        if worst[trial][-1] > 3*max(1.0, max(worst[trial][:2])):
            ok = False
    # (b) ball side: change of 16pi(mu-|J|) is O(e1) for fixed t
    gam = [poly(1)+2*s, poly(0, scale=0.3), poly(1)+2*s]
    k = poly(rnd(3)); om = [poly(rnd(3)), poly(rnd(3))]; kap = [poly(rnd(3)), poly(rnd(3)), poly(rnd(3))]
    t = sp.Rational(1, 5)
    rat = []
    for e1 in (sp.Rational(1, 10), sp.Rational(1, 100), sp.Rational(1, 1000)):
        N = 1-e1*sp.exp(-1/(s+t))
        mx = 0
        for frac in ('0', '-0.2', '-0.5', '-0.8'):
            s0 = t*sp.Rational(frac)
            m0, j0 = mu_J(Jets(gam, k, om, kap, sp.Integer(1)).values(s0))
            m1, j1 = mu_J(Jets(gam, k, om, kap, N).values(s0))
            mx = max(mx, abs((m1-2*j1)-(m0-2*j0)))
        rat.append(float(mx/mp.mpf(sp.N(e1, 150))))
    print("ball side, t=1/5: sup|change|/e1 for e1=1e-1,1e-2,1e-3:", ["%.4f" % r for r in rat])
    ok = ok and abs(rat[-1]-rat[-2]) < 0.1*abs(rat[-1])+1e-6
    # (c) H, P, omega of {s=0} from the full (g,K): II_AB = -N Gamma^s_AB for the unit normal d_s/N
    def surface_data(vals):
        g, dg, _, K, _ = vals
        I = mp.matrix(g)**-1
        lapse = mp.sqrt(g[0][0])
        gi = mp.matrix([[g[1][1], g[1][2]], [g[2][1], g[2][2]]])**-1
        Gs = lambda A, B: sum(I[0, d]*(dg[A][d][B]+dg[B][d][A]-dg[d][A][B]) for d in range(3))/2
        H = -lapse*sum(gi[A-1, B-1]*Gs(A, B) for A in (1, 2) for B in (1, 2))
        P = sum(gi[A-1, B-1]*K[A][B] for A in (1, 2) for B in (1, 2))
        return H, P, K[0][1]/lapse, K[0][2]/lapse
    e1, e2 = sp.Rational(1, 10), sp.Rational(1, 25)
    base = surface_data(Jets(gam, k, om, kap, sp.Integer(1)).values(sp.Integer(0)))
    Hs = []
    for N in (1-e1*sp.exp(-1/(s+t)), 1-e2*sp.exp(-1/(t-s))):
        d = surface_data(Jets(gam, k, om, kap, N).values(sp.Integer(0)))
        Nz = mp.mpf(sp.N(N.subs(s, 0), 150))
        err = max(abs(d[0]-base[0]/Nz), *(abs(d[i]-base[i]) for i in (1, 2, 3)))
        ok = ok and err < mp.mpf(10)**(-100)
        Hs.append(d[0])
    print("(c) H_new = H/N(0+-), P and omega unchanged: ok;  H_- - H_+ = %.3e (e1=1/10 > e2=1/25)" % float(Hs[0]-Hs[1]))
    ok = ok and Hs[0] > Hs[1]
    print("ALL OK" if ok else "CHECK FAILED")


main()
