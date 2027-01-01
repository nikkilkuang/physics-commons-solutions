"""Independent local check of Lemma 2.3: curved graph (x,y,u(x,y)), random alpha, P with div P=(beta-alpha)H solved as a power
series, metric (2.3), 3D scalar curvature computed directly from g^c by jets, compared with (2.2) and with the limit (2.4)."""
import numpy as np
from jets import *
rng = np.random.default_rng(11)
X = J.var(0); Y = J.var(1); S = J.var(2)

def rpoly(scale, deg=5, c0=0.0):
    c = np.zeros(SH)
    for i in range(deg+1):
        for j in range(deg+1-i):
            c[i, j, 0] = scale*rng.normal()/(1+i+j)
    c[0, 0, 0] = c0; return J(c)

def dot(a, b): return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
def tr(gi, A): return sum((gi[i][j]*A[i][j] for i in range(2) for j in range(2)), J.const(0.0))
def norm2(gi, A):
    r = J.const(0.0)
    for i in range(2):
        for j in range(2):
            for k in range(2):
                for l in range(2): r = r + gi[i][k]*gi[j][l]*A[i][j]*A[k][l]
    return r
def surf(f):
    """metric, unit normal (upwards), second fundamental form A(X,Y)=<d nu X, df Y>"""
    e = [[f[a].d(i) for a in range(3)] for i in range(2)]
    n = [e[0][1]*e[1][2]-e[0][2]*e[1][1], e[0][2]*e[1][0]-e[0][0]*e[1][2], e[0][0]*e[1][1]-e[0][1]*e[1][0]]
    q = dot(n, n).sqrt().inv(); nu = [q*a for a in n]
    g = [[dot(e[i], e[j]) for j in range(2)] for i in range(2)]
    A = [[dot([nu[a].d(i) for a in range(3)], e[j]) for j in range(2)] for i in range(2)]
    return g, nu, A
def lieP(P, g):
    return [[P[0]*g[i][j].d(0)+P[1]*g[i][j].d(1)+sum((g[k][j]*P[k].d(i)+g[i][k]*P[k].d(j) for k in range(2)), J.const(0.0))
             for j in range(2)] for i in range(2)]
def lap(g, a):
    gi = matinv(g); sq = (g[0][0]*g[1][1]-g[0][1]*g[1][0]).sqrt(); r = J.const(0.0)
    for i in range(2):
        fl = sq*(gi[i][0]*a.d(0)+gi[i][1]*a.d(1)); r = r+fl.d(i)
    return r/sq

def setup(beta_on, seed_u=0.6):
    u = rpoly(seed_u); al = rpoly(0.5, c0=1.3); be = rpoly(0.8, c0=0.9) if beta_on else J.const(0.0)
    f = [X, Y, u]; g, nu, A = surf(f); H = tr(matinv(g), A)
    sq = (g[0][0]*g[1][1]-g[0][1]*g[1][0]).sqrt(); P2 = rpoly(0.7, c0=0.4); p0 = np.zeros(SH)
    for j in range(5): p0[0, j, 0] = 0.5*rng.normal()
    fl1 = (sq*(be-al)*H-(sq*P2).d(1)).integ(0)+J(p0); P = [fl1/sq, P2]
    return f, g, nu, A, H, al, be, P

def collar(data, t, s0):
    f, g, nu, A, H, al, be, P = data; sig = S+s0
    ft = [f[a]+t*(be*nu[a]) for a in range(3)]; gt, nut, At = surf(ft); gti = matinv(gt)
    fs = lambda sg: [f[a]+t*(sg*be*nu[a]) for a in range(3)]
    def ind(F): return [[dot([F[a].d(i) for a in range(3)], [F[a].d(j) for a in range(3)]) for j in range(2)] for i in range(2)]
    ghat = ind(fs(sig))
    # Ahat at sigma = 0,1 (sigma-derivative by jets in S around that value)
    def Ahat(s1):
        gg = ind(fs(S+s1)); L = lieP(P, gg); c = (2*t*al).inv()
        M = [[(gg[i][j].d(2)-t*L[i][j])*c for j in range(2)] for i in range(2)]
        # restrict to S=0
        def r0(q):
            c0 = np.zeros(SH); c0[:, :, 0] = q.c[:, :, 0]; return J(c0)
        return [[r0(M[i][j]) for j in range(2)] for i in range(2)]
    A1h, A0h = Ahat(1.0), Ahat(0.0)
    D = [[At[i][j]-A1h[i][j] for j in range(2)] for i in range(2)]; trD = tr(gti, D)
    T = [[2*al*(D[i][j]-0.5*trD*gt[i][j]) for j in range(2)] for i in range(2)]
    gi = matinv(g); b1 = t*al*trD; b0 = t*al*(H-tr(gi, A0h))+0.5*t*tr(gi, T)
    b = b0*sig*(1-sig)*(1-sig)+b1*sig*sig*(sig-1)
    gs = [[ghat[i][j]+t*(sig*sig-sig)*T[i][j]+b*ghat[i][j] for j in range(2)] for i in range(2)]
    return gs, T, gt, At
