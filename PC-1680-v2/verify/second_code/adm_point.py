"""Point values of the quantities of 5.1 from the raw metric, brute force: full 5x5 curvature (geom.py)
contracted with Q = g^{-1}+2 n n; K_0^2, r^2 from covariant derivatives (Christoffel symbols), not from (5.2).
Reference for the tests of my (C1) code."""
import sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from flint import arb, ctx
import geom
from tay import Ring, Jet
from psmetric import *
from test_metric import metric_jets
from data import *

def point_quantities(x, j, t):
    """returns P, r, K0^2, |Riem|_+, all arb"""
    g, p = metric_jets(x, j, t, 2)
    gi, det = geom.mat_inv_block(g)
    Gam = geom.christoffel(g, gi)
    Rm = geom.lower_first(g, geom.riemann_up(Gam))
    n5 = range(5)
    gv = [[g[a][b].c[0] for b in n5] for a in n5]
    giv = [[gi[a][b].c[0] for b in n5] for a in n5]
    k = [arb(0), arb(2), arb(-1), arb(0), arb(0)]
    P = sum((giv[a][b]*k[a]*k[b] for a in range(3) for b in range(3)), arb(0))
    # unit normal n^a = -g^{a0}/sqrt(-g^{00}) (future directed: n^0>0)
    w = (-giv[0][0]).sqrt()
    n = [-(giv[a][0])/w for a in n5]
    # as jets of degree 1 for the derivative of n
    wj = (-gi[0][0]).sqrt()
    nj = [-(gi[a][0]/wj) for a in n5]
    # nabla_c n^p = d_c n^p + Gam^p_{ca} n^a
    def nab(v, c, pp):
        s = v[pp].diff(c-3).c[0] if c >= 3 else arb(0)
        for a in n5: s = s+Gam[pp][c][a].c[0]*v[a].c[0]
        return s
    # Q
    Q = [[giv[a][b]+2*n[a]*n[b] for b in n5] for a in n5]
    # K(X,Y)=g(nabla_X n,Y): K_{ca}=g_{ap} nabla_c n^p ;  K0^2 = sum over i (merid), A(angular) = K_{iA}K_{iB} g^{ii} f^{AB}
    f = [[gv[1][1], gv[1][2]], [gv[1][2], gv[2][2]]]
    df = f[0][0]*f[1][1]-f[0][1]**2
    fi = [[f[1][1]/df, -f[0][1]/df], [-f[0][1]/df, f[0][0]/df]]
    K = [[sum((gv[a][pp]*nab(nj, c, pp) for pp in n5), arb(0)) for a in n5] for c in n5]
    K0sq = sum((giv[i][i]*fi[A][B]*K[i][1+A]*K[i][1+B] for i in (3, 4) for A in (0, 1) for B in (0, 1)), arb(0))
    asym = max(float(abs(K[i][1+A]-K[1+A][i]).abs_upper()) for i in (3, 4) for A in (0, 1))
    # r^2 = sum g(nabla_{k#} e_A, e_i)^2 ; nabla_{k#} m_A = k^c Gam^p_{cA}
    ku = [sum((giv[a][b]*k[b] for b in range(3)), arb(0)) for a in n5]
    Nm = [[sum((ku[c]*Gam[i][c][1+A].c[0] for c in range(3)), arb(0))*gv[i][i] for A in (0, 1)] for i in (3, 4)]
    r2 = sum((giv[3+i][3+i]*fi[A][B]*Nm[i][A]*Nm[i][B] for i in (0, 1) for A in (0, 1) for B in (0, 1)), arb(0))
    # |Riem|_+^2 : raise all indices with Q
    T = [[[[Rm[a][b][c][d].c[0] for d in n5] for c in n5] for b in n5] for a in n5]
    U = T
    for slot in range(4):
        V = [[[[arb(0)]*5 for _ in n5] for _ in n5] for _ in n5]
        for a in n5:
            for b in n5:
                for c in n5:
                    for d in n5:
                        idx = [a, b, c, d]
                        s = arb(0)
                        for e in n5:
                            if Q[idx[slot]][e].is_zero(): continue
                            i2 = list(idx); i2[slot] = e
                            s = s+Q[idx[slot]][e]*U[i2[0]][i2[1]][i2[2]][i2[3]]
                        V[a][b][c][d] = s
        U = V
    R2 = sum((T[a][b][c][d]*U[a][b][c][d] for a in n5 for b in n5 for c in n5 for d in n5), arb(0))
    # purely spatial part etc. for the check of (5.5): |S|^2 = sum with h = g^{-1}+n n
    return P, r2, K0sq, R2, asym

if __name__ == '__main__':
    ctx.dps = 40
    t = t_of_sigma(fmpq(55, 100))
    for z1, z2 in ((0, 0), (.18, .3), (-.18, .3), (.18, -.3), (-.18, -.3)):
        x = arb(XC)+arb(F33)*z1; j = arb(JC)+arb(F44)*z2
        P, r2, K2, R2, asym = point_quantities(x, j, t)
        r = r2.sqrt(); Rn = R2.sqrt()
        e = 4*r+(12*K2+2*Rn)/N
        print('z=(%.2f,%.2f) P=%s r=%s K0=%s |Riem|_+=%s e=%s ratio=%s asym %.1e' % (z1, z2, P.str(6), r.str(6), K2.sqrt().str(6), Rn.str(6), e.str(6), (e/(N*P)).str(5), asym))
