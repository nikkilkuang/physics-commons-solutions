"""Radial recursion and determinants per total angular momentum J (see pwop.py)."""
import sys, os, time, pickle
from pwop import *
import mpmath as mp
IDX_SIG = [0, 1, -1, 0]                                   # spin projection carried by a lower index t,p,m,z
E2 = [Rational(1), Rational(1, 2), Rational(1, 2), Rational(1)]
def basis(rank, J):
    """channels (kind, L, S, number of spatial indices)"""
    if rank == 0: return [('s', J, 0, 0)]
    if rank == 1: return [('t', J, 0, 0)]+[('v', L, 1, 1) for L in range(max(0, abs(J-1)), J+2)]
    return [('tt', J, 0, 0)]+[('ti', L, 1, 1) for L in range(abs(J-1), J+2)]+[('tr', J, 0, 2)]+[('s2', L, 2, 2) for L in range(abs(J-2), J+3)]
def parity(ch): return (-1)**(ch[1]+ch[3])
class Harm:
    """solid harmonics S_{L,m} = r^L Y_{Lm} and derivatives at the nodes (r=1, phi=0)"""
    def __init__(self, bg): self.bg = bg; self.y = {}
    def Y(self, L, m):
        nq = self.bg.nq
        if L < 0 or abs(m) > L: return [arb(0)]*nq
        if (L, m) in self.y: return self.y[L, m]
        if m < 0: v = [x*(-1)**m for x in self.Y(L, -m)]
        elif L == m:
            v = [ (arb(1)/(4*arb.pi())).sqrt() ]*nq
            for k in range(1, m+1): v = [-x*(A(Rational(2*k+1, 2*k))).sqrt()*s for x, s in zip(v, self.bg.s)]
        else:
            l = L-1; a = A(Rational(4*L*L-1, L*L-m*m)).sqrt(); b = A(Rational(l*l-m*m, 4*l*l-1)).sqrt() if l > m else arb(0)
            y1 = self.Y(l, m); y2 = self.Y(l-1, m); v = [(a*(c*p-b*q)).mid() for c, p, q in zip(self.bg.c, y1, y2)]
        self.y[L, m] = v; return v
    def der(self, terms, i):
        """terms: {(L,m): coef} ; derivative with respect to p, m, z (i = 1, 2, 3)"""
        R = {}
        for (L, m), c in terms.items():
            if L == 0: continue
            f = Rational(2*L+1, 2*L-1)
            if i == 3: k, r = (L-1, m), sq(f*(L-m)*(L+m))
            elif i == 2: k, r = (L-1, m+1), sq(f*(L-m)*(L-m-1))/2
            else: k, r = (L-1, m-1), -sq(f*(L+m)*(L+m-1))/2
            if abs(k[1]) <= k[0]: R[k] = R.get(k, arb(0))+c*r
        return R
    def val(self, terms):
        nq = self.bg.nq; v = [arb(0)]*nq
        for (L, m), c in terms.items(): v = [x+c*y for x, y in zip(v, self.Y(L, m))]
        return v
def coefs(rank, J, M, ch):
    """components (index tuple) -> (L, m_L, coefficient) of the normalised harmonic, lower coordinate components"""
    kind, L, S, n = ch; e = {0: arb(1), 1: -sq(Rational(1, 2)), 2: sq(Rational(1, 2)), 3: arb(1)}; R = {}
    if kind in ('s', 't', 'tt'): R[() if kind == 's' else (0,) if kind == 't' else (0, 0)] = (L, M, arb(1))
    elif kind in ('v', 'ti'):
        for i in (1, 2, 3):
            s = IDX_SIG[i]; c = cg(L, M-s, 1, s, J, M)*e[i]
            R[(i,) if kind == 'v' else (0, i)] = (L, M-s, c*(1 if kind == 'v' else sq(Rational(1, 2))))
    else:
        for i in (1, 2, 3):
            for j in range(i, 4):
                s = IDX_SIG[i]+IDX_SIG[j]; c = cg(1, IDX_SIG[i], 1, IDX_SIG[j], S, s)*cg(L, M-s, S, s, J, M)*e[i]*e[j]
                R[(i, j)] = (L, M-s, c)
    return R
