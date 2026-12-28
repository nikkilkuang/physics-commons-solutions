"""The operator (5.6) on amplitudes.  All entries are jets in (z1,z2)."""
from flint import arb, arb_mat, fmpq, ctx
from tay import Ring, Jet
from data import *
from frame_d import *
import slots
from slots import SLOTS, POS, ismer, phase

HALF = arb(1)/2

class Geo:
    """geometric data from the jets of G_ab, H_1, H_2 (degree d) at a point or on a box."""
    def __init__(self, z1, z2, p, d, base=None):
        """base = (G,H1,H2) jets; if None they are evaluated from the raw metric at (z1,z2)"""
        self.d = d
        if base is None:
            x, j = xj_jets(z1, z2, d)
            base = frame_metric(x, j, p)
        self.G, self.H1, self.H2 = base
        assert self.H1.R.d == d
        self.Gi, self.det = inv3(self.G)
        self.H = [self.H1, self.H2]
        self.k = kframe()
        # k^# (upper), orbit components
        self.kup = [self.Gi[a][0]*self.k[0]+self.Gi[a][1]*self.k[1]+self.Gi[a][2]*self.k[2] for a in range(3)]
        d1 = d-1
        self.dG = [[[self.G[a][b].diff(i) for b in range(3)] for a in range(3)] for i in range(2)]
        self.Gi1 = [[self.Gi[a][b].trunc(d1) for b in range(3)] for a in range(3)]
        self.kup1 = [q.trunc(d1) for q in self.kup]
        self.Hd = [h.trunc(d1) for h in self.H]
        self.dH = [[self.H[k].diff(i) for k in range(2)] for i in range(2)]      # dH[i][k] = d_i H_k
        iH = [h.inv() for h in self.Hd]
        self.iH1 = iH
        dlogdet = [self.det.dlog(i) for i in range(2)]
        self.dlogmu = [(dlogdet[i]-self.dH[i][0]*iH[0]-self.dH[i][1]*iH[1])*HALF for i in range(2)]
        self.V = [-(self.dH[i][i])-self.Hd[i]*self.dlogmu[i] for i in range(2)]
        # w_ia
        self.w = [[self.dG[i][a][0]*self.kup1[0]+self.dG[i][a][1]*self.kup1[1]+self.dG[i][a][2]*self.kup1[2]
                   for a in range(3)] for i in range(2)]
        zero = self.V[0]*0
        self.zero = zero
        # X_a^p = k^c Gamma^p_{ca}
        X = [[zero]*5 for _ in range(5)]
        for i in range(2):
            for a in range(3):
                X[a][3+i] = -(self.Hd[i]*self.w[i][a])*HALF
                X[3+i][a] = (self.Gi1[a][0]*self.w[i][0]+self.Gi1[a][1]*self.w[i][1]+self.Gi1[a][2]*self.w[i][2])*HALF
        self.X = X
        # (Y_i)_a^p = Gamma^p_{ia}
        self.Y = []
        for i in range(2):
            Y = [[zero]*5 for _ in range(5)]
            for a in range(3):
                for b in range(3):
                    s = self.Gi1[b][0]*self.dG[i][0][a]+self.Gi1[b][1]*self.dG[i][1][a]+self.Gi1[b][2]*self.dG[i][2][a]
                    Y[a][b] = s*HALF
            for jj in range(2):
                for k in range(2):
                    Y[3+jj][3+k] = self.Gam2(k, i, jj)
            self.Y.append(Y)

    def dg2(self, i, k):
        """d_i (1/H_k)"""
        return -(self.dH[i][k]*self.iH1[k]*self.iH1[k])

    def Gam2(self, k, i, j):
        """Gamma^k_{ij} of the metric diag(1/H1,1/H2)"""
        s = self.zero
        if k == j:
            s = s+self.dg2(i, k)
        if k == i:
            s = s+self.dg2(j, k)
        if i == j:
            s = s-self.dg2(k, i)
        return s*self.Hd[k]*HALF

    def riemann(self):
        """lower components R_{abcd} in the frame, as dictionary function; degree d-2"""
        d2 = self.d-2
        t = lambda q: q.trunc(d2)
        G, H = self.G, self.H
        dG = [[[t(self.dG[i][a][b]) for b in range(3)] for a in range(3)] for i in range(2)]
        Hi = [t(h) for h in self.H]
        Gi = [[t(self.Gi[a][b]) for b in range(3)] for a in range(3)]
        ddG = [[None]*2 for _ in range(2)]
        for i in range(2):
            for j in range(2):
                ddG[i][j] = [[self.dG[i][a][b].diff(j) for b in range(3)] for a in range(3)]
        Gam = [[[t(self.Gam2(k, i, j)) for j in range(2)] for i in range(2)] for k in range(2)]
        quarter = HALF*HALF
        # mixed blocks: R_{a i b j}
        # dG_i G^{-1} dG_j
        def prod(i, j):
            A = [[dG[i][a][0]*Gi[0][c]+dG[i][a][1]*Gi[1][c]+dG[i][a][2]*Gi[2][c] for c in range(3)] for a in range(3)]
            return [[A[a][0]*dG[j][0][b]+A[a][1]*dG[j][1][b]+A[a][2]*dG[j][2][b] for b in range(3)] for a in range(3)]
        Pm = [[prod(i, j) for j in range(2)] for i in range(2)]
        self.Raibj = {}
        for i in range(2):
            for j in range(2):
                for a in range(3):
                    for b in range(3):
                        s = -(ddG[i][j][a][b]-Gam[0][i][j]*dG[0][a][b]-Gam[1][i][j]*dG[1][a][b])*HALF
                        # order of i,j in the quadratic term: see test_ops.py (compared with brute force)
                        s = s+Pm[j][i][a][b]*quarter
                        self.Raibj[(a, i, b, j)] = s
        self.Rorb = {}
        for a in range(3):
            for b in range(3):
                for c in range(3):
                    for e in range(3):
                        s = None
                        for i in range(2):
                            q = Hi[i]*(dG[i][a][c]*dG[i][b][e]-dG[i][a][e]*dG[i][b][c])
                            s = q if s is None else s+q
                        self.Rorb[(a, b, c, e)] = -s*quarter
        # 2D curvature R_{3434} = K/(H1 H2)... from E=1/H1, Gm=1/H2:
        # K = -1/(2 sqrt(E Gm)) [ d_1( d_1 Gm/sqrt(E Gm)) + d_2( d_2 E/sqrt(E Gm)) ]
        S = (H[0]*H[1])
        d1 = self.d-1
        S1 = S.trunc(d1)
        gG = self.dg2(0, 1)        # d_1 (1/H2)
        gE = self.dg2(1, 0)        # d_2 (1/H1)
        # sqrt(S) d(sqrt(S) f) = S d f + (1/2) dS f
        K = -(t(S)*(gG.diff(0)+gE.diff(1))+(t(S.diff(0))*t(gG)+t(S.diff(1))*t(gE))*HALF)*HALF
        self.K2 = K
        self.R3434 = K/(t(S))
        return self

    def Rlow(self, a, b, c, d):
        """R_{abcd} in the frame; None when it vanishes by parity"""
        m = [ismer(q) for q in (a, b, c, d)]
        if sum(m) == 0:
            return self.Rorb[(a, b, c, d)]
        if sum(m) == 4:
            s = 0
            if a == b or c == d:
                return None
            sg = (1 if a < b else -1)*(1 if c < d else -1)
            return self.R3434*sg
        if sum(m) != 2:
            return None
        if m == [False, True, False, True]:
            return self.Raibj[(a, b-3, c, d-3)]
        if m == [True, False, True, False]:
            return self.Raibj[(b, a-3, d, c-3)]
        if m == [False, True, True, False]:
            return -self.Raibj[(a, b-3, d, c-3)]
        if m == [True, False, False, True]:
            return -self.Raibj[(b, a-3, c, d-3)]
        if m == [False, False, True, True]:      # R_{abij} = R_{aibj}-R_{ajbi}
            return self.Raibj[(a, c-3, b, d-3)]-self.Raibj[(a, d-3, b, c-3)]
        if m == [True, True, False, False]:
            return self.Raibj[(c, a-3, d, b-3)]-self.Raibj[(c, b-3, d, a-3)]
        raise ValueError

