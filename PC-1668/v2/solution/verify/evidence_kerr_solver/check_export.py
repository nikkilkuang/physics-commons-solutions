"""Independent check of case V of kerr_solver.py: are the exported data vacuum?

Input: the VALUES of g_ij and K_ij at the nodes (r, z), written by kerr_solver.py with EXPORT=<file.npz>. Nothing else is used from the solver: all
derivatives are computed here from these values, by differentiating the interpolation polynomials (in r on each element, in z on all nodes), and the
constraints are written with explicit Christoffel symbols and K^i_j. Also checked: near the two ends of the shell the data are exact Kerr slices with
the masses 1 and 'mass' and the same m*a.

usage: python3 check_export.py <file.npz>"""
import sys
import numpy as np
d = np.load(sys.argv[1]); r, z = d['r'], d['z']; ne, ng = r.shape; nz = len(z); R3 = range(3)


def dmat(x):
    """differentiation matrix of polynomial interpolation at the nodes x (barycentric weights computed with scaled products)"""
    n = len(x); c = 4/(x.max()-x.min()); w = np.array([1/np.prod(c*(x[i]-np.delete(x, i))) for i in range(n)])
    D = np.array([[0 if i == j else w[j]/w[i]/(x[i]-x[j]) for j in range(n)] for i in range(n)])
    return D-np.diag(D.sum(axis=1))


Dz = dmat(z); Dr = np.array([dmat(q) for q in r]); s2 = 1-z*z
# regular factors at the poles: g_zz = G_zz/(1-z^2), g_phiphi = (1-z^2) G_phiphi, and components with one phi index carry (1-z^2)
pw = np.array([[0, 0, 1], [0, -1, 1], [1, 1, 1]])


def dr(f): return np.einsum('eab,ebk->eak', Dr, f)
def dz(f): return f@Dz.T


def deriv(T):
    """[k][i][j] = d_k T_ij for k = r, z, phi"""
    out = np.zeros((3,)+T.shape)
    for i in R3:
        for j in R3:
            q = pw[i][j]; G = T[i, j]/s2**q
            out[0, i, j] = dr(T[i, j]); out[1, i, j] = dz(G)*s2**q+G*q*(-2*z)*s2**(q-1.0)
    return out


def constraints(g, K):
    gi = np.moveaxis(np.linalg.inv(np.moveaxis(g, (0, 1), (-2, -1))), (-2, -1), (0, 1)); dg = deriv(g)
    low = 0.5*(np.einsum('jli...->lij...', dg)+np.einsum('ilj...->lij...', dg)-dg)                    # Gamma_{l,ij}: 1/2 (d_j g_li + d_i g_lj - d_l g_ij)
    Gam = np.einsum('kl...,lij...->kij...', gi, low)
    # derivatives of Gamma: from d Gamma^k_ij = g^{kl}(d low_{l,ij} - d g_{lm} Gamma^m_ij), with second derivatives of g
    ddg = np.zeros((3, 3)+g.shape)
    for i in R3:
        for j in R3:
            q = pw[i][j]; G = g[i, j]/s2**q; f0, f1, f2 = s2**q, q*(-2*z)*s2**(q-1.0), q*(-2.0)*s2**(q-1.0)+q*(q-1.0)*4*z*z*s2**(q-2.0)
            ddg[0, 0, i, j] = dr(dr(g[i, j])); ddg[0, 1, i, j] = ddg[1, 0, i, j] = dr(dg[1, i, j]); ddg[1, 1, i, j] = dz(dz(G))*f0+2*dz(G)*f1+G*f2
    dlow = 0.5*(np.einsum('ajli...->alij...', ddg)+np.einsum('ailj...->alij...', ddg)-np.einsum('alij...->alij...', ddg))
    dGam = np.einsum('kl...,alij...->akij...', gi, dlow-np.einsum('alm...,mij...->alij...', dg, Gam))
    Ric = np.einsum('kkij...->ij...', dGam)-np.einsum('jkik...->ij...', dGam)+np.einsum('kkl...,lij...->ij...', Gam, Gam)-np.einsum('kjl...,lik...->ij...', Gam, Gam)
    M = np.einsum('ik...,kj...->ij...', gi, K); tr = np.einsum('ii...->...', M)                       # K^i_j
    rho = np.einsum('ij...,ij...->...', gi, Ric)-np.einsum('ij...,ji...->...', M, M)+tr**2
    dK = deriv(K); dtr = np.einsum('ij...,aij...->a...', gi, dK)-np.einsum('ik...,akl...,lj...,ij...->a...', gi, dg, gi, K)
    DK = dK-np.einsum('lki...,lj...->kij...', Gam, K)-np.einsum('lkj...,il...->kij...', Gam, K)
    J = 2*(dtr-np.einsum('jk...,kij...->i...', gi, DK))
    e = 1/np.sqrt(np.array([g[i, i] for i in R3]))
    return np.sqrt(((J*e)**2).sum(axis=0)+rho**2)


def kerr(m, a):
    rr = r[..., None]; Sg = rr**2+a*a*z*z; De = rr**2-2*m*rr+a*a; DD = (rr**2+a*a)*Sg+2*m*a*a*rr*s2
    g = np.zeros((3, 3, ne, ng, nz)); K = np.zeros_like(g)
    g[0, 0], g[1, 1], g[2, 2] = Sg/De, Sg/s2, DD*s2/Sg
    N = np.sqrt(Sg*De/DD); DDr = 2*rr*Sg+(rr**2+a*a)*2*rr+2*m*a*a*s2; DDz = (rr**2+a*a)*2*a*a*z-4*m*a*a*rr*z
    K[0, 2] = K[2, 0] = -g[2, 2]/(2*N)*(-2*m*a)*(1/DD-rr*DDr/DD**2); K[1, 2] = K[2, 1] = -g[2, 2]/(2*N)*(2*m*a*rr*DDz/DD**2)
    return g, K


new, old = constraints(d['g'], d['K']), constraints(d['g_base'], d['K_base'])
gk, Kk = kerr(1.0, 0.6)
floor = constraints(gk, Kk)
zone = lambda a, b: (r.min(axis=1) > a) & (r.max(axis=1) < b)
print('mass of the outer end 1 %+.6e, perturbation %g' % (d['mass']-1, d['amp']))
print('max |Psi| from the values alone (orthonormal frame):')
for a, b in ((1.95, 2.2), (2.2, 5), (5, 10), (10, 21.4), (21.4, 21.8)):
    q = zone(a, b)
    print('   %5.2f < r < %5.2f: base data %.2e, corrected data %.2e;   exact Kerr (rounding level of this check) %.1e' % (a, b, old[q].max(), new[q].max(), floor[q].max()))
g1, K1 = kerr(float(d['mass']), float(d['a']))
dist = lambda q, g, K: max(np.abs((d['g']-g)[:, :, q]).max(), np.abs((d['K']-K)[:, :, q]).max())
print('distance to the exact Kerr slices on the first and the last element (largest difference of a component): %.1e (mass 1), %.1e (outer mass; components up to %.0f)'
      % (dist([0], gk, Kk), dist([ne-1], g1, K1), np.abs(d['g'][:, :, ne-1]).max()))
