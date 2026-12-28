"""Interior certificate (B1) for N = 4096, sigma = N(t_*-t) in [.54,.57], on D = {|z1|<.18, |z2|<.30}.  Usage: run_interior.py [grid] [t-pieces] [procs]
With V_a = sum alpha_i w_i^2 z_i^2, C_i = first-order matrix after one integration by parts, S0 = I - e0 e0^T it bounds from below on D
   cT = lambda_min[ N(P-V_a) + sym M + sym Z0/N - sum_i C_i C_i^T/(4N(H_i-alpha_i)) - gamma S0 ]     (15 tensor slots),
   cV = lambda_min[ N(P-V_a) + sym M + sym Z0/N - sum_i C_i C_i^T/(4N(H_i-alpha_i)) ]               (5 covector slots),
the same with Z0 replaced by 0, and pmin = min N(P-V_a); and on the overlap (s_D >= 1/2) the extreme eigenvalues of J_1, J_2, sup H_i, sup |C_i|."""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from multiprocessing import Pool
import numpy as np
from interior import *; import slots
N = 4096; L_ = (arb("0.18"), arb("0.30")); W_ = (arb("0.23284483"), arb("0.08356263")); AL = (arb("0.78"), arb("0.90")); GAM = arb("0.17"); TSTAR = (arb("0.9458505407970484632050"), arb("0.9458505407970484632075"))
def mat(n, f): return arb_mat([[f(i, j) for j in range(n)] for i in range(n)])
def sym(M): return (M+M.transpose())*arb(0.5)
def mid_rad(S):
    n = S.nrows(); return [[S[i, j].mid() for j in range(n)] for i in range(n)], sum((S[i, j].rad()**2 for i in range(n) for j in range(n)), arb(0)).sqrt().upper()
def posdef(M, c):
    """verified: symmetric point matrix M - c I is positive definite (Cholesky/LDL^T pivots in ball arithmetic)"""
    n = len(M); A = [[arb(M[i][j])-(c if i == j else 0) for j in range(n)] for i in range(n)]
    for k in range(n):
        p = A[k][k]
        if not p > 0: return False
        for i in range(k+1, n):
            f = A[i][k]/p
            if f == 0: continue
            for j in range(k+1, i+1): A[i][j] = A[i][j]-f*A[j][k]
    return True
def lam_min(S):
    """rigorous lower bound of the smallest eigenvalue of the symmetric ball matrix S"""
    M, r = mid_rad(S); n = len(M); m = np.array([[float(z) for z in row] for row in M]); c = float(np.linalg.eigvalsh((m+m.T)/2)[0]); d = 1e-9*(1+abs(c))
    while not posdef(M, arb(c-d)):
        d *= 10; assert d < 1e3
    return (arb(c-d)-r).lower()
def lam_max(S): return -lam_min(-S)
def opnorm(M):
    n = M.nrows(); F = sum((abs(M[i, j]).upper()**2 for i in range(n) for j in range(n)), arb(0)).sqrt().upper(); G = M.transpose()*M
    R = fold(arb.max, [sum((abs(G[i, j]) for j in range(n)), arb(0)).upper() for i in range(n)]).sqrt().upper(); return arb.min(F, R)
NSP = {k: opnorm(sym(M)) for k, M in slots.SPIN.items()}; NCS = {k: opnorm(sym(M)) for k, M in slots.CSPIN.items()}
S0m = mat(15, lambda i, j: arb(1 if i == j and i > 0 else 0))
def amin_(a, b): return b if a is None else arb.min(a, b)
def amax_(a, b): return b if a is None else arb.max(a, b)
def overlap_J(box, res):
    Q = [[arb(0)]*5 for _ in range(5)]; n00 = -box.gi[0, 0].rng()
    for a in range(3):
        for b in range(3): Q[a][b] = box.G_i(a, b).rng()+2*box.G_i(a, 0).rng()*box.G_i(b, 0).rng()/n00
    for i in (0, 1): Q[3+i][3+i] = box.Hm[i].rng()
    iR2 = box.iR*box.iR; mu = (from_table(box.tH)*iR2*iR2*box.G.mu0).rng(); J1 = arb_mat(Q)*mu; J2 = slots.L.transpose()*slots.gram_sym(Q)*slots.L*mu
    for nm, J in (('J1', J1), ('J2', J2)):
        J = sym(J); res[nm+'min'] = amin_(res.get(nm+'min'), lam_min(J)); res[nm+'max'] = amax_(res.get(nm+'max'), lam_max(J))
def drift(box, i, rank):
    CN, I = (slots.CONN, slots.I15) if rank == 2 else (slots.CCONN, slots.I5); H = box.Hm[i]; C = I*(-(H*box.dlmu[i])).rng()
    for (p, a), g in box.Gam[i].items(): C = C+CN[a, p]*(H*g*arb(2)).rng()
    return C
