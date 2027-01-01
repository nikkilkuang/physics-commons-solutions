"""OPTIONAL remark (not needed for the correctness of the text).
From F_eta(Omega) = -G(eta) and (4.5):  |W| <= 2(eta s - G) + delta_sigma   (sharper than (4.8) |W| <= 2 eta s + delta_sigma).
With P = eta G' - G, p = P/eta <= s, y = sqrt(G'), tau = log eta, (3f) gives a.e.
     1/ydot <= (2.02/eps_1^2) (3 eps_1/eta + (theta/A_0) p/y),      dp = -p dtau + d(y^2)  (as measures, y nondecreasing)
=> int p/y dtau <= 2 y_*,  and by Cauchy-Schwarz  T^2 = (int dtau)^2 <= y_* (2.02/eps_1^2)(3 eps_1/eta_0 + 2 theta y_*/A_0) = K theta^2.
So contact is excluded as soon as log(eta_1/eta_0) > sqrt(K) theta: an exponent LINEAR in theta.
Checked here: (1) the constant K; (2) random monotone (y,p) (with jumps): int p/y <= 2 y_end - y_0; (3) the extremal ODE system."""
import numpy as np
from math import sqrt, log, exp
K = 2.02 * sqrt(1.003) * 16 * (3 / 4 / 0.7 + 2 * sqrt(1.003)); print('K =', K, ' sqrt(K) =', sqrt(K))
# log(eta_1/eta_0) = log(theta)/2 - log(560) + log(1/A_0)/2 > sqrt(K) theta   <=  A_0 <= a exp(-20 theta) with
print('sufficient: A_0 <=', exp(-2 * log(560)), '* exp(-', 2 * sqrt(K), 'theta )')
rng = np.random.default_rng(3); ok = True; best = 0
for _ in range(3000):                                  # (2) random nondecreasing y on a tau grid, jumps allowed
    n = 400; T = 10 ** rng.uniform(0, 2); dt = T / n
    dy = rng.random(n) ** rng.integers(1, 12) * (rng.random(n) < rng.uniform(.01, 1)); y = rng.random() * .5 + np.concatenate([[1e-3], 1e-3 + np.cumsum(dy)]); y /= y[-1]
    p = np.empty(n + 1); p[0] = y[0] ** 2 * rng.random(); I = 0
    for i in range(n):                                 # exact on each step: y constant on the open interval, jump at its right end
        I += p[i] * (1 - exp(-dt)) / y[i]; p[i + 1] = p[i] * exp(-dt) + y[i + 1] ** 2 - y[i] ** 2
    ok &= I <= 2 * y[-1] - y[0] + 1e-12; best = max(best, I / (2 * y[-1] - y[0]))
print('int p/y <= 2 y_end - y_0 :', 'ok' if ok else 'FAIL', ' largest quotient', round(best, 4))
print('(3) extremal system: length T of the log-interval at which y reaches y_*')
for th in (1.0, 2.0, 5.0, 20.0, 100.0):
    e1 = 1 / (4 * sqrt(th)); a0 = .7 / th ** 1.5           # eta/sqrt(A_0) at tau=0;  Y=y/sqrt(A_0), q=p/A_0
    Y, q, t = 1e-6, 1e-12, 0.0; h = 2e-3
    def f(t, Y, q):
        e = a0 * exp(min(t, 600)); d = e1 ** 2 * Y / (2.02 * (3 * e1 * Y / e + th * q)); return d, 2 * Y * d - q
    while Y < sqrt(1.003) and t < 3000:
        k1 = f(t, Y, q); k2 = f(t + h/2, Y + h/2*k1[0], q + h/2*k1[1]); k3 = f(t + h/2, Y + h/2*k2[0], q + h/2*k2[1]); k4 = f(t + h, Y + h*k3[0], q + h*k3[1])
        Y += h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); q += h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1]); t += h
    print(f'   theta={th:6.1f}: T={t:9.2f}, T/theta={t/th:.3f}  (bound {sqrt(K):.2f})'); assert t <= sqrt(K) * th
# (4) would (h4'): kappa_*^2 A_0 <= theta, A_0 <= 3e-6 exp(-20 theta) be enough for all A_0-dependent constants of Steps 3 and 4?
from mpmath import mp, mpf, exp as mexp, log as mlog, sqrt as msq, pi as mpi
mp.dps = 40; good = True; m1 = m2 = m3 = mpf(10)
for th in [mpf(1), mpf('1.01'), mpf('1.3'), mpf(2), mpf(5), mpf(30), mpf(1000), mpf(10)**6]:
    A = mpf('3e-6') * mexp(-20 * th); eta1 = 1 / (800 * th); eta0 = mpf('.7') * th**mpf('-1.5') * msq(A)
    good &= eta0 < eta1; m1 = min(m1, mlog(eta1 / eta0) / (msq(mpf(K)) * th))              # must be > 1  (contradiction in (3g))
    yc = 9 * mpf('3.1e5') * th**3 * mpf('1.003') * A
    for u in [mpf(0), mpf('1e-5'), mpf(1), mpf(1000)]:
        B = 2 * mpi + mpf('.507') * th + 3 * u; q = ((msq(yc) + msq(yc + 4 * B)) / 2)**2
        m2 = min(m2, (mpf('6.791') * th + mpf('3.01') * u) / q)                            # must be >= 1  (bound for q_i)
    m3 = min(m3, mpf('.009') * th / (mpf('3.01') * 5 * msq(A) / msq(mpf('.0199') / th)), 1 / (12 * mpi * mpf('1.5') * A))
print('(4) with A_0 <= 3e-6 exp(-20 theta): log(eta_1/eta_0)/(sqrt(K) theta) >=', mp.nstr(m1, 8), '; q_i bound quotient >=', mp.nstr(m2, 10), '; other >=', mp.nstr(m3, 4), '->', 'ok' if good and m1 > 1 and m2 >= 1 and m3 >= 1 else 'FAIL')
