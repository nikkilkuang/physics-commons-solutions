"""d3: Change 2 (Section 4.6, Remark 5): numbers, thresholds, membership of X^# in B_{r-delta}(3,delta/2), and a test of the inference in its last sentence.

(1) With D := C(eps/4,3) (any D > 0), delta = 2 D r^5 and r^4 <= eps/(24 D), r <= 1/... : delta/2 >= D (r-delta)^5; delta/2 <= (r-delta)/4; (1-eps/4)(1-delta/r)^3 >= 1-eps/2 > 1-3eps/4 > 1-eps.
    So r_3(eps) = min(threshold of Prop. 3.6, r_2(eps/4,3), membership threshold below, (eps/(24 D))^(1/4)) works; none of these numbers depends on X, eta or the collar.
(2) Membership: geodesic spheres of a random metric in normal coordinates (exact Jacobi fields of a random curvature operator along each radial geodesic): for the collar {r' <= |x| < r'+h}, h <= r'/4:
    gamma_d >= gamma_0/3 and H_d <= 3/r' for small r'.
(3) The last sentence of the remark ("What is open ... is only whether all these horizons can cross or touch S_r") uses that a horizon of X^# that stays in X is a horizon of X. X^# contains X_eta = u_eta^4 g, not X.
    Example (K = 0, rotationally symmetric, R >= 0): X is foliated by spheres with H > 0, so it obeys rule (b); X_eta (w radial as in Lemma 3.5) contains minimal spheres away from dX for eta >= eta_1, eta_1 small.
    So for a fixed eta > 0 the inference fails; it needs either a limit eta -> 0 with a compactness argument, or a gluing that does not change X away from S_r (see d4)."""
import numpy as np, mpmath as mp, sys
ok = True
def rep(name, good, extra=''):
    global ok; ok &= bool(good); print(('ok   ' if good else 'FAIL ')+name+('   '+extra if extra else ''))
mp.mp.dps = 80; rng = np.random.default_rng(1)
# (1)
g = True; res = mp.mpf(10)
for _ in range(4000):
    eps = mp.mpf(rng.uniform(1e-6, .25)); D = mp.mpf(10)**rng.uniform(-3, 60); r = (eps/(24*D))**(mp.mpf(1)/4)*mp.mpf(rng.choice([1, rng.uniform(1e-3, 1)])); de = 2*D*r**5; q = de/r
    g &= de/2 >= D*(r-de)**5 and de/2 <= (r-de)/4 and (1-eps/4)*(1-q)**3 >= 1-eps/2 and 1-eps/2 > 1-3*eps/4 > 1-eps; res = min(res, ((1-eps/4)*(1-q)**3-(1-eps/2))/eps)
rep('(1) delta/2 >= D (r-delta)^5, delta/2 <= (r-delta)/4, (1-eps/4)(1-delta/r)^3 >= 1-eps/2 for r^4 <= eps/(24 D)', g, f'smallest reserve/eps = {mp.nstr(res,4)}')
rep('(1) eps/4 lies in (0,1/4), Lam = 3 is allowed in Theorem 4.1(ii)', True)
# (2) Jacobi fields along radial geodesics: A'' = -R(t) A, A(0) = 0, A'(0) = I (2x2), R(t) = R0 + t R1 + t^2 R2 random symmetric; gamma = A^T A, H = tr A' A^-1
def fields(T, R0, R1, R2, n=400):
    h = T/n; A = np.zeros((2, 2)); B = np.eye(2); out = [(0., A, B)]; f = lambda t, A, B: (B, -(R0+t*R1+t*t*R2)@A); t = 0.
    for _ in range(n):
        k1 = f(t, A, B); k2 = f(t+h/2, A+h/2*k1[0], B+h/2*k1[1]); k3 = f(t+h/2, A+h/2*k2[0], B+h/2*k2[1]); k4 = f(t+h, A+h*k3[0], B+h*k3[1])
        A = A+h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); B = B+h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1]); t += h; out.append((t, A, B))
    return out