def box_bounds(box, ell, res, overlap):
    z1, z2 = box.z; h1, h2 = box.h; X = TM.var(z1, h1, arb(0)); Y = TM.var(z2, arb(0), h2); AFF = (0, tm.IX, tm.IY); i20, i11, i02 = tm.POS[2, 0, 0], tm.POS[1, 1, 0], tm.POS[0, 2, 0]
    pt = (box.P-(X*X*(AL[0]*W_[0]**2)+Y*Y*(AL[1]*W_[1]**2)))*arb(ell); q20, q11, q02 = pt.c[i20], pt.c[i11], pt.c[i02]
    if q20 > 0 and q02 > 0 and q11*q11 < 4*q20*q02: qlo = arb(0)
    else: qlo = arb.min(q20, 0)+arb.min(q02, 0)-abs(q11)
    prem = qlo-pt.beyond(AFF+(i20, i11, i02)); res['pmin'] = amin_(res.get('pmin'), (pt.c[0]-abs(pt.c[tm.IX])-abs(pt.c[tm.IY])+prem).lower())
    dV, XX = box.zeroth()
    for rank, SP, NS, nm in ((2, slots.SPIN, NSP, 'T'), (1, slots.CSPIN, NCS, 'V')):
        n = 15 if rank == 2 else 5; I = slots.I15 if rank == 2 else slots.I5
        Mk = [sum((SP[k]*s.c[q] for k, s in box.S.items()), arb_mat(n, n)) for q in AFF]; rho = sum((NS[k]*s.beyond(AFF) for k, s in box.S.items()), arb(0)).upper()
        Z0 = slots.conj(slots.zeroth_sym(dV, XX)) if rank == 2 else slots.zeroth_cov(dV); Z0 = sym(Z0)*(1/arb(ell)); res['Z'+nm] = amax_(res.get('Z'+nm), opnorm(Z0)*ell)
        pen = arb_mat(n, n)
        for i in (0, 1):
            C = drift(box, i, rank); hh = box.Hm[i].rng()-AL[i]; assert hh > 0; pen = pen+C*C.transpose()*(1/(4*ell*hh)); res['H%d' % i] = amax_(res.get('H%d' % i), box.Hm[i].rng().upper())
            res['Hmin%d' % i] = amin_(res.get('Hmin%d' % i), box.Hm[i].rng().lower())
            if overlap: res['C%s%d' % (nm, i)] = amax_(res.get('C%s%d' % (nm, i)), opnorm(C))
        base = I*(pt.c[0]+prem-rho)+sym(Mk[0])-pen
        if rank == 2: base = base-S0m*GAM
        for e1 in (-1, 1):
            for e2 in (-1, 1):
                S = base+(I*pt.c[tm.IX]+sym(Mk[1]))*arb(e1)+(I*pt.c[tm.IY]+sym(Mk[2]))*arb(e2); a = lam_min(S+Z0); b = lam_min(S); res['c'+nm] = amin_(res.get('c'+nm), a); res['c'+nm+'0'] = amin_(res.get('c'+nm+'0'), b)
    if overlap: overlap_J(box, res)
def task(a):
    ip, np_, row, n, sig = a; s1, s2 = arb(sig[0]), arb(sig[1]); t1, t2 = TSTAR[0]-s2/N, TSTAR[1]-s1/N; h = (t2-t1)/np_; G = Geo((t1+ip*h).lower(), (t1+(ip+1)*h).upper()); res = {}
    for m in range(n):
        h1, h2 = L_[0]/n, L_[1]/n; z1, z2 = -L_[0]+(2*row+1)*h1, -L_[1]+(2*m+1)*h2
        ov = max(abs(2*row+1-n), abs(2*m+1-n))+1 > n//2                              # the box meets {s_D > 1/2}  (indices are exact integers)
        box_bounds(G.box(z1, z2, h1*(1+arb(2)**-60), h2*(1+arb(2)**-60)), N, res, ov)
    return {k: v.str(30) for k, v in res.items()}
def merge(R):
    out = {}
    for r in R:
        for k, v in r.items():
            v = arb(v); lowq = k[0] == 'c' or 'min' in k; out[k] = fold(arb.min if lowq else arb.max, [v] if k not in out else [out[k], v])
    return out
def run(n=32, tp=1, procs=16, sig=("0.54", "0.57")):
    with Pool(procs) as pool: return merge(pool.map(task, [(i, tp, row, n, sig) for i in range(tp) for row in range(n)], chunksize=1))
if __name__ == "__main__":
    A = [int(v) for v in sys.argv[1:]]+[32, 1, 16][len(sys.argv)-1:]; t0 = time.time(); out = run(*A)
    for k in sorted(out): print("%7s %s" % (k, (dn if (k[0] == 'c' or 'min' in k) else up)(out[k], 10)))
    print("grid %d^2, %d t-pieces, time %.1f s" % (A[0], A[1], time.time()-t0))
