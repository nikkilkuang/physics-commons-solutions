"""Independent numerical check of the Weyl-eigenvalue identities of Section 7 of solution.md on generic (no symmetry, type I)
static Einstein metrics with Lam>0, constructed by a truncated Cauchy-Kovalevskaya series.  Usage: python3 check_identities.py [N]
Labels printed: (D1), (D3) = the two parts of (7.1); (D2) = (7.2); (D3b) = (7.3); (D4) = (7.4), both sides; (D6) = (8.13), both sides."""
import sys, numpy as np
from series3 import *

def shift(f, p, n):
    """re-expand polynomial f about p, truncated at degree n; returns raw array (n+1)^3"""
    from math import comb
    N = f.c.shape[0]-1
    M = [np.array([[comb(i, a)*p[d]**(i-a) if i >= a else 0. for i in range(N+1)] for a in range(n+1)]) for d in range(3)]
    r = np.einsum('ai,bj,ck,ijk->abc', *M, f.c)
    i, j, k = np.indices(r.shape); r[i+j+k > n] = 0
    return r

def det3(M):
    return (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1]) - M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
            + M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))
def inv3(g):
    D = 1/det3(g); r = [[None]*3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            a = [k for k in range(3) if k != j]; b = [k for k in range(3) if k != i]
            r[i][j] = (g[a[0]][b[0]]*g[a[1]][b[1]]-g[a[0]][b[1]]*g[a[1]][b[0]])*((-1)**(i+j))*D
    return r
S0 = lambda: Ser.const(0.)

class Geo:
    def __init__(s, g, u, Lam):
        s.g, s.u, s.Lam = g, u, Lam
        s.gi = inv3(g); d = lambda f, a: f.d(a); s.d = d
        s.G = christ(g, s.gi, d); G = s.G
        s.sq = det3(g).sqrt()
        def riem(a, b, c, e):
            t = d(G[a][b][e], c)-d(G[a][b][c], e)
            for k in range(3): t = t + G[a][c][k]*G[k][b][e]-G[a][e][k]*G[k][b][c]
            return t
        s.Ric = [[None]*3 for _ in range(3)]
        for b in range(3):
            for e in range(b, 3):
                s.Ric[b][e] = s.Ric[e][b] = sum((riem(a, b, a, e) for a in range(3)), S0())
        s.ui = 1/u
    def grad(s, f): return [s.d(f, a) for a in range(3)]                       # covector
    def up(s, w): return [sum((s.gi[a][b]*w[b] for b in range(3)), S0()) for a in range(3)]
    def lo(s, v): return [sum((s.g[a][b]*v[b] for b in range(3)), S0()) for a in range(3)]
    def ip(s, v, w): return sum((s.g[a][b]*v[a]*w[b] for a in range(3) for b in range(3)), S0())
    def hess(s, f):
        return [[s.d(s.d(f, a), b)-sum((s.G[c][a][b]*s.d(f, c) for c in range(3)), S0()) for b in range(3)] for a in range(3)]
    def div(s, v):   # divergence of vector
        return sum((s.d(s.sq*v[a], a) for a in range(3)), S0())/s.sq
    def lap4(s, f):  # Laplacian of u^2 dtau^2 + g on tau-invariant functions
        gr = s.up(s.grad(f)); return s.div([s.u*c for c in gr])*s.ui
    def cov(s, v):   # (nabla_b v)^a  -> [b][a]
        return [[s.d(v[a], b)+sum((s.G[a][b][c]*v[c] for c in range(3)), S0()) for a in range(3)] for b in range(3)]
    def cross(s, v, w):  # vector cross product, orientation of (s,x,y)
        a, b = v, w; low = [s.sq*(a[1]*b[2]-a[2]*b[1]), s.sq*(a[2]*b[0]-a[0]*b[2]), s.sq*(a[0]*b[1]-a[1]*b[0])]
        return s.up(low)

def eigen(geo, W):
    """eigenvalue series and unit eigenvector series (vectors), W covariant symmetric"""
    Wm = [[sum((geo.gi[a][c]*W[c][b] for c in range(3)), S0()) for b in range(3)] for a in range(3)]  # W^a_b
    M0 = np.array([[Wm[a][b].c[0, 0, 0] for b in range(3)] for a in range(3)])
    lam = np.sort(np.linalg.eigvals(M0).real)[::-1]
    c2 = S0()
    for a in range(3):
        for b in range(3): c2 = c2 + Wm[a][b]*Wm[b][a]
    c2 = c2*(-0.5); c3 = det3(Wm)            # char poly: l^3 + c2 l - c3 = 0 (trace free)
    out = []
    for l0 in lam:
        l = Ser.const(l0)
        for _ in range(5): l = l - (l*l*l + c2*l - c3)/(3*(l*l)+c2)
        # eigenvector: use cofactor of (W - l g) (covariant): v^a ~ cross product of two rows
        B = [[W[a][b]-l*geo.g[a][b] for b in range(3)] for a in range(3)]
        best = None
        for (i, j) in ((0, 1), (0, 2), (1, 2)):
            r = [B[i][1]*B[j][2]-B[i][2]*B[j][1], B[i][2]*B[j][0]-B[i][0]*B[j][2], B[i][0]*B[j][1]-B[i][1]*B[j][0]]
            nrm = sum(abs(c.c[0, 0, 0]) for c in r)
            if best is None or nrm > best[0]: best = (nrm, r)
        v = best[1]; n = 1/(geo.ip(v, v).sqrt()); v = [c*n for c in v]
        out.append((l, v))
    # orient n3 = n1 x n2
    n3 = geo.cross(out[0][1], out[1][1])
    out[2] = (out[2][0], n3)
    return out

# ---- quaternionic structure on T*X = R e0 + TM : (a, V) ~ a e0 + V
def J(geo, v, X):
    a, V = X
    c = geo.cross(v, V)
    return (-1*geo.ip(v, V), [a*v[i]+c[i] for i in range(3)])
def lc(*terms):
    a = S0(); V = [S0() for _ in range(3)]
    for k, X in terms:
        a = a + k*X[0]; V = [V[i]+k*X[1][i] for i in range(3)]
    return (a, V)
def nrm2(geo, X): return X[0]*X[0]+geo.ip(X[1], X[1])
val = lambda f: f.c[0, 0, 0]

def run(N, f, Lam, p, n=5):
    Ser.setup(N)
    q, A = sphere_surface_data(f(Ser.var(1), Ser.var(2)), Lam)
    g, u = evolve(q, A, Lam)
    gs = [[shift(g[a][b], p, n) for b in range(3)] for a in range(3)]; us = shift(u, p, n)
    Ser.setup(n)
    g = [[Ser(gs[a][b]) for b in range(3)] for a in range(3)]; u = Ser(us)
    geo = Geo(g, u, Lam); res = {}
    # field equations
    H = geo.hess(u)
    res['static eq'] = max(abs(val(H[a][b]-u*(geo.Ric[a][b]-Lam*g[a][b]))) for a in range(3) for b in range(3))
    W = [[(2*Lam/3)*g[a][b]-geo.Ric[a][b] for b in range(3)] for a in range(3)]
    ev = eigen(geo, W); lam = [e[0] for e in ev]; nn = [e[1] for e in ev]
    dlu = geo.up([geo.d(u, a)*geo.ui for a in range(3)])          # grad log u
    # eta_ij = <nabla omega_i, omega_j>/2 as element of R e0 + TM
    def eta(i, j):
        C = geo.cov(nn[i]); low = [geo.ip(C[b], nn[j]) for b in range(3)]
        return (geo.ip(geo.cross(nn[i], dlu), nn[j]), geo.up(low))
    def V(i, j): return J(geo, nn[i], J(geo, nn[j], eta(i, j)))   # J_i J_j eta_ij
    V12, V13, V23 = V(0, 1), V(0, 2), V(1, 2)
    l1, l2, l3 = lam
    gl = [(S0(), geo.up(geo.grad(l))) for l in lam]
    def diff(X, Y): 
        D = lc((1., X), (-1., Y)); return max([abs(val(D[0]))]+[abs(val(c)) for c in D[1]])
    r1 = lc((l1-l2, V12), (l1-l3, V13)); r2 = lc((l2-l1, V12), (l2-l3, V23)); r3 = lc((l3-l1, V13), (l3-l2, V23))
    sgn = np.sign(val(geo.ip(gl[0][1], r1[1])))
    res['sign'] = sgn
    res['(D1) grad lam_i'] = max(diff(gl[0], lc((sgn, r1))), diff(gl[1], lc((sgn, r2))), diff(gl[2], lc((sgn, r3))))
    V12, V13, V23 = [lc((sgn, X)) for X in (V12, V13, V23)]
    # Laplacian of each eigenvalue
    sq = l1*l1+l2*l2+l3*l3; e12, e13, e23 = nrm2(geo, V12), nrm2(geo, V13), nrm2(geo, V23)
    L = [2*Lam*l1-6*l1*l1+2*sq+2*(l1-l2)*e12+2*(l1-l3)*e13,
         2*Lam*l2-6*l2*l2+2*sq+2*(l2-l1)*e12+2*(l2-l3)*e23,
         2*Lam*l3-6*l3*l3+2*sq+2*(l3-l1)*e13+2*(l3-l2)*e23]
    res['(D2) Lap lam_i'] = max(abs(val(geo.lap4(lam[i])-L[i])) for i in range(3))
    S = lc((1., V12), (1., V13)); D = lc((1., V12), (-1., V13)); de = (l2-l3)/(2*l1)
    res['(D3) grad log lam1'] = diff((S0(), [c/l1 for c in gl[0][1]]), lc((1.5, S), (-1*de, D)))
    div4 = lambda X: geo.div([u*c for c in X[1]])*geo.ui
    S2, D2 = nrm2(geo, S), nrm2(geo, D)
    res['(D3b) div S'] = abs(val(div4(S)-(4*Lam/3-2*l1-0.5*(S2-D2))))
    # l1^{2/3}: series via exp/log free Newton: t^3 = l1^2
    t = Ser.const(val(l1)**(2/3))
    for _ in range(5): t = t-(t*t*t-l1*l1)/(3*(t*t))
    lhs = -1*div4(lc((t*de, D))); rhs = t*(4*de*de*l1+(0.75-de*de/3)*D2)
    res['(D4) lhs'] = val(lhs); res['(D4) rhs'] = val(rhs)
    ph = Ser.const(val(l1)**(1/3))
    for _ in range(5): ph = ph-(ph*ph*ph-l1)/(3*(ph*ph))
    pot = 2*Lam/3-l1
    rhs6 = pot*ph + ph*((4/3)*de*de*l1+(2/3)*(0.75-de*de/3)*D2)
    res['(D6) lhs'] = val(geo.lap4(ph)); res['(D6) rhs'] = val(rhs6)
    res['eigenvalues'] = [val(l) for l in lam]; res['delta'] = val(de)
    res['|D|^2, D_e0'] = (val(D2), val(D[0]))
    return res

if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    tests = [
      (lambda x, y: 0.7+0.3*x-0.2*y+0.25*x*x+0.1*x*y-0.15*y*y+0.2*x*x*x-0.1*x*y*y, 3.0, (0.06, 0.03, -0.04)),
      (lambda x, y: 0.4-0.1*x+0.35*y-0.3*x*x+0.4*x*y+0.2*y*y-0.3*y*y*y+0.1*x*x*y, 1.0, (-0.09, -0.05, 0.02)),
      (lambda x, y: 1.1+0.2*x+0.1*y+0.5*x*x-0.6*x*y-0.4*y*y+0.3*x*y*y, 0.5, (0.10, 0.02, 0.05)),
    ]
    ok = True
    for k, (f, Lam, p) in enumerate(tests):
        print('--- test', k, ' Lam =', Lam, ' point', p); res = run(N, f, Lam, p)
        for key, v in res.items(): print('  %-22s' % key, v)
        rel = lambda key: abs(res[key+' lhs']-res[key+' rhs'])/(1+abs(res[key+' lhs']))
        ok = ok and res['static eq'] < 1e-4 and res['(D1) grad lam_i'] < 1e-2 and res['(D2) Lap lam_i'] < 1e-1 and res['(D3) grad log lam1'] < 1e-2 and res['(D3b) div S'] < 1e-4 and rel('(D4)') < 1e-2 and rel('(D6)') < 1e-2
    print('ALL PASS' if ok else 'SOME FAILED')
