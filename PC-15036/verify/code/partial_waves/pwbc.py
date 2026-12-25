"""Boundary conditions at r = 0 that respect gauge invariance: solves N(Wg) in W, F(W) in Wg for kap (fields) and kg (ghosts), order by order in M and T, on the exact vacuum background.
Entries of kap allowed: local terms (p >= 0 powers of xi) and the exchange of the position z of the mass (J = 1, parity -)."""
from pwmaps import *
import random
AM = AMAX+1
SKIP = {'E': [], 'B': ['(M^2,T^0) J=1 par=-1', '(M^3,T^0) J=1 par=-1']}     # free parameters that a later order fixes ; they stay 0 when the others are randomised (seed)
def mz(n, m): return arb_mat(n, m)
def ser(n, m): return [mz(n, m) for _ in range(AM)]
def smul(x, y):
    """product of two series in M"""
    R = [mz(x[0].nrows(), y[0].ncols()) for _ in range(AM)]
    for a in range(AM):
        for b in range(AM-a): R[a+b] = R[a+b]+x[a]*y[b]
    return R
def sadd(*xs): 
    R = list(xs[0])
    for x in xs[1:]: R = [u+v for u, v in zip(R, x)]
    return R
def scal(x, w): return [u*w for u in x]
def zpair(La, Lb, a): return max(1, La)+max(1, Lb)-1 <= a                                # V^(a1) V^(a2)/(M xi^2 + M T + ...), V^(a1) couples to channels with L <= a1, a1 >= 1
def mask0(J, par, a):
    """allowed entries (L_i, L_j) of kappa at order M^a T^0 : local L_i+L_j+1 <= a ; J = 1, parity -: also exchange of z"""
    return lambda x, y: x+y+1 <= a or (J == 1 and par == -1 and zpair(x, y, a))
def mask1(J, par, j, pj, a):
    """rows: sector j, columns: sector J ; order M^a T"""
    A_, B_ = (j, pj) == (1, -1), (J, par) == (1, -1)
    if A_ and B_: return lambda x, y: x+y+1 <= a-2 or zpair(x, y, a)
    if B_: return lambda x, y: x+y+1 <= a-2 or (a == 3 and x <= 1 and y <= 1)
    if A_: return lambda x, y: x+y+1 <= a-2 or (a == 3 and x <= 1 and y <= 1)
    return lambda x, y: x+y+1 <= a-2
def mask2(J, par, a):
    return lambda x, y: x+y+1 <= a-4 or (J == 1 and par == -1 and zpair(x, y, a))