class Ops:
    """matrix elements for one field: rank, rho"""
    def __init__(self, bg, rank, rho=0):
        self.bg, self.rank = bg, rank; comps, B, C = bg.matrices(rank, rho); self.comps = comps; nc = len(comps); nq = bg.nq; self.H = Harm(bg); self.cache = {}; self.fcache = {}
        self.wt = [(2 if rank == 2 and c[0] != c[1] else 1)/ (E2[c[0]]*E2[c[1]] if rank == 2 else E2[c[0]] if rank == 1 else Rational(1)) for c in comps]
        rb = [None]+[[ (s/2) for s in bg.s], [(s/2) for s in bg.s], bg.c]                # d_p r, d_m r, d_z r at r=1
        self.rb = rb; self.op = {}
        for o in ORD:
            if o == (0, 0): continue
            g = bg.gi.d.get(o); L = []
            for q in range(nq):
                Bm = [arb_mat(nc, nc, [B[o][q, b, i, j] for i in range(nc) for j in range(nc)]) for b in range(4)]
                Br = Bm[1]*rb[1][q]+Bm[2]*rb[2][q]+Bm[3]*rb[3][q]; Cm = arb_mat(nc, nc, [C[o][q, i, j] for i in range(nc) for j in range(nc)])
                gg = [[g[q, a, b] if g is not None else arb(0) for b in range(4)] for a in range(4)]
                L.append((gg, Bm, Br, Cm))
            self.op[o] = L
    def field(self, J, M):
        """arrays at each node: val, D_b, D_bc as nc x nbasis matrices"""
        if (J, M) in self.fcache: return self.fcache[J, M]
        ch = basis(self.rank, J); nc, nb, nq = len(self.comps), len(ch), self.bg.nq; sl = {(): None}; keys = [()]+[(b,) for b in (1, 2, 3)]+[(b, c) for b in (1, 2, 3) for c in range(b, 4)]
        dat = {k: [[arb(0)]*(nc*nb) for _ in range(nq)] for k in keys}
        for ib, c in enumerate(ch):
            for comp, (L, m, co) in coefs(self.rank, J, M, c).items():
                if co.is_zero() or abs(m) > L: continue
                ic = self.comps.index(comp); t0 = {(L, m): co}; T = {(): t0}
                for b in (1, 2, 3): T[(b,)] = self.H.der(t0, b)
                for b in (1, 2, 3):
                    for d in range(b, 4): T[(b, d)] = self.H.der(T[(b,)], d)
                for k in keys:
                    v = self.H.val(T[k])
                    for q in range(nq): dat[k][q][ic*nb+ib] = v[q]
        F = {k: [arb_mat(nc, nb, x) for x in v] for k, v in dat.items()}; self.fcache[J, M] = (ch, F); return ch, F
    def elements(self, o, J1, J, M):
        """<J1 M| V^(a,b) |J M> as dict (k,j) -> matrix ; V = -(perturbation of the box-type operator)"""
        key = (o, J1, J, M)
        if key in self.cache: return self.cache[key]
        ch, F = self.field(J, M); ch1, F1 = self.field(J1, M); nc, nb, nb1 = len(self.comps), len(ch), len(ch1); R = {k: arb_mat(nb1, nb) for k in ((0,0), (0,1), (0,2), (1,0), (1,1), (2,0))}; rb = self.rb
        for q in range(self.bg.nq):
            gg, Bm, Br, Cm = self.op[o][q]; v = F[()][q]; D = {b: F[(b,)][q] for b in (1, 2, 3)}; r = {b: rb[b][q] for b in (1, 2, 3)}
            x00 = Cm*v+Bm[1]*D[1]+Bm[2]*D[2]+Bm[3]*D[3]; x01 = Br*v; s2 = arb(0); s1 = arb(0)
            for b in (1, 2, 3):
                for c in range(b, 4):
                    g = gg[b][c]*(1 if b == c else 2)
                    if g.is_zero(): continue
                    x00 = x00+F[(b, c)][q]*g; x01 = x01+(D[c]*r[b]+D[b]*r[c])*g
                    rbc = {(1, 2): Rational(1, 2), (3, 3): Rational(1)}.get((b, c)); s1 = s1+g*((A(rbc) if rbc else arb(0))-2*r[b]*r[c]); s2 = s2+g*r[b]*r[c]      # d_b d_c r = eta_bc - r_b r_c
            x01 = x01+v*s1; x02 = v*s2; x10 = Bm[0]*v; s = arb(0)
            for b in (1, 2, 3):
                g = 2*gg[0][b]
                if not g.is_zero(): x10 = x10+D[b]*g; s = s+g*r[b]
            x11 = v*s; x20 = v*gg[0][0]
            W = 2*arb.pi()*self.bg.w[q]; P = arb_mat(nb1, nc, [F1[()][q][j, i]*A(self.wt[j])*W for i in range(nb1) for j in range(nc)])
            for k, x in (((0,0), x00), ((0,1), x01), ((0,2), x02), ((1,0), x10), ((1,1), x11), ((2,0), x20)): R[k] = R[k]-P*x
        R = {k: v.mid() for k, v in R.items()}; self.cache[key] = R; return R
