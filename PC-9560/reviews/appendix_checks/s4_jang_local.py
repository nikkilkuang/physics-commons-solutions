"""(I5), local identities at a point for random jets; own truncated power series (tps.py), independent of the author's code:
 a) sub/supersolution formula of Step 3 for u = c - kappa d in a generic metric dd^2 + gamma_d (H_out for -grad d)
 b) Schoen-Yau identity of Step 6: g, f arbitrary, K' := h + T - (1/3) tr_gbar(T) gbar, so Jang's equation holds as an identity of jets
 c) barrier of Step 2: H(b_Lambda) by definition of the divergence, for Lambda >= R_3 = 20 m_3 (also without the +10)"""
import random, math
from fractions import Fraction as Fr
from tps import T, S, MON, N, inv3, chris, scal, R3
random.seed(5)
def poly(deg, c0=0): return T({m: Fr(random.randint(-6, 6), random.randint(3, 9)) if sum(m) else Fr(c0) for m in MON if sum(m) <= deg})
def symm(deg, diag, off=Fr(1, 7)):
    P = {(i, j): poly(deg, diag if i == j else off) for i in R3 for j in range(i, 3)}
    return [[P[(min(i, j), max(i, j))] for j in R3] for i in R3]
def jang_ops(g, K, f):
    gi, G = chris(g); df = [f.d(i) for i in R3]; up = [S(gi[i][j] * df[j] for j in R3) for i in R3]
    W2 = S(up[i] * df[i] for i in R3) + 1; Wi = W2.pow(-0.5)
    H = [[df[i].d(j) - S(G[c][i][j] * df[c] for c in R3) for j in R3] for i in R3]
    P = [[gi[i][j] - up[i] * up[j] * W2.inv() for j in R3] for i in R3]
    return S(P[i][j] * H[i][j] for i in R3 for j in R3) * Wi, S(P[i][j] * K[i][j] for i in R3 for j in R3), H, up, Wi, gi, G
# a)
err = 0
for trial in range(3):
    g = symm(3, 2); K = symm(2, 1)
    for i in range(2): g[i][2] = g[2][i] = T()
    g[2][2] = T.const(Fr(1))
    gi, G = chris(g)
    Hout = -S(gi[i][j] * g[i][j].d(2) for i in range(2) for j in range(2)) * Fr(1, 2)
    trS = S(gi[i][j] * K[i][j] for i in range(2) for j in range(2))
    for kap in (Fr(2, 3), Fr(5), Fr(400)):
        u = T({(0, 0, 0): Fr(2), (0, 0, 1): -kap}); a, b, *_ = jang_ops(g, K, u); k = float(kap)
        err = max(err, abs(float((a - b).v()) - (k / math.sqrt(1 + k * k) * float(Hout.v()) - float(trS.v()) - float(K[2][2].v()) / (1 + k * k))))
print(f"a) H(u)-tr(K')(u) for u = c - kappa d: max deviation from the formula {err:.1e}")
# b)
for trial in range(3):
    g = symm(3, 2); f = poly(4); TT = symm(2, 0)
    _, _, H, up, Wi, gi, G = jang_ops(g, TT, f)
    gb = [[g[i][j] + f.d(i) * f.d(j) for j in R3] for i in R3]; gbi = inv3(gb)
    tr = S(gbi[i][j] * TT[i][j] for i in R3 for j in R3)
    h = [[H[i][j] * Wi for j in R3] for i in R3]; K = [[h[i][j] + TT[i][j] - gb[i][j] * tr * Fr(1, 3) for j in R3] for i in R3]
    w = [up[i] * Wi for i in R3]
    a, b, *_ = jang_ops(g, K, f); res = a - b                      # must vanish as a jet (value and first derivatives are used)
    r0 = max(abs(float(res.c.get(m, 0))) for m in [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)])
    A = [[h[i][j] - K[i][j] for j in R3] for i in R3]; q = [S(A[i][j] * w[j] for j in R3) for i in R3]
    trK = S(gi[i][j] * K[i][j] for i in R3 for j in R3)
    nK = lambda c, a, b: K[a][b].d(c) - S(G[e][c][a] * K[e][b] + G[e][c][b] * K[a][e] for e in R3)
    J = [S(gi[c][a] * nK(c, a, b) for a in R3 for c in R3) - trK.d(b) for b in R3]
    v = lambda t: float(t.v()); giv = [[v(gi[i][j]) for j in R3] for i in R3]; gbv = [[v(gbi[i][j]) for j in R3] for i in R3]
    K2 = sum(giv[a][c] * giv[b][d] * v(K[a][b]) * v(K[c][d]) for a in R3 for b in R3 for c in R3 for d in R3)
    A2 = sum(gbv[a][c] * gbv[b][d] * v(A[a][b]) * v(A[c][d]) for a in R3 for b in R3 for c in R3 for d in R3)
    q2 = sum(gbv[a][b] * v(q[a]) * v(q[b]) for a in R3 for b in R3)
    Rg, _, _ = scal(g); Rb, _, Gb = scal(gb)
    div = sum(gbv[a][b] * (v(q[b].d(a)) - sum(v(Gb[e][a][b]) * v(q[e]) for e in R3)) for a in R3 for b in R3)
    mu = v(Rg) + v(trK) ** 2 - K2; Jw = sum(v(J[i]) * v(w[i]) for i in R3)
    rhs = mu - 2 * Jw + A2 + 2 * q2 - 2 * div
    print(f"b) Jang residual {r0:.1e};  R_gbar = {v(Rb):.10g}, rhs = {rhs:.10g}, diff = {v(Rb)-rhs:.1e};  2J(w) = {2*Jw:.3g}, 2 div q = {2*div:.3g} (both signs matter)")
# c)
def H_b(rho, Lam, m, soft=1.0):
    ps = lambda r: 1 + m / (2 * math.sqrt(r * r + soft))
    fl = lambda r: -ps(r) ** 2 * r * r / math.sqrt((r / Lam) ** 3 - 1 + ps(r) ** -4)
    h = 1e-4 * (rho - Lam) if rho < 1.5 * Lam else 1e-4 * rho
    d = (8 * (fl(rho + h) - fl(rho - h)) - (fl(rho + 2 * h) - fl(rho - 2 * h))) / (12 * h)
    return d / (ps(rho) ** 6 * rho ** 2), rho * d / fl(rho)
low = 1e9; mx = -1e9
for m in (0.01, 1, 100, 1e4):
    for R_ in (20 * m, 20 * m + 10):
        for lf in (1, 2, 10):
            for tt in (1.001, 1.05, 1.3, 2, 5, 50):
                H, r_ = H_b(R_ * lf * tt, R_ * lf, m); low = min(low, r_); mx = max(mx, H)
print(f"c) max H(b_Lambda) = {mx:.2e} (< 0);  min rho Q'/Q = {low:.4f} (>= 0.15)")
