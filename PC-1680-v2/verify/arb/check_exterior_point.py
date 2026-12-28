"""Check of exterior.py at single points against the raw metric (mpmath, 40 digits, finite differences): P, r, K0^2 must agree, |Riem|_+ must be below the bound."""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'verify'))
import mpmath as mp, sympy as sp, pickle
from ps_metric import *
mp.mp.dps = 50
A = pickle.load(open(os.path.join(HERE, '..', 'verify', "seed_gram.pkl"), "rb")); Hxy, Hyx = Hf(x, y), Hf(y, x); nuf = (1-nu)**2; D = Hxy*(x-y)**2*nuf
Ge = {(0, 0): -Hyx/Hxy, (0, 1): 2*lam*s*o_phi/den_phi/Hxy, (0, 2): 2*lam*s*o_psi/Hxy, (1, 1): A['Aphph']/(D*den_phi**2), (1, 2): A['Aphps']/(D*den_phi), (2, 2): A['Apsps']/D}
Lam = 2*Hxy/((x-y)**2*nuf); Ge[3, 3] = Lam/Gf(x); Ge[4, 4] = -Lam/Gf(y); fn = {q: sp.lambdify((x, y, u, w, s), e, 'mpmath') for q, e in Ge.items()}
def metric(X, J, U, W):                                   # coordinates (t, phi, psi, x, j), scale k = 1/u
    c = (1-U)/U; S = mp.sqrt((1-U**2)*(1-U**2*W**4)); G = mp.zeros(5); K = 1/U; Y = -1-c*J
    for (i, j), f in fn.items():
        fac = 1 if (i, j) == (0, 0) else (K if i == 0 else K*K)
        if (i, j) == (4, 4): fac *= c*c
        G[i, j] = G[j, i] = fac*f(X, Y, U, W, S)
    return G
h = mp.mpf(10)**(-8)
def invariants(X, J, tt):
    W = mp.sqrt(tt); U = 2*W/(2*(1+tt)+mp.sqrt(4*(1+tt)**2-4*tt)); g = metric(X, J, U, W); gi = g**-1; M = lambda a, b: metric(X+a*h, J+b*h, U, W)
    f1 = lambda F: [mp.zeros(5)]*3+[(8*(F(1, 0)-F(-1, 0))-(F(2, 0)-F(-2, 0)))/(12*h), (8*(F(0, 1)-F(0, -1))-(F(0, 2)-F(0, -2)))/(12*h)]
    dg = f1(M); d2 = [[mp.zeros(5) for _ in range(5)] for _ in range(5)]
    d2[3][3] = (-M(2, 0)+16*M(1, 0)-30*g+16*M(-1, 0)-M(-2, 0))/(12*h*h); d2[4][4] = (-M(0, 2)+16*M(0, 1)-30*g+16*M(0, -1)-M(0, -2))/(12*h*h)
    D1_ = lambda a: (8*(M(a, 1)-M(a, -1))-(M(a, 2)-M(a, -2)))/(12*h); d2[3][4] = d2[4][3] = (8*(D1_(1)-D1_(-1))-(D1_(2)-D1_(-2)))/(12*h)
    r5 = range(5); G1 = [[[(dg[a][d_, b]+dg[b][d_, a]-dg[d_][a, b])/2 for b in r5] for a in r5] for d_ in r5]
    Gu = [[[mp.fsum(gi[c_, d_]*G1[d_][a][b] for d_ in r5) for b in r5] for a in r5] for c_ in r5]
    Rm = {}
    for a in r5:
        for b in r5:
            for c_ in r5:
                for d_ in r5:
                    Rm[a, b, c_, d_] = (d2[b][c_][a, d_]+d2[a][d_][b, c_]-d2[a][c_][b, d_]-d2[b][d_][a, c_])/2+mp.fsum(G1[e][b][c_]*Gu[e][a][d_]-G1[e][b][d_]*Gu[e][a][c_] for e in r5)
    ric = max(abs(mp.fsum(gi[a, c_]*Rm[a, b, c_, d_] for a in r5 for c_ in r5)) for b in r5 for d_ in r5)
    # orthonormal frame n, e_A, e_i
    L = mp.sqrt(-1/gi[0, 0]); n = mp.matrix([-gi[0, a]*L for a in r5]); f = g[1:3, 1:3]; e1 = mp.matrix([0, 1/mp.sqrt(f[0, 0]), 0, 0, 0]); cr = f[0, 1]/f[0, 0]
    e2 = mp.matrix([0, -cr, 1, 0, 0])/mp.sqrt(f[1, 1]-cr*f[0, 1]); e3 = mp.matrix([0, 0, 0, 1/mp.sqrt(g[3, 3]), 0]); e4 = mp.matrix([0, 0, 0, 0, 1/mp.sqrt(g[4, 4])]); E = [n, e1, e2, e3, e4]
    k = mp.matrix([0, 2, -1, 0, 0]); P = (k.T*gi*k)[0]; ks = gi*k
    def nab(X_, Y_, V):                                    # g(nabla_X Y, V), Y with constant components
        return mp.fsum(G1[d_][a][b]*X_[a]*Y_[b]*V[d_] for d_ in r5 for a in r5 for b in r5)
    r2 = mp.fsum(nab(ks, E[a], E[i])**2 for a in (1, 2) for i in (3, 4)); K02 = mp.fsum(nab(E[a], n, E[i])**2 for a in (1, 2) for i in (3, 4))   # K(e_i,e_A) = g(nabla_{e_A} n, e_i)
    # the +-norm of Riem: contract with E on all slots
    T = mp.mpf(0)
    import itertools
    idx = [q for q in Rm]
    def tr(R, M_):                                         # transform the first slot and rotate
        out = {}
        for (a, b, c_, d_) in itertools.product(r5, repeat=4): out[b, c_, d_, a] = mp.fsum(R[e, b, c_, d_]*M_[a][e] for e in r5)
        return out
    R = Rm
    for _ in range(4): R = tr(R, E)
    T = mp.sqrt(mp.fsum(v_**2 for v_ in R.values()))
    return P, mp.sqrt(r2), K02, T, ric
