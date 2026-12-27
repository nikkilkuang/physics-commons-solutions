"""Check 10: identities of Appendix A, 60-digit jet arithmetic with random fields.
(a) (A.2):  2 S(Y,W) = - div Y <Y,W> - Y^i Y^j nabla_i W_j - (1/2) div W |Y|^2 + div( <Y,W> Y + |Y|^2 W / 2 ),  S = L_Y g / 2
(b) (A.3) before integration:  |L_Z g|^2 / 2 = |nabla Z|^2 + (div Z)^2 - Ric(Z,Z) + div( nabla_Z Z - (div Z) Z )
(c) scaling: with K^ = c K, g^ = g and derivatives multiplied by c,  c^2 Psi(K,g) = Psi(K^,g^);
    then (A.11): psi(p) phi(p)^{3/2} psi^{-2} [Psi(b + psi^2 Phi u) - Psi(b)] against its scaled form
(d) (A.1): <P_0^*(Y,N),(Q,h)> - (Y^i J'_i + N rho') is a divergence, tested as: rho'-J' pairing minus [first row . Q + second row . h] = d_i B^i
    with first row alpha(L_Y g - 2 N K) and the B^i that corresponds to (2.9); the h-row is tested through the KID e_1, e_2 = 0 and its N,Y symbol."""
import random
import mpmath as mp
from jets import *
random.seed(301073)
rq = lambda lo, hi: mp.mpf(random.randint(int(lo*1000), int(hi*1000)))/1000
R3 = range(3); tol = mp.mpf(10)**(-45); Z0 = T.const(0); half = mp.mpf(1)/2


def rand(y, scale=1):
    f = T.const(rq(-1, 1)*scale); dy = [y[i]-y[i].c[0] for i in R3]
    for i in R3:
        f = f+rq(-1, 1)*scale*dy[i]
        for j in range(i, 3):
            f = f+rq(-1, 1)*scale*dy[i]*dy[j]
    return f


def rand_metric(y):
    g = [[None]*3 for _ in R3]
    for i in R3:
        for j in range(i, 3):
            g[i][j] = g[j][i] = (T.const(1) if i == j else Z0)+rand(y, mp.mpf(1)/8)
    return g


S = lambda it: sum(it, Z0)
worst = [mp.mpf(0)]*2
for _ in range(5):
    y = point(rq(0, 1), rq(0, 1), rq(0, 1)); g = rand_metric(y)
    R, G, Rc, gi = ricci_scalar(g); sg = det3(g)**half
    Y = [rand(y) for _ in R3]; W = [rand(y) for _ in R3]
    low = lambda V: [S(g[i][k]*V[k] for k in R3) for i in R3]
    dot = lambda A, B: S(g[i][j]*A[i]*B[j] for i in R3 for j in R3)
    nab = lambda V: [[V[j].d(i)+S(G[j][i][k]*V[k] for k in R3) for j in R3] for i in R3]      # nab[i][j] = nabla_i V^j
    div = lambda V: S((sg*V[i]).d(i) for i in R3)/sg
    nY, nW = nab(Y), nab(W); Yl, Wl = low(Y), low(W)
    lie = [[S(nY[i][k]*g[k][j]+nY[j][k]*g[k][i] for k in R3) for j in R3] for i in R3]
    lhs = S(lie[i][j]*Y[i]*W[j] for i in R3 for j in R3)
    YW, YY = dot(Y, W), dot(Y, Y)
    rhs = -div(Y)*YW-S(Y[i]*nW[i][j]*Yl[j] for i in R3 for j in R3)-half*div(W)*YY+div([YW*Y[i]+half*YY*W[i] for i in R3])
    worst[0] = max(worst[0], abs((lhs-rhs).e_part(0)))
    up = lambda A: [[S(gi[i][k]*gi[j][l]*A[k][l] for k in R3 for l in R3) for j in R3] for i in R3]
    lu = up(lie); lhs = half*S(lie[i][j]*lu[i][j] for i in R3 for j in R3)
    nYl = [[S(nY[i][k]*g[k][j] for k in R3) for j in R3] for i in R3]; nYu = up(nYl)
    n2 = S(nYl[i][j]*nYu[i][j] for i in R3 for j in R3); dY = div(Y)
    flux = [S(Y[j]*nY[j][i] for j in R3)-dY*Y[i] for i in R3]
    rhs = n2+dY*dY-S(Rc[i][j]*Y[i]*Y[j] for i in R3 for j in R3)+div(flux)
    worst[1] = max(worst[1], abs((lhs-rhs).e_part(0)))
