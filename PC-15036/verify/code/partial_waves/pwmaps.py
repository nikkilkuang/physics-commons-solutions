"""BRST-consistent boundary conditions at r -> 0, exact vacuum background (dl = 0), orders M^a T^b, a <= 3, b <= 2 (T^2: averaged over the direction, in the normalisation sum over M).
Maps: 'N' : xi -> 2 nabla_(mu xi_nu)  (rank 1 -> 2) ;  'F' : h -> nabla^mu h_mu,nu - d_nu h/2  (rank 2 -> 1).  Both map solutions to solutions.
Spaces of regular solutions: fields W = {I + K kap}, ghosts Wg = {I + K kg}.  Conditions (solved in pwbc.py): N(Wg) in W, F(W) in Wg."""
from pwlog import *
PIDX = {}
for i_, c_ in enumerate(PAIRS): PIDX[c_] = i_; PIDX[c_[::-1]] = i_
fl = lambda x: abs(float(x.mid()))
def lstsq_exact(A, y, ncol, eps=1e-60):
    """solve A x = y (arb lists) by Gauss elimination with pivoting; returns particular solution (free unknowns 0), list of null vectors, largest residual"""
    rows = [list(r)+[v] for r, v in zip(A, y)]; piv = []; r = 0; fl = lambda x: abs(float(x.mid()))
    for c in range(ncol):
        k = max(range(r, len(rows)), key=lambda i: fl(rows[i][c]), default=None)
        if k is None or fl(rows[k][c]) < eps: continue
        rows[r], rows[k] = rows[k], rows[r]; x = rows[r][c]; rows[r] = [(v/x).mid() for v in rows[r]]
        for i in range(len(rows)):
            if i != r and fl(rows[i][c]) > 0: x = rows[i][c]; rows[i] = [(u-x*v).mid() for u, v in zip(rows[i], rows[r])]
        piv.append(c); r += 1
        if r == len(rows): break
    res = max([fl(rows[i][-1]) for i in range(r, len(rows))]+[0.0]); sol = [arb(0)]*ncol
    for i, c in enumerate(piv): sol[c] = rows[i][-1]
    free = [c for c in range(ncol) if c not in piv]; null = []
    for f in free:
        v = [arb(0)]*ncol; v[f] = arb(1)
        for i, c in enumerate(piv): v[c] = -rows[i][f]
        null.append(v)
    return sol, null, res
