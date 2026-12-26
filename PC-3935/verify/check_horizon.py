"""Corollary 9.3: the expansions (14.15), (14.16) and those used in the proof of part (c), with independent code.
This program was written by a reviewing run (only this text, the names of the checks and the choice of seeds were changed afterwards).

Exact power series of (g,u) at a horizon with ARBITRARY metric q0 = e^{2f}(dx^2+dy^2), f = random polynomial of degree 6 with f(0) = 0:
own recursion for (u, q_s) (integral form of the two equations of 1.1, kappa = 1), then a separate three-dimensional curvature
computation (Christoffel symbols of ds^2+q_s in the coordinates (s,x,y)).  Everything over QQ, truncated in s and in (x,y).
Checked at the point x = y = 0 (k = K-Lam/3):
  (A) all six components of Hess u = u(Ric - Lam g), up to the order of the truncation
  (B) u = s-(K/6)s^3+..., q_2 = (K-Lam)/2 q0, (q_4)_0 = (Hess K)_0/48
  (C) (14.15) with the stated orders of the error terms
  (D) (14.16): the discriminant of the characteristic polynomial of E is (81/4) k^4 tau^2 s^4 + O(s^6), tau^2 = -det T;
      four wrong coefficients in place of 4/(3k) must fail
  (E) for 9.3 (c): |E|^2, H_u^2, K_u and the trace-free second fundamental form of the surfaces {u = const}
usage: python3 check_horizon.py [seeds]     (default 2 3 4, about 60 s)"""
import sys, random
from sympy import QQ, ring
R, s, x, y = ring("s,x,y", QQ)
NS, NX = 7, 6                       # s-degree, (x,y)-degree kept


def tr(p, ns=None, nx=NX):
    ns = NS if ns is None else ns
    return R.from_dict({m: c for m, c in p.items() if m[0] <= ns and m[1]+m[2] <= nx})


def mul(a, b): return tr(a*b)


def inv(a):
    c = a.coeff(1); assert c != 0
    z = R(1) - a*(QQ(1)/c); z = tr(z); r = R(1); p = R(1)
    for _ in range(NS+NX+2):
        p = mul(p, z)
        if p == 0: break
        r = r+p
    return r*(QQ(1)/c)


def exps(a):                        # a(0) = 0
    r = R(1); p = R(1); n = 0
    while True:
        n += 1; p = mul(p, a)*(QQ(1)/n)
        if p == 0: return r
        r = r+p


def integ(p): return R.from_dict({(m[0]+1, m[1], m[2]): c/QQ(m[0]+1) for m, c in p.items() if m[0]+1 <= NS})
def divs(p): assert all(m[0] >= 1 for m in p); return R.from_dict({(m[0]-1, m[1], m[2]): c for m, c in p.items()})
def D(p, v): return p.diff(v)
def at(p): return {m[0]: c for m, c in p.items() if m[1] == m[2] == 0}      # restriction to x = y = 0 as a dict in s


def mm(A, B): n = len(A); return [[tr(sum((A[i][k]*B[k][j] for k in range(n)), R(0))) for j in range(n)] for i in range(n)]


def inv2(q):
    d = inv(mul(q[0][0], q[1][1])-mul(q[0][1], q[0][1])); return [[mul(q[1][1], d), -mul(q[0][1], d)], [-mul(q[0][1], d), mul(q[0][0], d)]]


def christ(g, gi, X):
    n = len(X); low = [[[(D(g[l][j], X[k])+D(g[l][k], X[j])-D(g[j][k], X[l]))*QQ(1, 2) for k in range(n)] for j in range(n)] for l in range(n)]
    return [[[tr(sum((gi[i][l]*low[l][j][k] for l in range(n)), R(0))) for k in range(n)] for j in range(n)] for i in range(n)]


def ricci(G, X):
    n = len(X); out = [[None]*n for _ in range(n)]
    for j in range(n):
        for k in range(j, n):
            t = R(0)
            for i in range(n):
                t += D(G[i][j][k], X[i])-D(G[i][j][i], X[k])
                for l in range(n): t += mul(G[i][i][l], G[l][j][k])-mul(G[i][k][l], G[l][j][i])
            out[j][k] = out[k][j] = tr(t)
    return out


def hess(w, G, X): n = len(X); return [[tr(D(D(w, X[i]), X[j])-sum((G[k][i][j]*D(w, X[k]) for k in range(n)), R(0))) for j in range(n)] for i in range(n)]


