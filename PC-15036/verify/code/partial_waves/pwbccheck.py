"""Boundary conditions (12) at r = 0 tested with the separately written tensor calculus of pwsubst.py.   usage: pwbccheck.py E|B
Fields h = I + K kappa and ghosts z = I + K kappa_g (kappa, kappa_g from pwbc.py, all free parameters 0) are rebuilt in Cartesian components at random points ; F h = div h - d(tr h)/2 and N z = 2 sym(nabla z) are formed with the
Christoffel symbols of pwsubst.py and expanded in ghosts / fields that obey the boundary conditions, order by order in M^a T^b, a <= 3, b <= 1 (J <= 3, m = 0, 1).  Printed: largest residual / largest value ; control: kappa = kappa_g = 0."""
import sys, time, numpy as np
import pwsubst as P, pwrun as W, pwlog as LG
from pwbc import BC
from flint import arb, ctx
tide = sys.argv[1]; tp = 1 if tide == 'E' else -1; t0 = time.time(); ctx.prec = 600; pmax = 44; bc = BC(tide, prec=600, nodes=20, rnd=None, log=False); r0 = bc.solve_all(); print('boundary conditions solved, residual %.0e  %.0f s' % (r0, time.time()-t0), flush=True)
ctx.prec = 500; bg = W.Background(tide, arb(0), 20); ops = {k: W.Ops(bg, k, 0) for k in (1, 2)}; rng = np.random.default_rng(3); v = rng.normal(size=(14, 3)); pts = v/np.sqrt((v**2).sum(1))[:, None]*np.linspace(.9, 1.7, 14)[:, None]; geo = P.Geometry(P.metric(tide), pts); O1 = [(a, b) for b in (0, 1) for a in range(4)]
S_, V_ = {}, {}
def S(rank, J, par):
    if (rank, J, par) not in S_: S_[rank, J, par] = LG.solve_log(ops[rank], J, par, pmax, tp, J <= 3, 1)
    return S_[rank, J, par]
def V(rank, J, par, q, m):
    """solution q of the start sector: value and first derivatives at orders M^a T^b"""
    if (rank, J, par, q, m) in V_: return V_[rank, J, par, q, m]
    s = S(rank, J, par); st = [W.basis(rank, J)[i] for i in s['st']]; F = {}
    def arr(t, a): cs = s['sol'][t][a]; nl = max([len(c) for c in cs]+[1]); return np.array([[[float(c[l][i, q].mid()) if l < len(c) else 0. for i in range(len(s['Lrow'][t]))] for c in cs] for l in range(nl)])
    ex = lambda a, b: np.array([s['s0'][q]-a+2*b+p for p in range(pmax+1)], float)
    for a in range(4):
        F[a, 0] = P.build(rank, J, m, st, arr((0, J), a), ex(a, 0), pts)[:2]; F[a, 1] = tuple(0*u for u in F[a, 0])
        for j in s['J1s']:
            if abs(m) <= j: F[a, 1] = tuple(u+w for u, w in zip(F[a, 1], P.build(rank, j, m, [W.basis(rank, j)[i] for i in s['idx'][j]], P.cgr(J, m, j)*arr((1, j), a), ex(a, 1), pts)[:2]))
    V_[rank, J, par, q, m] = F; return F
num = lambda k: [np.array([[float(x[i, q].mid()) for q in range(x.ncols())] for i in range(x.nrows())]).reshape(x.nrows(), x.ncols()) for x in k]
def sol(rank, J, par, m, on=True):
    """all solutions I + K kappa of the start sector (J, par)"""
    s = S(rank, J, par)
    if s is None or abs(m) > J: return []
    k0, k1 = (bc.k0, bc.k1) if rank == 2 else (bc.g0, bc.g1); n = s['ns']; out = []
    for q in range(n):
        F = {o: [u.copy() for u in x] for o, x in V(rank, J, par, q, m).items()}
        def put(k, col, w, db):
            for a in range(4):
                for c in range(a+1):
                    for i in range(k[c].shape[0]):
                        if k[c][i, q]:
                            for b in range(2-db):
                                for u, x in zip(F[a, b+db], col(i)[a-c, b]): u += w*k[c][i, q]*x
        if on and (J, par) in k0 and J <= 3: put(num(k0[J, par]), lambda i: V(rank, J, par, n+i, m), 1, 0)
        for j in s['J1s']:
            if on and (J, par, j) in k1 and abs(m) <= j and j <= 3: put(num(k1[J, par, j]), lambda i: V(rank, j, par*tp, S(rank, j, par*tp)['ns']+i, m), P.cgr(J, m, j), 1)
        out.append(F)
    return out
def image(rank, F):
    h, dh = {o: x[0] for o, x in F.items()}, {o: x[1] for o, x in F.items()}; G, gi = geo.G, geo.gi
    if rank == 1: X = P.add(dh, P.mul('nlbm,nl->nbm', G, h, O1), -1); return {o: x+x.transpose(0, 2, 1) for o, x in X.items() if o in O1}
    X = P.add(dh, P.add(P.mul('nlbm,nlk->nbmk', G, h, O1), P.mul('nlbk,nml->nbmk', G, h, O1)), -1); R = P.add(P.mul('nsm,nsmk->nk', gi, X, O1), P.mul('nab,nkab->nk', gi, X, O1), -.5); return {o: R[o] for o in O1}
def expand(rank, J, par, m, T, on=True):
    """largest residual of the expansion of T in the solutions of rank `rank` with start sectors (J, par) and, at order T^1, (j, par tp)"""
    B0 = sol(rank, J, par, m, on); B1 = [F for j in range(abs(J-2), J+3) if j+J >= 2 for F in sol(rank, j, par*tp, m, on)]; res = {}; p0, p1 = [], []; scale = max(abs(T[o]).max() for o in O1)
    for b, B in ((0, B0), (1, B1)):
        for a in range(4):
            y = T[a, b].astype(complex).copy()
            for c in range(a+1 if b else a):
                for f, F in zip(p0[c], B0): y -= f*F[a-c, b][0]
            for c in range(a if b else 0):
                for f, F in zip(p1[c], B1): y -= f*F[a-c, 0][0]
            if B: A = np.stack([F[0, 0][0].ravel() for F in B], 1); x = np.linalg.lstsq(A, y.ravel(), rcond=None)[0]; y = y.ravel()-A@x
            else: x = []
            (p1 if b else p0).append(x); res[a, b] = abs(y).max()/max(abs(T[a, b]).max(), 1e-3*scale)
    return res
worst = 0
for J in range(4):
    for par in (1, -1):
        for rank, name in ((2, 'F: fields -> ghosts'), (1, 'N: ghosts -> fields')):
            if S(rank, J, par) is None: continue
            R, C = {}, {}
            for m in range(min(J, 1)+1):
                for on, D in ((True, R), (False, C)):
                    for F in sol(rank, J, par, m, on):
                        for o, x in expand(3-rank, J, par, m, image(rank, F), on).items(): D[o] = max(D.get(o, 0), x)
            print('%s  J=%d parity %+d  %s:  T^0: %s   T^1: %s    control: T^0: %s   T^1: %s   %.0f s' % ((tide, J, par, name)+tuple(' '.join('%.0e' % D[a, b] for a in range(4)) for D in (R, C) for b in (0, 1))+(time.time()-t0,)), flush=True); worst = max([worst]+list(R.values()))
print('largest residual %.1e' % worst); assert worst < 1e-7; print('boundary conditions: ok')