class Maps:
    def __init__(self, bg, o1, o2): self.bg, self.o, self.cache = bg, {1: o1, 2: o2}, {}
    def raw(self, kind, order, J1, J, M):
        """matrices X0 (no derivative with N-L, r^(N-1-a+2b)), X1 (coefficient of N-L), Xt (time derivative, r^(N-a+2b))"""
        key = (kind, order, J1, J, M)
        if key in self.cache: return self.cache[key]
        bg = self.bg; src, tgt = (1, 2) if kind == 'N' else (2, 1); of, ot = self.o[src], self.o[tgt]; ch, F = of.field(J, M); ch1, F1 = ot.field(J1, M); nb, nb1 = len(ch), len(ch1); ncf, nct = len(of.comps), len(ot.comps); R = [arb_mat(nb1, nb) for _ in range(3)]; Z = arb(0)
        flat = order == (0, 0); Gam = bg.Gam.d.get(order); gi = bg.gi.d.get(order); gam = bg.gam.d.get(order)
        for q in range(bg.nq):
            v = F[()][q]; D = {b: F[(b,)][q] for b in (1, 2, 3)}; rb = {b: of.rb[b][q] for b in (1, 2, 3)}; W = 2*arb.pi()*bg.w[q]; P = arb_mat(nb1, nct, [F1[()][q][j, i]*A(ot.wt[j])*W for i in range(nb1) for j in range(nct)])
            mk = lambda f, comps: arb_mat(nct, nb, [x for c in comps for x in [f(c, i) for i in range(nb)]])
            if kind == 'N':
                if flat:
                    x0 = mk(lambda c, i: (D[c[0]][c[1], i] if c[0] else Z)+(D[c[1]][c[0], i] if c[1] else Z), PAIRS); x1 = mk(lambda c, i: (v[c[1], i]*rb[c[0]] if c[0] else Z)+(v[c[0], i]*rb[c[1]] if c[1] else Z), PAIRS); xt = mk(lambda c, i: (v[c[1], i] if c[0] == 0 else Z)+(v[c[0], i] if c[1] == 0 else Z), PAIRS); X = [x0, x1, xt]
                else:
                    if Gam is None: continue
                    X = [mk(lambda c, i: sum((Gam[q, l, c[0], c[1]]*v[l, i] for l in range(4) if not Gam[q, l, c[0], c[1]].is_zero()), Z)*(-2), PAIRS), None, None]
            else:
                X = [None, None, None]; cs = [(n,) for n in range(4)]
                if gi is not None:
                    g = gi[q]; pr = [(m, l) for m in range(4) for l in range(4) if not g[m, l].is_zero()]
                    x0 = mk(lambda c, i: sum((g[m, l]*D[l][PIDX[m, c[0]], i] for m, l in pr if l), Z)-(sum((g[m, l]*D[c[0]][PIDX[m, l], i] for m, l in pr), Z)/2 if c[0] else Z), cs)
                    x1 = mk(lambda c, i: sum((g[m, l]*rb[l]*v[PIDX[m, c[0]], i] for m, l in pr if l), Z)-(sum((g[m, l]*v[PIDX[m, l], i] for m, l in pr), Z)*rb[c[0]]/2 if c[0] else Z), cs)
                    xt = mk(lambda c, i: sum((g[m, l]*v[PIDX[m, c[0]], i] for m, l in pr if l == 0), Z)-(sum((g[m, l]*v[PIDX[m, l], i] for m, l in pr), Z)/2 if c[0] == 0 else Z), cs); X = [x0, x1, xt]
                if gam is not None:
                    y = mk(lambda c, i: -sum((gam[q, s]*v[PIDX[s, c[0]], i] for s in range(4) if not gam[q, s].is_zero()), Z), cs); X[0] = y if X[0] is None else X[0]+y
            for k in range(3):
                if X[k] is not None: R[k] = R[k]+P*X[k]
        R = [x.mid() for x in R]; self.cache[key] = R; return R
    def avg(self, kind, order, J):
        """(2J+1) x average over M of the diagonal element (as pwrun.red2)"""
        key = (kind, order, J, 'avg')
        if key in self.cache: return self.cache[key]
        Ms = [M for M in (0, 1, 2) if M <= J]; n = len(Ms); X = [self.raw(kind, order, J, J, M) for M in Ms]; inv = arb_mat(n, n, [cg(J, M, 2*k, 0, J, M) for M in Ms for k in range(n)]).inv(); R = []
        for k in range(3):
            s = X[0][k]*inv[0, 0]
            for i in range(1, n): s = s+X[i][k]*inv[0, i]
            R.append((s*(2*J+1)).mid())
        self.cache[key] = R; return R
    def apply(self, kind, S, b, j, tp, prange, amax=AMAX):
        """image of the towers of S: b = 0: sector J ; b = 1: sector j ; b = 2: sector J (averaged).  {(a,p): list over logs} ; exponent of r: s0-1-a+2b+p"""
        J, par = S['J'], S['par']; tgt = 2 if kind == 'N' else 1; J1 = j if b == 1 else J; pa = par*(tp if b == 1 else 1); ch1 = basis(tgt, J1); rows = [i for i, c in enumerate(ch1) if parity(c) == pa]; Ls = [ch1[i][1] for i in rows]; s0 = S['s0']; nc = len(s0); out = {}
        if not rows: return rows, Ls, out
        MM = lambda x, y: 1 if min(x, y) >= 1 else 0; terms = []                         # (tower, order b of the tower, order b1 of the map, elements(a1), columns, weight)
        if b == 0: terms.append(((0, J), 0, 0, lambda a1: self.raw(kind, (a1, 0), J, J, MM(J, J)), S['st'], None))
        if b == 1:
            if (1, j) in S['sol'] : terms.append(((1, j), 1, 0, lambda a1: self.raw(kind, (a1, 0), j, j, MM(j, j)), S['idx'][j], None))
            terms.append(((0, J), 0, 1, lambda a1: self.raw(kind, (a1, 1), j, J, MM(j, J)), S['st'], None))
        if b == 2:
            for t in S['sol']:
                if t[0] == 2: terms.append((t, 2, 0, lambda a1: self.raw(kind, (a1, 0), J, J, MM(J, J)), S['st'], None))
            for i in S['J1s']: terms.append(((1, i), 1, 1, lambda a1, i=i: self.raw(kind, (a1, 1), J, i, MM(i, J)), S['idx'][i], w3j2(i, J, MM(i, J))))
            terms.append(((0, J), 0, 2, lambda a1: self.avg(kind, (a1, 2), J), S['st'], None))
        E = {}
        for n, (t, bt, b1, el, cols, w) in enumerate(terms):
            for a1 in range(amax+1):
                if kind == 'N' and b1 and a1 == 0 and self.bg.Gam.d.get((a1, b1)) is None: E[n, a1] = None; continue
                x = el(a1); E[n, a1] = [sub(y, rows, cols)*(w if w is not None else 1) for y in x]
        nzm = {k: [not all(fl(e) < 1e-200 for e in y.entries()) for y in v] if v else [False]*3 for k, v in E.items()}
        for a in range(amax+1):
            for p in prange:
                r = []
                for n, (t, bt, b1, el, cols, w) in enumerate(terms):
                    sol = S['sol'][t]; Lr = S['Lrow'][t]
                    for a1 in range(a+1):
                        a0 = a-a1; z = nzm[n, a1]
                        if not any(z): continue
                        c = sol[a0][p] if p < len(sol[a0]) else []
                        if c and z[0]: r = addl(r, [E[n, a1][0]*x for x in c])
                        if c and z[1]: f = [s0[q]-a0+2*bt+p-Lr[i] for i in range(len(Lr)) for q in range(nc)]; r = addl(r, [E[n, a1][1]*x for x in shift(c, f)])
                        c = sol[a0][p-1] if 1 <= p <= len(sol[a0]) else []
                        if c and z[2]: r = addl(r, [E[n, a1][2]*x for x in c])
                out[a, p] = r
        return rows, Ls, out
