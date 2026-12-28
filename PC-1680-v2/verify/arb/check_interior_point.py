"""Independent check of interior.py / slots.py: the coefficients of A = W_s/ell at single points against a brute-force evaluation of the covariant operators
W_2 h = -Box h - 2 Riem h and W_1 v = -Box v on h = e^{i ell theta} U(z) (raw metric, mpmath 50 digits, central differences)."""
import os, sys, time, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import mpmath as mp
from check_exterior_point import metric
from interior import *; import slots
from flint import arb, arb_mat
mp.mp.dps = 50; r5 = range(5); m_ = lambda v: mp.mpf(float(v)) if isinstance(v, float) else mp.mpf(v)
fo = [[m_(float(v)) for v in row] for row in FO]; f33, f44, xc, jc = (m_(float(v)) for v in (F33, F44, XC, JC)); kf = [2*fo[1][a]-fo[2][a] for a in range(3)]+[mp.mpf(0)]*2
FM = mp.zeros(5)
for a in range(3):
    for b in range(3): FM[a, b] = fo[a][b]
FM[3, 3] = f33; FM[4, 4] = f44
h = mp.mpf(10)**(-9)
class Brute:
    def __init__(self, tt): self.W = mp.sqrt(tt); self.U = 2*self.W/(2*(1+tt)+mp.sqrt(4*(1+tt)**2-4*tt)); self.cache = {}
    def g(self, z): return FM.T*metric(xc+f33*z[0], jc+f44*z[1], self.U, self.W)*FM
    def d(self, F, z, i):
        e = lambda c: F((z[0]+c*h, z[1]) if i == 0 else (z[0], z[1]+c*h)); a, b, c, d_ = e(1), e(-1), e(2), e(-2); return (8*(a-b)-(c-d_))/(12*h)
    def Gam(self, z):
        if z in self.cache: return self.cache[z]
        g = self.g(z); gi = g**-1; dg = [mp.zeros(5)]*3+[self.d(self.g, z, 0), self.d(self.g, z, 1)]
        G = [[[mp.fsum(gi[c, e]*(dg[a][e, b]+dg[b][e, a]-dg[e][a, b]) for e in r5)/2 for b in r5] for a in r5] for c in r5]; self.cache[z] = (gi, G); return gi, G
    def partial(self, F, z, c, ell):                      # d_c of e^{i ell theta}F(z), stripped of the phase; F returns a flat mp.matrix
        return mp.mpc(0, 1)*ell*kf[c]*F(z) if c < 3 else self.d(F, z, c-3)
    def W2(self, U, z, ell):
        ix = lambda a, b: 5*a+b
        def T(z):                                         # nabla_d h_ab, flat index 25 d + 5 a + b
            gi, G = self.Gam(z); u = U(z); out = mp.matrix(125, 1)
            for d in r5:
                p = self.partial(U, z, d, ell)
                for a in r5:
                    for b in r5: out[25*d+ix(a, b)] = p[ix(a, b)]-mp.fsum(G[e][d][a]*u[ix(e, b)]+G[e][d][b]*u[ix(a, e)] for e in r5)
            return out
        gi, G = self.Gam(z); t = T(z); dT = [self.partial(T, z, c, ell) for c in r5]; u = U(z)
        dG = [None]*3+[self.d(lambda y: mp.matrix([self.Gam(y)[1][e][a][b] for e in r5 for a in r5 for b in r5]), z, i) for i in (0, 1)]
        def Rup(e, a, c, b):                              # R^e_{a c b} = d_c Gamma^e_{ba} - d_b Gamma^e_{ca} + Gamma Gamma
            s = mp.mpf(0)
            if c > 2: s += dG[c][25*e+5*b+a]
            if b > 2: s -= dG[b][25*e+5*c+a]
            return s+mp.fsum(G[e][c][f]*G[f][b][a]-G[e][b][f]*G[f][c][a] for f in r5)
        out = mp.matrix(25, 1)
        for a in r5:
            for b in r5:
                s = mp.mpf(0)
                for c in r5:
                    for d in r5:
                        if gi[c, d] == 0: continue
                        s += gi[c, d]*(dT[c][25*d+ix(a, b)]-mp.fsum(G[e][c][d]*t[25*e+ix(a, b)]+G[e][c][a]*t[25*d+ix(e, b)]+G[e][c][b]*t[25*d+ix(a, e)] for e in r5))
                R = mp.mpf(0)                              # R_{a}^c_b^d h_cd = g^{cf} g^{dq} R_{a f b q} h_cd,  R_{f a q b} = g_{fe} R^e_{a q b}
                for c in r5:
                    for d in r5:
                        for q in r5:
                            if gi[d, q] != 0: R += gi[d, q]*Rup(c, a, q, b)*u[ix(c, d)]     # R^c_{a q b} g^{qd} h_cd = R_a^c_b^d h_cd by pair symmetry
                out[ix(a, b)] = -s-2*R
        return out
    def W1(self, U, z, ell):
        def T(z):
            gi, G = self.Gam(z); u = U(z); out = mp.matrix(25, 1)
            for d in r5:
                p = self.partial(U, z, d, ell)
                for a in r5: out[5*d+a] = p[a]-mp.fsum(G[e][d][a]*u[e] for e in r5)
            return out
        gi, G = self.Gam(z); t = T(z); dT = [self.partial(T, z, c, ell) for c in r5]; out = mp.matrix(5, 1)
        for a in r5:
            out[a] = -mp.fsum(gi[c, d]*(dT[c][5*d+a]-mp.fsum(G[e][c][d]*t[5*e+a]+G[e][c][a]*t[5*d+e] for e in r5)) for c in r5 for d in r5 if gi[c, d] != 0)
        return out