print("10a. identity (A.2):", mp.nstr(worst[0], 3), worst[0] < tol)
print("10b. identity (A.3):", mp.nstr(worst[1], 3), worst[1] < tol)


def Psi(K, g):
    """(J_i, rho) of (2.1) from K_ij, g_ij"""
    R, G, Rc, gi = ricci_scalar(g)
    trK = S(gi[i][j]*K[i][j] for i in R3 for j in R3)
    Ku = [[S(gi[i][k]*gi[j][l]*K[k][l] for k in R3 for l in R3) for j in R3] for i in R3]
    rho = R-S(K[i][j]*Ku[i][j] for i in R3 for j in R3)+trK*trK
    J = []
    for i in R3:
        s = 2*trK.d(i)
        for j in R3:
            for k in R3:
                dK = K[i][j].d(k)-S(G[l][k][i]*K[l][j]+G[l][k][j]*K[i][l] for l in R3)
                s = s-2*gi[j][k]*dK
        J.append(s)
    return J+[rho]


def rescale(f, c):
    """Taylor number of zeta -> f(p + c zeta)"""
    return T([v*c**(m[0]+m[1]+m[2]) for m, v in zip(MONO, f.c)])


worst = [mp.mpf(0)]*2
for _ in range(4):
    y = point(rq(0, 1), rq(0, 1), rq(0, 1)); g = rand_metric(y)
    K = [[None]*3 for _ in R3]
    for i in R3:
        for j in range(i, 3):
            K[i][j] = K[j][i] = rand(y)
    c = rq(0.1, 0.9); sc = lambda A, f=1: [[rescale(A[i][j], c)*f for j in R3] for i in R3]
    A = Psi(K, g); B = Psi(sc(K, c), sc(g))
    worst[0] = max([worst[0]]+[abs(c*c*A[q].e_part(0)-B[q].e_part(0)) for q in range(4)])
    # (A.11): u = T_0 y arbitrary; psi, phi arbitrary positive functions with values psi0, phi0 at p; c = lambda phi0
    lam = rq(0.1, 0.9); x = 0.4+rand(y, mp.mpf(1)/50); phi = x*x; psi = fn(x, lambda q: mp.exp(-1/q))
    phi0, psi0 = phi.c[0], psi.c[0]; c = lam*phi0; mu = psi0*mp.sqrt(phi0)
    u1 = [[None]*3 for _ in R3]; u2 = [[None]*3 for _ in R3]
    for i in R3:
        for j in range(i, 3):
            u1[i][j] = u1[j][i] = rand(y); u2[i][j] = u2[j][i] = rand(y)
    Kp = [[K[i][j]+psi*psi*phi*u1[i][j] for j in R3] for i in R3]; gp = [[g[i][j]+psi*psi*phi*phi*u2[i][j] for j in R3] for i in R3]
    P1, P0 = Psi(Kp, gp), Psi(K, g)
    lhs = [psi0*phi0**(mp.mpf(3)/2)*(P1[q]-P0[q]).e_part(0)/psi0**2 for q in range(4)]
    hat = lambda A: [[rescale(A[i][j], c)*(psi0*phi0**(mp.mpf(3)/2)) for j in R3] for i in R3]
    pr, fr = rescale(psi, c)*(1/psi0), rescale(phi, c)*(1/phi0)
    U1, U2 = hat(u1), hat(u2); Kh = [[rescale(K[i][j], c)*c for j in R3] for i in R3]; gh = [[rescale(g[i][j], c) for j in R3] for i in R3]
    Kq = [[Kh[i][j]+mu*lam*pr*pr*fr*U1[i][j] for j in R3] for i in R3]; gq = [[gh[i][j]+mu*pr*pr*fr*fr*U2[i][j] for j in R3] for i in R3]
    Q1, Q0 = Psi(Kq, gq), Psi(Kh, gh)
    rhs = [(Q1[q]-Q0[q]).e_part(0)/(mu*lam**2) for q in range(4)]
    worst[1] = max([worst[1]]+[abs(l-r)/(1+abs(l)) for l, r in zip(lhs, rhs)])
