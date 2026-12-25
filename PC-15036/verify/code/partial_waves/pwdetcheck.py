"""Second evaluation of the determinants for given angular momenta.   usage: pwdetcheck.py E|B [J | J0-J1] [ranks] [workers] [Rmin Rmax nR]
From pwlog.py only the coefficients of the radial solutions on the exact background are taken (they are checked by pwsubst.py).  Summation of the series (integers), matrix algebra (mpmath), sums over the magnetic quantum
number and the extraction of the constant term for R -> infinity are written here again.  Order M^3 T^2, terms with the intermediate angular momentum j shared equally between J and j as in pwreg.combine:
    S_J = tr[Y0_J^-1 Y2_J] + 1/2 sum_j { tr[Y0_J^-1 Y2_J(j)] + tr[Y0_j^-1 Y2_j(J)] - w_jJ tr[Y0_J^-1 Y1_Jj Y0_j^-1 Y1_jJ] } ;
Y0, Y1, Y2 = matrices (channel, solution) of the regular solutions at r = R as power series in M ; Y2_J(j): second order through j ; Y2_J: direct second-order term.  Constant term: fit with the powers R^4, R^3, ...
Compared with data/partial_waves/low_<tide>.json (J <= 6), or with the mean of the regulated runs at dl = +-1e-8 plus the coefficient of R^(-6 dl) (larger J).
For J <= 5 the solutions singular at r = 0 enter: Y = I + K kappa ; the numbers kappa (solution of the linear equations (12)) are taken from pwbc.py, the products are formed here."""
import sys, os, json, time, mpmath as mp
from operator import mul
from concurrent.futures import ProcessPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.environ.get('PWDATA') or os.path.join(HERE, '..', '..', 'data', 'partial_waves'); DPS = 180; BITS = 900
def sector(a):
    """matrices (channel, solution) at all R for the start sector (j, par): {(order b, intermediate or target j', a): list over R}"""
    tide, rank, J, par, targets, R0, R1, nR = a; t0 = time.time(); import pwrun as W, pwlog as LG; from flint import arb, ctx; ctx.prec = 1500; mp.mp.dps = DPS; tp = 1 if tide == 'E' else -1
    pmax = int(4.3*R1)+3*J+30; S = LG.solve_log(W.Ops(W.Background(tide, arb(0), max(20, J+16)), rank, 0), J, par, pmax, tp, J <= 3, 2)
    if S is None: return (J, par), None, 0
    Rq = [(R0*(nR-1)+(R1-R0)*i, nR-1) for i in range(nR)]; X = []; pw = [R1**p for p in range(pmax+1)]; out = {}
    for n, d in Rq:
        x = [1 << BITS]
        for _ in range(pmax): x.append(x[-1]*n//(d*R1))                       # (R/R1)^p as integers
        X.append(x)
    for t, byA in S['sol'].items():
        if t[0] and t[1] not in targets: continue
        for a_, cs in enumerate(byA):
            nr = len(S['Lrow'][t]); nc = len(S['s0']); vals = [[[mp.mpf(0)]*nc for _ in range(nr)] for _ in Rq]
            for i in range(nr):
                for q in range(nc):
                    for l in range(max([len(c) for c in cs]+[0])):
                        P, C = [], []
                        for p, c in enumerate(cs):
                            if l < len(c):
                                m, e = c[l][i, q].mid().man_exp(); m, e = int(m)*pw[p], int(e)+BITS
                                if m: P.append(p); C.append(m << e if e >= 0 else m >> -e)
                        if not P: continue
                        for k, (n, d) in enumerate(Rq): R = mp.mpf(n)/d; vals[k][i][q] += mp.ldexp(mp.mpf(sum(map(mul, C, [X[k][p] for p in P]))), -2*BITS)*mp.log(R)**l
            for k, (n, d) in enumerate(Rq):
                R = mp.mpf(n)/d
                for q in range(nc):
                    f = R**(S['s0'][q]-a_+2*t[0])
                    for i in range(nr): vals[k][i][q] *= f
            out[t+(a_,)] = vals
    return (J, par), out, time.time()-t0
def kappas(tide):
    from pwbc import BC
    from flint import ctx; ctx.prec = 1500; bc = BC(tide, prec=1500, nodes=20, rnd=None, log=False); bc.solve_all(); mp.mp.dps = DPS; cv = lambda d: {k: [[[mp.mpf(m[i, q].mid().str(DPS, radius=False)) for q in range(m.ncols())] for i in range(m.nrows())] for m in v] for k, v in d.items()}
    return {2: [cv(bc.k0), cv(bc.k1), cv(bc.k2)], 1: [cv(bc.g0), cv(bc.g1), cv(bc.g2)]}
def ser_mul(A, B): return [sum((A[i]*B[n-i] for i in range(1, n+1)), A[0]*B[n]) for n in range(4)]
def ser_inv(A):
    I = [A[0]**-1]
    for n in range(1, 4): I.append(-I[0]*sum((A[k]*I[n-k] for k in range(2, n+1)), A[1]*I[n-1]))
    return I
def add(*x): return [sum(v[1:], v[0]) for v in zip(*x)]
def main(tide, J0, J1, rank, nw, R0, R1, nR, kap):
    import pwrun as W; from flint import ctx; ctx.prec = 700; t0 = time.time(); mp.mp.dps = DPS; tp = 1 if tide == 'E' else -1; tr = lambda A, B: mp.fsum(ser_mul(A, B)[3][i, i] for i in range(A[0].rows)); cg = lambda *a: mp.mpf(W.cg(*a).mid().str(DPS, radius=False))
    Js = list(range(J0, J1+1)); sec = [j for j in range(max(0, J0-2), J1+3)]; sec.sort(key=lambda j: (j > 3, -j)); D = {}; k0, k1, k2 = kap[rank] if kap else ({}, {}, {}); mm = lambda k: [mp.matrix(x) for x in k]; out = {}
    jobs = [(tide, rank, j, par, [-1]+list(range(j-2, j+3)) if j in Js else Js, R0, R1, nR) for j in sec for par in (1, -1)]
    with ProcessPoolExecutor(nw) as ex:
        for k, o, t in ex.map(sector, jobs): D[k] = o
    def weight(j, J):
        m0 = 1 if min(j, J) else 0; return mp.fsum(cg(J, m, 2, 0, j, m)*cg(j, m, 2, 0, J, m) for m in range(-min(j, J), min(j, J)+1) if m or (J+j) % 2 == 0)/(cg(J, m0, 2, 0, j, m0)*cg(j, m0, 2, 0, J, m0))
    def part(j, par, n, *k):
        """matrices of the solutions I and of the solutions K of the start sector (j, par) for one target at radius n"""
        M = [mp.matrix(D[j, par][k+(a,)][n]) for a in range(4)]; c = M[0].cols; r = M[0].rows; f = c//2 if j <= 3 else c; cut = lambda m, u, v: mp.matrix([[m[i, q] for q in range(u, v)] for i in range(r)]); return [cut(m, 0, f) for m in M], [cut(m, f, c) for m in M] if j <= 3 else None
    def Y(J, par, n, b, j):
        """solutions Y = I + K kappa of the start sector (J, par): order b in the tide, target / intermediate j"""
        I, K = part(J, par, n, b, j); q = [I]
        def times(K, k, w=1):
            if K is None: assert all(x == 0 for m in k for r in m for x in r), 'singular solutions needed at J > 3'
            else: q.append([w*m for m in ser_mul(K, mm(k))])
        if (J, par) in k0: times(K, k0[J, par])
        if b == 2 and j == -1 and (J, par) in k2: times(part(J, par, n, 0, J)[1], k2[J, par])
        if j != -1 and b and (J, par, j) in k1: times(part(j, par*tp, n, b-1, j if b == 1 else J)[1], k1[J, par, j], 1 if b == 1 else weight(j, J))
        return add(*q)
    RS = [R0+mp.mpf(R1-R0)*i/(nR-1) for i in range(nR)]; ds = []
    for J in Js:
        tot = [mp.mpf(0)]*nR
        for par in (1, -1):
            if D[J, par] is None: continue
            for n in range(nR):
                YJ = ser_inv(Y(J, par, n, 0, J)); tot[n] += tr(YJ, Y(J, par, n, 2, -1))
                for j in range(max(0, J-2), J+3):
                    if j+J < 2 or D.get((j, par*tp)) is None or (1, j, 0) not in D[J, par]: continue
                    Yj = ser_inv(Y(j, par*tp, n, 0, j)); tot[n] += (tr(YJ, Y(J, par, n, 2, j))+tr(Yj, Y(j, par*tp, n, 2, J))-weight(j, J)*tr(ser_mul(YJ, Y(j, par*tp, n, 1, J)), ser_mul(Yj, Y(J, par, n, 1, j))))/2
        res = []
        for k in (nR, nR-3):                                  # two fits with different numbers of powers and points
            A = mp.matrix(k, k); b = mp.matrix(k, 1)
            for i in range(k):
                b[i] = tot[i+nR-k]
                for q in range(k): A[i, q] = (RS[i+nR-k]/R1)**(4-q)
            x = mp.lu_solve(A, b); res.append([x[4]]+[x[q]/mp.mpf(R1)**(4-q) for q in range(4)])
        st = stored(tide, rank, J); d = abs(res[0][0]-st); ds.append(d)
        print('tide %s, rank %d, J=%d: S_J = %s   second fit: difference %s   coefficients of R^4 ... R: %s   stored %s   difference %s   %.0f s' % (tide, rank, J, mp.nstr(res[0][0], 16), mp.nstr(res[1][0]-res[0][0], 2), ', '.join(mp.nstr(x, 2) for x in res[0][1:]), mp.nstr(st, 16), mp.nstr(d, 2), time.time()-t0), flush=True)
    return ds
def stored(tide, rank, J):
    v = json.load(open(os.path.join(DATA, 'low_%s.json' % tide)))['res']['None']['S'].get('%d,%d' % (rank, J))
    if v: return mp.mpf(v[0])
    t = [json.load(open(os.path.join(DATA, '%s_%s_%s.json' % ({0: 's0', 1: 'v1', 2: 'g2'}[rank], tide, x))))['tab'][str(J)] for x in 'pm']; return (sum(mp.mpf(y[0]) for y in t)+sum(mp.mpf(y[2]) for y in t))/2
if __name__ == '__main__':
    a = sys.argv[1:]; J = [int(x) for x in (a[1] if len(a) > 1 else '6').split('-')]; nw = int(a[3]) if len(a) > 3 else 6; R0, R1, nR = (int(x) for x in a[4:7]) if len(a) > 6 else (50, 130, 50); ks = a[2] if len(a) > 2 else '21'
    kap = kappas(a[0]) if J[0] <= 5 and ks != '0' else None; ds = [d for k in ks for d in main(a[0], J[0], J[-1], int(k), nw, R0, R1, nR, kap if k != '0' else None)]
    assert all(d < 1e-6 for d in ds); print('determinants: ok')
