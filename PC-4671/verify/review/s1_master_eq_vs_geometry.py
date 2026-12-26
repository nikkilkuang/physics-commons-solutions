"""Independent check (reviewer script): the run's toric form (2) of the master equation
versus a direct 4D Riemannian computation of
   Delta(1/2 Delta R + 2/3 Ric.Ric - 1/3 R^2) + nabla^a(R_ab nabla^b R)
for the toric metric h = H_ij dx^i dx^j + U_ij dphi^i dphi^j, U = H^{-1}, H = Hess g.
Exact rational jets at a point (truncated multivariate Taylor polynomials)."""
import random
from sympy import QQ, Rational
from sympy.polys.rings import ring

N = 8  # jet order of g
Rg, h1, h2 = ring('h1,h2', QQ)
X = [h1, h2]

def trunc(f, d):
    return Rg({mon: c for mon, c in f.terms() if sum(mon) <= d})

class J:
    """jet valid up to total degree v"""
    def __init__(self, f, v):
        self.f = trunc(f, v); self.v = v
    def __add__(s, o):
        if not isinstance(o, J): o = J(Rg(o), 99)
        v = min(s.v, o.v); return J(s.f + o.f, v)
    __radd__ = __add__
    def __neg__(s): return J(-s.f, s.v)
    def __sub__(s, o): return s + (-o if isinstance(o, J) else J(Rg(-o), 99))
    def __rsub__(s, o): return (-s) + o
    def __mul__(s, o):
        if not isinstance(o, J): return J(s.f * o, s.v)
        v = min(s.v, o.v); return J(trunc(s.f, v) * trunc(o.f, v), v)
    __rmul__ = __mul__
    def d(s, i): return J(s.f.diff(X[i]), s.v - 1)
    def inv(s):
        a0 = s.f.coeff(1) if hasattr(s.f, 'coeff') else None
        a0 = dict(s.f.terms()).get((0, 0), QQ(0))
        assert a0 != 0
        e = J((s.f - a0) * (QQ(1) / a0), s.v)
        out = J(Rg(1), s.v); p = J(Rg(1), s.v)
        for _ in range(s.v + 1):
            p = p * J(-e.f, e.v)
            out = out + p
        return out * (QQ(1) / a0)
    def c0(s):
        assert s.v >= 0, s.v
        return dict(s.f.terms()).get((0, 0), QQ(0))

random.seed(12345)
g = (h1**2 + h2**2) * QQ(1, 2) + QQ(1, 5) * h1 * h2
for dgr in range(3, N + 1):
    for a in range(dgr + 1):
        g += QQ(random.randint(-9, 9), 7 * dgr) * h1**a * h2**(dgr - a)
G = J(g, N)
H = [[G.d(i).d(j) for j in range(2)] for i in range(2)]
detH = H[0][0] * H[1][1] - H[0][1] * H[1][0]
idet = detH.inv()
U = [[H[1][1] * idet, -H[0][1] * idet], [-H[1][0] * idet, H[0][0] * idet]]

# ---- run's formula (2)
p = [(U[i][0].d(0) + U[i][1].d(1)) * QQ(-1, 2) for i in range(2)]
B = [[p[i].d(j) for j in range(2)] for i in range(2)]
Rrun = (B[0][0] + B[1][1]) * 2
detB = B[0][0] * B[1][1] - B[0][1] * B[1][0]
gradR = [Rrun.d(0), Rrun.d(1)]
UgR = [U[i][0] * gradR[0] + U[i][1] * gradR[1] for i in range(2)]
Lam = (UgR[0].d(0) + UgR[1].d(1)) * QQ(1, 2) - detB * QQ(8, 3)
gL = [Lam.d(0), Lam.d(1)]
BU = [[B[i][0] * U[0][j] + B[i][1] * U[1][j] for j in range(2)] for i in range(2)]
Jv = [U[i][0] * gL[0] + U[i][1] * gL[1] + BU[i][0] * gradR[0] + BU[i][1] * gradR[1] for i in range(2)]
E_run = (Jv[0].d(0) + Jv[1].d(1)).c0()