def w3j2(J1, J, M):                                        # sum_M' (3j)^2 / (3j at M)^2 : (1/5) / (J1 2 J; -M 0 M)^2
    c = cg(J, M, 2, 0, J1, M); return arb(1)/5*(2*J1+1)/(c*c)      # 3j^2 = CG^2/(2 J1+1)
def sub(m, rows, cols): return arb_mat(len(rows), len(cols), [m[i, j] for i in rows for j in cols])
def red2(ops, o, J):
    """(2J+1) x average over M of <J M|V^(a,2)|J M>"""
    Ms = [M for M in (0, 1, 2) if M <= J]; n = len(Ms); X = [ops.elements(o, J, J, M) for M in Ms]
    f = lambda k, M: cg(J, M, k, 0, J, M); Mat = arb_mat(n, n, [f(2*k, M) for M in Ms for k in range(n)]); inv = Mat.inv(); R = {}
    for k in X[0]:
        S_ = X[0][k]*inv[0, 0]
        for i in range(1, n): S_ = S_+X[i][k]*inv[0, i]
        R[k] = (S_*(2*J+1)).mid()
    return R
def solve(ops, J, par, dl, pmax, tideparity):
    """coefficients c^(a,b)_p for all start channels of parity par ; returns (channels, {(b,J1): list over a of list over p})"""
    chJ = basis(ops.rank, J); st = [i for i, c in enumerate(chJ) if parity(c) == par]; ns = len(st)
    if not ns: return None
    La = [chJ[i][1] for i in st]; J1s = [j for j in range(abs(J-2), J+3) if j+J >= 2]; idx = {}
    for j in J1s: b1 = basis(ops.rank, j); idx[j] = [i for i, c in enumerate(b1) if parity(c) == par*tideparity]
    J1s = [j for j in J1s if idx[j]]
    Lrow = {(0, J): La, (2, -1): La}; Lrow.update({(2, j): La for j in J1s}); Lrow.update({(1, j): [basis(ops.rank, j)[i][1] for i in idx[j]] for j in J1s})
    M0 = 1 if J >= 1 else 0
    V = {}                                                  # (target, source, a') -> {(k,j): matrix}
    for a in range(0, AMAX+1):
        if a:
            e = ops.elements((a, 0), J, J, M0); m = {k: sub(x, st, st) for k, x in e.items()}; V[(0, J), (0, J), a] = m; [V.__setitem__(((2, j), (2, j), a), m) for j in J1s+[-1]]
            for j in J1s: e = ops.elements((a, 0), j, j, 1 if j else 0); V[(1, j), (1, j), a] = {k: sub(x, idx[j], idx[j]) for k, x in e.items()}
        for j in J1s:
            M = 1 if min(j, J) >= 1 else 0
            e = ops.elements((a, 1), j, J, M); V[(1, j), (0, J), a] = {k: sub(x, idx[j], st) for k, x in e.items()}
            e = ops.elements((a, 1), J, j, M); w = w3j2(j, J, M); V[(2, j), (1, j), a] = {k: (sub(x, st, idx[j])*w).mid() for k, x in e.items()}
        e = red2(ops, (a, 2), J); V[(2, -1), (0, J), a] = {k: sub(x, st, st) for k, x in e.items()}
    V = {k: {kk: x for kk, x in v.items() if any(not e.contains(0) or abs(float(e.mid())) > 1e-200 for e in x.entries())} for k, v in V.items()}
    T = [(0, J)]+[(1, j) for j in J1s]+[(2, j) for j in J1s+[-1]]; bysrc = {t: [(s, a, V[t, s, a]) for (tt, s, a) in V if tt == t and V[tt, s, a]] for t in T}
    ex = lambda a, b, p: [arb(L)-a-2*rg(a, b)*dl+2*b+p for L in La]
    sol = {t: [[] for _ in range(AMAX+1)] for t in T}; K1 = {t: [[] for _ in range(AMAX+1)] for t in T}; K2 = {t: [[] for _ in range(AMAX+1)] for t in T}
    zero = {t: arb_mat(len(Lrow[t]), ns) for t in T}
    for p in range(pmax+1):
        for t in T:
            b = t[0]; Lr = Lrow[t]; nr = len(Lr)
            for a in range(AMAX+1):
                N = ex(a, b, p)
                if t == (0, J) and a == 0 and p == 0: c = arb_mat(ns, ns, [arb(1) if i == j else arb(0) for i in range(ns) for j in range(ns)])
                else:
                    rhs = sol[t][a][p-2] if p >= 2 else zero[t]
                    for s, a1, mats in bysrc[t]:
                        a0 = a-a1
                        if a0 < 0: continue
                        for (k, j), m in mats.items():
                            if p-k < 0: continue
                            rhs = rhs+m*(sol, K1, K2)[j][s][a0][p-k]
                    ent = rhs.entries(); out = []
                    for i in range(nr):
                        for q in range(ns):
                            d = N[q]*(N[q]+1)-Lr[i]*(Lr[i]+1); e = ent[i*ns+q]
                            if d.contains(0):
                                assert abs(float(e.mid())) < 1e-60, ('resonance', J, par, t, a, p, i, q, e); out.append(arb(0))
                            else: out.append(e/d)
                    c = arb_mat(nr, ns, out).mid()
                sol[t][a].append(c); ce = c.entries(); k1 = [ce[i*ns+q]*(N[q]-Lr[i]) for i in range(nr) for q in range(ns)]
                K1[t][a].append(arb_mat(nr, ns, k1).mid()); K2[t][a].append(arb_mat(nr, ns, [k1[i*ns+q]*(N[q]-Lr[i]) for i in range(nr) for q in range(ns)]).mid())
    return dict(J=J, par=par, st=st, idx=idx, J1s=J1s, ns=ns, sol=sol)
def evaluate(S, Rs, pmax):
    """hatted solution matrices at the sample radii: {(t,a)}: list over R of matrices"""
    V = arb_mat(pmax+1, len(Rs), [R**p for p in range(pmax+1) for R in Rs]); out = {}
    for t, byA in S['sol'].items():
        for a, cs in enumerate(byA):
            nr, ns = cs[0].nrows(), cs[0].ncols(); big = arb_mat(nr*ns, pmax+1, [x for col in zip(*[c.entries() for c in cs]) for x in col]); v = (big*V).mid()
            out[t, a] = [arb_mat(nr, ns, [v[e, i] for e in range(nr*ns)]) for i in range(len(Rs))]
    return out
def inv_series(Y):                                          # Y: list over a ; inverse to order AMAX
    I0 = Y[0].inv().mid(); I = [I0]
    for n in range(1, AMAX+1):
        s = Y[1]*I[n-1]
        for k in range(2, n+1): s = s+Y[k]*I[n-k]
        I.append((I0*s*(-1)).mid())
    return I
def tr(m): return sum((m[i, i] for i in range(m.nrows())), arb(0))
