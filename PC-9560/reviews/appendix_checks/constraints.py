"""Independent constraint evaluator (shares no code with the author's scripts).
Input: components of g with first and second derivatives, K with first derivatives, at one point,
in arbitrary coordinates.  Output: 16 pi mu, 8 pi J_i (covector), R, tr K, |K|^2, Christoffel symbols."""
import numpy as np

def christoffel(g, dg):
    # dg[c,a,b] = d_c g_ab
    gi = np.linalg.inv(g)
    low = 0.5 * (np.einsum('adb->dab', dg) + np.einsum('bda->dab', dg) - dg)   # low[d,a,b]
    return gi, np.einsum('cd,dab->cab', gi, low), low

def scalar_curvature(g, dg, ddg):
    # Riemann through  R_abcd = 1/2( d_b d_c g_ad + d_a d_d g_bc - d_a d_c g_bd - d_b d_d g_ac ) + g(G,G) - g(G,G)
    gi, G, low = christoffel(g, dg)
    n = g.shape[0]
    d2 = 0.5 * (np.einsum('bcad->abcd', ddg) + np.einsum('adbc->abcd', ddg)
                - np.einsum('acbd->abcd', ddg) - np.einsum('bdac->abcd', ddg))
    q = np.einsum('ebc,ead->abcd', low, G) - np.einsum('ebd,eac->abcd', low, G)
    Rm = d2 + q                            # R_abcd with R_abab<0? sign fixed below by the round sphere test
    Ric = np.einsum('ac,abcd->bd', gi, Rm)
    return np.einsum('bd,bd->', gi, Ric), G, gi

def constraints(g, dg, ddg, K, dK):
    R, G, gi = scalar_curvature(g, dg, ddg)
    trK = np.einsum('ab,ab->', gi, K)
    K2 = np.einsum('ac,bd,ab,cd->', gi, gi, K, K)
    DK = dK - np.einsum('eca,eb->cab', G, K) - np.einsum('ecb,ae->cab', G, K)     # nabla_c K_ab
    divK = np.einsum('ca,cab->b', gi, DK)
    dtr = np.einsum('ab,cab->c', gi, DK)
    J = divK - dtr
    return R + trK ** 2 - K2, J, R, trK, K2, G, gi

if __name__ == '__main__':
    # sign test: round S^3 in stereographic coordinates, R = 6
    x = np.array([0.3, -0.2, 0.5]); s = x @ x; n = 3
    f = lambda s: 4 / (1 + s) ** 2; f1 = lambda s: -8 / (1 + s) ** 3; f2 = lambda s: 24 / (1 + s) ** 4
    I = np.eye(3)
    g = f(s) * I
    dg = np.einsum('c,ab->cab', 2 * x * f1(s), I)
    ddg = np.einsum('cd,ab->cdab', 2 * I * f1(s) + 4 * np.outer(x, x) * f2(s), I)
    print('R(S^3) =', scalar_curvature(g, dg, ddg)[0])