def A_formula(box, v, dv, ddv, ell, rank):
    """(W_s/ell) v at the centre of the box from the formulas of Part 5: v, dv[i], ddv[i] = value, first, second (ii) derivatives of the amplitude (arb column matrices)"""
    c0 = lambda t: t.c[0]; n = 15 if rank == 2 else 5; SP, CN = (slots.SPIN, slots.CONN) if rank == 2 else (slots.CSPIN, slots.CCONN); I = slots.I15 if rank == 2 else slots.I5
    out = v*(ell*c0(box.P))
    for k, s in box.S.items(): out = out+SP[k]*v*c0(s)
    for i in (0, 1):
        H = c0(box.Hm[i]); out = out-ddv[i]*(H/ell); B = I*c0(box.V[i])
        for (p, a), g in box.Gam[i].items(): B = B+CN[a, p]*(2*H*c0(g))              # B_i = V^i - 2 H_i D_i, (D_i h)_ab = -Gamma^p_ia h_pb - ...
        out = out+B*dv[i]*(1/arb(ell))
    dV, X = box.zeroth(); Z0 = slots.conj(slots.zeroth_sym(dV, X)) if rank == 2 else slots.zeroth_cov(dV)
    return out+Z0*v*(1/arb(ell))
if __name__ == "__main__":
    t0 = time.time(); random.seed(5); tt = mp.mpf("0.94571"); G = Geo(arb("0.94571"), arb("0.94571")); br = Brute(tt); worst = 0
    LL = mp.matrix(15, 15)
    for i in range(15):
        for l in range(15): LL[i, l] = mp.mpf(str(slots.L[i, l].mid().str(25, radius=False)))
    for z1, z2, ell in ((0.05, -0.11, 4096), (-0.13, 0.2, 8192), (0.0625, 0.03125, 3)):
        zz = (mp.mpf(z1), mp.mpf(z2)); eps = arb(2)**(-60); box = G.box(z1, z2, eps, eps)
        for rank in (2, 1):
            n = 15 if rank == 2 else 5; c = [[mp.mpf(random.randint(-9, 9)) for _ in range(6)] for _ in range(n)]
            amp = lambda z: mp.matrix([q[0]+q[1]*(z[0]-zz[0])+q[2]*(z[1]-zz[1])+q[3]*(z[0]-zz[0])**2+q[4]*(z[0]-zz[0])*(z[1]-zz[1])+q[5]*(z[1]-zz[1])**2 for q in c])
            if rank == 2:
                def U(z):
                    f = LL*amp(z); u = mp.matrix(25, 1)
                    for m, (a, b) in enumerate(slots.PAIRS): u[5*a+b] = u[5*b+a] = f[m]*(mp.mpc(0, 1) if slots.MIX[m] else 1)
                    return u
                w = br.W2(U, zz, ell); f = mp.matrix([w[5*a+b]/(mp.mpc(0, 1) if slots.MIX[m] else 1) for m, (a, b) in enumerate(slots.PAIRS)]); f = LL**-1*f/ell
            else:
                U = lambda z: mp.matrix([amp(z)[a]*(mp.mpc(0, 1) if a > 2 else 1) for a in r5]); w = br.W1(U, zz, ell); f = mp.matrix([w[a]/(mp.mpc(0, 1) if a > 2 else 1)/ell for a in r5])
            col = lambda j, s=1: arb_mat([[arb(int(q[j]))*s] for q in c]); af = A_formula(box, col(0), (col(1), col(2)), (col(3, 2), col(5, 2)), ell, rank)
            size = max(abs(z) for z in f); err = max(abs(f[m]-mp.mpf(af[m, 0].mid().str(40, radius=False))) for m in range(n))/size; worst = max(worst, err)
            print("z=(%s,%s) ell=%d rank %d: |A v|_max = %s, relative discrepancy %s, imaginary part %s" % (z1, z2, ell, rank, mp.nstr(size, 6), mp.nstr(err, 3), mp.nstr(max(abs(mp.im(z)) for z in f), 2)), flush=True)
    print("largest discrepancy", mp.nstr(worst, 3), "time %.1f s" % (time.time()-t0)); assert worst < mp.mpf(10)**(-12)
