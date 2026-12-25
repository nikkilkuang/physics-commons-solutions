"""constant term S_J (order M^3 T^2, R -> infinity) of ln det_J at dl = 0 with the BRST-consistent boundary conditions at r = 0, fields (rank 2) and ghosts (rank 1)
usage: PREC=1500 pwlow.py tide Jmax Rmin Rmax nR outfile.json [workers] [seeds for the free parameters of the boundary conditions, e.g. -,5 ; - = all free parameters 0]"""
import sys, os, time, pickle, json, shutil
from pwdetv import *
import pwreg
from concurrent.futures import ProcessPoolExecutor
def ev_job(a):
    tide, rank, J, par, Rs_, prec, withK, nodes, wd = a; ctx.prec = prec; t0 = time.time(); Rs = [arb(fmpq(*r)) for r in Rs_]; pmax = int(4.3*float(Rs[-1])+3*J+30); bg = Background(tide, arb(0), nodes); ops = Ops(bg, rank, 0)
    S = solve_log(ops, J, par, pmax, 1 if tide == 'E' else -1, withK, 2)
    if S is None: return (rank, J, par), None, 0
    ev = evaluate_log(S, Rs, pmax); X = dict(ns=S['ns'], La=S['La'], J1s=S['J1s'], withK=withK, ev={k: [pwreg.pack(m) for m in v] for k, v in ev.items()}); pickle.dump(X, open('%s/%d_%d_%d.pkl' % (wd, rank, J, par), 'wb')); return (rank, J, par), True, time.time()-t0
def split(X, key, i):
    """series in M of the I part and K part at radius i"""
    n = X['ns']; I, K = [], []
    for a in range(AM):
        m = pwreg.unpack(X['ev'][key, a][i]); I.append(arb_mat(m.nrows(), n, [m[r, q] for r in range(m.nrows()) for q in range(n)])); K.append(arb_mat(m.nrows(), n, [m[r, q+n] for r in range(m.nrows()) for q in range(n)]) if X['withK'] else mz(m.nrows(), n))
    return I, K
def khat(k, Lr, Lc, b, R):
    """kappa_kq R^(-L_k-1-L_q+a-2b)"""
    return [arb_mat(len(Lr), len(Lc), [k[a][i, q]*R**(-Lr[i]-1-Lc[q]+a-2*b) if not k[a][i, q].is_zero() else arb(0) for i in range(len(Lr)) for q in range(len(Lc))]) for a in range(AM)]
def compose(E, rank, k0, k1, k2, Rs, tp):
    """solution matrices for the space {I + K kap} in the format of pwreg.combine"""
    D = {}
    for (rk, J, par), X in E.items():
        if rk != rank or X is None: continue
        n = X['ns']; La = X['La']; ev = {}; keys = {k for k, a in X['ev']}
        def put(key, i, ser_):
            for a in range(AM): ev.setdefault((key, a), [None]*len(Rs))[i] = pwreg.pack(ser_[a].mid())
        for i, R in enumerate(Rs):
            I0, K0 = split(X, (0, J), i); h0 = khat(k0[J, par], La, La, 0, R) if (J, par) in k0 else ser(n, n); put((0, J), i, sadd(I0, smul(K0, h0)))
            I2, K2 = split(X, (2, -1), i); y = sadd(I2, smul(K2, h0))
            if (J, par) in k2: y = sadd(y, smul(K0, khat(k2[J, par], La, La, 2, R)))
            put((2, -1), i, y)
            for j in X['J1s']:
                Z = E.get((rank, j, par*tp))
                if Z is None: continue
                I1, K1 = split(X, (1, j), i); y = sadd(I1, smul(K1, h0)); I2, K2 = split(X, (2, j), i); y2 = sadd(I2, smul(K2, h0))
                if (J, par, j) in k1:
                    h1 = khat(k1[J, par, j], Z['La'], La, 1, R); _, Kj = split(Z, (0, j), i); y = sadd(y, smul(Kj, h1)); _, K1b = split(Z, (1, J), i); y2 = sadd(y2, scal(smul(K1b, h1), w3j2(j, J, 1 if min(j, J) >= 1 else 0)))
                put((1, j), i, y); put((2, j), i, y2)
        D[J, par] = dict(ns=n, J1s=[j for j in X['J1s'] if E.get((rank, j, par*tp)) is not None], ev=ev)
    return D
