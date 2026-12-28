"""Geometry of the reduced operator on the meridional rectangle D = {|z_i| < l_i}, in Taylor models (tm.py), from the raw metric polynomials (ringadm.py).
x = xc + F33 z1, j = jc + F44 z2; orbit frame e_a = sum_b Fo[b][a] d_b, (d_0,d_1,d_2) = (d_t, d_phi, d_psi); scale k_PS = 1/u.
In this commuting frame g = G_ab(z) (3x3) + diag(1/H_1, 1/H_2).  Everything below is defined in Part 5, section 5.3."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from arbring import *
import tm; from tm import TM, from_table
A_ = lambda v: arb(v)
FO = [[A_(11.811457005279674), A_(0), A_(0)], [A_(0.9121157217379463), A_(0.06111707187357978), A_(0.05528857776210039)], [A_(1.346989735828403), A_(-0.35500756390032795), A_(0.11057715552420078)]]
F33, F44 = A_(0.42534474919988874), A_(0.1265107874437668); XC, JC = A_(-0.26627094068047524), A_(0.6349773266624049)
KF = [2*FO[1][a]-FO[2][a] for a in range(3)]                                 # components k(e_a)
UNIT = ball(arb(0), arb(1))                                                  # S^2 in [0,1]
class SP:
    """polynomial in (x, j) with coefficients c0 + S c1 (S in [-1,1] the scaled parameter; S^2-terms are absorbed in c0 as balls): tables m0, m1"""
    def __init__(self, m0, m1): self.m0, self.m1 = m0, m1
    @staticmethod
    def of(d):                                                               # {(i,l): (c0,c1) or number}
        n = max(i for i, l in d)+1; m = max(l for i, l in d)+1; A = [[arb(0)]*m for _ in range(n)]; B = [[arb(0)]*m for _ in range(n)]
        for (i, l), v in d.items():
            if isinstance(v, tuple): A[i][l], B[i][l] = v
            else: A[i][l] = arb(v)
        return SP(arb_mat(A), arb_mat(B))
    def __mul__(P, Q):
        if isinstance(Q, tuple):                                             # scalar c0 + S c1
            return SP(P.m0*Q[0]+P.m1*(Q[1]*UNIT), P.m0*Q[1]+P.m1*Q[0])
        if not isinstance(Q, SP): return SP(P.m0*arb(Q), P.m1*arb(Q))
        return SP(pmul(P.m0, Q.m0)+pmul(P.m1, Q.m1)*UNIT, pmul(P.m0, Q.m1)+pmul(P.m1, Q.m0))
def pmul(A, B):                                                              # product of coefficient tables
    R = [[arb(0)]*(A.ncols()+B.ncols()-1) for _ in range(A.nrows()+B.nrows()-1)]
    for i in range(A.nrows()):
        for l in range(A.ncols()):
            if A[i, l] == 0: continue
            for p in range(B.nrows()):
                for q in range(B.ncols()): R[i+p][l+q] += A[i, l]*B[p, q]
    return arb_mat(R)
def madd(T):
    n = max(M.nrows() for M in T); m = max(M.ncols() for M in T); R = [[arb(0)]*m for _ in range(n)]
    for M in T:
        for i in range(M.nrows()):
            for l in range(M.ncols()): R[i][l] += M[i, l]
    return arb_mat(R)
def padd(*T): return SP(madd([P.m0 for P in T]), madd([P.m1 for P in T]))
def s2mul(a, b): return (a[0]*b[0]+a[1]*b[1]*UNIT, a[0]*b[1]+a[1]*b[0])
class Geo:
    def __init__(self, tlo, thi):
        S = self.S = Seed(tlo, thi); sc = S.scal2; co = {k: SP(*v) for k, v in S.pair.items()}; pol = SP.of
        c = sc(lambda t, w, u: (1-u)/u); u = sc(lambda t, w, u: u); ut = sc(lambda t, w, u: u*t); one = pol({(0, 0): 1})
        R = pol({(0, 0): 1, (1, 0): 1, (0, 1): c}); R2 = R*R; a = pol({(0, 0): 1, (2, 0): -1}); J = pol({(0, 1): 1})
        s0 = pol({(0, 0): 1, (1, 0): u})*pol({(0, 0): 1, (1, 0): ut}); two = pol({(0, 0): 2, (0, 1): c}); omj = pol({(0, 0): 1, (0, 1): -1}); yy = pol({(0, 0): sc(lambda t, w, u: 1-u*t), (0, 1): sc(lambda t, w, u: -(1-u)*t)})
        k2 = sc(lambda t, w, u: 1/(u*u*(1-u*u*t)*(1-u*u*t))); kd = sc(lambda t, w, u: 1/(u*u*(1-u*u*t)*(1-u*u*t)*(1-u)*(1-u*t))); kdd = sc(lambda t, w, u: 1/(u*u*(1-u*u*t)*(1-u*u*t)*((1-u)*(1-u*t))**2))
        ls = sc(lambda t, w, u: 2*(1+t)*((1-u*u)*(1-u*u*t*t)).sqrt()); lsd = sc(lambda t, w, u: 2*(1+t)*((1-u*u)*(1-u*u*t*t)).sqrt()/((1-u)*(1-u*t)))        # 2 lam s k, 2 lam s k/d with k = 1/u
        Gh = {(0, 0): co['Hyx']*R2*(-1), (0, 1): J*co['O1']*R2*lsd, (0, 2): a*co['O2']*R2*ls, (1, 1): J*co['A1']*kdd, (1, 2): J*a*co['A3']*kd, (2, 2): a*co['A2']*k2}
        self.Gh = {}
        for p in range(3):
            for q in range(p, 3):
                T = []
                for b in range(3):
                    for e in range(3):
                        f = FO[b][p]*FO[e][q]
                        if f != 0: T.append(Gh[min(b, e), max(b, e)]*f)
                self.Gh[p, q] = padd(*T)
        self.E = co['H']*R2; self.H = co['H']; self.R = R
        self.N1 = R2*a*s0*sc(lambda t, w, u: (1-u*u*t)**2*u*u/2)*(1/(F33*F33))                          # H_1 = N1/H
        self.N2 = R2*J*two*omj*yy*sc(lambda t, w, u: (1-u*u*t)**2*u*u*u/2)*(1/(F44*F44))                # H_2 = N2/H  (c = (1-u)/u)
        self.PNR = co['PN']*R2*sc(lambda t, w, u: u*u*u/(4*(1-u)*(1-u))); self.PD = a*s0*J*two*omj*yy*co['H']
        d3 = F33*F44*FO[0][0]*(FO[1][1]*FO[2][2]-FO[1][2]*FO[2][1]); m0 = sc(lambda t, w, u: 4*(1-u)/(u**5*(1-u*u*t)**3)); self.mu0 = TM.var(m0[0]*d3, arb(0), arb(0), m0[1]*d3)       # mu = mu0 H/R^4
    def box(self, zb1, zb2, h1, h2): return Box(self, arb(zb1), arb(zb2), arb(h1), arb(h2))
class Box:
    def __init__(self, G, z1, z2, h1, h2):
        self.G = G; self.z = (z1, z2); self.h = h = (h1, h2); xc, hx, jc, hj = XC+F33*z1, F33*h1, JC+F44*z2, F44*h2; self.sc = sc = (1/h1, 1/h2)
        tb = lambda M: (shifted(M.m0, xc, hx, jc, hj), shifted(M.m1, xc, hx, jc, hj))
        self.tE, self.tH, self.tR = tb(G.E), tb(G.H), tb(G.R); self.tG = {k: tb(M) for k, M in G.Gh.items()}; self.tN = (tb(G.N1), tb(G.N2))
        q = self.q = from_table(self.tE).inv(); self.g = {}; self.dg = {}
        dE = [from_table(self.tE, 1, 0, sc[0]), from_table(self.tE, 0, 1, sc[1])]; self.dlE = [e*q for e in dE]
        for k, T in self.tG.items():
            g = from_table(T)*q; self.g[k] = g
            for i in (0, 1): self.dg[i, k[0], k[1]] = from_table(T, 1-i, i, sc[i])*q-g*self.dlE[i]
        self.iH = iH = from_table(self.tH).inv(); iR = from_table(self.tR).inv(); self.iR = iR
        self.dlH = [from_table(self.tH, 1, 0, sc[0])*iH, from_table(self.tH, 0, 1, sc[1])*iH]; self.dlR = [from_table(self.tR, 1, 0, sc[0])*iR, from_table(self.tR, 0, 1, sc[1])*iR]
        self.Hm = [from_table(self.tN[i])*iH for i in (0, 1)]
        iN = [from_table(self.tN[i]).inv() for i in (0, 1)]; self.iN = iN
        self.dlHm = [[from_table(self.tN[i], 1-m, m, sc[m])*iN[i]-self.dlH[m] for m in (0, 1)] for i in (0, 1)]                 # d_m log H_i
        self.dlmu = [self.dlH[m]-4*self.dlR[m] for m in (0, 1)]                                                              # d_m log mu
        self.P = from_table(tb(G.PNR))*from_table(tb(G.PD)).inv()
        gg = lambda p, q_: self.g[min(p, q_), max(p, q_)]
        cof = {}
        for p in range(3):
            for r in range(p, 3):
                a, b = [i for i in range(3) if i != p]; c, d = [i for i in range(3) if i != r]; m = gg(a, c)*gg(b, d)-gg(a, d)*gg(b, c); cof[p, r] = m if (p+r) % 2 == 0 else -m
        det = gg(0, 0)*cof[0, 0]+gg(0, 1)*cof[0, 1]+gg(0, 2)*cof[0, 2]; idet = det.inv(); self.gi = {k: c*idet for k, c in cof.items()}
        self.ks = [sum((self.G_i(a, b)*KF[b] for b in range(2)), TM.const(0)) for a in range(3)]                             # k^a = g^ab k_b  (KF[2] = 0 up to rounding, added below)
        if KF[2] != 0: self.ks = [k+self.G_i(a, 2)*KF[2] for a, k in enumerate(self.ks)]
        self.wv = [[sum((self.dG(i, a, c)*self.ks[c] for c in range(3)), TM.const(0)) for a in range(3)] for i in (0, 1)]   # d_i G_ac k^c
        # spin matrix S[a][p] = - k^c Gamma^p_{ca}: S[a][3+i] = H_i w_ia/2,  S[3+i][a] = - g^ab w_ib/2
        self.S = {}
        for i in (0, 1):
            for a in range(3):
                self.S[a, 3+i] = self.Hm[i]*self.wv[i][a]*arb(0.5); self.S[3+i, a] = sum((self.G_i(a, b)*self.wv[i][b] for b in range(3)), TM.const(0))*arb(-0.5)
        # connection along z_i: Gam[i][p, a] = Gamma^p_{i a}  (orbit block and meridional block)
        self.Gam = [{}, {}]
        for i in (0, 1):
            for p in range(3):
                for a in range(3): self.Gam[i][p, a] = sum((self.G_i(p, b)*self.dG(i, b, a) for b in range(3)), TM.const(0))*arb(0.5)
            k = 1-i; ratio = self.Hm[k]*from_table(self.tH)*iN[i]                                                            # H_k/H_i
            self.Gam[i][3+i, 3+i] = self.dlHm[i][i]*arb(-0.5); self.Gam[i][3+i, 3+k] = self.dlHm[i][k]*arb(-0.5)                # Gamma^i_ii, Gamma^i_ik = d_k log g_ii/2
            self.Gam[i][3+k, 3+k] = self.dlHm[k][i]*arb(-0.5); self.Gam[i][3+k, 3+i] = ratio*self.dlHm[i][k]*arb(0.5)         # Gamma^k_ik ; Gamma^k_ii = - H_k d_k g_ii/2 = (H_k/H_i) d_k log H_i/2
        self.V = [-(self.Hm[i]*(self.dlHm[i][i]+self.dlmu[i])) for i in (0, 1)]                                              # V^i = g^ab Gamma^i_ab
    def G_i(self, a, b): return self.gi[min(a, b), max(a, b)]
    def dG(self, i, a, b): return self.dg[i, min(a, b), max(a, b)]
    # ---------------- second-order data (ball level) -----------------
    def second(self):
        sc = self.sc; T2 = lambda T, i, m: from_table(T, (i == 0)+(m == 0), (i == 1)+(m == 1), sc[i]*sc[m])
        q = self.q; dE = [e.rng() for e in self.dlE]; self.d2g = {}
        for i, m in ((0, 0), (0, 1), (1, 1)):
            e2 = (T2(self.tE, i, m)*q).rng()
            for (a, b), T in self.tG.items():
                self.d2g[i, m, a, b] = (T2(T, i, m)*q).rng()-self.dg[i, a, b].rng()*dE[m]-self.dg[m, a, b].rng()*dE[i]-self.g[a, b].rng()*e2
        l2 = lambda T, inv, d1: (lambda i, m: (T2(T, i, m)*inv).rng()-d1[i]*d1[m])
        H2 = l2(self.tH, self.iH, [z.rng() for z in self.dlH]); R2 = l2(self.tR, self.iR, [z.rng() for z in self.dlR])
        N2 = [l2(self.tN[i], self.iN[i], [(self.dlHm[i][m]+self.dlH[m]).rng() for m in (0, 1)]) for i in (0, 1)]
        self.d2lHm = [lambda i, m, r=r: N2[r](i, m)-H2(i, m) for r in (0, 1)]; self.d2lmu = lambda i, m: H2(i, m)-4*R2(i, m)
        # dV[i][p] = d_i V^p
        self.dV = [[-(self.Hm[p].rng()*(self.dlHm[p][i].rng()*(self.dlHm[p][p].rng()+self.dlmu[p].rng())+self.d2lHm[p](i, p)+self.d2lmu(i, p))) for p in (0, 1)] for i in (0, 1)]
    def zeroth(self):
        """Z0 acting on constant symmetric tensors: returns (dV, X) with (Z0 h)_ij = d_i V^p h_pj + d_j V^p h_ip + X[i,p,j,q] h_pq,
        X = -2 g^ab Gamma^p_ai Gamma^q_bj - 2 R_ i ^p_ j ^q   (dictionary of balls)"""
        self.second(); r5 = range(5); Z_ = arb(0); g = [[Z_]*5 for _ in r5]; gi = [[Z_]*5 for _ in r5]
        for a in range(3):
            for b in range(3): g[a][b] = self.g[min(a, b), max(a, b)].rng(); gi[a][b] = self.gi[min(a, b), max(a, b)].rng()
        for i in (0, 1): gi[3+i][3+i] = self.Hm[i].rng(); g[3+i][3+i] = (from_table(self.tH)*self.iN[i]).rng()
        d1 = {}; d2 = {}
        for i in (0, 1):
            for a in range(3):
                for b in range(3): d1[3+i, a, b] = self.dG(i, a, b).rng()
            for r in (0, 1): d1[3+i, 3+r, 3+r] = -g[3+r][3+r]*self.dlHm[r][i].rng()
            for m in (0, 1):
                ii, mm = min(i, m), max(i, m)
                for a in range(3):
                    for b in range(3): d2[3+i, 3+m, a, b] = self.d2g[ii, mm, min(a, b), max(a, b)]
                for r in (0, 1): d2[3+i, 3+m, 3+r, 3+r] = g[3+r][3+r]*(self.dlHm[r][i].rng()*self.dlHm[r][m].rng()-self.d2lHm[r](ii, mm))
        G1 = lambda e, a, b: (d1.get((a, e, b), Z_)+d1.get((b, e, a), Z_)-d1.get((e, a, b), Z_))/2
        L1 = {(e, a, b): G1(e, a, b) for e in r5 for a in r5 for b in r5 if ((e > 2)+(a > 2)+(b > 2)) % 2 == 1}
        U1 = {}
        for (e, a, b) in L1:
            U1[e, a, b] = sum((gi[e][f]*L1[f, a, b] for f in (range(3) if e < 3 else (e,)) if (f, a, b) in L1), Z_)
        self.L1, self.U1 = L1, U1; D2 = lambda a, b, c, d: d2.get((a, b, c, d), Z_)
        X = {}
        orb = lambda a: range(3) if a < 3 else (a,)
        def Riem(a, b, c, d):
            s = (D2(b, c, a, d)+D2(a, d, b, c)-D2(a, c, b, d)-D2(b, d, a, c))/2
            for e in r5:
                if (e, b, c) in L1 and (e, a, d) in U1: s += L1[e, b, c]*U1[e, a, d]
                if (e, b, d) in L1 and (e, a, c) in U1: s -= L1[e, b, d]*U1[e, a, c]
            return s
        Rc = {}
        for i in r5:
            for p in r5:
                for j in r5:
                    for q in r5:
                        if ((i > 2)+(p > 2)+(j > 2)+(q > 2)) % 2 == 0:
                            key = (i, p, j, q); alt = (j, q, i, p)
                            Rc[key] = Rc[alt] if alt in Rc else Riem(i, p, j, q)
        self.Rc = Rc
        GG = {}
        for i in r5:
            for p in r5:
                for j in r5:
                    for q in r5:
                        if ((i > 2)+(p > 2)+(j > 2)+(q > 2)) % 2: continue
                        s = Z_
                        for a in r5:
                            if (p, a, i) not in U1: continue
                            for b in orb(a):
                                if (q, b, j) in U1: s += gi[a][b]*U1[p, a, i]*U1[q, b, j]
                        t = Z_
                        for p2 in orb(p):
                            for q2 in orb(q): t += gi[p][p2]*gi[q][q2]*Rc[i, p2, j, q2]
                        X[i, p, j, q] = -2*s-2*t
        return self.dV, X
