"""ln det_J of the operators -box (rank 0), -box + rho Ric (rank 1), -box - 2 Riem (rank 2) at order M^3 T^2, with the analytic regulator M -> m r^(-2 dl) at r -> infinity (and at r -> 0).
F_J = constant term for R -> infinity of ln det_J(R) = ln det of the matrix of regular solutions, relative to M = T = 0 ; products of two first-order terms of a pair (J,J') are split half-half.
usage: PREC=2600 pwreg.py tide rank rho dl Jmin Jmax Rmin Rmax nR outfile.json [workers]        e.g.  PREC=2600 python3 pwreg.py E 2 0 1/100000000 0 16 80 200 90 g2_E_p.json 6
The sectors J-2 .. J+2 are needed for F_J ; they are stored in the directory <outfile>_wk during the run."""
import sys, os, time, pickle, json, shutil
from pwrun import *
from concurrent.futures import ProcessPoolExecutor
NODES = {0: 8, 1: 10, 2: 12}
def pack(m): return (m.nrows(), m.ncols(), [tuple(int(v) for v in x.mid().man_exp()) for x in m.entries()])
def unpack(t): return arb_mat(t[0], t[1], [arb(m) if e == 0 else arb(m)*arb(2)**e for m, e in t[2]])
CFG = {}
def job(a):
    tide, rank, rho, dl, Js, Rs_, prec = a; ctx.prec = prec; t0 = time.time(); Rs = [arb(fmpq(*r)) for r in Rs_]; pmax = int(4.3*float(Rs[-1])+3*max(Js)+20)
    bg = Background(tide, arb(fmpq(*dl)), max(Js)+2+NODES[rank]); ops = Ops(bg, rank, rho); out = {}
    for J in Js:
        for par in (1, -1):
            S = solve(ops, J, par, arb(fmpq(*dl)), pmax, 1 if tide == 'E' else -1)
            if S is None: continue
            ev = evaluate(S, Rs, pmax); out[J, par] = dict(ns=S['ns'], J1s=S['J1s'], ev={k: [pack(m) for m in v] for k, v in ev.items()})
    return out, time.time()-t0
def combine(D, J, tide, nR):
    """F-hat^(a,b) at the sample radii: orders (3,0), (3,2)"""
    tp = 1 if tide == 'E' else -1; res = {'30': [arb(0)]*nR, '32': [arb(0)]*nR, '02': [arb(0)]*nR, '12': [arb(0)]*nR, '22': [arb(0)]*nR}
    for par in (1, -1):
        if (J, par) not in D: continue
        X = D[J, par]
        for i in range(nR):
            Y0 = [unpack(X['ev'][(0, J), a][i]) for a in range(4)]; I0 = inv_series(Y0); Y2 = [unpack(X['ev'][(2, -1), a][i]) for a in range(4)]
            # ln det at order M^3: tr(U1 U1 U1)/3 - tr(U1 U2) + tr U3, U_n = I00 Y0n
            U = [I0[0]*Y0[a] for a in range(4)]; res['30'][i] = res['30'][i]+(2*J+1)*(tr(U[3])-tr(U[1]*U[2])+tr(U[1]*U[1]*U[1])/3)
            acc = [sum((tr(I0[k]*Y2[a-k]) for k in range(a+1)), arb(0)) for a in range(4)]
            for j in X['J1s']:
                if (j, par*tp) not in D: raise KeyError((j, par*tp))
                Z = D[j, par*tp]; Yj = [unpack(Z['ev'][(0, j), a][i]) for a in range(4)]; Ij = inv_series(Yj); A1 = [unpack(X['ev'][(1, j), a][i]) for a in range(4)]; B1 = [unpack(Z['ev'][(1, J), a][i]) for a in range(4)]
                L = [sum((I0[k]*B1[a-k] for k in range(a)), I0[a]*B1[0]) for a in range(4)]; M = [sum((Ij[k]*A1[a-k] for k in range(a)), Ij[a]*A1[0]) for a in range(4)]
                w = w3j2(j, J, 1 if min(j, J) >= 1 else 0)
                P1 = [unpack(X['ev'][(2, j), a][i]) for a in range(4)]; P2 = [unpack(Z['ev'][(2, J), a][i]) for a in range(4)]
                for a in range(4): acc[a] = acc[a]+(sum((tr(I0[k]*P1[a-k])+tr(Ij[k]*P2[a-k]) for k in range(a+1)), arb(0))-w*sum((tr(L[k]*M[a-k]) for k in range(a+1)), arb(0)))/2
            for a in range(4): res['%d2' % a][i] = res['%d2' % a][i]+acc[a]
    return res
