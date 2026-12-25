"""Radial recursion at dl = 0 (exact vacuum background) with powers of ln r.  Start solutions of a sector (J, parity):  I_i ~ r^L_i ,  K_i ~ r^(-L_i-1).
At every resonance (exponent = L_j or -L_j-1 in channel j) the coefficient of (ln r)^0 is set to zero ; a solution is then fixed by its coefficients at these places (its free data)."""
import os, sys, time
from pwrun import *
def mag(x):
    """binary exponent of the midpoint (-10^9 for zero)"""
    m, e = x.mid().man_exp(); return -10**9 if m == 0 else int(e)+int(abs(int(m))).bit_length()
def addl(x, y):
    """sum of two lists over powers of ln r (None = 0)"""
    if len(x) < len(y): x, y = y, x
    return [x[q]+y[q] if q < len(y) else x[q] for q in range(len(x))]
def shift(c, f):
    """(N - L + d/dln r) c ; f = matrix of N-L (entrywise)"""
    n = len(c); return [arb_mat(c[q].nrows(), c[q].ncols(), [a*b+(q+1)*d for a, b, d in zip(c[q].entries(), f, c[q+1].entries())]) if q+1 < n else arb_mat(c[q].nrows(), c[q].ncols(), [a*b for a, b in zip(c[q].entries(), f)]) for q in range(n)]
def couplings(ops, J, par, tp):
    """as in pwrun.solve: channels and interaction matrices of all targets (0,J), (1,j), (2,j), (2,-1)"""
    chJ = basis(ops.rank, J); st = [i for i, c in enumerate(chJ) if parity(c) == par]
    if not st: return None
    La = [chJ[i][1] for i in st]; J1s = [j for j in range(abs(J-2), J+3) if j+J >= 2]; idx = {}
    for j in J1s: b1 = basis(ops.rank, j); idx[j] = [i for i, c in enumerate(b1) if parity(c) == par*tp]
    J1s = [j for j in J1s if idx[j]]; Lrow = {(0, J): La, (2, -1): La}; Lrow.update({(2, j): La for j in J1s}); Lrow.update({(1, j): [basis(ops.rank, j)[i][1] for i in idx[j]] for j in J1s}); M0 = 1 if J >= 1 else 0; V = {}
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
    return st, idx, J1s, La, Lrow, V
def solve_log(ops, J, par, pmax, tp, withK=True, bmax=2):
    """columns: I_i for all start channels, then (withK) K_i ; sol[t][a][p] = list over powers of ln r"""
    cp = couplings(ops, J, par, tp)
    if cp is None: return None
    st, idx, J1s, La, Lrow, V = cp; ns = len(st); s0 = list(La)+([-L-1 for L in La] if withK else []); nc = len(s0)
    T = [(0, J)]+([(1, j) for j in J1s] if bmax >= 1 else [])+([(2, j) for j in J1s+[-1]] if bmax >= 2 else []); bysrc = {t: [(s, a, V[t, s, a]) for (tt, s, a) in V if tt == t and V[tt, s, a] and s in T] for t in T}
    sol = {t: [[] for _ in range(AMAX+1)] for t in T}; K1 = {t: [[] for _ in range(AMAX+1)] for t in T}; K2 = {t: [[] for _ in range(AMAX+1)] for t in T}
    for p in range(pmax+1):
        for t in T:
            b = t[0]; Lr = Lrow[t]; nr = len(Lr)
            for a in range(AMAX+1):
                N = [s-a+2*b+p for s in s0]
                if t == (0, J) and a == 0 and p == 0: cs = [arb_mat(ns, nc, [arb(1) if i == j % ns else arb(0) for i in range(ns) for j in range(nc)])]
                else:
                    rhs = list(sol[t][a][p-2]) if p >= 2 else []
                    for s, a1, mats in bysrc[t]:
                        a0 = a-a1
                        if a0 < 0: continue
                        for (k, j), m in mats.items():
                            if p-k < 0: continue
                            src = (sol, K1, K2)[j][s][a0][p-k]
                            if src: rhs = addl(rhs, [m*x for x in src])
                    if not rhs: cs = []
                    else:
                        E = [x.entries() for x in rhs]; nq = len(E); out = [[arb(0)]*(nr*nc) for _ in range(nq+1)]; top = 0
                        for i in range(nr):
                            for q in range(nc):
                                e = i*nc+q; n = N[q]; d0 = n*(n+1)-Lr[i]*(Lr[i]+1); f = 2*n+1
                                if d0:
                                    c2 = c1 = arb(0)
                                    for l in range(nq-1, -1, -1):
                                        c0 = (E[l][e]-f*(l+1)*c1-(l+2)*(l+1)*c2)/d0; out[l][e] = c0; c2, c1 = c1, c0
                                else:
                                    u1 = arb(0)
                                    for l in range(nq-1, -1, -1):
                                        u0 = (E[l][e]-(l+1)*u1)/f; out[l+1][e] = u0/(l+1); u1 = u0
                        top = max([mag(x) for l_ in out for x in l_]); cut = top-ctx.prec//2
                        while out and all(mag(x) < cut for x in out[-1]): out.pop()
                        cs = [arb_mat(nr, nc, x).mid() for x in out]
                sol[t][a].append(cs)
                if cs: f = [N[q]-Lr[i] for i in range(nr) for q in range(nc)]; k1 = [x.mid() for x in shift(cs, f)]; K1[t][a].append(k1); K2[t][a].append([x.mid() for x in shift(k1, f)])
                else: K1[t][a].append([]); K2[t][a].append([])
    return dict(J=J, par=par, st=st, idx=idx, J1s=J1s, ns=ns, La=La, Lrow=Lrow, s0=s0, sol=sol, withK=withK)
def evaluate_log(S, Rs, pmax):
    """hatted matrices (factor R^(s0_q - a + 2 b) removed) at the sample radii: {(t,a)}: list over R"""
    out = {}; lg = [R.log() for R in Rs]; Vp = arb_mat(pmax+1, len(Rs), [R**p for p in range(pmax+1) for R in Rs])
    for t, byA in S['sol'].items():
        nr, nc = len(S['Lrow'][t]), len(S['s0'])
        for a, cs in enumerate(byA):
            nq = max([len(c) for c in cs]+[0]); acc = [arb_mat(nr, nc) for _ in Rs]
            for l in range(nq):
                big = arb_mat(nr*nc, pmax+1, [x for col in zip(*[(c[l].entries() if l < len(c) else [arb(0)]*(nr*nc)) for c in cs]) for x in col]); v = (big*Vp).mid()
                acc = [m+arb_mat(nr, nc, [v[e, i] for e in range(nr*nc)])*lg[i]**l for i, m in enumerate(acc)]
            out[t, a] = [m.mid() for m in acc]
    return out
def coef(S, t, a, N, row):
    """free data: coefficient of r^N (ln r)^0 in row of target t at order M^a, for all columns"""
    b = t[0]; v = []
    for q, s in enumerate(S['s0']):
        p = N-(s-a+2*b); cs = S['sol'][t][a][p] if 0 <= p < len(S['sol'][t][a]) else []; v.append(cs[0][row, q] if cs else arb(0))
    return v