class BC:
    def __init__(self, tide, pm_need=22, prec=600, nodes=16, rnd=None, log=True, Jmax=3):
        ctx.prec = prec; self.tide = tide; self.tp = 1 if tide == 'E' else -1; self.rnd = random.Random(rnd) if rnd is not None else None; self.bg = Background(tide, arb(0), nodes); self.o1, self.o2 = Ops(self.bg, 1, 0), Ops(self.bg, 2); self.maps = Maps(self.bg, self.o1, self.o2); self.pm = pm_need; self.C = {}; self.D = {}; self.log = log; self.Jmax = Jmax
        self.k0, self.g0, self.k1, self.g1, self.k2, self.g2 = {}, {}, {}, {}, {}, {}; self.info = []; self.skip = SKIP[tide]
    def tow(self, rank, J, par):
        if (rank, J, par) not in self.C: self.C[rank, J, par] = solve_log(self.o1 if rank == 1 else self.o2, J, par, self.pm, self.tp, True, 2)
        return self.C[rank, J, par]
    def data(self, kind, b, J, par, j=None):
        """free data of the image of the I and K towers: dict II, IK (I part of images of I, K starts), KI, KK (K part)"""
        key = (kind, b, J, par, j)
        if key in self.D: return self.D[key]
        S = self.tow(1 if kind == 'N' else 2, J, par)
        if S is None: self.D[key] = None; return None
        rows, Ls, H = self.maps.apply(kind, S, b, j, self.tp, range(0, self.pm-3)); n = S['ns']
        if not rows: self.D[key] = None; return None
        dI, dK = fdata(H, Ls, S['s0'], b); cut = lambda R, o: [arb_mat(len(Ls), n, [m[i, q+o] for i in range(len(Ls)) for q in range(n)]) for m in R]
        self.D[key] = dict(II=cut(dI, 0), IK=cut(dI, n), KI=cut(dK, 0), KK=cut(dK, n), Ls=Ls, L0=S['La']); return self.D[key]
    def linsolve(self, tag, nr, nc, mr, mc, maskK, maskG, eK0, G0, qK0, P0, RN, RF):
        """unknown k (nr x nc), g (mr x mc):  k G0 - eK0 g = RN ;  g P0 - qK0 k = RF"""
        uk = [(i, j) for i in range(nr) for j in range(nc) if maskK(i, j)]; ug = [(i, j) for i in range(mr) for j in range(mc) if maskG(i, j)]; pk = {u: n for n, u in enumerate(uk)}; pg = {u: n+len(uk) for n, u in enumerate(ug)}; N = len(uk)+len(ug); A_, y = [], []
        for i in range(nr):
            for q in range(mc):
                r = [arb(0)]*N
                for j in range(nc):
                    if (i, j) in pk: r[pk[i, j]] = r[pk[i, j]]+G0[j, q]
                for l in range(mr):
                    if (l, q) in pg: r[pg[l, q]] = r[pg[l, q]]-eK0[i, l]
                A_.append(r); y.append(RN[i, q])
        for l in range(mr):
            for j in range(nc):
                r = [arb(0)]*N
                for q in range(mc):
                    if (l, q) in pg: r[pg[l, q]] = r[pg[l, q]]+P0[q, j]
                for i in range(nr):
                    if (i, j) in pk: r[pk[i, j]] = r[pk[i, j]]-qK0[l, i]
                A_.append(r); y.append(RF[l, j])
        if N == 0: s, null, res = [], [], max([fl(v) for v in y]+[0.0])
        else: s, null, res = lstsq_exact(A_, y, N)
        if self.rnd and null and not any(tag.startswith(x) for x in self.skip):
            for v in null: c = arb(self.rnd.randint(-9, 9))/7; s = [x+c*z for x, z in zip(s, v)]
        k = arb_mat(nr, nc, [s[pk[i, j]] if (i, j) in pk else arb(0) for i in range(nr) for j in range(nc)]) if nr and nc else mz(nr, nc)
        g = arb_mat(mr, mc, [s[pg[i, j]] if (i, j) in pg else arb(0) for i in range(mr) for j in range(mc)]) if mr and mc else mz(mr, mc)
        self.info.append((tag, len(uk), len(ug), len(null), res))
        if self.log and (N or res > 1e-50): print('   %-28s unknowns %d+%d, free %d, residual %.1e' % (tag, len(uk), len(ug), len(null), res), flush=True)
        return k, g
    def ch(self, rank, J, par): 
        S = self.tow(rank, J, par); return S['La'] if S else []
    def solve0(self, J, par):
        Lf, Lg = self.ch(2, J, par), self.ch(1, J, par); n, m = len(Lf), len(Lg); k, g = ser(n, n), ser(m, m)
        N, F = self.data('N', 0, J, par), self.data('F', 0, J, par)
        if m:
            for a in range(1, AM):
                G = sadd(N['II'], smul(N['IK'], g)); E = sadd(N['KI'], smul(N['KK'], g)); P = sadd(F['II'], smul(F['IK'], k)); Q = sadd(F['KI'], smul(F['KK'], k))
                RN = E[a]-smul(k, G)[a]; RF = Q[a]-smul(g, P)[a]
                k[a], g[a] = self.linsolve('(M^%d,T^0) J=%d par=%+d' % (a, J, par), n, n, m, m, lambda i, j: mask0(J, par, a)(Lf[i], Lf[j]), lambda i, j: Lg[i]+Lg[j]+1 <= a, N['KK'][0], N['II'][0], F['KK'][0], F['II'][0], RN, RF)
        self.k0[J, par], self.g0[J, par] = k, g
    def get0(self, J, par):
        if (J, par) not in self.k0: self.solve0(J, par)
        return self.k0[J, par], self.g0[J, par]
    def solve1(self, J, par, j):
        """coupling J -> j"""
        pj = par*self.tp; LfJ, LgJ, Lfj, Lgj = self.ch(2, J, par), self.ch(1, J, par), self.ch(2, j, pj), self.ch(1, j, pj); k, g = ser(len(Lfj), len(LfJ)), ser(len(Lgj), len(LgJ))
        k0J, g0J = self.get0(J, par); k0j, g0j = self.get0(j, pj); NJ, FJ = self.data('N', 0, J, par), self.data('F', 0, J, par); Nj, Fj = self.data('N', 0, j, pj), self.data('F', 0, j, pj); N1 = self.data('N', 1, J, par, j) if LgJ else None; F1 = self.data('F', 1, J, par, j) if Lgj else None; nf, mf, ng, mg = len(Lfj), len(LfJ), len(Lgj), len(LgJ)
        for a in range(1, AM):
            if mg:
                G1 = sadd(N1['II'], smul(N1['IK'], g0J)); E1 = sadd(N1['KI'], smul(N1['KK'], g0J))
                if ng: G1 = sadd(G1, smul(Nj['IK'], g)); E1 = sadd(E1, smul(Nj['KK'], g))
                G0 = sadd(NJ['II'], smul(NJ['IK'], g0J)); RN = E1[a]-smul(k0j, G1)[a]-smul(k, G0)[a]
            else: RN = mz(nf, 0)
            if ng:
                P1 = sadd(F1['II'], smul(F1['IK'], k0J), smul(Fj['IK'], k)); Q1 = sadd(F1['KI'], smul(F1['KK'], k0J), smul(Fj['KK'], k)); RF = Q1[a]-smul(g0j, P1)[a]
                if mg: P0 = sadd(FJ['II'], smul(FJ['IK'], k0J)); RF = RF-smul(g, P0)[a]
            else: RF = mz(0, mf)
            kk, gg = self.linsolve('(M^%d,T^1) J=%d par=%+d -> %d' % (a, J, par, j), nf, mf, ng, mg, lambda i, q: mask1(J, par, j, pj, a)(Lfj[i], LfJ[q]), lambda i, q: Lgj[i]+LgJ[q]+1 <= a-2, Nj['KK'][0] if ng else mz(nf, 0), NJ['II'][0] if mg else mz(mf, 0), Fj['KK'][0] if ng else mz(0, nf), FJ['II'][0] if mg else mz(0, mf), RN, RF)
            k[a], g[a] = k[a]+kk, g[a]+gg
        self.k1[J, par, j], self.g1[J, par, j] = k, g
    def get1(self, J, par, j):
        if (J, par, j) not in self.k1: self.solve1(J, par, j)
        return self.k1[J, par, j], self.g1[J, par, j]
    def solve2(self, J, par):
        Lf, Lg = self.ch(2, J, par), self.ch(1, J, par); n, m = len(Lf), len(Lg); k, g = ser(n, n), ser(m, m); k0, g0 = self.get0(J, par)
        if m:
            N0, F0, N2, F2 = self.data('N', 0, J, par), self.data('F', 0, J, par), self.data('N', 2, J, par), self.data('F', 2, J, par); S = self.tow(2, J, par); S1 = self.tow(1, J, par); pj = par*self.tp
            for a in range(1, AM):
                G2 = sadd(N2['II'], smul(N2['IK'], g0), smul(N0['IK'], g)); E2 = sadd(N2['KI'], smul(N2['KK'], g0), smul(N0['KK'], g)); P2 = sadd(F2['II'], smul(F2['IK'], k0), smul(F0['IK'], k)); Q2 = sadd(F2['KI'], smul(F2['KK'], k0), smul(F0['KK'], k)); sN, sF = mz(n, m), mz(m, n)
                for j in S['J1s']:
                    w = w3j2(j, J, 1 if min(j, J) >= 1 else 0); kjJ, gjJ = self.get1(J, par, j); kJj, gJj = self.get1(j, pj, J); g0j, k0j = self.get0(j, pj)[1], self.get0(j, pj)[0]; mj = len(self.ch(1, j, pj))
                    if mj: N1b = self.data('N', 1, j, pj, J); G2 = sadd(G2, scal(smul(N1b['IK'], gjJ), w)); E2 = sadd(E2, scal(smul(N1b['KK'], gjJ), w))
                    F1b = self.data('F', 1, j, pj, J); P2 = sadd(P2, scal(smul(F1b['IK'], kjJ), w)); Q2 = sadd(Q2, scal(smul(F1b['KK'], kjJ), w))
                    N1 = self.data('N', 1, J, par, j); G1 = sadd(N1['II'], smul(N1['IK'], g0))
                    if mj: G1 = sadd(G1, smul(self.data('N', 0, j, pj)['IK'], gjJ))
                    sN = sN+smul(kJj, G1)[a]*w
                    if mj: F1 = self.data('F', 1, J, par, j); P1 = sadd(F1['II'], smul(F1['IK'], k0), smul(self.data('F', 0, j, pj)['IK'], kjJ)); sF = sF+smul(gJj, P1)[a]*w
                G0 = sadd(N0['II'], smul(N0['IK'], g0)); P0 = sadd(F0['II'], smul(F0['IK'], k0)); RN = E2[a]-smul(k0, G2)[a]-smul(k, G0)[a]-sN; RF = Q2[a]-smul(g0, P2)[a]-smul(g, P0)[a]-sF
                kk, gg = self.linsolve('(M^%d,T^2) J=%d par=%+d' % (a, J, par), n, n, m, m, lambda i, q: mask2(J, par, a)(Lf[i], Lf[q]), lambda i, q: Lg[i]+Lg[q]+1 <= a-4, N0['KK'][0], N0['II'][0], F0['KK'][0], F0['II'][0], RN, RF); k[a], g[a] = k[a]+kk, g[a]+gg
        self.k2[J, par], self.g2[J, par] = k, g
    def solve_all(self, Jmax=3):
        """all sectors that can feel r -> 0 at order M^3 ; returns the largest residual of the linear systems"""
        for J in range(Jmax+1):
            for par in (1, -1):
                S = self.tow(2, J, par)
                for j in (S['J1s'] if S else []):
                    if j <= Jmax and self.tow(2, j, par*self.tp) is not None: self.get1(J, par, j)
        for J in range(Jmax+1):
            for par in (1, -1):
                if self.tow(2, J, par) is not None: self.solve2(J, par)
        return max(x[4] for x in self.info)