def fit(Rs, y, a, b, dl, kmax=4):
    """y(R) R^(2b - a - 2 g dl) = const + R^(-2 g dl) sum_k c_k R^k , g = rg(a,b) ; returns const and some c_k ; order (a,b)"""
    g = rg(a, b); n = len(Rs); ks = list(range(kmax, kmax-n+1, -1)); r0 = Rs[n//2]
    M = arb_mat(n, n, [x for R in Rs for x in [arb(1)]+[(R/r0)**k*R**(-2*g*dl) for k in ks]]); v = arb_mat(n, 1, [Y*R**(arb(2*b-a)-2*g*dl) for Y, R in zip(y, Rs)])
    s = M.mid().solve(v.mid(), algorithm='approx') if False else M.mid().inv()*v.mid(); return s[0, 0], {k: s[1+i, 0]/r0**k for i, k in enumerate(ks)}
def job2(a):
    tide, rank, rho, dl, J, Rs_, prec, wd = a; o, t = job((tide, rank, rho, dl, [J], Rs_, prec)); pickle.dump(o, open('%s/%d.pkl' % (wd, J), 'wb')); return J, t
def comb2(a):
    tide, dl, J, Rs_, prec, wd = a; ctx.prec = prec; D = {}; nR = len(Rs_); Rs = [arb(fmpq(*r)) for r in Rs_]; d = arb(fmpq(*dl)); f = {}
    for j in range(max(0, J-2), J+3): D.update(pickle.load(open('%s/%d.pkl' % (wd, j), 'rb')))
    r = combine(D, J, tide, nR)
    for km in (6, 7): c32, k32 = fit(Rs, r['32'], 3, 2, d, km); c30, k30 = fit(Rs, r['30'], 3, 0, d, km); f[km] = (c32, c30, k32)
    c, c30, k32 = f[7]; return J, (c.mid().str(60, radius=False), c30.mid().str(60, radius=False), k32[0].mid().str(40, radius=False), abs(float(f[7][0]-f[6][0])))
if __name__ == '__main__':
    a = sys.argv[1:]; tide, rank, rho = a[0], int(a[1]), int(a[2]); dl = tuple(int(x) for x in a[3].split('/')); J0, J1 = int(a[4]), int(a[5]); R0, R1, nR = int(a[6]), int(a[7]), int(a[8]); nw = int(a[10]) if len(a) > 10 else 6
    prec = int(os.environ.get('PREC', 900)); ctx.prec = prec; t0 = time.time(); wd = a[9]+'_wk'; os.makedirs(wd, exist_ok=True)
    Rs_ = [(R0*(nR-1)+(R1-R0)*i, nR-1) for i in range(nR)]; Jl = list(range(max(0, J0-2), J1+3)); tab = {}
    with ProcessPoolExecutor(nw, max_tasks_per_child=1) as ex:
        for J, t in ex.map(job2, [(tide, rank, rho, dl, J, Rs_, prec, wd) for J in Jl[::-1]]): print('sector %d: %.0fs  (%.0fs)' % (J, t, time.time()-t0), flush=True)
    with ProcessPoolExecutor(min(nw, 5), max_tasks_per_child=1) as ex:
        for J, v in ex.map(comb2, [(tide, dl, J, Rs_, prec, wd) for J in range(J0, J1+1)]): tab[J] = v; print('J=%d  F32 = %s   (difference of two fits %.1e)   c_{R^0} = %s   F30 = %s   (%.0fs)' % (J, v[0][:32], v[3], v[2][:16], v[1][:22], time.time()-t0), flush=True)
    json.dump(dict(what='J: [F_J(M^3 T^2), F_J(M^3), coefficient of R^(-2 rg(3,2) dl) (default: R^(-6 dl)) at M^3 T^2, difference of two fits]', args=a[:9], prec=prec, regulator=REGAB, tab=tab), open(a[9], 'w'), indent=1); shutil.rmtree(wd); print('%.0fs' % (time.time()-t0))
