"""normalisation determinant of the exact sequence  Wg --N--> W --F--> Wg :  v = [G | phi | D],  N zeta = X G,  F X = zeta P,  P D = 1, P phi = 0 (phi: physical solutions, J >= 2, local representatives).
For every pair of BRST-consistent spaces:  ln det(fields) - 2 ln det(ghosts) + ln det v = ln det(physical modes) + local terms at r -> infinity."""
from pwbc import *
def inv_ser(Y):
    I0 = Y[0].inv().mid(); I = [I0]
    for n in range(1, AM):
        s = Y[1]*I[n-1]
        for k in range(2, n+1): s = s+Y[k]*I[n-k]
        I.append((I0*s*(-1)).mid())
    return I
def rows_of(x, r): return [arb_mat(len(r), m.ncols(), [m[i, j] for i in r for j in range(m.ncols())]) for m in x]
def cols_of(x, c): return [arb_mat(m.nrows(), len(c), [m[i, j] for i in range(m.nrows()) for j in c]) for m in x]
def embed(x, r, n):
    """rows r of an n-row matrix series"""
    R = []
    for m in x:
        y = [[arb(0)]*m.ncols() for _ in range(n)]
        for a, i in enumerate(r):
            for j in range(m.ncols()): y[i][j] = m[a, j]
        R.append(arb_mat(n, m.ncols(), [e for q in y for e in q]))
    return R
def hcat(*xs): return [arb_mat(xs[0][a].nrows(), sum(x[a].ncols() for x in xs), [e for i in range(xs[0][a].nrows()) for x in xs for e in [x[a][i, j] for j in range(x[a].ncols())]]) for a in range(AM)]
def neg(x): return [m*(-1) for m in x]
def one(n): return [arb_mat(n, n, [arb(1) if i == j else arb(0) for i in range(n) for j in range(n)])]+[mz(n, n) for _ in range(AM-1)]
def mul(x, y):
    n, k, m = x[0].nrows(), x[0].ncols(), y[0].ncols()
    return smul(x, y) if n and k and m else [mz(n, m) for _ in range(AM)]
