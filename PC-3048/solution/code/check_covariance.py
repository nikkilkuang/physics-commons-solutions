"""Second-order averaged response of the scalar version of the LJS process (arXiv:2512.13092, Sec. V).

   D F_u + R_u (1 - b U+) F_u - b U- R_u F_u = delta ,  R_u = (1 + M_u)^(-1),  M_u(t,t') = v F_u(t,t')^2
   U+ (absorption) and U- (emission) are diagonal in time.
Covariances compared (C(s1,s2) for <u+(s1) u-(s2)>):
   'causal': Theta(s1-s2)            -> literal covariance of the source paper; ++ and -- vanish
   'static': u+ = frozen Gaussian of unit variance, u- = 0 (tests the machinery; equals (1/2) d^2F/du^2)
Predictions in the plateau limit (x = L b f(1-f), L = 1/(1 - m'(1-f)^2), m = v f^2):
   f2/L = (1-f)^2 [ w (m''/2) x^2 + w m' x b + m b^2 ] - x^2/(1-f),   w = 2 (causal), w = 1 (static)
   (emission acts at the early end, absorption at the late end of a long-lived block, so <u+u-> contributes twice when the
   two noise vertices sit on parallel lines or bracket a block, and once when they sit in two blocks in series).
   Near criticality L -> infinity only the x^2 terms survive:  coefficient  w*lambda_v - 1,  lambda_v = (m''/2)(1-f)^3.
Operators are lower-triangular matrices on a uniform grid (backward Euler), Richardson-extrapolated in the step h.
"""
import numpy as np, sys, os
TH0 = float(os.environ.get("TH0", "0"))   # weight of the equal-time slice (measure zero in the continuum)
def toep(c):
    N = len(c); A = np.zeros((N, N))
    for i in range(N): A[np.arange(i, N), np.arange(N-i)] = c[i]
    return A
def setup(v, N, h, u=0.0, b=1.0):
    I = np.eye(N); D = (I - np.diag(np.ones(N-1), -1))/h
    F0 = np.exp(-np.arange(N)*h)
    for it in range(2000):
        R = np.linalg.inv(I + toep(v*F0**2)*h)
        new = np.linalg.solve(D + R*(1-b*u), I[:, 0]/h)
        err = np.max(abs(new-F0)); F0 = new
        if err < 1e-14: break
    return F0, R, np.linalg.inv(D + R*(1-b*u)), it
def solve_lin(src, P, R, F0m, v, h):
    """X = src + P R (2 v F0 X h) R F0 : TTI-breaking but causal; march in t-t' (Neumann series, factorially convergent)"""
    X = src.copy(); PR = P@R; RF = R@F0m
    for it in range(5000):
        Xn = src + PR@(2*v*F0m*X*h)@RF
        e = np.max(abs(Xn-X)); X = Xn
        if e < 1e-13*max(1, np.max(abs(X))): return X, it
    raise RuntimeError('no convergence')
def second(v, N, T, kind, b=1.0):
    h = T/N; F0, R, P, _ = setup(v, N, h, 0.0, b); F0m = toep(F0); I = np.eye(N)
    Xp = np.zeros((N, N, N)); Xm = np.zeros((N, N, N)); itm = 0
    for s in range(N):
        U = np.zeros((N, N)); U[s, s] = 1
        Xp[s], it = solve_lin(b*P@R@U@F0m, P, R, F0m, v, h); itm = max(itm, it)
        Xm[s], it = solve_lin(b*P@U@R@F0m, P, R, F0m, v, h)
    S = np.zeros((N, N)); FF = np.zeros((N, N))
    if kind == 'causal':
        cum = np.cumsum(Xm, axis=0)
        for s1 in range(N):
            A = Xp[s1]; B = cum[s1] - (1-TH0)*Xm[s1]
            Ra, Rb = -R@(2*v*F0m*A*h)@R, -R@(2*v*F0m*B*h)@R
            Up = np.zeros((N, N)); Up[s1, s1] = 1; d = np.zeros(N); d[:s1] = 1; d[s1] = TH0; Um = np.diag(d)
            FF += 2*A*B
            S += (R@(2*v*F0m*A*h)@R@(2*v*F0m*B*h)@R + R@(2*v*F0m*B*h)@R@(2*v*F0m*A*h)@R)@F0m
            S += Ra@B + Rb@A - b*Rb@Up@F0m - b*R@Up@B - b*Um@Ra@F0m - b*Um@R@A
    else:
        A = Xp.sum(0); M1 = 2*v*F0m*A*h; R1 = -R@M1@R
        FF = A*A; S = R@M1@R@M1@R@F0m + R1@A - b*R1@F0m - b*R@A
    S += -R@(v*FF*h)@R@F0m
    X, it = solve_lin(-P@S, P, R, F0m, v, h)
    return F0, X[:, 0], Xp[:, :, 0].sum(0), Xm[:, :, 0].sum(0), h, itm
def static(v, b=1.0):
    f = (1+np.sqrt(1-4/v))/2; m, m1, m2 = v*f*f, 2*v*f, 2*v
    L = 1/(1-m1*(1-f)**2); x = L*b*f*(1-f)
    base = (1-f)**2*(m1*x*b + m*b*b) - x*x/(1-f)
    return f, x, L*(base + (1-f)**2*(m2*x*x + m1*x*b)), L*(base + (1-f)**2*m2/2*x*x)
if __name__ == '__main__':
    v, N, T = float(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    f, x, lit, frz = static(v)
    # brute-force second derivative for a static field, same grid
    h = T/N; du = 1e-3
    a = [setup(v, N, h, u)[0] for u in (-du, 0, du)]; brute = 0.5*(a[0]-2*a[1]+a[2])/du**2
    r1 = second(v, N, T, 'static'); r2 = second(v, N, T, 'causal')
    print(f"v={v} N={N} T={T} h={h:.4f} | f pred {f:.5f} x pred {x:.5f} | predictions causal {lit:.5f} static {frz:.5f} | iterations {r2[5]}")
    for frac in (0.4, 0.6, 0.8, 0.98):
        i = int(frac*(N-1))
        print(f"  t={i*h:5.2f} F0={r2[0][i]:.5f} F1(+)={r2[2][i]:.5f} F1(-)={r2[3][i]:.5f} | F2 static: brute {brute[i]:.5f} pert {r1[1][i]:.5f} | F2 causal {r2[1][i]:.5f}")
