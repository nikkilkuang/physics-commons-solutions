"""Small jet calculus used by the checks. All numbers are mpmath reals with 60 digits.

A 'field' is a function of the point y = (r, z, phi) that accepts Taylor numbers. We need values, first and second
derivatives of the metric and values and first derivatives of the momentum density at one point, and the dependence on a
perturbation parameter e up to order e^2. We therefore work in the truncated polynomial ring
      R = reals[dr, dz, dphi, e] / (total degree in (dr,dz,dphi) > 2, degree in e > 2).
The constraint densities are then computed from these jets with the textbook formulas (Christoffel symbols etc.),
written here from scratch; no formula of proof.md or of the prior package is used."""
import itertools
import mpmath as mp
mp.mp.dps = 60

EMAX, YMAX = 2, 2
MONO = [(i, j, k, l) for i in range(YMAX+1) for j in range(YMAX+1) for k in range(YMAX+1) for l in range(EMAX+1)
        if i+j+k <= YMAX]
IDX = {m: n for n, m in enumerate(MONO)}
PAIRS = [[] for _ in MONO]
for a, ma in enumerate(MONO):
    for b, mb in enumerate(MONO):
        mc = tuple(x+y for x, y in zip(ma, mb))
        if mc in IDX:
            PAIRS[IDX[mc]].append((a, b))


class T:
    __slots__ = ("c",)

    def __init__(self, c):
        self.c = c

    @staticmethod
    def const(v):
        c = [mp.mpf(0)]*len(MONO); c[0] = mp.mpf(v); return T(c)

    @staticmethod
    def var(i, v0=0):
        c = [mp.mpf(0)]*len(MONO); c[0] = mp.mpf(v0)
        m = [0, 0, 0, 0]; m[i] = 1; c[IDX[tuple(m)]] = mp.mpf(1); return T(c)

    def __add__(self, o):
        o = o if isinstance(o, T) else T.const(o)
        return T([a+b for a, b in zip(self.c, o.c)])
    __radd__ = __add__

    def __neg__(self): return T([-a for a in self.c])
    def __sub__(self, o): return self + (-(o if isinstance(o, T) else T.const(o)))
    def __rsub__(self, o): return T.const(o) + (-self)

    def __mul__(self, o):
        if not isinstance(o, T):
            o = mp.mpf(o); return T([a*o for a in self.c])
        x, y = self.c, o.c
        return T([mp.fsum(x[a]*y[b] for a, b in p if x[a] and y[b]) for p in PAIRS])
    __rmul__ = __mul__

    def compose(self, derivs):
        """f(self) from the list [f, f', f''/2!, ...] evaluated at the constant term."""
        u = T(list(self.c)); u.c[0] = mp.mpf(0)
        out = T.const(derivs[0]); pw = T.const(1)
        for d in derivs[1:]:
            pw = pw*u; out = out + pw*d
        return out

    def __pow__(self, p):
        x0 = self.c[0]; n = YMAX+EMAX
        return self.compose([mp.binomial(p, k)*mp.power(x0, p-k) for k in range(n+1)])

    def __truediv__(self, o):
        if not isinstance(o, T): return self*(mp.mpf(1)/mp.mpf(o))
        return self*(o**(-1))
    def __rtruediv__(self, o): return T.const(o)*(self**(-1))

    def d(self, i):
        """derivative with respect to y_i (loses one order in y; the caller must respect this)"""
        c = [mp.mpf(0)]*len(MONO)
        for m, v in zip(MONO, self.c):
            if m[i] and v:
                q = list(m); q[i] -= 1; c[IDX[tuple(q)]] = v*m[i]
        return T(c)

    def e_part(self, l):
        """coefficient of e^l at the base point"""
        return self.c[IDX[(0, 0, 0, l)]]


def fn(x, f, n=YMAX+EMAX):
    """analytic function f applied to a Taylor number"""
    return x.compose(mp.taylor(f, x.c[0], n))


def det3(g):
    return (g[0][0]*(g[1][1]*g[2][2]-g[1][2]*g[2][1]) - g[0][1]*(g[1][0]*g[2][2]-g[1][2]*g[2][0])
            + g[0][2]*(g[1][0]*g[2][1]-g[1][1]*g[2][0]))


