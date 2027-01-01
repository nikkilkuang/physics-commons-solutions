"""Local check of Lemma 2.3 for a general deformation f_s = f + s Y + s^2 Y_2 (Y with normal and tangential part) and for the rigid case.
(A) random surface patch, random alpha, Y, Y_2; P with div P = div_f Y - alpha H solved as a power series: boundary data at sigma = 0, 1, direct 3D curvature = (2.2), bounded as t -> 0.
(B) f_s = exp(sV)(f + s nu), V(y) = a x y + b random, alpha = 1, P = 0: T = 0, b = 0 and the collar is flat."""
import numpy as np
from scipy.linalg import expm
from jets import *
from collar_local_test import rpoly, dot, tr, surf, lieP, g3, Asig, formula22, X, Y as YY, S
rng = np.random.default_rng(5)

def ind(F): return [[dot([F[a].d(i) for a in range(3)], [F[a].d(j) for a in range(3)]) for j in range(2)] for i in range(2)]
def r0(q):
    c = np.zeros(SH); c[:, :, 0] = q.c[:, :, 0]; return J(c)

def collar(F, g, H, al, P, t, s0):
    """F(sg) = f_{t sg} for a jet sg; returns (2.3), T, b and the data of f_t"""
    sig = S+s0; gt, nut, At = surf([r0(q) for q in F(J.const(1.0))]); gti = matinv(gt); ghat = ind(F(sig))
    def Ahat(s1):
        gg = ind(F(S+s1)); L = lieP(P, gg); c = (2*t*al).inv()
        return [[r0((gg[i][j].d(2)-t*L[i][j])*c) for j in range(2)] for i in range(2)]
    A1h, A0h = Ahat(1.0), Ahat(0.0); D = [[At[i][j]-A1h[i][j] for j in range(2)] for i in range(2)]; trD = tr(gti, D)
    T = [[2*al*(D[i][j]-0.5*trD*gt[i][j]) for j in range(2)] for i in range(2)]; gi = matinv(g)
    b1 = t*al*trD; b0 = t*al*(H-tr(gi, A0h))+0.5*t*tr(gi, T); b = b0*sig*(1-sig)*(1-sig)+b1*sig*sig*(sig-1)
    gs = [[ghat[i][j]+t*(sig*sig-sig)*T[i][j]+b*ghat[i][j] for j in range(2)] for i in range(2)]
    return gs, T, b, gt, At

def report(F, g, H, al, P, ts):
    for s0 in (0.0, 0.37, 1.0):
        for t in ts:
            gs, T, b, gt, At = collar(lambda sg: F(sg, t), g, H, al, P, t, s0)
            Rd = scalar_curvature(g3(gs, al, P, t), [0, 1, 2]); R22, Hs = formula22(gs, al, P, t)
            mT = max(abs(T[i][j].v()) for i in range(2) for j in range(2))
            msg = f" s={s0:4.2f} t={t:.0e}: R direct={Rd: .6f} (2.2)={R22: .6f}  max|T|={mT:.1e} |b|={abs(b.v()):.1e}"
            if s0 == 0.0: msg += f" | s=0: |gam_0-gam|={max(abs(gs[i][j].v()-g[i][j].v()) for i in range(2) for j in range(2)):.1e} H_0-H={Hs-H.v():.1e}"
            if s0 == 1.0:
                As = Asig(gs, al, P, t)
                msg += f" | s=1: |gam_1-gam^t|={max(abs(gs[i][j].v()-gt[i][j].v()) for i in range(2) for j in range(2)):.1e} |A_1-A^t|={max(abs(As[i][j].v()-At[i][j].v()) for i in range(2) for j in range(2)):.1e}"
            print(msg)

if __name__ == "__main__":
    for trial in range(2):
        u = rpoly(0.6); f = [X, YY, u]; g, nu, A = surf(f); gi = matinv(g); H = tr(gi, A); al = rpoly(0.5, c0=1.3)
        Yd = [rpoly(0.7, c0=c) for c in (0.3, -0.5, 0.8)]; Y2 = [rpoly(0.5, c0=0.2) for _ in range(3)]
        divY = tr(gi, [[dot([f[a].d(i) for a in range(3)], [Yd[a].d(j) for a in range(3)]) for j in range(2)] for i in range(2)])
        sq = (g[0][0]*g[1][1]-g[0][1]*g[1][0]).sqrt(); P2 = rpoly(0.7, c0=0.4); p0 = np.zeros(SH)
        for j in range(5): p0[0, j, 0] = 0.5*rng.normal()
        P = [((sq*(divY-al*H)-(sq*P2).d(1)).integ(0)+J(p0))/sq, P2]
        dv = ((sq*P[0]).d(0)+(sq*P[1]).d(1))/sq
        print(f"\n(A) trial {trial}: div P - (div_f Y - alpha H) at 0: {(dv-(divY-al*H)).v():.1e}")
        report(lambda sg, t: [f[a]+(t*sg)*Yd[a]+(t*sg)*(t*sg)*Y2[a] for a in range(3)], g, H, al, P, (1e-1, 1e-2, 1e-3))
        a, b = rng.normal(size=3), rng.normal(size=3)
        M = np.zeros((4, 4)); M[:3, :3] = [[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]]; M[:3, 3] = b
        def Frig(sg, t):
            s0 = sg.v(); d = sg-s0; E0 = expm(t*s0*M); co = [np.eye(4)]
            for k in range(1, N+1): co.append(co[-1]@(t*M)/k)
            base = [f[i]+(t*sg)*nu[i] for i in range(3)]; out = []; pw = [J.const(1.0)]
            for k in range(N): pw.append(pw[-1]*d)
            for i in range(3):
                r = J.const(0.0)
                for k in range(N+1):
                    m = E0@co[k]
                    if np.abs(m).max() == 0: continue
                    r = r+pw[k]*(m[i, 0]*base[0]+m[i, 1]*base[1]+m[i, 2]*base[2]+m[i, 3])
                out.append(r)
            return out
        print(f"(B) trial {trial}: rigid motion, a={np.round(a,2)}, b={np.round(b,2)}")
        report(Frig, g, H, J.const(1.0), [J.const(0.0), J.const(0.0)], (1e-1, 1e-2))
