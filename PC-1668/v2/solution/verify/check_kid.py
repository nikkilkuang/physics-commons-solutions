"""Check 8: exact rational arithmetic (Fractions) on the Kerr spacetime metric at one point, coordinates (t, r, z, phi).
(a) I_1 + i I_2 = 48 M^2/(r + i a z)^6 up to the orientation sign of the dual (Abdelqader-Lake Eq. (A.2)).
(b) A Killing field has (xi, d xi) at p in the common kernel of L_xi g = 0, L_xi R = 0, L_xi (nabla R) = 0. We compute the
    rank over Q of this linear system in the 20 unknowns (xi^m, d_a xi^m). Kernel dimension 2 means: at most two
    independent Killing fields near p. This is independent of the argument in Lemma 2.2."""
from fractions import Fraction as F
import sys
DEG = 4
MON = [(i, j) for d in range(DEG+1) for i in range(d, -1, -1) for j in [d-i]]
IX = {m: k for k, m in enumerate(MON)}
PR = [(a, b, IX[(ma[0]+mb[0], ma[1]+mb[1])]) for a, ma in enumerate(MON) for b, mb in enumerate(MON) if ma[0]+mb[0]+ma[1]+mb[1] <= DEG]


class S:      # truncated Taylor series in (dr, dz), sparse dict of Fractions
    __slots__ = ("c",)
    def __init__(s, c): s.c = {k: v for k, v in c.items() if v}
    def __add__(s, o):
        d = dict(s.c)
        for k, v in (o.c if isinstance(o, S) else {0: F(o)}).items(): d[k] = d.get(k, 0)+v
        return S(d)
    __radd__ = __add__
    def __neg__(s): return S({k: -v for k, v in s.c.items()})
    def __sub__(s, o): return s+(-o)
    def __rsub__(s, o): return (-s)+o
    def __mul__(s, o):
        if not isinstance(o, S): return S({k: v*o for k, v in s.c.items()})
        if not s.c or not o.c: return S({})
        d = {}
        for a, x in s.c.items():
            ma = MON[a]
            for b, y in o.c.items():
                mb = MON[b]; m = (ma[0]+mb[0], ma[1]+mb[1])
                if m[0]+m[1] <= DEG: k = IX[m]; d[k] = d.get(k, 0)+x*y
        return S(d)
    __rmul__ = __mul__
    def inv(s):
        a0 = s.c[0]; u = S({k: -v/a0 for k, v in s.c.items() if k}); out = S({0: F(1)}); p = S({0: F(1)})
        for _ in range(DEG): p = p*u; out = out+p
        return out*(1/a0)
    def d(s, i):   # derivative; i = 1 (r), 2 (z); zero for t, phi
        if i not in (1, 2): return S({})
        q = i-1; out = {}
        for k, v in s.c.items():
            m = list(MON[k])
            if m[q]: m[q] -= 1; out[IX[tuple(m)]] = v*(m[q]+1)
        return S(out)
    def val(s): return s.c.get(0, F(0))