def Z0_slots(q):
    """the matrix of Z_0 on the slots (acts on U_ab, preserves the phases), Taylor coefficient 0.
    (Z0 h)_ij = d_i V^p h_pj + d_j V^p h_ip - 2 g^{ab} Gam^p_{ai} Gam^q_{bj} h_pq - 2 R_i^p_j^q h_pq"""
    c0 = lambda f: f.c[0]
    zero = arb(0)
    # gamma[a][p][i] = Gam^p_{ai} in value form; upper inverse metric
    gi = [[zero]*5 for _ in range(5)]
    for a in range(3):
        for b in range(3):
            gi[a][b] = c0(q.Gi[a][b])
    gi[3][3] = c0(q.H[0]); gi[4][4] = c0(q.H[1])
    Gam = [[[zero]*5 for _ in range(5)] for _ in range(5)]      # Gam[p][a][i]
    for i in range(2):
        for a in range(5):
            for p in range(5):
                v = c0(q.Y[i][a][p])
                Gam[p][3+i][a] = v
                Gam[p][a][3+i] = v
    for a in range(3):
        for b in range(3):
            for i in range(2):
                Gam[3+i][a][b] = -(c0(q.Hd[i])*c0(q.dG[i][a][b]))*HALF
    # dV[i][p] = d_i V^p
    dV = [[c0(q.V[p].diff(i)) for p in range(2)] for i in range(2)]
    # W[p][q][i][j] coefficient tensor
    def coef(i, j, p, qq):
        """coefficient of h_{p qq} (ordered) in (Z0 h)_{ij} without the dV terms"""
        s = zero
        for a in range(5):
            for b in range(5):
                if gi[a][b].is_zero():
                    continue
                g1 = Gam[p][a][i]; g2 = Gam[qq][b][j]
                if g1.is_zero() or g2.is_zero():
                    continue
                s = s-2*gi[a][b]*g1*g2
        # R_i^p_j^q = g^{pr} g^{qs} R_{i r j s}
        for r in range(5):
            if gi[p][r].is_zero(): continue
            for ss in range(5):
                if gi[qq][ss].is_zero(): continue
                Rv = q.Rlow(i, r, j, ss)
                if Rv is None: continue
                s = s-2*gi[p][r]*gi[qq][ss]*Rv.c[0]
        return s
    out = []
    for (i, j) in SLOTS:
        row = [zero]*15
        for p in range(5):
            for qq in range(5):
                if (ismer(i) != ismer(j)) != (ismer(p) != ismer(qq)):
                    continue
                row[POS[(p, qq)]] = row[POS[(p, qq)]]+coef(i, j, p, qq)
        if ismer(i):
            for p in range(2):
                row[POS[(3+p, j)]] = row[POS[(3+p, j)]]+dV[i-3][p]
        if ismer(j):
            for p in range(2):
                row[POS[(i, 3+p)]] = row[POS[(i, 3+p)]]+dV[j-3][p]
        out += row
    return arb_mat(15, 15, out)