print("10c. scaling identity c^2 Psi(b) = Psi(b^):", mp.nstr(worst[0], 3), worst[0] < tol, "; (A.11):", mp.nstr(worst[1], 3), worst[1] < tol)

# (d) adjoint: random vacuum-free test needs the exact Kerr data (Psi(b_*) = 0). Compare with formula (2.4) of Chrusciel-Delay.
worst = [mp.mpf(0)]*2
for _ in range(2):
    y = point(rq(1.85, 9), rq(-0.8, 0.8), rq(0, 3)); g, P, N0, beta = kerr_data(mp.mpf(1), mp.mpf(3)/5, y)
    R, G, Rc, gi = ricci_scalar(g); sg = det3(g)**half
    Ku = [[P[i][j]/sg for j in R3] for i in R3]; K = [[S(g[i][k]*g[j][l]*Ku[k][l] for k in R3 for l in R3) for j in R3] for i in R3]
    Km = [[S(gi[i][k]*K[k][j] for k in R3) for j in R3] for i in R3]                             # K^i_j
    def Pstar(Y, N):                                                                            # (2.4) of the source, Y^i vector field
        nY = [[Y[j].d(i)+S(G[j][i][k]*Y[k] for k in R3) for j in R3] for i in R3]; Yl = [S(g[i][k]*Y[k] for k in R3) for i in R3]
        nYl = [[S(nY[i][k]*g[k][j] for k in R3) for j in R3] for i in R3]; dv = S(nY[i][i] for i in R3)
        trK = S(Km[i][i] for i in R3)
        first = [[nYl[i][j]+nYl[j][i]-2*dv*g[i][j]-2*N*K[i][j]+2*trK*N*g[i][j] for j in R3] for i in R3]
        dN = [N.d(i) for i in R3]; hN = [[dN[j].d(i)-S(G[k][i][j]*dN[k] for k in R3) for j in R3] for i in R3]
        lap = S(gi[i][j]*hN[i][j] for i in R3 for j in R3)
        nK = [[[K[i][j].d(l)-S(G[q][l][i]*K[q][j]+G[q][l][j]*K[i][q] for q in R3) for j in R3] for i in R3] for l in R3]   # nabla_l K_ij
        dK = [S(gi[p][q]*nK[p][q][l] for p in R3 for q in R3) for l in R3]
        KdY = S(Km[q][l]*nY[q][l] for q in R3 for l in R3)
        sec = [[dv*K[i][j]-S(Km[l][i]*nYl[j][l]+Km[l][j]*nYl[i][l] for l in R3)+KdY*g[i][j]-lap*g[i][j]+hN[i][j]
                + S((dK[l]*g[i][j]-nK[l][i][j])*Y[l] for l in R3)-N*Rc[i][j]+2*N*S(K[i][l]*Km[l][j] for l in R3)-2*N*trK*K[i][j]
                for j in R3] for i in R3]
        return first, sec
    # the two KIDs in the order (Y, N): e_1 = (-beta d_phi, N), e_2 = (-d_phi, 0)
    for Y, N in (([Z0, Z0, -beta], N0), ([Z0, Z0, T.const(-1)], Z0)):
        a1, a2 = Pstar(Y, N)
        worst[0] = max([worst[0]]+[abs(a1[i][j].e_part(0)) for i in R3 for j in R3]+[abs(a2[i][j].e_part(0)) for i in R3 for j in R3])
    # random (Y,N), random (Q,h): Y J' + N rho' - <P^*(Y,N),(Q,h)> = (1/sqrt g) d_i B^i with (2.9) for (N,-Y)
    Y = [rand(y) for _ in R3]; N = rand(y); e = T.var(3)
    Q = [[None]*3 for _ in R3]; h = [[None]*3 for _ in R3]
    for i in R3:
        for j in range(i, 3):
            Q[i][j] = Q[j][i] = rand(y); h[i][j] = h[j][i] = rand(y)
    pert = Psi([[K[i][j]+e*Q[i][j] for j in R3] for i in R3], [[g[i][j]+e*h[i][j] for j in R3] for i in R3])
    val = lambda f: f.e_part(0)
    lhs = sum(val(Y[i])*pert[i].e_part(1) for i in R3)+val(N)*pert[3].e_part(1)
    a1, a2 = Pstar(Y, N)
    a1u = [[S(gi[i][k]*gi[j][l]*a1[k][l] for k in R3 for l in R3) for j in R3] for i in R3]; a2u = [[S(gi[i][k]*gi[j][l]*a2[k][l] for k in R3 for l in R3) for j in R3] for i in R3]
    bulk = sum(val(a1u[i][j])*val(Q[i][j])+val(a2u[i][j])*val(h[i][j]) for i in R3 for j in R3)
    # variation p of P^{ij} = sqrt g (K^{ij} - tr K g^{ij}) in the direction (Q,h)
    ge = [[g[i][j]+e*h[i][j] for j in R3] for i in R3]; Ke = [[K[i][j]+e*Q[i][j] for j in R3] for i in R3]
    gie, De = inv3(ge); sge = De**half
    Kue = [[S(gie[i][k]*gie[j][l]*Ke[k][l] for k in R3 for l in R3) for j in R3] for i in R3]; tre = S(gie[i][j]*Ke[i][j] for i in R3 for j in R3)
    def ecoef(f):                                                                               # coefficient of e as a function of y
        c = [mp.mpf(0)]*len(MONO)
        for m, v in zip(MONO, f.c):
            if m[3] == 1: c[IDX[(m[0], m[1], m[2], 0)]] = v
        return T(c)
    p = [[ecoef(sge*(Kue[i][j]-tre*gie[i][j])) for j in R3] for i in R3]
    trh = S(gi[i][j]*h[i][j] for i in R3 for j in R3)
    nh = lambda k, i, j: h[i][j].d(k)-S(G[l][k][i]*h[l][j]+G[l][k][j]*h[i][l] for l in R3)
    Ym = [-Y[i] for i in R3]; B = []
    for i in R3:
        s = Z0
        for l in R3:
            s = s+sg*gi[i][l]*(N*(S(gi[j][k]*nh(k, j, l) for j in R3 for k in R3)-trh.d(l))+trh*N.d(l))
            s = s-sg*S(gi[i][k]*gi[l][q]*h[k][q] for k in R3 for q in R3)*N.d(l)
        for j in R3:
            for k in R3:
                s = s+2*Ym[j]*(p[i][k]*g[k][j]+P[i][k]*h[k][j])-Ym[i]*P[j][k]*h[j][k]
        B.append(s)
    rhs = bulk+val(S(B[i].d(i) for i in R3)/sg)
    worst[1] = max(worst[1], abs(lhs-rhs)/(1+abs(lhs)))
print("10d. (2.4) of Chrusciel-Delay annihilates e_1, e_2:", mp.nstr(worst[0], 3), worst[0] < tol,
      "; adjoint identity with the flux (2.9), random (Y,N,Q,h):", mp.nstr(worst[1], 3), worst[1] < tol)
