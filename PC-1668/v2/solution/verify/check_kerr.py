"""Checks 1-3: the Kerr slice is vacuum; the two KIDs annihilate the linearized constraints up to an explicit
divergence (this tests the KID equations and the flux formula (2.9) together); H and tr_S K on the coordinate spheres.
60-digit arithmetic, random rational points and random perturbation jets."""
import random
import mpmath as mp
from jets import *
random.seed(1668)
M, a = mp.mpf(1), mp.mpf(3)/5
tol = mp.mpf(10)**(-45)
rq = lambda lo, hi: mp.mpf(random.randint(int(lo*1000), int(hi*1000)))/1000
R3 = range(3)

worst = mp.mpf(0)
for _ in range(4):
    y = point(rq(1.81, 30), rq(-0.95, 0.95))
    g, P, N, beta = kerr_data(M, a, y)
    H, Mj = constraints(g, P)
    worst = max([worst, abs(H.e_part(0))] + [abs(m.e_part(0)) for m in Mj])
print("1. Kerr slice vacuum: max |H|, |M_j| =", mp.nstr(worst, 3), worst < tol)


def randfield(y):
    """random polynomial of degree 2 in the increments (value, first and second derivatives all random)"""
    f = T.const(rq(-2, 2)); dy = [y[i]-y[i].c[0] for i in R3]
    for i in R3:
        f = f + rq(-2, 2)*dy[i]
        for j in range(i, 3):
            f = f + rq(-2, 2)*dy[i]*dy[j]
    return f


def flux(g, P, h, p, lap, Y):
    """B^i = sqrt(g)[N(div h^i - d^i tr h) - h^{ij} d_j N + tr h d^i N] + 2 Y^j (p^{ik} g_kj + P^{ik} h_kj) - Y^i P^{kl} h_kl"""
    gi, D = inv3(g); sg = D**(mp.mpf(1)/2)
    _, G, _, _ = ricci_scalar(g)
    Z = T.const(0)
    def nabh(k, i, j):   # nabla_k h_ij
        s = h[i][j].d(k)
        for l in R3:
            s = s - G[l][k][i]*h[l][j] - G[l][k][j]*h[i][l]
        return s
    trh = sum((gi[i][j]*h[i][j] for i in R3 for j in R3), Z)
    out = []
    for i in R3:
        s = Z
        for l in R3:
            divh = sum((gi[j][k]*nabh(k, j, l) for j in R3 for k in R3), Z)
            s = s + sg*gi[i][l]*(lap*(divh - trh.d(l)) + trh*lap.d(l))
            for j in R3:
                hij = sum((gi[i][k]*gi[l][q]*h[k][q] for k in R3 for q in R3), Z) if j == l else None
                if hij is not None:
                    s = s - sg*hij*lap.d(l)
        for j in R3:
            for k in R3:
                s = s + 2*Y[j]*(p[i][k]*g[k][j] + P[i][k]*h[k][j]) - Y[i]*P[j][k]*h[j][k]
        out.append(s)
    return out


worst = [mp.mpf(0), mp.mpf(0)]
for _ in range(3):
    y = point(rq(1.82, 25), rq(-0.9, 0.9), rq(0, 6))
    g, P, N, beta = kerr_data(M, a, y)
    e = T.var(3)
    h = [[None]*3 for _ in R3]; p = [[None]*3 for _ in R3]
    for i in R3:
        for j in range(i, 3):
            h[i][j] = h[j][i] = randfield(y); p[i][j] = p[j][i] = randfield(y)
    ge = [[g[i][j] + e*h[i][j] for j in R3] for i in R3]; Pe = [[P[i][j] + e*p[i][j] for j in R3] for i in R3]
    H, Mj = constraints(ge, Pe)
    Z = T.const(0)
    for n, (lap, Y) in enumerate([(N, [Z, Z, beta]), (Z, [Z, Z, T.const(1)])]):
        lhs = lap.c[0]*H.e_part(1) + 2*sum(Y[j].c[0]*Mj[j].e_part(1) for j in R3)
        B = flux(g, P, h, p, lap, Y)
        rhs = sum(B[i].d(i).e_part(0) for i in R3)
        worst[n] = max(worst[n], abs(lhs-rhs)/(1+abs(lhs)))
print("2. N DH + 2 Y^j DM_j = div B for all variations, (N,Y) = (N, beta d_phi):", mp.nstr(worst[0], 3), worst[0] < tol)
print("   the same for (0, d_phi):", mp.nstr(worst[1], 3), worst[1] < tol)

