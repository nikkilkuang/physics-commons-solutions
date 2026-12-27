"""Check 5 (numerical illustration of Lemma 5.2 and formula (1), not used in the proof).
On a Kerr tube r in [r0-dr, r0+dr], |z - z0| < dz we build the algebraic right inverse of the linearized constraint
operator on Fourier mode n from the 24 x 24 prolonged adjoint system, correct the raw wave with it, and evaluate the
charge q = -P(D^2 Phi[V,V])/2 of the corrected wave directly from the nonlinear constraint densities.
Chebyshev collocation in (r, z); exact Fourier dependence in phi."""
import sys
import numpy as np
from jetsnp import *

m, a = 1.0, 0.6
SYM = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]
XD = [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)]            # meridional jets of order <= 2


def cheb(N):
    k = np.arange(N+1); x = np.cos(np.pi*k/N); c = np.ones(N+1); c[0] = c[-1] = 2; c *= (-1.0)**k
    X = np.tile(x, (N+1, 1)).T; dX = X-X.T+np.eye(N+1)
    D = np.outer(c, 1/c)/dX; D -= np.diag(D.sum(1))
    th = np.pi*k/N; w = np.zeros(N+1); v = np.ones(N-1)          # Clenshaw-Curtis weights
    if N % 2 == 0:
        w[0] = w[-1] = 1/(N*N-1)
        for q in range(1, N//2): v -= 2*np.cos(2*q*th[1:-1])/(4*q*q-1)
        v -= np.cos(N*th[1:-1])/(N*N-1)
    else:
        w[0] = w[-1] = 1/(N*N)
        for q in range(1, (N-1)//2+1): v -= 2*np.cos(2*q*th[1:-1])/(4*q*q-1)
    w[1:-1] = 2*v/N
    return x, D, w


def run(r0, dr, z0, dz, s, ns, Nc=26, power=6):
    x, D1, w = cheb(Nc); n1 = Nc+1
    xi, et = np.meshgrid(x, x, indexing='ij'); r = r0+dr*xi; z = z0+dz*et
    W = np.outer(w, w)*dr*dz
    dR = lambda f: np.tensordot(D1, f, (1, 0))/dr                                    # d_r on axis 0
    dZ = lambda f: np.moveaxis(np.tensordot(D1, f, (1, 1)), 0, 1)/dz                 # d_z on axis 1
    def jet(f): fr, fz = dR(f), dZ(f); return [f, fr, fz, dR(fr), dZ(fr), dZ(fz)]
    g, P, N, be, X, sg, A1, A2 = kerr(m, a, r, z)
    X0, N0, b0, sg0, A10, A20 = X.c[0], N.c[0], be.c[0], sg.c[0], A1.c[0], A2.c[0]
    one = np.ones_like(r); fac = {0: 1, 1: 1, 2: 2}
    # coefficients: L_{row}(field I with jet d_x^alpha d_phi^k) , rows H, 2M_r, 2M_z, 2M_phi
    def lin(h=None, p=None):
        e = V({IDX[(0, 0, 0, 1)]: one})
        ge = [[g[i][j]+(e*h[i][j] if h is not None and h[i][j] is not None else Z0) for j in range(3)] for i in range(3)]
        Pe = [[P[i][j]+(e*p[i][j] if p is not None and p[i][j] is not None else Z0) for j in range(3)] for i in range(3)]
        H, M = constraints(ge, Pe)
        return np.stack([np.broadcast_to(q, r.shape) for q in (H.part(1), 2*M[0].part(1), 2*M[1].part(1), 2*M[2].part(1))], -1)
    ch, cp = {}, {}
    for I, (i, j) in enumerate(SYM):
        for (al, ga) in XD:
            for k in range(3-al-ga):
                f = V({IDX[(al, ga, k, 0)]: one/(fac[al]*fac[ga]*fac[k])}); q = [[None]*3 for _ in range(3)]; q[i][j] = q[j][i] = f
                ch[(I, al, ga, k)] = lin(h=q)
                if al+ga+k <= 1: cp[(I, al, ga, k)] = lin(p=q)
    def Lop(n, h, p):                # h, p: amplitude arrays [.., 6]; returns [.., 4]
        jh = jet(h); jp = jet(p); out = 0
        for (I, al, ga, k), c in ch.items(): out = out+(1j*n)**k*c*jh[XD.index((al, ga))][..., I, None]
        for (I, al, ga, k), c in cp.items(): out = out+(1j*n)**k*c*jp[XD.index((al, ga))][..., I, None]
        return out
    # transpose: coefficient functions of G_I, D_I on the jets of F = (f, X^j); XD order
    def transpose(n, cc, maxord):
        T = np.zeros(r.shape+(6, 6, 4), complex)      # [.., jet, I, comp]
        for (I, al, ga, k), c in cc.items():
            sign = (-1)**(al+ga)*(1j*n)**k
            # (-1)^{|alpha|} d^alpha (c F) = sum of binomials d^{alpha-beta} c d^beta F
            for b1 in range(al+1):
                for b2 in range(ga+1):
                    dc = c
                    for _ in range(al-b1): dc = dR(dc)
                    for _ in range(ga-b2): dc = dZ(dc)
                    bin_ = {(2, 1): 2}.get((al, b1), 1)*{(2, 1): 2}.get((ga, b2), 1)
                    T[..., XD.index((b1, b2)), I, :] += sign*bin_*dc
        return T
    res = []
    bump = lambda t: np.where(abs(t) < 1, (1-t*t)**power, 0.0)
    b = bump(xi)*bump(et)
    mu = b*b/(32*np.pi*X0)*sg0*2*np.pi
    lim = np.array([(W*mu*(N0/X0+s*b0)).sum(), (W*mu*s).sum()])
    for n in ns:
        TG = transpose(n, ch, 2); TD = transpose(n, cp, 1)
        def dcoef(T, dfun, shift):          # coefficient table of d_a applied to a first-order expression
            out = np.zeros_like(T)
            for q, (al, ga) in enumerate(XD[:3]):
                out[..., q, :, :] += dfun(T[..., q, :, :])
                tgt = (al+shift[0], ga+shift[1]); out[..., XD.index(tgt), :, :] += T[..., q, :, :]
            return out
        T1 = dcoef(TD, dR, (1, 0)); T2 = dcoef(TD, dZ, (0, 1))
        rows = [TG/n**2, TD/n, T1/n**2, T2/n**2]
        scale = np.array([n**(al+ga) for (al, ga) in XD], float)          # unknowns n^{-|alpha|} d^alpha F
        Mx = np.concatenate(rows, axis=-2)*scale[:, None, None]             # [.., jet, 24, comp]
        Mx = np.moveaxis(Mx, -3, -2).reshape(r.shape+(24, 24))              # [.., 24 rows, jet*comp]
        smin = np.linalg.svd(Mx, compute_uv=False)[..., -1].min()
        B = np.linalg.inv(Mx)[..., :4, :]                                 # first four unknowns are F itself
        BT = [np.swapaxes(B[..., 6*q:6*q+6], -1, -2) for q in range(4)]
        ap = lambda Bt, S: np.einsum('...ij,...j->...i', Bt, S)
        hr = np.zeros(r.shape+(6,), complex); vr = hr.copy()
        hr[..., 0] = b/n*A10; hr[..., 1] = -b/n*A20
        amp = 1j*s*b*sg0/(2*X0); vr[..., 0] = amp/A10; vr[..., 1] = -amp/A20
        S = Lop(n, hr, vr)
        # off-diagonal components: the pairing counts them once here because lin() switches on h_ij and h_ji together
        hc = ap(BT[0], S)/n**2; pc = ap(BT[1], S)/n-(dR(ap(BT[2], S))+dZ(ap(BT[3], S)))/n**2
        err = abs(Lop(n, hc, pc)-S).max()/abs(S).max()
        hV, vV = hr-hc, vr-pc
        resid = abs(Lop(n, hV, vV)).max()
        def charge(h, p, nphi=8):
            jh, jp = jet(h), jet(p); tot = np.zeros(2)
            for q in range(nphi):
                ph = 2*np.pi*q/nphi; E = np.exp(1j*ph)
                def fld(j, I):
                    d = {}
                    for t, (al, ga) in enumerate(XD):
                        for k in range(3-al-ga):
                            d[IDX[(al, ga, k, 1)]] = ((1j*n)**k*j[t][..., I]*E).real/(fac[al]*fac[ga]*fac[k])
                    return V(d)
                ge = [[g[i][j] for j in range(3)] for i in range(3)]; Pe = [[P[i][j] for j in range(3)] for i in range(3)]
                for I, (i, j) in enumerate(SYM):
                    fh, fp = fld(jh, I), fld(jp, I)
                    ge[i][j] = ge[i][j]+fh; Pe[i][j] = Pe[i][j]+fp
                    if i != j: ge[j][i] = ge[j][i]+fh; Pe[j][i] = Pe[j][i]+fp
                H, M = constraints(ge, Pe); H2, M2 = H.part(2), M[2].part(2)
                tot += np.array([-(W*(N0*H2+2*b0*M2)).sum()/(16*np.pi), -(W*M2).sum()/(8*np.pi)])*2*np.pi/nphi
            return tot
        qr, qc = charge(hr, vr), charge(hV, vV)
        res.append((n, smin, abs(S).max(), err, resid, *(qr/lim), *(qc/lim), *(n*(qc/lim-1))))
    print(f"tube r0={r0}, dr={dr}, z0={z0}, dz={dz}, s={s:+d}; limit of (1): E={lim[0]:.8e}, spin={lim[1]:.8e}, E/|spin|={lim[0]/abs(lim[1]):+.6f}")
    print("    n   min sing.  max|S|   |L corr-S|/|S|  |L V_n|   raw E/lim  raw J/lim  corr E/lim  corr J/lim  n*(E/lim-1)  n*(J/lim-1)")
    for t in res: print("%5d  %.3e  %.3e  %.2e      %.2e  %.6f   %.6f   %.6f    %.6f    %+.3f       %+.3f" % t)
    last = res[-1]
    print("at the largest n: |E/lim - 1| < 0.004:", bool(abs(last[7]-1) < 0.004), "; |J/lim - 1| < 0.0001:", bool(abs(last[8]-1) < 1e-4),
          "; for every n: right inverse exact to 1e-9:", bool(max(t[3] for t in res) < 1e-9), "; |L V_n| < 1e-8:", bool(max(t[4] for t in res) < 1e-8),
          "; n |E/lim - 1| does not grow:", all(abs(b[9]) <= abs(a[9]) for a, b in zip(res, res[1:])))


CASES = {"A": (3.0, 0.8, 0.1, 0.35, +1, [16, 32, 64, 128]), "B": (3.0, 0.8, 0.1, 0.35, -1, [16, 32, 64, 128]),
         "C": (1.9, 0.05, 0.0, 0.2, +1, [64, 128, 256, 512])}          # C lies in the ergoregion: negative energy
if __name__ == "__main__":
    for c in (sys.argv[1:] or CASES):
        print("case", c); run(*CASES[c])