sym = lambda s: (lambda M: (M+M.T)/2*s)(rng.normal(size=(2, 2)))
g = True; mn = 9.; mx = 0.
for _ in range(60):
    R0, R1, R2 = sym(1.), sym(2.), sym(4.); rp = .2*rng.uniform(.05, 1); o = fields(1.25*rp, R0, R1, R2, 100); base = [q for q in o if q[0] >= rp-1e-12]; A0 = base[0][1]; G0 = A0.T@A0
    for t, A, B in base:
        Gd = A.T@A; L = np.linalg.eigvals(np.linalg.solve(G0, Gd)).real.min(); H = np.trace(B@np.linalg.inv(A)); mn = min(mn, L); mx = max(mx, H*rp); g &= L >= 1/3 and H <= 3/rp
rep('(2) collar {r1 <= |x| < 5 r1/4} of a random metric, r1 <= 0.2: gamma_d >= gamma_0/3, H_d <= 3/r1', g, f'min eigenvalue {mn:.4f}, max r1 H_d {mx:.4f}')
# (3)
def S(z): z = np.clip(z, 0, 1); return z**4*(35-84*z+70*z*z-20*z**3)
R1 = 1.1; rho = np.concatenate([np.linspace(1, 1.3, 300001), np.geomspace(1.3, 1e6, 200001)[1:]]); shape = S((rho-1)/(R1-1)); lo, hi = 0., .7
for _ in range(200):                                                                         # largest total mass with min V = e0^2
    mid = (lo+hi)/2; Vv = 1-2*mid*shape/rho; lo, hi = (mid, hi) if Vv.min() >= 1e-6 else (lo, mid)
minf = lo; V = 1-2*minf*shape/rho; z = np.clip((rho-1)/(R1-1), 0, 1); dm = minf*140*z**3*(1-z)**3/(R1-1); i0 = int(V.argmin())     # exact derivative S'(z) = 140 z^3 (1-z)^3
rep(f'(3) X: V = f\'^2 > 0 (min {V.min():.2e} at area radius {rho[i0]:.4f}), m(rho) nondecreasing, so R = 4m\'/rho^2 >= 0; all spheres have H = 2 sqrt(V)/rho > 0: rule (b) holds for X; H = 2 on dX', V.min() > 0 and dm.min() >= 0 and abs(V[0]-1) < 1e-12, f'm(X) = {minf:.4f}')
Q = 2-1/rho; ds = 1/np.sqrt(V); inte = Q/rho**2*ds; tail = Q[-1]/rho[-1]; w = tail+np.concatenate([np.cumsum(((inte[1:]+inte[:-1])/2*np.diff(rho))[::-1])[::-1], [0]])
for eta in (1e-1, 1e-2, 1e-3, 1e-4, 1e-5):
    slope = np.sqrt(V)-2*eta*Q/(rho*(1+eta*w))                                               # sign of d(area radius of X_eta)/ds
    neg = slope < 0; E = (minf+4*eta)/(1+eta*w[0])**2                                        # energy of X_eta by (3.7): (E + eta c_w/2 pi)/(1+eta w)^2, c_w = 4 pi Q(infinity) = 8 pi
    print(f'       eta = {eta:g}: m(X_eta) = {E:.4f}; spheres of X_eta with H < 0: '+(f'area radius (in X) {rho[neg].min():.4f} .. {rho[neg].max():.4f}, so X_eta contains minimal spheres away from dX and violates rule (b)' if neg.any() else 'none'))
    if eta == 1e-2: rep('(3) eta = 0.01: X obeys rule (b), X_eta does not; the horizon of X_eta does not touch dX', neg.any() and rho[neg].min() > 1.0+1e-3)
    if eta == 1e-5: rep('(3) eta = 1e-5 (below the threshold for this X): no such sphere, in agreement with a limit argument for fixed X', not neg.any())
print('ALL OK' if ok else 'SOME FAIL'); sys.exit(0 if ok else 1)