def fit0(Rs, ys, s, kmax):
    n = len(Rs); r0 = Rs[n//2]; ks = list(range(kmax, kmax-n, -1)); I = arb_mat(n, n, [((R/r0)**k).mid() for R in Rs for k in ks]).inv(); row = ks.index(0); return sum((I[row, i]*(y*R**s) for i, (y, R) in enumerate(zip(ys, Rs))), arb(0)).mid()
def comb_job(a):
    """S_J for one J: loads the sectors J-2..J+2"""
    tide, rank, J, Rs_, prec, wd, k0, k1, k2 = a; ctx.prec = prec; tp = 1 if tide == 'E' else -1; Rs = [arb(fmpq(*r)) for r in Rs_]; E = {}; un = lambda d: {k: [pwreg.unpack(m) for m in v] for k, v in d.items()}
    for j in range(max(0, J-2), J+3):
        for par in (1, -1):
            f = '%s/%d_%d_%d.pkl' % (wd, rank, j, par)
            if os.path.exists(f): E[rank, j, par] = pickle.load(open(f, 'rb'))
    D = compose(E, rank, un(k0), un(k1), un(k2), Rs, tp); r = pwreg.combine(D, J, tide, len(Rs)); f = [fit0(Rs, r['32'], 1, k) for k in (7, 6)]; g = [fit0(Rs, r['30'], -3, k) for k in (7, 6)]
    return rank, J, (f[0].str(50, radius=False), g[0].str(50, radius=False), abs(float(f[0]-f[1])), abs(float(g[0]-g[1])))
def boundary(tide, prec, nodes, sd, t0):
    bc = BC(tide, prec=prec, nodes=nodes, rnd=sd, log=False); r = bc.solve_all(); pk = lambda d: {k: [pwreg.pack(m) for m in v] for k, v in d.items()}; dv = DetV(bc).lndet(3)
    return sd, r, {2: (pk(bc.k0), pk(bc.k1), pk(bc.k2)), 1: (pk(bc.g0), pk(bc.g1), pk(bc.g2))}, time.time()-t0, {J: (v[0].str(40, radius=False), v[1][3].str(40, radius=False)) for J, v in dv.items()}
if __name__ == '__main__':
    a = sys.argv[1:]; tide, Jmax, R0, R1, nR, out = a[0], int(a[1]), int(a[2]), int(a[3]), int(a[4]), a[5]; nw = int(a[6]) if len(a) > 6 else 6; seeds = [None if x == '-' else int(x) for x in a[7].split(',')] if len(a) > 7 else [None]; prec = int(os.environ.get('PREC', 1300)); t0 = time.time(); wd = out+'_wk'; os.makedirs(wd, exist_ok=True)
    Rs_ = [(R0*(nR-1)+(R1-R0)*i, nR-1) for i in range(nR)]; nodes = Jmax+2+12; order = [J for J in range(Jmax+2, -1, -1)]; order.sort(key=lambda J: J > 3); jobs = [(tide, rank, J, par, Rs_, prec, J <= 3, nodes, wd) for rank in (2, 1) for J in order for par in (1, -1)]; res = {}
    with ProcessPoolExecutor(nw, max_tasks_per_child=1) as ex:
        fb = [ex.submit(boundary, tide, prec, nodes, sd, t0) for sd in seeds]
        for k, X, t in ex.map(ev_job, jobs): print(k, '%.0fs  (%.0fs)' % (t, time.time()-t0), flush=True)
        bcs = [f.result() for f in fb]
        for sd, r, _, t, dv in bcs: res[str(sd)] = dict(residual=r, lndetv=dv, S={}); print('boundary conditions (seed %s): largest residual %.1e  %.0fs' % (sd, r, t), flush=True)
        cj = [(sd, ex.submit(comb_job, (tide, rank, J, Rs_, prec, wd)+K[rank])) for sd, _, K, _, _ in bcs for rank in (2, 1) for J in range(Jmax+1)]
        for sd, f in cj:
            rank, J, v = f.result(); res[str(sd)]['S']['%d,%d' % (rank, J)] = v; print('seed %s rank %d J=%d  S32 = %s (%.0e)   S30 = %s (%.0e)' % (sd, rank, J, v[0][:24], v[2], v[1][:20], v[3]), flush=True)
    for sd in res:
        S_, dv = res[sd]['S'], res[sd]['lndetv']; g = lambda J, k: arb(S_['2,%d' % J][k])-2*arb(S_['1,%d' % J][k])
        for J in range(Jmax+1): print('   seed %s  fields - 2 ghosts: J=%d   M^3 T^2: %s   M^3: %s   | ln det v: %s  %s' % (sd, J, g(J, 0).mid().str(16, radius=False), g(J, 1).mid().str(16, radius=False), dv[J][1][:18] if J in dv else '0', dv[J][0][:18] if J in dv else '0'))
        print('   seed %s  sum over J <= %d of (fields - 2 ghosts) + ln det v:  M^3 T^2: %s   M^3: %s' % (sd, Jmax, (sum((g(J, 0) for J in range(Jmax+1)), arb(0))+sum((arb(v[1]) for v in dv.values()), arb(0))).mid().str(14, radius=False), (sum((g(J, 1) for J in range(Jmax+1)), arb(0))+sum((arb(v[0]) for v in dv.values()), arb(0))).mid().str(14, radius=False)))
    json.dump(dict(what='S[rank,J]: [S_J(M^3 T^2), S_J(M^3), differences of two fits] ; lndetv[J]: [M^3, M^3 T^2]', args=a[:5], prec=prec, res=res), open(out, 'w'), indent=1); shutil.rmtree(wd); print('%.0fs' % (time.time()-t0))