def g3(gs, al, P, t):
    Pl = [gs[i][0]*P[0]+gs[i][1]*P[1] for i in range(2)]
    G = [[None]*3 for _ in range(3)]
    G[2][2] = t*t*al*al+t*t*(P[0]*Pl[0]+P[1]*Pl[1])
    for i in range(2):
        G[i][2] = G[2][i] = t*Pl[i]
        for j in range(2): G[i][j] = gs[i][j]
    return G
def Asig(gs, al, P, t):
    L = lieP(P, gs); c = (2*t*al).inv()
    return [[(gs[i][j].d(2)-t*L[i][j])*c for j in range(2)] for i in range(2)]
def formula22(gs, al, P, t):
    gi = matinv(gs); As = Asig(gs, al, P, t); Hs = tr(gi, As)
    K2 = scalar_curvature(gs, [0, 1])
    return K2-(Hs*Hs).v()-norm2(gi, As).v()-(2/(t*al.v()))*(t*lap(gs, al).v()+Hs.d(2).v()-t*(P[0]*Hs.d(0)+P[1]*Hs.d(1)).v()), Hs.v()
def R0(data, T, s0):
    f, g, nu, A, H, al, be, P = data; gi = matinv(g); a = al.v()
    As = [[A[i][j]+(s0-1)*(T[i][j]/al) for j in range(2)] for i in range(2)]
    return -norm2(gi, A).v()-norm2(gi, As).v()+(2/a)*(-lap(g, al).v()+(P[0]*H.d(0)+P[1]*H.d(1)).v())+(6*s0**2-6*s0+1)*norm2(gi, T).v()/a**2

if __name__ == "__main__":
  for beta_on in (False, True):
      for trial in range(2):
          data = setup(beta_on); f, g, nu, A, H, al, be, P = data
          divP = ((g[0][0]*g[1][1]-g[0][1]**2 if False else (g[0][0]*g[1][1]-g[0][1]*g[1][0])).sqrt())
          dv = ((divP*P[0]).d(0)+(divP*P[1]).d(1))/divP
          print(f"\nbeta_on={beta_on} trial={trial}: div P-(beta-alpha)H at 0: {(dv-(be-al)*H).v():.1e};  H={H.v():.4f}  |A|^2={norm2(matinv(g),A).v():.4f}")
          for s0 in (0.0, 0.37, 1.0):
              for t in (1e-1, 1e-2, 1e-3):
                  gs, T, gt, At = collar(data, t, s0); Rd = scalar_curvature(g3(gs, al, P, t), [0, 1, 2]); R22, Hs = formula22(gs, al, P, t)
                  msg = f" s={s0:4.2f} t={t:.0e}: R direct={Rd: .6f} (2.2)={R22: .6f}"
                  if not beta_on: msg += f" (2.4)={R0(data,T,s0): .6f}"
                  if s0 == 0.0:
                      e = max(abs(gs[i][j].v()-g[i][j].v()) for i in range(2) for j in range(2)); msg += f" | s=0: |gam_0-gam|={e:.1e} H_0-H={Hs-H.v():.1e}"
                  if s0 == 1.0:
                      As = Asig(gs, al, P, t); e = max(abs(gs[i][j].v()-gt[i][j].v()) for i in range(2) for j in range(2)); e2 = max(abs(As[i][j].v()-At[i][j].v()) for i in range(2) for j in range(2))
                      msg += f" | s=1: |gam_1-gam^t|={e:.1e} |A_1-A^t|={e2:.1e}"
                  print(msg)
