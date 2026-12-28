"""Overlap certificate (B3 input): on D (or on {s_D >= 1/2} of D) and t in [t_*-.57/N0, t_*-sig_hi/N0] bounds for
  (a) the extreme eigenvalues of J_1 = mu Q and J_2 = mu L^T Gram(Q) L   (affine Taylor part at the corners + remainder; smallest eigenvalue through the inverse),
  (b) K_0 and the loss 4 r + (12 K_0^2 + 2 |Riem|_+)/ell of the Lorentzian form (A1), from exterior.py (unscaled by (R/d0)^2).
Usage: run_overlap.py [grid J] [grid loss] [procs]"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from multiprocessing import Pool
from run_interior import *
from exterior import Exterior
QE = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2), (3, 3), (4, 4)]
def _elem(e):
    M = [[arb(0)]*5 for _ in range(5)]; M[e[0]][e[1]] = arb(1); M[e[1]][e[0]] = arb(1); return M
def _bil(e, f):
    """Gram matrix coefficient of Q_e Q_f"""
    A, B = _elem(e), _elem(f); G = lambda X, Y: arb_mat([[sum((X[a1][c1]*Y[b1][d1] for (a1, b1) in {(a, b), (b, a)} for (c1, d1) in {(c, d), (d, c)}), arb(0)) for (c, d) in slots.PAIRS] for (a, b) in slots.PAIRS])
    return G(A, B) if e == f else G(A, B)+G(B, A)
DM = arb_mat([[arb(0) if i != j else (arb(1) if a == b else arb(2)) for j in range(15)] for i, (a, b) in enumerate(slots.PAIRS)]); DMI = DM.inv()
BIL = {}; BILI = {}
for m, e in enumerate(QE):
    for f in QE[m:]:
        B = _bil(e, f); BIL[e, f] = sym(slots.L.transpose()*B*slots.L); BILI[e, f] = sym(slots.LI*DMI*B*DMI*slots.LI.transpose())
NB, NBI = {k: opnorm(M) for k, M in BIL.items()}, {k: opnorm(M) for k, M in BILI.items()}; AFF = (0, tm.IX, tm.IY)
LIN1 = {e: arb_mat(_elem(e)) for e in QE}
def lammax_affine(coef, mats, norms, n):
    """upper bound of lambda_max( sum_e coef_e(X,Y,S) mats_e ) on the box"""
    A = [sum((mats[e]*c.c[q] for e, c in coef.items()), arb_mat(n, n)) for q in AFF]; rho = sum((norms[e]*c.beyond(AFF) for e, c in coef.items()), arb(0)).upper()
    return fold(arb.max, [lam_max(sym(A[0]+A[1]*arb(p)+A[2]*arb(q))) for p in (-1, 1) for q in (-1, 1)])+rho
def J_task(a):
    row, n, sig = a; s1, s2 = arb(sig[0]), arb(sig[1]); G = Geo((TSTAR[0]-s2/N).lower(), (TSTAR[1]-s1/N).upper()); out = [None]*4
    for m in range(n):
        if max(abs(2*row+1-n), abs(2*m+1-n))+1 <= n//2: continue                       # box inside {s_D <= 1/2}
        h1, h2 = L_[0]/n, L_[1]/n; b = G.box(-L_[0]+(2*row+1)*h1, -L_[1]+(2*m+1)*h2, h1*(1+arb(2)**-60), h2*(1+arb(2)**-60)); iR2 = b.iR*b.iR; mu = from_table(b.tH)*iR2*iR2*b.G.mu0; imu = mu.inv()
        i00 = (-b.gi[0, 0]).inv(); Q = {}; QI = {}
        for e in QE[:6]:
            Q[e] = b.G_i(*e)+b.G_i(e[0], 0)*b.G_i(e[1], 0)*i00*arb(2); QI[e] = b.g[e]          # Q^{-1} = g + 2 n n (lowered), n_a = -(1/sqrt(-g^00)) delta_a^0
        QI[0, 0] = QI[0, 0]+i00*arb(2)
        for i in (0, 1): Q[3+i, 3+i] = b.Hm[i]; QI[3+i, 3+i] = from_table(b.tH)*b.iN[i]
        pr = {k: mu*(Q[k[0]]*Q[k[1]]) for k in BIL}; pi_ = {k: imu*(QI[k[0]]*QI[k[1]]) for k in BIL}
        one = {e: arb(1) for e in QE}; j1x = lammax_affine({e: mu*Q[e] for e in QE}, LIN1, one, 5); j1i = lammax_affine({e: imu*QI[e] for e in QE}, LIN1, one, 5)
        j2x = lammax_affine(pr, BIL, NB, 15); j2i = lammax_affine(pi_, BILI, NBI, 15)
        for q, v in enumerate((j1i, j1x, j2i, j2x)): out[q] = v.upper() if out[q] is None else arb.max(out[q], v.upper())
    return [None if v is None else v.str(30) for v in out]
def loss_task(a):
    row, n, sig, half = a; s1, s2 = arb(sig[0]), arb(sig[1]); EX = Exterior((TSTAR[0]-s2/N).lower(), (TSTAR[1]-s1/N).upper()); ls = k0 = arb(0)
    for m in range(n):
        if half and max(abs(2*row+1-n), abs(2*m+1-n))+1 <= n//2: continue
        h1, h2 = L_[0]/n, L_[1]/n; z1, z2 = -L_[0]+(2*row+1)*h1, -L_[1]+(2*m+1)*h2; x0, x1, j0, j1 = XC+F33*(z1-h1), XC+F33*(z1+h1), JC+F44*(z2-h2), JC+F44*(z2+h2)
        q = EX(x0.lower(), x1.upper(), j0.lower(), j1.upper(), N, detail=True); f = q['scale2']; ls = arb.max(ls, (q['loss']*f).upper()); k0 = arb.max(k0, (q['K2']*f).upper().sqrt().upper())
    return ls.str(30), k0.str(30)
def overlap(nJ=32, nl=48, procs=16, sig=("0.54", "0.57")):
    with Pool(procs) as pool:
        RJ = pool.map_async(J_task, [(r, nJ, sig) for r in range(nJ)], chunksize=1); RL = pool.map_async(loss_task, [(r, nl, sig, True) for r in range(nl)], chunksize=1); RJ, RL = RJ.get(), RL.get()
    mx = [fold(arb.max, [arb(r[q]) for r in RJ if r[q] is not None]) for q in range(4)]
    return dict(J1min=(1/mx[0]).lower(), J1max=mx[1].upper(), J2min=(1/mx[2]).lower(), J2max=mx[3].upper(), loss=fold(arb.max, [arb(r[0]) for r in RL]).upper(), K0=fold(arb.max, [arb(r[1]) for r in RL]).upper())
if __name__ == "__main__":
    A = [int(v) for v in sys.argv[1:]]+[32, 48, 16][len(sys.argv)-1:]; t0 = time.time(); o = overlap(*A)
    print("on {1/2 <= s_D <= 1}, sigma in [.54,.57], N0=%d:" % N, ", ".join("%s %s" % (k, (dn if "min" in k else up)(v, 8)) for k, v in o.items()), "time %.1f s" % (time.time()-t0))