class DetV:
    def __init__(self, bc): self.bc = bc; self.c0, self.c1, self.c2 = {}, {}, {}
    def chan(self, J, par): 
        S = self.bc.tow(2, J, par)
        if S is None: return None
        b = basis(2, J); ch = [(b[i][0], b[i][1]) for i in S['st']]; f = lambda k, L: ch.index((k, L)) if (k, L) in ch else None
        if par == (-1)**J: sD = [f('ti', J+1), f('s2', J) if J >= 2 else (f('tr', 1) if J == 1 else None), f('s2', J+2)]; x = [f('tt', J)] if J >= 2 else []
        else: sD = [f('s2', J+1)]; x = [f('ti', J)] if J >= 2 else []
        return ch, [i for i in sD if i is not None], x
    def GP0(self, J, par):
        bc = self.bc; k0, g0 = bc.get0(J, par); N, F = bc.data('N', 0, J, par), bc.data('F', 0, J, par); return (sadd(N['II'], smul(N['IK'], g0)), sadd(F['II'], smul(F['IK'], k0))) if N else (None, None)
    def GP1(self, J, par, j):
        bc = self.bc; pj = par*bc.tp; k0, g0 = bc.get0(J, par); k1, g1 = bc.get1(J, par, j); N1, F1, Nj, Fj = bc.data('N', 1, J, par, j) if bc.ch(1, J, par) else None, bc.data('F', 1, J, par, j), bc.data('N', 0, j, pj), bc.data('F', 0, j, pj); G = P = None
        if N1: G = sadd(N1['II'], smul(N1['IK'], g0)); G = sadd(G, smul(Nj['IK'], g1)) if Nj and bc.ch(1, j, pj) else G
        if F1: P = sadd(F1['II'], smul(F1['IK'], k0), smul(Fj['IK'], k1))
        return G, P
    def GP2(self, J, par):
        bc = self.bc; pj = par*bc.tp; k0, g0 = bc.get0(J, par)
        if (J, par) not in bc.k2: bc.solve2(J, par)
        N0, F0, N2, F2 = bc.data('N', 0, J, par), bc.data('F', 0, J, par), bc.data('N', 2, J, par), bc.data('F', 2, J, par); G = sadd(N2['II'], smul(N2['IK'], g0), smul(N0['IK'], bc.g2[J, par])); P = sadd(F2['II'], smul(F2['IK'], k0), smul(F0['IK'], bc.k2[J, par]))
        for j in bc.tow(2, J, par)['J1s']:
            w = w3j2(j, J, 1 if min(j, J) >= 1 else 0); k1, g1 = bc.get1(J, par, j)
            if bc.ch(1, j, pj): G = sadd(G, scal(smul(bc.data('N', 1, j, pj, J)['IK'], g1), w))
            P = sadd(P, scal(smul(bc.data('F', 1, j, pj, J)['IK'], k1), w))
        return G, P
    def v0(self, J, par):
        if (J, par) in self.c0: return self.c0[J, par]
        ch, sD, x = self.chan(J, par); n = len(ch); G, P = self.GP0(J, par)
        if not self.bc.ch(1, J, par): raise ValueError
        Pi = inv_ser(cols_of(P, sD)); D = embed(Pi, sD, n); m = len(sD); phi = embed(sadd(neg(mul(Pi, cols_of(P, x)))), sD, n) if x else [mz(n, 0) for _ in range(AM)]
        if x: phi[0] = phi[0]+arb_mat(n, 1, [arb(1) if i == x[0] else arb(0) for i in range(n)])
        v = hcat(G, phi, D); self.c0[J, par] = dict(v=v, vi=inv_ser(v), Pi=Pi, sD=sD, S=hcat(phi, D), n=n, m=m, P=P, G=G); return self.c0[J, par]
    def v1(self, J, par, j):
        """columns of sector J, rows of sector j"""
        if (J, par, j) in self.c1: return self.c1[J, par, j]
        pj = par*self.bc.tp; X, Z = self.v0(J, par), self.v0(j, pj); G1, P1 = self.GP1(J, par, j); S1 = embed(neg(mul(Z['Pi'], mul(P1, X['S']))), Z['sD'], Z['n']); self.c1[J, par, j] = dict(v=hcat(G1, S1), S=S1, P=P1); return self.c1[J, par, j]
    def v2(self, J, par):
        X = self.v0(J, par); G2, P2 = self.GP2(J, par); r = mul(P2, X['S'])
        for j in self.bc.tow(2, J, par)['J1s']: r = sadd(r, scal(mul(self.v1(j, par*self.bc.tp, J)['P'], self.v1(J, par, j)['S']), w3j2(j, J, 1 if min(j, J) >= 1 else 0)))
        return hcat(G2, embed(neg(mul(X['Pi'], r)), X['sD'], X['n']))
    def lndet(self, Jm):
        """orders (3,0) and (3,2) of ln det v, by J (pairs split half-half)"""
        tr_ = lambda x: [sum((m[i, i] for i in range(m.nrows())), arb(0)) for m in x]; out = {}
        for J in range(Jm+1):
            r30 = r32 = arb(0); full = [arb(0)]*AM
            for par in (1, -1):
                if self.bc.tow(2, J, par) is None: continue
                X = self.v0(J, par); U = [X['vi'][0]*m for m in X['v']]; t3 = tr_([U[3]-U[1]*U[2]+U[1]*U[1]*U[1]*(arb(1)/3)])[0]; r30 = r30+(2*J+1)*t3; a2 = tr_(mul(X['vi'], self.v2(J, par))); full = [x+y for x, y in zip(full, a2)]
                for j in self.bc.tow(2, J, par)['J1s']:
                    if self.bc.tow(2, j, par*self.bc.tp) is None: continue
                    Z = self.v0(j, par*self.bc.tp); w = w3j2(j, J, 1 if min(j, J) >= 1 else 0); t = tr_(mul(mul(X['vi'], self.v1(j, par*self.bc.tp, J)['v']), mul(Z['vi'], self.v1(J, par, j)['v']))); full = [x-y*w/2 for x, y in zip(full, t)]
            out[J] = (r30.mid(), [x.mid() for x in full])
        return out
