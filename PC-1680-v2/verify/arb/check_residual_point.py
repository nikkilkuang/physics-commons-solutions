"""Independent checks: (1) e = phi^{-1}(W_2/N)(phi p) - lambda e0 from residual.py at single points against brute-force covariant evaluation of W_2 on the actual
trial tensor field; (2) J_1, J_2 of run_overlap.py against direct contraction with g^{-1}+2nn and sqrt(-det g) from the raw metric."""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from check_interior_point import *
import residual as rs, run_overlap as ro
if __name__ == "__main__":
    t0 = time.time(); N = 4096; LL = mp.matrix(15, 15); worst = 0
    for i in range(15):
        for l in range(15): LL[i, l] = mp.mpf(str(slots.L[i, l].mid().str(30, radius=False)))
    w = [mp.mpf("0.23284483"), mp.mpf("0.08356263")]; path = os.path.join(HERE, "ring_packets_4096.txt")
    for side, z1, z2 in ((-1, 0.03125, -0.0625), (1, -0.046875, 0.09375)):
        tts = "0.945718703"; tt = mp.mpf(tts); br = Brute(tt); G = Geo(arb(tts), arb(tts)); zz = (mp.mpf(z1), mp.mpf(z2)); eps = arb(2)**(-60); box = G.box(z1, z2, eps, eps); lam, p = rs.load_packets(path)[side]
        P = {k: [mp.mpf(str(c.mid().str(40, radius=False))) for c in v] for k, v in p.items()}; s = [mp.sqrt(N*q) for q in w]
        def amp(z):
            y = (s[0]*z[0], s[1]*z[1]); g = mp.exp(-(y[0]**2+y[1]**2)/2); return mp.matrix([g*mp.fsum(v[a]*y[0]**j*y[1]**k for (j, k), v in P.items()) for a in range(15)])
        def U(z):
            f = LL*amp(z); u = mp.matrix(25, 1)
            for m, (a, b) in enumerate(slots.PAIRS): u[5*a+b] = u[5*b+a] = f[m]*(mp.mpc(0, 1) if slots.MIX[m] else 1)
            return u
        W = br.W2(U, zz, N); f = mp.matrix([W[5*a+b]/(mp.mpc(0, 1) if slots.MIX[m] else 1) for m, (a, b) in enumerate(slots.PAIRS)]); f = LL**-1*f/N
        g = mp.exp(-((s[0]*zz[0])**2+(s[1]*zz[1])**2)/2); e = f/g; e[0] -= mp.mpf(str(lam.str(30, radius=False)))
        tv, _, _ = rs.residual_vector(box, rs.tables(p), lam); d = max(abs(e[a]-mp.mpf(tv.m[a, 0].mid().str(40, radius=False))) for a in range(15)); worst = max(worst, d)
        print("residual at z=(%s,%s): |e| = %s, largest component discrepancy %s" % (z1, z2, mp.nstr(mp.norm(e), 6), mp.nstr(d, 3)))
        # J matrices
        gF = br.g(zz); gi = gF**-1; n = mp.matrix([-gi[a, 0]/mp.sqrt(-gi[0, 0]) for a in r5]); Q = gi+2*n*n.T; mu = mp.sqrt(-mp.det(gF))
        iR2 = box.iR*box.iR; m_ = (from_table(box.tH)*iR2*iR2*box.G.mu0).c[0]; dm = abs(mu-mp.mpf(m_.mid().str(40, radius=False)))
        # |h|_+^2 mu for a random amplitude
        fa = mp.matrix([mp.mpf(random.randint(-9, 9)) for _ in range(15)]); h_ = mp.matrix(5, 5); ff = LL*fa
        for m, (a, b) in enumerate(slots.PAIRS): h_[a, b] = h_[b, a] = ff[m]
        direct = mp.fsum(Q[a, c]*Q[b, d]*h_[a, b]*h_[c, d] for a in r5 for b in r5 for c in r5 for d in r5)*mu
        i00 = (-box.gi[0, 0]).inv(); QQ = {}; QI = {}
        for q in ro.QE[:6]: QQ[q] = box.G_i(*q)+box.G_i(q[0], 0)*box.G_i(q[1], 0)*i00*arb(2); QI[q] = box.g[q]
        QI[0, 0] = QI[0, 0]+i00*arb(2)
        for i in (0, 1): QQ[3+i, 3+i] = box.Hm[i]; QI[3+i, 3+i] = from_table(box.tH)*box.iN[i]
        J2 = sum((ro.BIL[k]*(m_*QQ[k[0]].c[0]*QQ[k[1]].c[0]) for k in ro.BIL), arb_mat(15, 15)); J2i = sum((ro.BILI[k]*(QI[k[0]].c[0]*QI[k[1]].c[0]/m_) for k in ro.BILI), arb_mat(15, 15))
        av = arb_mat([[arb(int(v))] for v in fa]); val = (av.transpose()*J2*av)[0, 0]; dj = abs(direct-mp.mpf(val.mid().str(40, radius=False)))/abs(direct); I_ = J2*J2i-slots.I15; di = max(abs(float(I_[i, j].mid())) for i in range(15) for j in range(15))
        print("   mu discrepancy %s, |h|_+^2 mu relative discrepancy %s, |J2 J2^{-1} - 1| %.1e" % (mp.nstr(dm, 3), mp.nstr(dj, 3), di)); worst = max(worst, dm, dj, di)
    print("largest discrepancy %s, time %.1f s" % (mp.nstr(worst, 3), time.time()-t0)); assert worst < 1e-12
