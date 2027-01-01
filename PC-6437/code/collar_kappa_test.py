"""Local check for case (A) of Theorem 2 (Sections 2.11-2.15).
(A) Collar with moving shift P_sigma = P + t sigma P', div P = -alpha H, div P' = -alpha kappa, f_t = f, end data at sigma = 1: metric gamma, second fundamental form A + (t/2) kappa gamma.
    Checked by jets: boundary data at sigma = 0, 1; b = 0; direct 3D scalar curvature -> R_0 - 2 kappa/alpha as t -> 0 (R_0 = formula (2.4)).
(B) Tensor near the wall of a cavity: h = k - (1/2) tr k delta, k = psi nu x nu, psi = kappa theta(s)/J: scalar curvature of delta + t h divided by t -> kappa theta''(s)/J (= 0 where theta = -2s),
    boundary metric gamma, second fundamental form of the wall A + (t/2) kappa gamma exactly."""
import numpy as np
from jets import *
from collar_local_test import rpoly, dot, tr, norm2, surf, lieP, lap, g3, Asig, X, Y as YY, S
rng = np.random.default_rng(23)
R2 = range(2)

def r0(q):
    c = np.zeros(SH); c[:, :, 0] = q.c[:, :, 0]; return J(c)
def solve_div(sq, rhs, seed):
    """P with div P = rhs (power series), P_2 random"""
    P2 = rpoly(0.7, c0=0.4*seed); p0 = np.zeros(SH)
    for j in range(5): p0[0, j, 0] = 0.5*rng.normal()
    return [((sq*rhs-(sq*P2).d(1)).integ(0)+J(p0))/sq, P2]

def partA(trial):
    u = rpoly(0.6); f = [X, YY, u]; g, nu, A = surf(f); gi = matinv(g); H = tr(gi, A)
    al = rpoly(0.5, c0=1.3); ka = rpoly(1.5, c0=2.0*(-1)**trial); sq = (g[0][0]*g[1][1]-g[0][1]*g[1][0]).sqrt()
    P = solve_div(sq, -(al*H), 1.0); Pp = solve_div(sq, -(al*ka), -0.7)
    print(f"\n(A) trial {trial}: H={H.v():.4f} kappa={ka.v():.4f} alpha={al.v():.4f}")
    L0 = lieP(P, g); T0 = [[2*al*A[i][j]+L0[i][j] for j in R2] for i in R2]; a = al.v()
    for s0 in (0.0, 0.37, 0.8, 1.0):
        As0 = [[A[i][j]+(s0-1)*(T0[i][j]/al) for j in R2] for i in R2]
        lim = (-norm2(gi, A).v()-norm2(gi, As0).v()+(2/a)*(-lap(g, al).v()-ka.v()+(P[0]*H.d(0)+P[1]*H.d(1)).v())
               + (6*s0**2-6*s0+1)*norm2(gi, T0).v()/a**2)
        for t in (1e-1, 1e-2, 1e-3):
            sig = S+s0; Ps = [P[i]+(t*sig)*Pp[i] for i in R2]; P1 = [P[i]+t*Pp[i] for i in R2]
            At = [[A[i][j]+(0.5*t)*ka*g[i][j] for j in R2] for i in R2]
            L1 = lieP(P1, g); A1h = [[-(L1[i][j]/(2*al)) for j in R2] for i in R2]; A0h = [[-(L0[i][j]/(2*al)) for j in R2] for i in R2]
            D = [[At[i][j]-A1h[i][j] for j in R2] for i in R2]; trD = tr(gi, D)
            T = [[2*al*(D[i][j]-0.5*trD*g[i][j]) for j in R2] for i in R2]
            b1 = t*al*trD; b0 = t*al*(H-tr(gi, A0h))+0.5*t*tr(gi, T)
            gs = [[g[i][j]+t*(sig*sig-sig)*T[i][j]+(b0*sig*(1-sig)*(1-sig)+b1*sig*sig*(sig-1))*g[i][j] for j in R2] for i in R2]
            Rd = scalar_curvature(g3(gs, al, Ps, t), [0, 1, 2]); As = Asig(gs, al, Ps, t); Hs = tr(matinv(gs), As).v()
            msg = f" s={s0:4.2f} t={t:.0e}: R direct={Rd: .6f} limit={lim: .6f} diff/t={(Rd-lim)/t: .3f} |b0|,|b1|={abs(b0.v()):.0e},{abs(b1.v()):.0e} H_s-(H+t s kappa)={Hs-H.v()-t*s0*ka.v(): .2e}"
            if s0 == 0.0: msg += f" | gam err {max(abs(gs[i][j].v()-g[i][j].v()) for i in R2 for j in R2):.0e} H err {Hs-H.v():.0e}"
            if s0 == 1.0: msg += f" | gam err {max(abs(gs[i][j].v()-g[i][j].v()) for i in R2 for j in R2):.0e} A err {max(abs(As[i][j].v()-At[i][j].v()) for i in R2 for j in R2):.0e}"
            print(msg)

def partB(trial):
    u = rpoly(0.6); f = [X, YY, u]; g, nu, A = surf(f); gi = matinv(g); H = tr(gi, A); ka = rpoly(1.5, c0=1.7)
    print(f"\n(B) trial {trial}: H={H.v():.4f} kappa={ka.v():.4f}")
    th = rng.normal(size=6)
    for name, s0, theta in (("theta=-2s, s=0", 0.0, lambda s: -2*s), ("theta=-2s, s=0.2", 0.2, lambda s: -2*s), ("theta random, s=0.2", 0.2, None)):
        s = S+s0
        if theta is None:
            thj = J.const(th[0])+th[1]*S+th[2]*S*S+th[3]*S*S*S; th2 = 2*th[2]
        else: thj = theta(s); th2 = 0.0
        fs = [f[a]+s*nu[a] for a in range(3)]
        gs = [[dot([fs[a].d(i) for a in range(3)], [fs[a].d(j) for a in range(3)]) for j in R2] for i in R2]
        Jac = ((gs[0][0]*gs[1][1]-gs[0][1]*gs[1][0])/(g[0][0]*g[1][1]-g[0][1]*g[1][0])).sqrt(); psi = ka*thj/Jac
        for t in (1e-2, 1e-3, 1e-4):
            Z0 = J.const(0.0); G = [[(1-0.5*t*psi)*gs[i][j] for j in R2]+[Z0] for i in R2]+[[Z0, Z0, 1+0.5*t*psi]]
            R = scalar_curvature(G, [0, 1, 2]); msg = f" {name:20s} t={t:.0e}: R/t={R/t: .6f}  kappa theta''/J={ka.v()*th2/Jac.v(): .6f}"
            if s0 == 0.0:
                lapse = (1+0.5*t*psi).sqrt()
                Aw = [[(G[i][j].d(2)/(2*lapse)).v() for j in R2] for i in R2]
                msg += f" | A_wall-(A+t kappa gamma/2): {max(abs(Aw[i][j]-A[i][j].v()-0.5*t*ka.v()*g[i][j].v()) for i in R2 for j in R2):.0e}"
            print(msg)

if __name__ == "__main__":
    for k in range(2): partA(k)
    for k in range(2): partB(k)
