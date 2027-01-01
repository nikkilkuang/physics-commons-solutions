"""(I5)/(I6) end to end on spherically symmetric data with STRICT DEC and the genuine blow-up solution of Jang's equation.
Areal radius r in [r0,oo), K = K_nn ds^2 + K_t r^2 dOmega^2, Misner-Sharp mass M(r):  r_s^2 = 1 - 2M/r + r^2 K_t^2,
Z := K_nn - K_t - r K_t':   16 pi mu = 4M'/r^2 + 4 K_t Z,   16 pi J_s = 4 (r_s/r) Z      (derived by hand, cross-checked below).
K_t = -b B(r) < 0 and M(r0) = r0/2 make r0 the outermost surface with theta_+ = H + tr K = 0; M' = r^2|Z|(r_s/r+|K_t|) + e(r), e > 0.
Outside a compact set K = 0 and the data are Schwarzschild of mass m = M(oo).  Jang: v_s + (2r_s/r)v = (1-v^2)K_nn + 2K_t, v(r0) = -1.
Checks: T2: 16 pi m = int |D^2u|^2/|Du| + R|Du| (all level sets of u = a(l)cos(theta) are discs, so HKK's inequality is an equality here);
        T3: 16 pi m >= 1/4 int |D^2u|^2/|Du| + int 16 pi(mu-|J|)|Du|;    T4: Schoen-Yau lower bound R >= rho_* + 2|q|^2 - 2 div q pointwise;
        T5: D = int_{F<5t}|DF|^2 <= 24000 pi t m and min area of a level of F in (0,5t) <= 2e12 m^2/t^2 (t = 1/80)."""
import numpy as np
from scipy.integrate import solve_ivp
ct, cw = np.polynomial.legendre.leggauss(48); st2 = 1 - ct ** 2
T = 1 / 80