O = S({}); R4 = range(4)
def main(r0, z0, M=F(1), a=F(3, 5)):
    r = S({0: r0, IX[(1, 0)]: F(1)}); z = S({0: z0, IX[(0, 1)]: F(1)})
    Sig = r*r+a*a*z*z; iS = Sig.inv(); Del = r*r-2*M*r+a*a; s2 = 1-z*z
    g = [[O]*4 for _ in R4]
    g[0][0] = -(1-2*M*r*iS); g[0][3] = g[3][0] = -2*M*a*r*s2*iS; g[1][1] = Sig*Del.inv(); g[2][2] = Sig*s2.inv()
    g[3][3] = s2*(r*r+a*a+2*M*a*a*r*s2*iS)
    db = (g[0][0]*g[3][3]-g[0][3]*g[0][3]).inv()
    gi = [[O]*4 for _ in R4]
    gi[0][0] = g[3][3]*db; gi[3][3] = g[0][0]*db; gi[0][3] = gi[3][0] = -g[0][3]*db; gi[1][1] = g[1][1].inv(); gi[2][2] = g[2][2].inv()
    dg = [[[g[i][j].d(k) for k in R4] for j in R4] for i in R4]
    Gl = [[[(dg[l][i][j]+dg[l][j][i]-dg[i][j][l])*F(1, 2) for j in R4] for i in R4] for l in R4]
    def ssum(it):
        t = O
        for x in it: t = t+x
        return t
    G = [[[ssum(gi[k][l]*Gl[l][i][j] for l in R4 if gi[k][l].c and Gl[l][i][j].c) for j in R4] for i in R4] for k in R4]
    pr = [(i, j) for i in R4 for j in range(i+1, 4)]
    Rm = {}
    for (k, l) in pr:                                          # R^i_{jkl} -> lower
        up = [[G[i][l][j].d(k)-G[i][k][j].d(l)+ssum(G[i][k][m]*G[m][l][j]-G[i][l][m]*G[m][k][j] for m in R4) for j in R4] for i in R4]
        for i in R4:
            for j in R4:
                v = ssum(g[i][m]*up[m][j] for m in R4 if g[i][m].c); Rm[i, j, k, l] = v; Rm[i, j, l, k] = -v
    get = lambda T, *ix: T.get(ix, O)
    ric = max(abs(ssum(gi[k][l]*get(Rm, k, i, l, j) for k in R4 for l in R4).val()) for i in R4 for j in R4)
    # invariants at p
    gv = [[gi[i][j].val() for j in R4] for i in R4]; Rv = {k: v.val() for k, v in Rm.items() if v.val()}
    def raise2(T): return {(m, n, k, l): sum(gv[m][i]*gv[n][j]*T.get((i, j, k, l), 0) for i in R4 for j in R4) for m in R4 for n in R4 for k in R4 for l in R4}
    U = raise2(Rv)                                            # R^{mn}_{kl}
    I1 = sum(U[m, n, k, l]*U[k, l, m, n] for m in R4 for n in R4 for k in R4 for l in R4)
    from itertools import permutations
    eps = {}
    for p in permutations(range(4)):
        sg = 1
        for i in range(4):
            for j in range(i+1, 4):
                if p[i] > p[j]: sg = -sg
        eps[p] = sg
    sq = Sig.val()                                            # sqrt(-g) = Sigma in (t, r, z, phi)
    # *R^{mn}{}_{kl} = (1/2) eps^{mnpq} R_{pqkl}, eps^{mnpq} = -[mnpq]/sqrt(-g)
    St = {(m, n, k, l): F(-1, 2)*sum(e*Rv.get((p[2], p[3], k, l), 0) for p, e in eps.items() if p[0] == m and p[1] == n)/sq for m in R4 for n in R4 for k in R4 for l in R4}
    I2 = sum(St[m, n, k, l]*U[k, l, m, n] for m in R4 for n in R4 for k in R4 for l in R4)
    re, im = r0, a*z0; w = (F(1), F(0))
    for _ in range(6): w = (w[0]*re-w[1]*im, w[0]*im+w[1]*re)
    n2 = w[0]**2+w[1]**2; tgt = (48*M*M*w[0]/n2, -48*M*M*w[1]/n2)
    print(f"point r = {r0}, z = {z0}: max |Ric| = {ric}; I_1 - Re W_1 = {I1-tgt[0]}; |I_2| - |Im W_1| = {abs(I2)-abs(tgt[1])}; all zero:", ric == 0 and I1 == tgt[0] and abs(I2) == abs(tgt[1]))
    # nabla R
    DR = {}
    for e in R4:
        for i, j in pr:
            for k, l in pr:
                if (k, l) < (i, j): continue
                v = get(Rm, i, j, k, l).d(e)
                for m in R4:
                    v = v-(G[m][e][i]*get(Rm, m, j, k, l)+G[m][e][j]*get(Rm, i, m, k, l)+G[m][e][k]*get(Rm, i, j, m, l)+G[m][e][l]*get(Rm, i, j, k, m))
                for (A, B, sA) in ((i, j, 1), (j, i, -1)):
                    for (C, D, sC) in ((k, l, 1), (l, k, -1)):
                        DR[e, A, B, C, D] = v*(sA*sC); DR[e, C, D, A, B] = v*(sA*sC)
    def lie_rows(T, rank):
        """rows of L_xi T = 0 in the unknowns xi^m (4) and d_a xi^m (16)"""
        from itertools import product
        rows = []
        for ix in product(R4, repeat=rank):
            row = [F(0)]*20; t = T(*ix)
            for m in (1, 2): row[m] += t.d(m).val()
            for q in range(rank):
                for m in R4:
                    jx = list(ix); jx[q] = m; row[4+4*ix[q]+m] += T(*jx).val()
            if any(row): rows.append(row)
        return rows
    def rank(rows):
        rows = [r[:] for r in rows]; rk = 0
        for c in range(20):
            piv = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
            if piv is None: continue
            rows[rk], rows[piv] = rows[piv], rows[rk]; pv = rows[rk][c]
            for i in range(rk+1, len(rows)):
                if rows[i][c]:
                    f = rows[i][c]/pv; rows[i] = [x-f*y for x, y in zip(rows[i], rows[rk])]
            rk += 1
        return rk
    A = lie_rows(lambda i, j: g[i][j], 2); B = lie_rows(lambda *x: get(Rm, *x), 4)
    C = lie_rows(lambda *x: get(DR, *x), 5)
    r1, r2, r3 = rank(A), rank(A+B), rank(A+B+C)
    print(f"   kernel dimensions of (L g), (L g, L R), (L g, L R, L nabla R) at p: {20-r1}, {20-r2}, {20-r3}; equal to 10, 4, 2:", (20-r1, 20-r2, 20-r3) == (10, 4, 2))
    return 20-r3


if __name__ == "__main__":
    assert main(F(2), F(1, 3)) == 2
