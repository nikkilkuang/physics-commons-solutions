"""r^2, K_0^2, |Riem|_+^2 from the data of ops_d.Geo in a constant commuting frame of the orbits.
S_i=(1/2) d_i G;  g(nabla_X Y,d_i) = -S_i(X,Y) for constant orbit vectors.  Values (Taylor coefficient 0)."""
from rig import *
from ops_d import *

def adm_values(q):
    """q: Geo with q.riemann() done.  returns (r2, K2, Riem2) as arb"""
    c0 = lambda f: f.c[0]
    Gi = [[c0(q.Gi[a][b]) for b in range(3)] for a in range(3)]
    w = -Gi[0][0]
    n = [Gi[a][0]/w.sqrt() for a in range(3)]        # sign irrelevant (only squares are used)
    # Qs = projector on the angular plane = g^{-1}+n n ; rows/columns 0 vanish exactly
    Qs = [[Gi[a][b]+n[a]*n[b] if (a > 0 and b > 0) else arb(0) for b in range(3)] for a in range(3)]
    Q = [[Gi[a][b]+2*n[a]*n[b] for b in range(3)] for a in range(3)]
    H = [c0(q.H[0]), c0(q.H[1])]
    r2 = K2 = arb(0)
    for i in range(2):
        wv = [c0(q.w[i][a]) for a in range(3)]
        r2 = r2+H[i]*sum((Qs[a][b]*wv[a]*wv[b] for a in (1, 2) for b in (1, 2)), arb(0))/4
        Sn = [sum((c0(q.dG[i][a][b])*n[b] for b in range(3)), arb(0))/2 for a in range(3)]
        K2 = K2+H[i]*sum((Qs[a][b]*Sn[a]*Sn[b] for a in (1, 2) for b in (1, 2)), arb(0))
    # curvature
    # orbit^4: as a bilinear form on bivectors (3 independent bivectors)
    BV = [(0, 1), (0, 2), (1, 2)]
    # metric on bivectors: <e_a^e_b, e_c^e_d> = Q_ac Q_bd - Q_ad Q_bc ; sum over ordered index pairs = 2 * (sum over a<b)
    GB = [[Q[a][c]*Q[b][d]-Q[a][d]*Q[b][c] for (c, d) in BV] for (a, b) in BV]
    RB = [[c0(q.Rlow(a, b, c, d)) for (c, d) in BV] for (a, b) in BV]
    GBm = arb_mat(GB); RBm = arb_mat(RB)
    # |R|^2 over ordered pairs: R_{abcd}R_{a'b'c'd'}QQQQ = 4 * sum_{I,J,I',J'} R_IJ R_I'J' G_II' G_JJ'
    t = GBm*RBm*GBm*RBm.transpose()
    orb = 4*sum((t[i, i] for i in range(3)), arb(0))
    Qm = arb_mat(Q)
    mix = arb(0)
    for i in range(2):
        for j in range(2):
            R1 = arb_mat(3, 3, [c0(q.Raibj[(a, i, b, j)]) for a in range(3) for b in range(3)])
            t = Qm*R1*Qm*R1.transpose()
            mix = mix+4*H[i]*H[j]*sum((t[k, k] for k in range(3)), arb(0))
            if i != j:
                R2 = arb_mat(3, 3, [c0(q.Raibj[(a, i, b, j)])-c0(q.Raibj[(a, j, b, i)]) for a in range(3) for b in range(3)])
                t = Qm*R2*Qm*R2.transpose()
                mix = mix+2*H[i]*H[j]*sum((t[k, k] for k in range(3)), arb(0))
    two = 4*c0(q.R3434)**2*H[0]**2*H[1]**2
    return r2, K2, orb+mix+two