def run(r0, X, b, z, e0amp, shape):
    def fields(x):
        y = x / X
        if y >= 1: return 0., 0., 0., 0., 0., 0.
        q = 1 - y * y; B = q ** 4; B1 = -8 * y * q ** 3 / X; B2 = (-8 * q ** 3 + 48 * y * y * q ** 2) / X ** 2
        S = z * y * y * q ** 4; e = e0amp * q ** 3 * (1 + shape * y * y)
        return -b * B, -b * B1, -b * B2, S, e, 0.
    def geom(x, qM):                               # qM = (M - r0/2)/x
        r = r0 + x; Kt, Kt1, Kt2, Z, e, _ = fields(x); one = x * (1 - 2 * qM) / r        # 1 - 2M/r
        rs = np.sqrt(one + r * r * Kt * Kt); Mr = r * r * abs(Z) * (rs / r + abs(Kt)) + e
        Knn = Z + Kt + r * Kt1; th_x = 2 * (1 - 2 * qM) / (r * r * (rs - r * Kt))          # theta_+/x
        M = r0 / 2 + x * qM; rs2r = 2 * M / r ** 2 - 2 * Mr / r + 2 * r * Kt ** 2 + 2 * r * r * Kt * Kt1
        mu = 4 * Mr / r ** 2 + 4 * Kt * Z; J = 4 * rs / r * Z
        # independent evaluation of the constraints from the metric (R_g, K):
        Rg = 2 * (1 - rs ** 2) / r ** 2 - 2 * rs2r / r
        mu2 = Rg + (Knn + 2 * Kt) ** 2 - Knn ** 2 - 2 * Kt ** 2; J2 = 2 * ((Knn - Kt) * 2 * rs / r - 2 * rs * Kt1)
        assert abs(mu - mu2) + abs(J - J2) < 1e-9 * (1 + abs(mu) + 1 / r ** 2), (mu, mu2, J, J2)
        return r, Kt, Knn, rs, Mr, th_x, rs2r, mu, J
    def local(x, qM, W):
        r, Kt, Knn, rs, Mr, th_x, rs2r, mu, J = geom(x, qM); w = x * x * W; v = w - 1
        wr_x = (th_x + x * W * (2 * Knn - 2 * rs / r) - x ** 3 * W * W * Knn) / rs                  # w_r / x
        om = x * np.sqrt(W * (2 - w)); rl = rs * om; rll = .5 * (rs2r * om ** 2 - 2 * v * x * wr_x * rs ** 2)
        return r, Kt, Knn, rs, Mr, mu, J, w, v, wr_x, om, rl, rll, -4 * rll / r + 2 * (1 - rl ** 2) / r ** 2
    st = dict(minrho=1e9, minR=1e9, D=0.0)
    def dens(r, rl, P, a):
        al = P * a; all_ = 2 * a / r ** 2 - 2 * rl / r * al; c = ct
        h2 = (all_ * c) ** 2 + 2 * (al / r - a * rl / r ** 2) ** 2 * st2 + 2 * ((rl / r * al - a / r ** 2) * c) ** 2
        g1 = np.sqrt((al * c) ** 2 + a * a * st2 / r ** 2); A = 2 * np.pi * r * r
        return A * np.sum(cw * h2 / g1), A * np.sum(cw * g1), al, all_
    def rhs(e, y):                                 # e = log x ; y = (qM, W, P, log a, I1, I2, I3)
        x = np.exp(e); qM, W, P, la = y[:4]; r, Kt, Knn, rs, Mr, mu, J, w, v, wr_x, om, rl, rll, Rb = local(x, qM, W)
        L = x / (rs * om); h, g1, _, _ = dens(r, rl, P, np.exp(la)); rho = mu - abs(J)
        return [Mr - qM, wr_x - 2 * W, L * (2 / r ** 2 - 2 * rl / r * P - P * P), L * P, L * h, L * Rb * g1, L * rho * g1]
    g0 = geom(0., 0.); q0 = g0[4]; g0 = geom(1e-30, q0); W0 = g0[5] / (2 * g0[3])
    y0 = [q0, W0, np.sqrt(2) / r0, 0, 0, 0, 0]; e0 = -45.0
    s1 = solve_ivp(rhs, (e0, np.log(X)), y0, method='DOP853', rtol=1e-10, atol=1e-14, max_step=.25, dense_output=True)
    s2 = solve_ivp(rhs, (np.log(X), np.log(1e7 * r0)), s1.y[:, -1], method='DOP853', rtol=1e-10, atol=1e-14, max_step=.25, dense_output=True)
    y = s2.y[:, -1]; xe = np.exp(s2.t[-1]); m = r0 / 2 + xe * y[0]; nor = np.exp(y[3]) / (r0 + xe - 1.5 * m)
    I1, I2, I3 = y[4:7] / nor; E = 16 * np.pi * m
    # pointwise: strict DEC, sign of R, Schoen-Yau inequality (div q by differencing), M < r/2
    es = np.linspace(-6, np.log(X) + 3, 1500); h = 1e-4; worst = 1e9; dec = 1e9; Rmin = 1e9; trapped = 1e9
    def qn(e):                                     # q(d_l) for the unit vector d_l of gbar:  q_i = (h_ij - K_ij) w^j
        s = s1 if e < np.log(X) else s2; x = np.exp(e); Y = s.sol(e); r, Kt, Knn, rs, Mr, mu, J, w, v, wr_x, om, rl, rll, Rb = local(x, Y[0], Y[1])
        # h_nn(g-unit) = f_ss/sqrt(1+f_s^2) = v_s/(1-v^2) ;  w = v d_s ;  q_s = (h_nn-K_nn) v ;  q(d_l) = om q_s
        return om * (rs * x * wr_x / om ** 2 - Knn) * v, r, rl, mu - abs(J), Rb, rs * om / x, Y[0]
    for e in es:
        q, r, rl, rho, Rb, dedl, qM = qn(e); dq = (qn(e + h)[0] - qn(e - h)[0]) / (2 * h) * dedl; div = dq + 2 * rl / r * q
        worst = min(worst, (Rb - (rho + 2 * q * q - 2 * div)) * r * r); trapped = min(trapped, 1 - 2 * qM)
        if e < np.log(X) - 1e-3: dec = min(dec, rho * r0 ** 2 / (1 - (np.exp(e) / X) ** 2) ** 3)
        Rmin = min(Rmin, Rb * r0 ** 2)
    # (I6): F(l) = (a'^2-1)^2 + 2(a^2/r^2-1)^2, F -> 0 at infinity
    ee = np.concatenate([np.linspace(-20, np.log(X), 6000), np.linspace(np.log(X), np.log(1e7 * r0), 6000)[1:]]); FF, LL, RR = [], [], []
    for e in ee:
        s = s1 if e <= np.log(X) else s2; Y = s.sol(e); r, *_, om, rl, rll, Rb = local(np.exp(e), Y[0], Y[1]); a = np.exp(Y[3]) / nor; al = Y[2] * a
        FF.append((al ** 2 - 1) ** 2 + 2 * (a * a / r ** 2 - 1) ** 2); LL.append(np.exp(e) / (np.sqrt(max(1e-300, 1 - 2 * (r0 / 2 + np.exp(e) * Y[0]) / r + r * r * fields(np.exp(e))[0] ** 2)) * om)); RR.append(r)
    FF, LL, RR = map(np.array, (FF, LL, RR)); Fe = np.gradient(FF, ee); ins = FF < 5 * T
    D = np.trapezoid(np.where(ins, 4 * np.pi * RR ** 2 * Fe ** 2 / LL, 0), ee); Amin = 4 * np.pi * RR[ins].min() ** 2
    ok = dec > 0 and trapped > 0 and abs(I1 + I2 - E) < 1e-5 * E and I1 / 4 + I3 < E and worst > -1e-5 and D < 24000 * np.pi * T * m and Amin < 2e12 * m * m / T ** 2
    print(f"r0={r0:3.1f} X={X:5.1f} b={b:5.2f} z={z:6.3f}: m={m:7.4f} (r0/2={r0/2:.2f}) min(1-2M_x)={trapped:.3f} DEC>0:{dec>0} min R r0^2={Rmin:7.3f} | 16pi m={E:9.4f} T2={I1+I2:9.4f} T3={I1/4+I3:9.4f} (I1={I1:8.3f} int rho|Du|={I3:8.3f}) | min SY slack r^2={worst:9.2e} | D/(24000 pi t m)={D/(24000*np.pi*T*m):.1e}, area t^2/(2e12 m^2)={Amin*T**2/(2e12*m*m):.1e} {'OK' if ok else 'FAIL'}")
    return ok

allok = True
for p in ((1, 2, .3, 0., .05, 0), (1, 6, .2, .05, .10, 0), (1, 6, .2, -.05, .10, 0), (1, 20, .5, .002, .30, 0), (1, 20, .05, -.004, .40, 0), (1, 40, .3, .0, .05, 40), (1, 3, 1.5, .1, .02, 0), (1, 100, .1, .0, .02, 100)):
    allok &= run(*p)
print("PASS" if allok else "FAIL")
