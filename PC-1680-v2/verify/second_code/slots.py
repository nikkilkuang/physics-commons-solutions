"""Linear algebra of the 15 slots and of the amplitudes f:  U_ab = i_ab (L f)_ab."""
from flint import arb, arb_mat, fmpq, fmpq_mat, ctx
from data import *

MER = (3, 4)
def ismer(a):
    return a >= 3
def phase(a, b):
    """power of i in i_ab"""
    return 1 if ismer(a) != ismer(b) else 0

POS = {}
for i_, (a_, b_) in enumerate(SLOTS):
    POS[(a_, b_)] = i_; POS[(b_, a_)] = i_

def S_int(a, p):
    """15x15 integer matrix of h -> (X h + h X^T), for X = unit matrix E_{ap}: (X h)_{ab} = X_a^p h_{pb}"""
    M = [[0]*15 for _ in range(15)]
    for r, (i, j) in enumerate(SLOTS):
        # (Xh)_{ij} + (Xh)_{ji}
        if i == a:
            M[r][POS[(p, j)]] += 1
        if j == a:
            M[r][POS[(p, i)]] += 1
    return M

L_INT = load_L()
Lq = fmpq_mat(15, 15, [fmpq(v, 10**9) for r in L_INT for v in r])
Lqi = Lq.inv()

def to_arb_mat(Mq):
    return arb_mat(Mq.nrows(), Mq.ncols(), [arb(Mq[i, j]) for i in range(Mq.nrows()) for j in range(Mq.ncols())])

def conj_L(M):
    """L^{-1} M L exactly (M integer or rational list of lists) -> fmpq_mat"""
    Mq = fmpq_mat(15, 15, [fmpq(v) for r in M for v in r])
    return Lqi*Mq*Lq

# ---- constant matrices on amplitudes f (exact rationals) ---------------------------------
# M acts on g = L f (real) by  sigma_{ab} * 2 * S(X),  sigma=-1 if phase(a,b)=0, +1 if phase=1,
#   because 2 i * i_{pb}/i_{ab} = 2i*i = -2 (row of phase 0) or 2i/i = 2 (row of phase 1).
# B_i acts by V^i + 2 H_i S(Y_i).
def Mbasis(a, p):
    """matrix on f of  X = E_{ap}  in the operator M (needs ismer(a) != ismer(p))"""
    S = S_int(a, p)
    out = []
    for r, (i, j) in enumerate(SLOTS):
        s = -2 if phase(i, j) == 0 else 2
        out.append([s*v for v in S[r]])
    return conj_L(out)
def Ybasis(a, p):
    """matrix on f of h -> (Y h + h Y^T) for Y = E_{ap} (ismer(a)==ismer(p))"""
    return conj_L(S_int(a, p))

XPAIRS = [(a, 3+i) for a in range(3) for i in range(2)]+[(3+i, a) for i in range(2) for a in range(3)]
YPAIRS = [(a, b) for a in range(3) for b in range(3)]+[(3+i, 3+j) for i in range(2) for j in range(2)]
_cache = {}
def Mbig():
    """225 x len(XPAIRS) arb matrix: column = flattened Mbasis"""
    key = ('M', ctx.prec)
    if key not in _cache:
        cols = [Mbasis(*q) for q in XPAIRS]
        _cache[key] = arb_mat(225, len(cols), [arb(c[r, s]) for r in range(15) for s in range(15) for c in cols])
    return _cache[key]
def Ybig():
    key = ('Y', ctx.prec)
    if key not in _cache:
        cols = [Ybasis(*q) for q in YPAIRS]
        _cache[key] = arb_mat(225, len(cols), [arb(c[r, s]) for r in range(15) for s in range(15) for c in cols])
    return _cache[key]
def Larb():
    key = ('L', ctx.prec)
    if key not in _cache:
        _cache[key] = (to_arb_mat(Lq), to_arb_mat(Lqi))
    return _cache[key]

def unflat(col, n=15):
    """arb_mat 225 x 1 or list -> 15x15"""
    return arb_mat(n, n, col)

def M_on_f(X, idx):
    """matrix of M for the Taylor coefficient number idx of X"""
    v = arb_mat(len(XPAIRS), 1, [X[a][p].c[idx] for a, p in XPAIRS])
    return unflat((Mbig()*v).entries())
def SY_on_f(Y, idx):
    v = arb_mat(len(YPAIRS), 1, [Y[a][p].c[idx] for a, p in YPAIRS])
    return unflat((Ybig()*v).entries())

def M_vec(X, idx):
    """5x5 matrix of M on covector amplitudes"""
    out = [arb(0)]*25
    for a, p in XPAIRS:
        out[5*a+p] = X[a][p].c[idx]*(2 if ismer(a) else -2)
    return arb_mat(5, 5, out)
def SY_vec(Y, idx):
    out = [arb(0)]*25
    for a, p in YPAIRS:
        out[5*a+p] = Y[a][p].c[idx]
    return arb_mat(5, 5, out)

def Gram(Q):
    """Q: function (a,b)->arb (symmetric, block).  |U|^2 = Q^{ac}Q^{bd}U_ab conj(U_cd)  on the 15 slots"""
    out = []
    for (a, b) in SLOTS:
        for (c, d) in SLOTS:
            s = Q(a, c)*Q(b, d)
            if a != b:
                s = s+Q(b, c)*Q(a, d)
            if c != d:
                s = s+Q(a, d)*Q(b, c)
            if a != b and c != d:
                s = s+Q(b, d)*Q(a, c)
            out.append(s)
    return arb_mat(15, 15, out)