def solve(f, L):
    e2f = exps(2*f); q0 = [[e2f, R(0)], [R(0), e2f]]; q = [r[:] for r in q0]; u = s; h = [[R(0)]*2, [R(0)]*2]
    for it in range(4):                                  # each sweep gains two orders in s
        qi = inv2(q); G = christ(q, qi, (x, y)); Rq = ricci(G, (x, y)); H2 = hess(u, G, (x, y)); hm = mm(qi, h); hh = mm(h, hm); H = hm[0][0]+hm[1][1]
        U = inv(divs(u)); nh = [[None]*2, [None]*2]
        for i in range(2):
            for j in range(2):
                rhs = mul(u, tr(Rq[i][j]+2*hh[i][j]-mul(H, h[i][j])-L*q[i][j]))-H2[i][j]
                nh[i][j] = mul(divs(integ(rhs)), U)
        h = nh; q = [[q0[i][j]+2*integ(h[i][j]) for j in range(2)] for i in range(2)]
        qi = inv2(q); G = christ(q, qi, (x, y)); H2 = hess(u, G, (x, y)); hm = mm(qi, h); H = hm[0][0]+hm[1][1]
        rhs = -mul(H, D(u, s))-tr(sum((qi[i][j]*H2[i][j] for i in range(2) for j in range(2)), R(0)))-L*u
        u = s+integ(integ(rhs))
    return q0, q, u


def low(d, n): return {k: v for k, v in d.items() if k <= n and v != 0}