def Z0_vec(q):
    zero = arb(0)
    out = [zero]*25
    for i in range(2):
        for p in range(2):
            out[5*(3+i)+3+p] = q.V[p].diff(i).c[0]
    return arb_mat(5, 5, out)

def Q_frame(q):
    """Q = g^{-1}+2 n n in the frame: returns function (a,b)->arb value and mu.
    n is the unit normal of the slice X^0=0: the covector n_flat is proportional to dX^0, i.e. to e^0
    (F01=F02=0), so n^a = g^{a0}/sqrt(-g^{00})."""
    gi = q.Gi
    w = -(gi[0][0].c[0])
    zero = arb(0)
    Qm = [[zero]*5 for _ in range(5)]
    for a in range(3):
        for b in range(3):
            Qm[a][b] = gi[a][b].c[0]+2*gi[a][0].c[0]*gi[0][b].c[0]/w
    Qm[3][3] = q.H[0].c[0]; Qm[4][4] = q.H[1].c[0]
    mu = (-(q.det.c[0])/(q.H[0].c[0]*q.H[1].c[0])).sqrt()
    return Qm, mu

def Z0_slots_jets(q, dz):
    """Taylor coefficients (degree <= dz) of the 15x15 matrix of Z_0 on the slots, as list of arb_mat.
    Same formula as Z0_slots, organised as  Z0 h = S(A) h - 2 T h  with A_i^p = d_i V^p."""
    t = lambda f: f.trunc(dz)
    Rg = Ring(2, dz, q.G[0][0].R.extra)
    zero = Rg.const(arb(0))
    g = [[None]*5 for _ in range(5)]
    for a in range(3):
        for b in range(3): g[a][b] = t(q.Gi[a][b])
    g[3][3] = t(q.H[0]); g[4][4] = t(q.H[1])
    Gam = [[[None]*5 for _ in range(5)] for _ in range(5)]        # Gam[p][a][i]
    for i in range(2):
        for a in range(5):
            for p in range(5):
                if ismer(a) != ismer(p): continue
                v = t(q.Y[i][a][p])
                Gam[p][3+i][a] = v; Gam[p][a][3+i] = v
    for a in range(3):
        for b in range(3):
            for i in range(2):
                Gam[3+i][a][b] = -(t(q.Hd[i])*t(q.dG[i][a][b]))*HALF
    # GG[p][b][i] = g^{ab} Gam^p_{ai}
    GG = [[[None]*5 for _ in range(5)] for _ in range(5)]
    for p in range(5):
        for i in range(5):
            for b in range(5):
                s = None
                for a in range(5):
                    if g[a][b] is None or Gam[p][a][i] is None: continue
                    x = g[a][b]*Gam[p][a][i]; s = x if s is None else s+x
                GG[p][b][i] = s
    # Rm[i][p][j][q] = R_i^p_j^q
    def Rl(a, b, c, d):
        v = q.Rlow(a, b, c, d)
        return None if v is None else v.trunc(dz)
    R1 = [[[[None]*5 for _ in range(5)] for _ in range(5)] for _ in range(5)]
    for i in range(5):
        for j in range(5):
            tmp = [[None]*5 for _ in range(5)]
            for r in range(5):
                for s_ in range(5): tmp[r][s_] = Rl(i, r, j, s_)
            half = [[None]*5 for _ in range(5)]
            for p in range(5):
                for s_ in range(5):
                    s = None
                    for r in range(5):
                        if g[p][r] is None or tmp[r][s_] is None: continue
                        x = g[p][r]*tmp[r][s_]; s = x if s is None else s+x
                    half[p][s_] = s
            for p in range(5):
                for qq in range(5):
                    s = None
                    for s_ in range(5):
                        if g[qq][s_] is None or half[p][s_] is None: continue
                        x = half[p][s_]*g[qq][s_]; s = x if s is None else s+x
                    R1[i][p][j][qq] = s
    ent = [[zero]*15 for _ in range(15)]
    for r, (i, j) in enumerate(SLOTS):
        for p in range(5):
            for qq in range(5):
                if (ismer(i) != ismer(j)) != (ismer(p) != ismer(qq)): continue
                s = R1[i][p][j][qq]
                for b in range(5):
                    if GG[p][b][i] is None or Gam[qq][b][j] is None: continue
                    x = GG[p][b][i]*Gam[qq][b][j]; s = x if s is None else s+x
                if s is not None:
                    c = POS[(p, qq)]
                    ent[r][c] = ent[r][c]-s*2
        for (m, o) in ((i, j), (j, i)):
            if ismer(m):
                for p in range(2):
                    c = POS[(3+p, o)]
                    ent[r][c] = ent[r][c]+q.V[p].diff(m-3).trunc(dz)
    return [arb_mat(15, 15, [ent[r][c].c[k] for r in range(15) for c in range(15)]) for k in range(Rg.nc)]
