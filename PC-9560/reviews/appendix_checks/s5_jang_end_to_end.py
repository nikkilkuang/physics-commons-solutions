"""(I5), Steps 5-6 end to end on spherically symmetric data with an exact blow-up solution of Jang's equation.
g = phi^4 delta, phi = 1 + m/(2 sqrt(rho^2+1)), rho >= rho0.  Prescribe v = f_s/sqrt(1+f_s^2) with v = -1 (double zero of 1+v) at rho0
(f -> +infinity, cylindrical end), v = 0 for rho >= rho1, K_nn arbitrary, and read off K_t from Jang's equation
    v_s + (2 r_s/r) v = (1-v^2) K_nn + 2 K_t .
u = a(l) cos(theta) harmonic for gbar = dl^2 + r^2 dOmega, dl = ds/sqrt(1-v^2); a -> 0 on the cylinder, a ~ rho at infinity.
Tests   (T1) theta_+ = H_in + tr K = 0 at the blow-up surface (f -> +inf)      (sign convention of d_+)
        (T2) 16 pi m >= int |D^2u|^2/|Du| + R_gbar |Du|                         (HKK Theorem 1.2, k = 0, R of either sign)
        (T3) 16 pi m >= 1/4 int |D^2u|^2/|Du| + int 16 pi (mu'-|J'|) |Du|       (the inequality of (I5))"""
import numpy as np
from scipy.integrate import solve_ivp
ct, cw = np.polynomial.legendre.leggauss(64); st2 = 1 - ct ** 2