def fdata(H, Ls, s0, b):
    """free data of the image: (I part, K part): lists over a of matrices (rows: channels, columns: all start solutions)"""
    res = []
    for kind in 'IK':
        R = []
        for a in range(AMAX+1):
            m = []
            for i, L in enumerate(Ls):
                for q, s in enumerate(s0):
                    p = (L if kind == 'I' else -L-1)-(s-1-a+2*b)
                    if p >= 0 and (a, p) not in H: raise KeyError((a, p, L, s))
                    c = H[a, p] if p >= 0 else []; m.append(c[0][i, q] if c else arb(0))
            R.append(arb_mat(len(Ls), len(s0), m))
        res.append(R)
    return res
def test_image(H, Ls, s0, b, combs, prange):
    """largest deviation between the image towers and  sum (towers I, K of the target)(free data);  combs: list of (S, target t, order b of t, data (gI, gK))"""
    worst = big = 0.0
    for (a, p), c in H.items():
        if p not in prange: continue
        for q in range(len(s0)):
            N = s0[q]-1-a+2*b+p
            for l in range(5):
                acc = [arb(0)]*len(Ls)
                for S, t, bt, (gI, gK), w in combs:
                    n = S['ns']
                    for a1 in range(a+1):
                        for k in range(n):
                            for off, g in ((0, gI), (n, gK)):
                                x = g[a1][k, q]
                                if x.is_zero(): continue
                                pp = N-(S['s0'][k+off]-(a-a1)+2*bt); cc = S['sol'][t][a-a1][pp] if 0 <= pp < len(S['sol'][t][a-a1]) else []
                                if l < len(cc): acc = [u+cc[l][i, k+off]*x*w for i, u in enumerate(acc)]
                for i in range(len(Ls)):
                    x = c[l][i, q] if l < len(c) else arb(0); worst = max(worst, fl(x-acc[i])); big = max(big, fl(x))
    return worst, big