def inv3(g):
    D = det3(g); iD = 1/D
    c = lambda i, j: (g[(i+1) % 3][(j+1) % 3]*g[(i+2) % 3][(j+2) % 3] - g[(i+1) % 3][(j+2) % 3]*g[(i+2) % 3][(j+1) % 3])
    return [[c(j, i)*iD for j in range(3)] for i in range(3)], D


def ricci_scalar(g):
    gi, _ = inv3(g); R3 = range(3)
    dg = [[[g[i][j].d(k) for k in R3] for j in R3] for i in R3]
    G = [[[mp.mpf(1)/2*sum((gi[k][l]*(dg[l][i][j]+dg[l][j][i]-dg[i][j][l]) for l in R3), T.const(0)) for j in R3]
          for i in R3] for k in R3]          # G[k][i][j] = Gamma^k_ij
    def ric(i, j):
        s = T.const(0)
        for k in R3:
            s = s + G[k][i][j].d(k) - G[k][i][k].d(j)
            for l in R3:
                s = s + G[k][k][l]*G[l][i][j] - G[k][j][l]*G[l][i][k]
        return s
    Rc = [[ric(i, j) for j in R3] for i in R3]
    return sum((gi[i][j]*Rc[i][j] for i in R3 for j in R3), T.const(0)), G, Rc, gi


def constraints(g, P):
    """densities H = sqrt(g) R + ((tr P)^2/2 - |P|^2)/sqrt(g), M_j = d_i(P^{ik} g_kj) - P^{ik} d_j g_ik / 2"""
    R3 = range(3)
    R, _, _, _ = ricci_scalar(g)
    sg = det3(g)**(mp.mpf(1)/2)
    trP = sum((g[i][j]*P[i][j] for i in R3 for j in R3), T.const(0))
    Pl = [[sum((g[i][k]*P[k][j] for k in R3), T.const(0)) for j in R3] for i in R3]     # P_i^j
    PP = sum((Pl[i][j]*Pl[j][i] for i in R3 for j in R3), T.const(0))
    H = sg*R + (trP*trP*(mp.mpf(1)/2) - PP)/sg
    M = []
    for j in R3:
        s = T.const(0)
        for i in R3:
            s = s + sum((P[i][k]*g[k][j] for k in R3), T.const(0)).d(i)
            for k in R3:
                s = s - P[i][k]*g[i][k].d(j)*(mp.mpf(1)/2)
        M.append(s)
    return H, M


def kerr_fields(m, a, y):
    """Kerr slice t_BL = 0 in coordinates (r, z = cos theta, phi): A1, A2, X, N, beta as Taylor numbers"""
    r, z = y[0], y[1]
    Sig = r*r + a*a*z*z; Del = r*r - 2*m*r + a*a; S2 = 1 - z*z
    D = (r*r+a*a)*(r*r+a*a) - a*a*Del*S2
    half = mp.mpf(1)/2
    A1 = Sig/Del; A2 = Sig/S2; X = (D*S2/Sig)**half; N = (Sig*Del/D)**half; beta = -2*m*a*r/D
    return A1, A2, X, N, beta


def kerr_data(m, a, y):
    """(g_ij, P^ij) with K = (1/2) L_n g, n the future normal, so K_{r phi} = -X^2 d_r beta/(2N), etc."""
    A1, A2, X, N, beta = kerr_fields(m, a, y)
    O = T.const(0)
    g = [[A1, O, O], [O, A2, O], [O, O, X*X]]
    K13 = -X*X*beta.d(0)/(2*N); K23 = -X*X*beta.d(1)/(2*N)
    sg = (A1*A2)**(mp.mpf(1)/2)*X
    P13 = sg*K13/(A1*X*X); P23 = sg*K23/(A2*X*X)         # tr K = 0
    P = [[O, O, P13], [O, O, P23], [P13, P23, O]]
    return g, P, N, beta


def point(r, z, phi=0):
    return [T.var(0, r), T.var(1, z), T.var(2, phi)]