def run(m, rho0, X, p, kn, verbose=True):
    phi = lambda R: 1 + m / (2 * np.sqrt(R * R + 1)); phi1 = lambda R: -m * R / (2 * (R * R + 1) ** 1.5)
    phi2 = lambda R: -m / 2 * ((R * R + 1) ** -1.5 - 3 * R * R * (R * R + 1) ** -2.5)
    # geometry of g as function of rho:  r = phi^2 rho, d/ds = phi^-2 d/drho
    def geo(R):
        f, f1, f2 = phi(R), phi1(R), phi2(R)
        r = f * f * R; r_R = 2 * f * f1 * R + f * f; r_RR = 2 * (f1 * f1 + f * f2) * R + 4 * f * f1
        r_s = r_R / f ** 2; r_ss = (r_RR / f ** 2 - 2 * f1 * r_R / f ** 3) / f ** 2
        return r, r_s, r_ss
    # v as function of x = s - s0
    def vv(x):
        y = x / X
        if y >= 1: return 0., 0., 0., 2. * 0 + 1.
        q = 1 - y * y; v = -q ** p; v1 = 2 * p * y * q ** (p - 1) / X
        v2 = (2 * p * q ** (p - 1) - 4 * p * (p - 1) * y * y * q ** (p - 2)) / X ** 2
        one = -np.expm1(p * np.log1p(-y * y))                  # 1 + v, accurate for small y
        return v, v1, v2, one
    def data(R, x):
        r, rs, rss = geo(R); v, v1, v2, onep = vv(x); w2 = onep * (1 - v)         # 1 - v^2
        k, k1 = kn(x, X); H = 2 * rs / r; Hs = 2 * (rss / r - rs * rs / r ** 2)
        Kt = 0.5 * (v1 + H * v - w2 * k); Kt1 = 0.5 * (v2 + Hs * v + H * v1 + 2 * v * v1 * k - w2 * k1)
        Rg = -4 * rss / r + 2 * (1 - rs ** 2) / r ** 2
        mu = Rg + (k + 2 * Kt) ** 2 - k * k - 2 * Kt * Kt; J = (k - Kt) * H - 2 * Kt1
        rl = np.sqrt(w2) * rs; rll = w2 * rss - v * v1 * rs                      # d/dl = sqrt(1-v^2) d/ds
        Rb = -4 * rll / r + 2 * (1 - rl ** 2) / r ** 2
        return dict(r=r, rl=rl, Rb=Rb, rho=mu - 2 * abs(J), mu=mu, J=J, w=np.sqrt(w2), H=H, Kt=Kt)
    # state: rho, x, P = a_l/a, log a, integrals I1 (|D2u|^2/|Du|), I2 (R|Du|), I3 (rho_*|Du|), Vol-type control
    def dens(d, P, a):
        al = P * a; rr, rl = d['r'], d['rl']; all_ = 2 * a / rr ** 2 - 2 * rl / rr * al
        c = ct; ull = all_ * c; ult = (al / rr - a * rl / rr ** 2); utt = (rl / rr * al - a / rr ** 2) * c
        h2 = ull ** 2 + 2 * ult ** 2 * st2 + 2 * utt ** 2; g1 = np.sqrt(al ** 2 * c * c + a * a * st2 / rr ** 2)
        A = 2 * np.pi * rr ** 2
        return A * np.sum(cw * h2 / g1), A * np.sum(cw * g1)
    def rhs_in(e, y):                     # e = log x
        R, P, la, *_ = y; x = np.exp(e); d = data(R, x); a = np.exp(la); L = x / d['w']      # dl/de
        h, g1 = dens(d, P, a)
        return [x / phi(R) ** 2, L * (2 / d['r'] ** 2 - 2 * d['rl'] / d['r'] * P - P * P), L * P, L * h, L * d['Rb'] * g1, L * d['rho'] * g1, -L * vv(x)[0] * (1 if True else 0)]
    e0 = -17.0; r0 = geo(rho0)[0]
    y0 = [rho0 + np.exp(e0) / phi(rho0) ** 2, np.sqrt(2) / r0, 0., 0., 0., 0., 0.]
    s1 = solve_ivp(rhs_in, (e0, np.log(X)), y0, rtol=1e-10, atol=1e-13, method='DOP853', max_step=0.2)
    y = s1.y[:, -1]
    def rhs_out(t, y):                    # t = log(rho), v = 0
        R = np.exp(t); d = data(R, 10 * X + 1); P, la = y[1], y[2]; L = R * phi(R) ** 2; h, g1 = dens(d, P, np.exp(la))
        return [R, L * (2 / d['r'] ** 2 - 2 * d['rl'] / d['r'] * P - P * P), L * P, L * h, L * d['Rb'] * g1, L * d['rho'] * g1, 0]
    s2 = solve_ivp(rhs_out, (np.log(y[0]), np.log(1e6)), y, rtol=1e-10, atol=1e-13, method='DOP853', max_step=0.5)
    y = s2.y[:, -1]; nor = np.exp(y[2]) / (1e6 - m / 2)
    I1, I2, I3 = y[3] / nor, y[4] / nor, y[5] / nor; d0 = data(rho0, 0.0)
    # sign statistics
    xs = np.linspace(1e-3 * X, X, 400); Rs = np.interp(xs, np.exp(s1.t), s1.y[0]); ds = [data(R, x) for R, x in zip(Rs, xs)]
    mr = min(d['rho'] for d in ds); mR = min(d['Rb'] for d in ds)
    E = 16 * np.pi * m
    print(f"m={m:5.2f} rho0={rho0:4.1f} X={X:4.1f}: theta_+ at blow-up = {d0['H']+2*d0['Kt']:.1e}; min rho_*={mr:8.3f}, min R_gbar={mR:8.3f};  16 pi m = {E:8.4f} | T2: {I1+I2:9.4f} | T3: {I1/4+I3:9.4f}   (I1={I1:.3f}, int R={I2:.3f}, int rho_*={I3:.3f})  {'OK' if E >= I1+I2-1e-6*E and E >= I1/4+I3 else 'VIOLATED'}")
    return E, I1, I2, I3
zero = lambda x, X: (0., 0.)
def bump(A):
    def k(x, X):
        y = x / X
        if y >= 1: return 0., 0.
        return A * y * (1 - y * y) ** 4, A * ((1 - y * y) ** 4 - 8 * y * y * (1 - y * y) ** 3) / X
    return k
print("16 pi m must dominate T2 and T3")
for m, r0, X, p, k in ((1, 2, 3, 4, zero), (1, 2, 8, 4, bump(.5)), (2, 1.5, 6, 5, bump(-.4)), (3, 6, 10, 4, bump(.2)), (5, 2.5, 20, 4, bump(-.1)), (.3, .3, 1.5, 4, zero), (10, 5, 60, 4, bump(.02))):
    run(m, r0, X, p, k)