if __name__ == "__main__":
    from exterior import *
    t0 = time.time(); tt = mp.mpf("0.94582"); EX = Exterior(arb("0.94582"), arb("0.94582")); worst = 0; EPS = arb(2)**(-64)
    pts = [("-0.5", "0.3"), ("0.3", "0.2"), ("-0.2", "0.62"), ("-0.9", "0.05"), ("0.7", "0.9"), ("-0.99", "0.004"), ("-0.3", "0.98"), ("0.999", "0.5"), ("0.1", "0.0005"), ("-0.9995", "0.6")]
    for X, J in pts:
        P, r, K2, T, ric = invariants(mp.mpf(X), mp.mpf(J), tt); q = EX(arb(X)-EPS, arb(X)+EPS, arb(J)-EPS, arb(J)+EPS, 4096, detail=True); f = q['scale2']
        g_ = lambda z: mp.mpf(str((z*f).mid().str(30, radius=False)))
        errs = [abs(g_(q['P'])/P-1), abs(g_(q['r'])/r-1), abs(g_(q['K2'])/K2-1)]; worst = max([worst]+errs)
        print("x=%7s j=%7s  P=%s r=%s K0^2=%s |Riem|=%s bound=%s ratio=%.4g  rel.err %s  Ric %s" % (X, J, mp.nstr(P, 6), mp.nstr(r, 6), mp.nstr(K2, 6), mp.nstr(T, 6), mp.nstr(g_(q['Riem']), 6), float(q['ratio']), [mp.nstr(e, 2) for e in errs], mp.nstr(ric, 2)))
        assert T <= g_(q['Riem'])
    print("largest relative discrepancy", mp.nstr(worst, 3), "time %.1f" % (time.time()-t0)); assert worst < mp.mpf(10)**(-14)   # boxes of half-width 2^-64