# ---- direct 4D geometry; coordinates (x1,x2,phi1,phi2); metric depends on x only
Z = J(Rg(0), 99)
gm = [[Z] * 4 for _ in range(4)]
gi = [[Z] * 4 for _ in range(4)]
for i in range(2):
    for j in range(2):
        gm[i][j] = H[i][j]; gm[2 + i][2 + j] = U[i][j]
        gi[i][j] = U[i][j]; gi[2 + i][2 + j] = H[i][j]
def dd(f, a):
    return f.d(a) if a < 2 else J(Rg(0), 99)
Gam = [[[None] * 4 for _ in range(4)] for _ in range(4)]
for a in range(4):
    for b in range(4):
        for c in range(4):
            s = J(Rg(0), 99)
            for e in range(4):
                t = dd(gm[e][c], b) + dd(gm[e][b], c) - dd(gm[b][c], e)
                s = s + gi[a][e] * t
            Gam[a][b][c] = s * QQ(1, 2)
Ric = [[None] * 4 for _ in range(4)]
for b in range(4):
    for c in range(4):
        s = J(Rg(0), 99)
        for a in range(4):
            s = s + dd(Gam[a][b][c], a) - dd(Gam[a][b][a], c)
            for e in range(4):
                s = s + Gam[a][a][e] * Gam[e][b][c] - Gam[a][c][e] * Gam[e][b][a]
        Ric[b][c] = s
Rs = J(Rg(0), 99)
for a in range(4):
    for b in range(4):
        Rs = Rs + gi[a][b] * Ric[a][b]
Ricup = [[None] * 4 for _ in range(4)]
for a in range(4):
    for b in range(4):
        s = J(Rg(0), 99)
        for c in range(4):
            for d_ in range(4):
                s = s + gi[a][c] * Ric[c][d_] * gi[d_][b]
        Ricup[a][b] = s
RicSq = J(Rg(0), 99)
for a in range(4):
    for b in range(4):
        RicSq = RicSq + Ricup[a][b] * Ric[a][b]
def lap(f):  # sqrt(det g)=1 for this metric
    gf = [f.d(0), f.d(1)]
    return (U[0][0] * gf[0] + U[0][1] * gf[1]).d(0) + (U[1][0] * gf[0] + U[1][1] * gf[1]).d(1)
T1 = lap(Rs) * QQ(1, 2) + RicSq * QQ(2, 3) - Rs * Rs * QQ(1, 3)
gRs = [Rs.d(0), Rs.d(1)]
V = [Ricup[i][0] * gRs[0] + Ricup[i][1] * gRs[1] for i in range(2)]
E_geo = (lap(T1) + V[0].d(0) + V[1].d(1)).c0()

# check sqrt det = 1 exactly in jets
detU = U[0][0] * U[1][1] - U[0][1] * U[1][0]
print("det H * det U - 1 (jet, deg<=6) is zero:", (detH * detU - 1).f == 0)
print("R_geo - R_run jet zero:", (Rs - Rrun).f == 0, " R_geo(0) =", Rs.c0(), " R_run(0) =", Rrun.c0())
mixed0 = [Ric[i][2 + j].c0() for i in range(2) for j in range(2)]
print("mixed Ricci x-phi at point:", mixed0)
BUc = [[BU[i][j].c0() for j in range(2)] for i in range(2)]
Rupc = [[Ricup[i][j].c0() for j in range(2)] for i in range(2)]
print("contravariant moment Ricci == B U at point:", BUc == Rupc)
print("Ric.Ric == 2 tr(B^2) at point:", RicSq.c0() == (2 * (B[0][0]*B[0][0] + 2*B[0][1]*B[1][0] + B[1][1]*B[1][1])).c0())
print("E_run =", E_run)
print("E_geo =", E_geo)
print("MATCH" if E_run == E_geo else "MISMATCH")