def run(seed):
    rn = random.Random(seed); r = lambda: QQ(rn.randint(-5, 5), rn.randint(2, 5)); L = QQ(rn.randint(1, 7), rn.randint(1, 3))
    f = sum((r()*x**i*y**j for i in range(7) for j in range(7-i) if i+j), R(0))
    q0, q, u = solve(f, L); X = (s, x, y)
    g = [[R(1), R(0), R(0)], [R(0), q[0][0], q[0][1]], [R(0), q[0][1], q[1][1]]]; qi = inv2(q); gi = [[R(1), R(0), R(0)], [R(0), qi[0][0], qi[0][1]], [R(0), qi[0][1], qi[1][1]]]
    G = christ(g, gi, X); Ric = ricci(G, X); Hu = hess(u, G, X); ok = []
    # ---------------- (A) static equations at x = y = 0, orders in s which are complete (q known to s^6 at the origin with a 6-jet)
    A = True; orders = []
    for i in range(3):
        for j in range(i, 3):
            d = at(tr(Hu[i][j]-mul(u, Ric[i][j]-L*g[i][j]))); nz = min(d) if d else 99; orders.append(nz); A &= nz >= 5
    ok.append(('A static eqs (first nonzero order in s of the 6 components: %s)' % orders, A))
    # ---------------- geometry of S
    qi0 = inv2(q0); G0 = christ(q0, qi0, (x, y)); R0 = ricci(G0, (x, y)); K = mul(R0[0][0], qi0[0][0]); K0 = K.coeff(1); k = K0-L/3
    HK = hess(K, G0, (x, y)); HK0 = [[HK[i][j].coeff(1) for j in range(2)] for i in range(2)]; dK = [D(K, x).coeff(1), D(K, y).coeff(1)]        # q0 = identity at the origin (f(0) = 0)
    tf = lambda M: [[M[0][0]-(M[0][0]+M[1][1])/2, M[0][1]], [M[1][0], M[1][1]-(M[0][0]+M[1][1])/2]]
    HKo = tf(HK0); dd = tf([[dK[i]*dK[j] for j in range(2)] for i in range(2)])
    # ---------------- (B)
    U = at(u); B = U.get(1) == 1 and U.get(3, 0) == -K0/6 and all(m % 2 for m in U)
    qq = [[at(q[i][j]) for j in range(2)] for i in range(2)]; q4 = tf([[qq[i][j].get(4, QQ(0)) for j in range(2)] for i in range(2)])
    B &= all(qq[i][j].get(2, 0) == ((K0-L)/2 if i == j else 0) and all(m % 2 == 0 for m in qq[i][j]) for i in range(2) for j in range(2)) and all(q4[i][j] == HKo[i][j]/48 for i in range(2) for j in range(2))
    ok.append(('B u = s-(K/6)s^3+O(s^5) odd, q_2 = (K-L)/2 q0, (q4)_0 = (Hess K)_0/48, q even', B))
    # ---------------- (C)
    E = [[tr(Ric[i][j]-2*L/3*g[i][j]) for j in range(3)] for i in range(3)]; Enn = at(E[0][0]); C1 = Enn.get(0, 0) == -k and Enn.get(1, 0) == 0
    C2 = all(at(E[0][1+i]).get(0, 0) == 0 and at(E[0][1+i]).get(1, 0) == -dK[i]/2 and at(E[0][1+i]).get(2, 0) == 0 for i in range(2))
    # trace-free part of E|TS with respect to q_s: E - (tr/2) q
    t = tr(sum((qi[i][j]*E[1+i][1+j] for i in range(2) for j in range(2)), R(0)))*QQ(1, 2); E0 = [[at(tr(E[1+i][1+j]-mul(t, q[i][j]))) for j in range(2)] for i in range(2)]
    C3 = at(t).get(0, 0) == k/2 and at(t).get(1, 0) == 0 and all(E0[i][j].get(n, 0) == (-HKo[i][j]/8 if n == 2 else 0) for i in range(2) for j in range(2) for n in range(4))
    du = [D(u, v) for v in X]; gu = [tr(sum((gi[i][j]*du[j] for j in range(3)), R(0))) for i in range(3)]; W = tr(sum((gu[i]*du[i] for i in range(3)), R(0)))
    rest = at(tr(W-1+K0*mul(u, u))); C4 = not low(rest, 3)
    ok += [('C E(nu,nu) = -k+O(s^2)', C1), ('C E(nu,X) = -(s/2)X(K)+O(s^3)', C2), ('C E|TS = (k/2+O(s^2))q_s-(s^2/8)(Hess K)_0+O(s^4)', C3), ('C |grad u|^2 = 1-K u^2+O(u^4)', C4)]
    # ---------------- (D) discriminant of E^i_j
    M = [[at(tr(sum((gi[i][l]*E[l][j] for l in range(3)), R(0)))) for j in range(3)] for i in range(3)]
    def pm(a, b): r = {}; [r.__setitem__(m+n, r.get(m+n, QQ(0))+c*d) for m, c in a.items() for n, d in b.items() if m+n <= 5]; return r
    def pa(*L_): r = {}; [r.__setitem__(m, r.get(m, QQ(0))+c) for a in L_ for m, c in a.items()]; return r
    def ps(a, c): return {m: v*c for m, v in a.items()}
    M2 = [[pa(*[pm(M[i][l], M[l][j]) for l in range(3)]) for j in range(3)] for i in range(3)]; p2 = pa(M2[0][0], M2[1][1], M2[2][2]); p3 = pa(*[pm(M2[i][l], M[l][i]) for i in range(3) for l in range(3)])
    # trace-free: disc = p2^3/2 - 3 p3^2
    disc = low(pa(ps(pm(pm(p2, p2), p2), QQ(1, 2)), ps(pm(p3, p3), QQ(-3))), 5)
    def tau2(c): T = [[-(HKo[i][j]-c*dd[i][j])/8 for j in range(2)] for i in range(2)]; return T[0][0]**2+T[0][1]**2
    good = QQ(81, 4)*k**4*tau2(QQ(4, 3)/k); bad = [QQ(81, 4)*k**4*tau2(c) for c in (QQ(1)/k, QQ(2, 3)/k, QQ(0), -QQ(4, 3)/k)]
    ok.append(('D disc = (81/4)k^4 tau^2 s^4+O(s^6), wrong coefficients fail', disc == {4: good} and good != 0 and all(b != good for b in bad)))
    # ---------------- (E) level surfaces of u
    Wi = inv(W); Hnn = tr(sum((mul(Hu[i][j], mul(gu[i], gu[j])) for i in range(3) for j in range(3)), R(0))); Hnn = mul(Hnn, Wi); lap = tr(sum((gi[i][j]*Hu[i][j] for i in range(3) for j in range(3)), R(0)))
    HuG = [tr(sum((Hu[i][j]*gu[j] for j in range(3)), R(0))) for i in range(3)]; n2 = mul(tr(sum((mul(gi[i][j], mul(HuG[i], HuG[j])) for i in range(3) for j in range(3)), R(0))), Wi)
    Hup = mm(gi, Hu); sq = tr(sum((Hup[i][j]*Hup[j][i] for i in range(3) for j in range(3)), R(0))); A2 = mul(tr(sq-2*n2+mul(Hnn, Hnn)), Wi); Hm2 = mul(mul(lap-Hnn, lap-Hnn), Wi)
    Rnn = mul(tr(sum((mul(Ric[i][j], mul(gu[i], gu[j])) for i in range(3) for j in range(3)), R(0))), Wi); Ku = (2*L-2*Rnn+Hm2-A2)*QQ(1, 2)
    e1 = at(Hm2).get(2, 0) == (K0-L)**2 and not low(at(Hm2), 1) and at(Hm2).get(3, 0) == 0; e2 = at(Ku).get(0, 0) == K0 and at(Ku).get(1, 0) == 0
    Ao = at(tr(A2-Hm2*QQ(1, 2))); e3 = low(Ao, 7) == low({6: (HKo[0][0]**2+HKo[0][1]**2)*2/64}, 7); e4 = p2.get(0, 0) == QQ(3, 2)*k**2 and p2.get(1, 0) == 0
    ok += [('E H_u^2 = (K-L)^2 u^2/kappa^2+O(u^4)', e1), ('E K_u = K+O(u^2)', e2), ('E |A_0|^2 of {u=c} = s^6 |(Hess K)_0|^2/64+O(s^8)', e3), ('E |E|^2 = (3/2)k^2+O(s^2)', e4)]
    print('seed %d: Lam = %s, K = %s, k = %s' % (seed, L, K0, k)); [print('    %-90s %s' % (n, v)) for n, v in ok]; return all(v for _, v in ok), k


if __name__ == '__main__':
    seeds = [int(v) for v in sys.argv[1:]] or [2, 3, 4]; res = [run(z) for z in seeds]; print('ALL PASS' if all(r[0] for r in res) else 'FAILED', ' signs of k:', ['+' if r[1] > 0 else '-' for r in res])
