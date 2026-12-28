"""Quantities of 5.3 in the constant frame e_a on D, as jets in (z1,z2), from the raw metric.
z1,z2 may be points or balls (then the jets are enclosures on the whole box)."""
from flint import arb, arb_mat, fmpq, fmpz_mat, fmpq_mat, ctx
from tay import Ring, Jet
from psmetric import raw_metric, params, Hf, Jf, Ff, Gf
from data import *

def asqrt(z):
    return z.sqrt()

def xj_jets(z1, z2, d, extra=None):
    R = Ring(2, d, extra)
    x = R.var(0, arb(XC)+arb(F33)*z1, one=arb(F33))
    j = R.var(1, arb(JC)+arb(F44)*z2, one=arb(F44))
    return x, j

def frame_metric(x, j, p):
    """G_ab = F^T G_IJ F (3x3 list of jets), H1=g^{-1}(dz1,dz1), H2"""
    y = -1-j*p['c']
    GI, gxx, gyy = raw_metric(x, y, p['la'], p['nu'], p['sqnu'], p['k'], p['C'])
    FF = [[arb(F[b][a]) for a in range(3)] for b in range(3)]
    G = [[None]*3 for _ in range(3)]
    for a in range(3):
        for b in range(a, 3):
            s = None
            for I in range(3):
                for J in range(3):
                    if FF[I][a].is_zero() or FF[J][b].is_zero():
                        continue
                    t = GI[I][J]*(FF[I][a]*FF[J][b])
                    s = t if s is None else s+t
            G[a][b] = G[b][a] = s
    H1 = (gxx*arb(F33)**2).inv()
    H2 = (gyy*(p['c']*arb(F44))**2).inv()
    return G, H1, H2

def P_raw(x, j, p):
    """P_t = g^{-1}(k,k), k=2dphi-dpsi, from the raw functions without the pole of 1/H(y,x):
       P = (4F(y,x)-4J(x,y)-F(x,y))/(rho^2 H(x,y))"""
    y = -1-j*p['c']
    la, nu, sq, k = p['la'], p['nu'], p['sqnu'], p['k']
    num = 4*Ff(y, x, la, nu, k)-4*Jf(x, y, la, nu, sq, k)-Ff(x, y, la, nu, k)
    d = x-y
    rho2 = -(Gf(x, la, nu)*Gf(y, la, nu))*(4*k**4/(1-nu)**2)/((d*d)*(d*d))
    return num/(rho2*Hf(x, y, la, nu))

def inv3(G):
    a = G
    c00 = a[1][1]*a[2][2]-a[1][2]*a[1][2]
    c01 = a[0][2]*a[1][2]-a[0][1]*a[2][2]
    c02 = a[0][1]*a[1][2]-a[0][2]*a[1][1]
    c11 = a[0][0]*a[2][2]-a[0][2]*a[0][2]
    c12 = a[0][2]*a[0][1]-a[0][0]*a[1][2]
    c22 = a[0][0]*a[1][1]-a[0][1]*a[0][1]
    det = a[0][0]*c00+a[0][1]*c01+a[0][2]*c02
    w = det.inv()
    c = [[c00*w, c01*w, c02*w], [None, c11*w, c12*w], [None, None, c22*w]]
    c[1][0] = c[0][1]; c[2][0] = c[0][2]; c[2][1] = c[1][2]
    return c, det

def kframe():
    """k(e_a), exact"""
    return [2*arb(F[1][a])-arb(F[2][a]) for a in range(3)]


def params_jet(R, T):
    """parameters as jets in the extra variable S = t - T (derivative 1), base value T (a ball)"""
    return params(R.var(R.n-1, T), lambda f: f.sqrt())

def base_list(b):
    G, H1, H2 = b
    return [G[a][c] for a in range(3) for c in range(a, 3)]+[H1, H2]
def base_unlist(L):
    G = [[None]*3 for _ in range(3)]
    n = 0
    for a in range(3):
        for c in range(a, 3):
            G[a][c] = G[c][a] = L[n]; n += 1
    return G, L[6], L[7]
