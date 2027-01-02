# N.(4.1) with its boundary term, and the integration by parts for nabla^2 w in Lemma I1 (iv), on the same corner example.
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'review_partI_base.py')).read())
def geo(P, inM):
    g, s, u, rho, Xa, Xb = setup(P, inM)
    G = np.stack([np.stack([g[i][j].v for j in range(3)], -1) for i in range(3)], 1)
    dG = np.stack([np.stack([g[i][j].d for j in range(3)], -1) for i in range(3)], 2)
    ddG = np.stack([np.stack([g[i][j].h for j in range(3)], -1) for i in range(3)], 3)
    gi = np.linalg.inv(G); sq = np.sqrt(np.linalg.det(G))
    low = .5 * (E('nilj->nlij', dG) + E('njli->nlij', dG) - E('nlij->nlij', dG))
    dlow = .5 * (E('nmilj->nmlij', ddG) + E('nmjli->nmlij', ddG) - E('nmlij->nmlij', ddG))
    Gam = E('nkl,nlij->nkij', gi, low); dgi = -E('nka,nmab,nbl->nmkl', gi, dG, gi)
    dGam = E('nmkl,nlij->nmkij', dgi, low) + E('nkl,nmlij->nmkij', gi, dlow)
    Ric = E('niijk->nkj', dGam) - E('njiik->nkj', dGam) + E('niim,nmjk->nkj', Gam, Gam) - E('nijm,nmik->nkj', Gam, Gam)
    A, B = (np.stack([c.v for c in X], -1) for X in (Xa, Xb))
    nA = np.stack([c.d for c in Xa], 1) + E('nkil,nl->nki', Gam, A); nB = np.stack([c.d for c in Xb], 1) + E('nkil,nl->nki', Gam, B)
    hU = u.h - E('nkij,nk->nij', Gam, u.d)
    bulk = E('nii->n', nA) * E('njj->n', nB) - E('nki,nik->n', nA, nB)
    RicAB = E('nij,ni,nj->n', Ric, A, B)
    # weight Y(l) replaced by rho: int_M rho nabla^2u(A,B) = -int_S rho <A,nu><du,B> - int_M { <du,B> div(rho A) + rho <du, nabla_A B> }
    hess = rho.v * E('nij,ni,nj->n', hU, A, B)
    ibp = E('ni,ni->n', u.d, B) * (rho.v * E('nii->n', nA) + E('ni,ni->n', rho.d, A)) + rho.v * E('nk,nki,ni->n', u.d, nB, A)
    return [q * sq for q in (bulk, RicAB, hess, ibp)]
def sph(nt, nf):
    c, wc = np.polynomial.legendre.leggauss(nt); f = 2 * np.pi * np.arange(nf) / nf
    C, F = np.meshgrid(c, f, indexing='ij'); W = np.repeat(wc[:, None], nf, 1) * 2 * np.pi / nf; S_ = np.sqrt(1 - C**2)
    return np.stack([S_ * np.cos(F), S_ * np.sin(F), C], -1).reshape(-1, 3), W.ravel()
D, W = sph(20, 40); nr = 14
def vol(a, b, inM):
    t, w = np.polynomial.legendre.leggauss(nr); R = (b - a) / 2 * t + (a + b) / 2; w = w * (b - a) / 2
    P = (R[:, None, None] * D[None]).reshape(-1, 3); ww = (w[:, None] * R[:, None]**2 * W[None]).ravel()
    return [np.sum(ww * q) for q in geo(P, inM)]
M, Bb = vol(1, 2, True), vol(0, 1, False)
g, s, u, rho, Xa, Xb = setup(D, True)
S = .5 * np.stack([np.stack([s[i][j].v for j in range(3)], -1) for i in range(3)], 1)
A, B = (np.stack([c.v for c in X], -1) for X in (Xa, Xb))
SAB = np.sum(W * E('nij,ni,nj->n', S, A, B))
print('N.(4.1): left', M[0] + Bb[0], ' int_M Ric(X,Y)', M[1], ' int_S S(X,Y)', SAB, ' left - (Ric - S) =', M[0] + Bb[0] - (M[1] - SAB))
bd = np.sum(W * rho.v * np.sum(A * D, 1) * np.sum(u.d * B, 1))
print('hessian by parts: left', M[2], ' right', -bd - M[3], ' diff', M[2] + bd + M[3])
