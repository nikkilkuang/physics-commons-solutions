# Pointwise check of I.(4.2), I.(4.3) and of d((alpha - u kappa)^drho), with exact 2-jets at a point (numpy, no finite differences).
# The metric, u, X_a, X_b, rho are random; nothing static is assumed.  A 1-jet is (value, gradient).
import numpy as np
rng = np.random.default_rng(11)
class J:
    __slots__ = ('v', 'd')
    def __init__(s, v, d=None): s.v = float(v); s.d = np.zeros(3) if d is None else np.asarray(d, float)
    def __add__(s, o): o = o if isinstance(o, J) else J(o); return J(s.v + o.v, s.d + o.d)
    __radd__ = __add__
    def __neg__(s): return J(-s.v, -s.d)
    def __sub__(s, o): return s + (-(o if isinstance(o, J) else J(o)))
    def __rsub__(s, o): return (-s) + o
    def __mul__(s, o): o = o if isinstance(o, J) else J(o); return J(s.v * o.v, s.v * o.d + o.v * s.d)
    __rmul__ = __mul__
def eps(i, j, k): return (i - j) * (j - k) * (k - i) / 2
I3 = range(3)
maxerr = 0; maxlin = 0
for trial in range(200):
    a = rng.normal(size=(3, 3)); g0 = a @ a.T + np.eye(3)
    dg = rng.normal(size=(3, 3, 3)); dg = (dg + dg.transpose(0, 2, 1)) / 2            # dg[k,i,j] = d_k g_ij
    ddg = rng.normal(size=(3, 3, 3, 3)); ddg = (ddg + ddg.transpose(0, 1, 3, 2)) / 2; ddg = (ddg + ddg.transpose(1, 0, 2, 3)) / 2
    f2 = lambda: (rng.normal(), rng.normal(size=3), (lambda h: h + h.T)(rng.normal(size=(3, 3))))
    u2, r2 = f2(), f2(); A2 = [f2() for _ in I3]; B2 = [f2() for _ in I3]
    val = lambda f: J(f[0], f[1]); der = lambda f, i: J(f[1][i], f[2][i])
    G = [[J(g0[i, j], dg[:, i, j]) for j in I3] for i in I3]
    dG = [[[J(dg[k, i, j], ddg[k, :, i, j]) for j in I3] for i in I3] for k in I3]     # dG[k][i][j]
    gi0 = np.linalg.inv(g0); dgi = np.array([-gi0 @ dg[k] @ gi0 for k in I3])
    Gi = [[J(gi0[i, j], dgi[:, i, j]) for j in I3] for i in I3]
    sq0 = np.sqrt(np.linalg.det(g0)); SQ = J(sq0, [0.5 * sq0 * np.trace(gi0 @ dg[k]) for k in I3])
    Gam = [[[sum((Gi[k][l] * (dG[i][l][j] + dG[j][l][i] - dG[l][i][j]) for l in I3), J(0)) * 0.5 for j in I3] for i in I3] for k in I3]
    u, rho = val(u2), val(r2); Xa = [val(f) for f in A2]; Xb = [val(f) for f in B2]
    nab = lambda X2, X: [[der(X2[k], i) + sum((Gam[k][i][l] * X[l] for l in I3), J(0)) for i in I3] for k in I3]
    nA, nB = nab(A2, Xa), nab(B2, Xb)
    ip = lambda V, W: sum((G[i][j] * V[i] * W[j] for i in I3 for j in I3), J(0))
    col = lambda M, i: [M[k][i] for k in I3]
    kap = [0.5 * (ip(col(nA, i), Xb) - ip(col(nB, i), Xa)) for i in I3]
    def cross(V, W):
        low = [SQ * sum((eps(k, i, j) * V[i] * W[j] for i in I3 for j in I3), J(0)) for k in I3]
        return [sum((Gi[l][k] * low[k] for k in I3), J(0)) for l in I3]
    du = [der(u2, i) for i in I3]; dr = [der(r2, i) for i in I3]
    up = lambda w: [sum((Gi[i][j] * w[j] for j in I3), J(0)) for i in I3]
    dn = lambda V: [sum((G[i][j] * V[j] for j in I3), J(0)) for i in I3]
    Z = cross(Xa, Xb); gu, gr = up(du), up(dr); al = dn(cross(gu, Z))
    be = [al[i] - u * kap[i] for i in I3]
    w = lambda i, j: be[i] * dr[j] - be[j] * dr[i]
    lhs = (w(1, 2).d[0] + w(2, 0).d[1] + w(0, 1).d[2]) / sq0                         # d(omega)/dvol
    # right side from curvature
    Rm = np.zeros((3, 3, 3, 3))                                                       # R(d_i,d_j)d_k = Rm[l,k,i,j] d_l
    Gv = np.array([[[Gam[k][i][j].v for j in I3] for i in I3] for k in I3])
    for l in I3:
        for k in I3:
            for i in I3:
                for j in I3:
                    Rm[l, k, i, j] = Gam[l][j][k].d[i] - Gam[l][i][k].d[j] + Gv[l, i] @ Gv[:, j, k] - Gv[l, j] @ Gv[:, i, k]
    Ric = np.einsum('ikij->kj', Rm); Rs = np.sum(gi0 * Ric)
    V = lambda X: np.array([c.v for c in X]); M = lambda N: np.array([[c.v for c in row] for row in N])
    z, r_, g_u = V(Z), V(gr), V(gu); U = u.v
    hess = u2[2] - np.einsum('kij,k->ij', Gv, u2[1]); lap = np.sum(gi0 * hess)
    lin = z @ hess @ r_ - lap * (z @ g0 @ r_) - U * (z @ Ric @ r_ - Rs / 2 * (z @ g0 @ r_))
    # nabla Z by the product rule from nA, nB (1-jet of Z is available, so use it directly)
    nZ = np.array([[Z[k].d[i] + Gv[k, i] @ z for i in I3] for k in I3])
    r1 = np.trace(nZ) * (g_u @ g0 @ r_) - (nZ @ g_u) @ g0 @ r_
    a_, b_ = M(nA), M(nB)
    q = (a_.T @ g0 @ b_).T - (a_.T @ g0 @ b_)                                         # q[i,j] = <n_j Xa,n_i Xb> - <n_i Xa,n_j Xb>
    wd = lambda f, m: (f[0] * m[1, 2] + f[1] * m[2, 0] + f[2] * m[0, 1]) / sq0
    k0 = V(kap); dr0 = V(dr); du0 = V(du)
    rhs = lin + r1 - U * wd(dr0, q) - wd(du0, np.outer(k0, dr0) - np.outer(dr0, k0))
    # curvature identity <R(Y,Y')A,A'> = (Ric - R/2 g)(YxY', AxA')
    ve = lambda p, s: gi0 @ (sq0 * np.cross(p, s))
    Y, Y1, P, P1 = rng.normal(size=(4, 3))
    c1 = np.einsum('lkij,i,j,k,lm,m->', Rm, Y, Y1, P, g0, P1); c2 = ve(Y, Y1) @ (Ric - Rs / 2 * g0) @ ve(P, P1)
    maxerr = max(maxerr, abs(lhs - rhs) / (1 + abs(lhs)), abs(c1 - c2) / (1 + abs(c1))); maxlin = max(maxlin, abs(lin))
print('max relative error', maxerr, '   (largest linear part', maxlin, ')')