# (2.7)-(2.9) with the explicit E^{ij} on a random background (not vacuum, not diagonal) and random (N, Y):
#   N H' + 2 Y^j M'_j - A^{ij} h_ij - D_ij p^{ij} - d_i B^i = 0
worst = mp.mpf(0)
for _ in range(2):
    y = [T.var(i, rq(-1, 1)) for i in R3]; Z = T.const(0); e = T.var(3)
    sym = lambda f: [[f(min(i, j), max(i, j)) for j in R3] for i in R3]
    small = {(i, j): randfield(y)*(mp.mpf(1)/9) for i in R3 for j in range(i, 3)}
    g = sym(lambda i, j: small[i, j]+(3 if i == j else 0))
    fields = [{(i, j): randfield(y) for i in R3 for j in range(i, 3)} for _ in range(3)]
    P, h, p = [sym(lambda i, j, f=f: f[i, j]) for f in fields]
    lap, Y = randfield(y), [randfield(y) for _ in R3]
    H, Mj = constraints([[g[i][j]+e*h[i][j] for j in R3] for i in R3], [[P[i][j]+e*p[i][j] for j in R3] for i in R3])
    lhs = lap.c[0]*H.e_part(1)+2*sum(Y[j].c[0]*Mj[j].e_part(1) for j in R3)
    B = flux(g, P, h, p, lap, Y); divB = sum(B[i].d(i).e_part(0) for i in R3)
    R, G, Rc, gi = ricci_scalar(g); sg = det3(g)**(mp.mpf(1)/2); val = lambda t: t.c[0]
    gv = [[val(g[i][j]) for j in R3] for i in R3]; giv = [[val(gi[i][j]) for j in R3] for i in R3]; s0 = val(sg)
    Pv = [[val(P[i][j]) for j in R3] for i in R3]
    trP = sum(gv[i][j]*Pv[i][j] for i in R3 for j in R3)
    Pm = [[sum(Pv[i][k]*gv[k][j] for k in R3) for j in R3] for i in R3]                 # P^i_j
    PPup = [[sum(Pm[i][k]*Pv[k][j] for k in R3) for j in R3] for i in R3]               # P^{ik} P_k^j
    PP = sum(Pm[i][j]*Pm[j][i] for i in R3 for j in R3)
    up = lambda S: [[sum(giv[i][k]*giv[j][l]*S[k][l] for k in R3 for l in R3) for j in R3] for i in R3]
    Ricup = up([[val(Rc[i][j]) for j in R3] for i in R3])
    E = [[-s0*(Ricup[i][j]-val(R)*giv[i][j]/2)+(trP*Pv[i][j]-2*PPup[i][j])/s0-giv[i][j]*(trP**2/2-PP)/(2*s0) for j in R3] for i in R3]
    hess = [[val(lap.d(i).d(j))-sum(val(G[k][i][j])*val(lap.d(k)) for k in R3) for j in R3] for i in R3]
    Hup = up(hess); lapl = sum(giv[i][j]*hess[i][j] for i in R3 for j in R3)
    dY = [[val(Y[i].d(k)) for k in R3] for i in R3]                                     # d_k Y^i
    LYP = [[sum(val(Y[k])*val(P[i][j].d(k))+Pv[i][j]*dY[k][k]-Pv[k][j]*dY[i][k]-Pv[i][k]*dY[j][k] for k in R3) for j in R3] for i in R3]
    LYg = [[sum(val(Y[k])*val(g[i][j].d(k))+gv[k][j]*dY[k][i]+gv[i][k]*dY[k][j] for k in R3) for j in R3] for i in R3]
    Pdn = [[sum(gv[i][k]*Pm[k][j] for k in R3) for j in R3] for i in R3]
    Kdn = [[(Pdn[i][j]-trP*gv[i][j]/2)/s0 for j in R3] for i in R3]
    N0 = val(lap); tot = lhs-divB
    for i in R3:
        for j in R3:
            tot -= (s0*(Hup[i][j]-giv[i][j]*lapl)+N0*E[i][j]+LYP[i][j])*val(h[i][j])
            tot -= (-2*N0*Kdn[i][j]-LYg[i][j])*val(p[i][j])
    worst = max(worst, abs(tot)/(1+abs(lhs)))
print("2'. (2.7)-(2.9) with the explicit E^{ij}, random background and random (N, Y):", mp.nstr(worst, 3), worst < tol)

worst = mp.mpf(0)
for _ in range(4):
    r0, z0 = rq(1.81, 30), rq(-0.95, 0.95); y = point(r0, z0)
    A1, A2, X, N, beta = kerr_fields(M, a, y)
    area = (A2*X*X)**(mp.mpf(1)/2)
    Hm = area.d(0).c[0]/area.c[0]/mp.sqrt(A1.c[0])
    Del = r0*r0-2*r0+a*a; Sig = r0**2+a*a*z0**2; D = (r0**2+a*a)**2-a*a*Del*(1-z0**2)
    dD = 4*r0*(r0**2+a*a)-a*a*(2*r0-2)*(1-z0**2)
    worst = max(worst, abs(Hm-mp.sqrt(Del/Sig)*dD/(2*D)))
print("3. H(S_r) = sqrt(Delta/Sigma) d_r D/(2 D):", mp.nstr(worst, 3), worst < tol)
