"""Are the tests against the physical modes in D=4 sensitive to both removable worldline operators O_R = int dtau R, O_V = int dtau R_mn v^m v^n ?   (solution.md, Sec. 5)
Same calculation as ../graviton_operators.py (parts I and II of the change of the graviton loop at first order in the coefficient of the operator), for two other backgrounds:
  (a) flat space (order tide^0: the test without a tide, ../tide_free.py),
  (b) de Sitter space at second order in h = Lambda/3 at d=3 (Lambda = d(d-1)h/2; the potential of run_sds.py), static coordinates  g_tt = -(1-h r^2), g_ij = delta_ij + x_i x_j h/(1-h r^2).
With Lambda the operators that vanish on shell are O_R - d(d+1)h int dtau and O_V + d h int dtau; the background solution is shifted by the same contact term as without Lambda, and in temporal
gauge int dtau has no second variation.  Part II now contains the second variation of -2 Lambda sqrt(-g) as well.  I+II must vanish.
usage: sds_operators.py [d]      d odd (default 3; 15 s)"""
import sys, os, time; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from graviton_operators import *
class DeSitter(Contact):
    def __init__(s, d): super().__init__(d, 'E', {}); s.T = s.T[:1]; s.N = [fmpq(1)]             # one 'tide' variable e0 = h
    def fields(s):                                      # through order h^2: N^2 = 1-h r^2 ;  g_ij = exp(-2U/(d-2)) (delta_ij+h_ij)
        d, x, h = s.d, s.x, s.e[0]; r2 = sum((t*t for t in x), 0*s.u); U = {(0,0,1,0): -h*r2/2, (0,0,2,0): -h**2*r2**2/4}; W = s.expo(U, fmpq(2, d-2))
        g = lambda i, j: add({(0,0,0,0): s.u} if i == j else {}, {(0,0,1,0): h*x[i]*x[j], (0,0,2,0): h**2*r2*x[i]*x[j]})
        return U, [{} for _ in range(d)], [[add(mul(W, g(i, j)), {(0,0,0,0): s.u} if i == j else {}, -1) for j in range(d)] for i in range(d)]
    def eh(s, z):                                       # GammaGamma Lagrangian - 2 Lambda sqrt(-g), Lambda = d(d-1)h/2
        X, sg, Gam, tr = s.curvature(s.metric(z)); R = range(s.d+1); tot = {(3, n, m+1, j): p*s.e[0]*(2*s.d*(s.d-1)) for (q, n, m, j), p in sg.items() if q == 3 and m < 2}
        for m in R:
            for n in range(m, s.d+1):
                q = total([mul(Gam[a][m][b], Gam[b][n][a]) for a in R for b in R]+[scal(mul(Gam[a][m][n], tr[a]), -1) for a in R]); tot = add(tot, mul(mul(sg, X[m][n]), q, 3), -2*(1 if m == n else 2))
        return {k[1:]: p for k, p in tot.items() if k[1] <= 1}
def on_shell(d):                                        # R_mn = d h g_mn through order h^2
    G = DeSitter(d); g = G.metric(None); bg = [[{k: p for k, p in q.items() if k[0] == 0} for q in r] for r in g]; X, sg, Gam, tr = G.curvature(bg); R = range(d+1)
    for m in R:
        for n in range(m, d+1):
            ric = total([G.dx(Gam[a][m][n], a) for a in R]+[scal(G.dx(tr[m], n), -1)]+[mul(tr[b], Gam[b][m][n]) for b in R]+[scal(mul(Gam[a][n][b], Gam[b][m][a]), -1) for a in R for b in R])
            if add(ric, {(q, k, t+1, j): p*G.e[0]*d for (q, k, t, j), p in bg[m][n].items() if t < 2}, -1): return False
    return True
if __name__ == '__main__':
    d = int(sys.argv[1]) if len(sys.argv) > 1 else 3; t0 = time.time(); assert d % 2 and on_shell(d); G = DeSitter(d); a_R = fmpq(-2, d-1); a_V = fmpq(1, d-1)
    for name, z in (('R', [-a_R]+[a_R]*d), ('V', [1-a_V]+[a_V]*d)):
        v = G.finish(G.eh(z)); o = G.op(name); base = {k: p for k, p in v.items() if k[0] == 0}; LII = Loop(G, {**base, **{k: p for k, p in v.items() if k[0] == 1}}); LI = Loop(G, {**base, **o})
        for lab, ws in (('flat space        ', [((1,0),)]), ('de Sitter, order h^2', None)):
            I, II = LI.energy(ws=ws), LII.energy(ws=ws); print('d=%d  O_%s  %s:  I = %.15f   II = %.15f   I+II = %.1e   (%.0fs)' % (d, name, lab, float(I), float(II), float(I+II), time.time()-t0), flush=True); assert abs(float(I+II)) < 1e-25
