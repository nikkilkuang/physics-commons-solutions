# own check of (B2.3): symbolic with infinite sums via mpmath, sharpness, and a brute force check with an independent series
import mpmath as mp, numpy as np
mp.mp.dps = 30
# boundary term by direct quadrature with random coefficients
rng = np.random.default_rng(3)
for _ in range(3):
    n = 9; b = rng.normal(size=n)*0.3; r = 1.3
    rho = lambda t: r*mp.sin(t)+sum(b[k-1]*r**(-k)*mp.sin(k*t) for k in range(1, n+1))
    dr = lambda t: mp.sin(t)-sum(k*b[k-1]*r**(-k-1)*mp.sin(k*t) for k in range(1, n+1))
    I = mp.quad(lambda t: rho(t)*dr(t)*r, [0, mp.pi/2, mp.pi]); J = mp.pi/2*(r**2-sum(k*b[k-1]**2*r**(-2*k) for k in range(1, n+1)))
    print(mp.nstr(I, 15), mp.nstr(J, 15))
# Cauchy-Schwarz constants, sharp values: sup of sum n|b_n| r^{-n-1} subject to sum n b_n^2 <= 1 (R=1)
for r in (1.1, 2**.5, 2, 3):
    s1 = mp.sqrt(mp.nsum(lambda n: n*mp.mpf(r)**(-2*n-2), [1, mp.inf])); s2 = mp.sqrt(mp.nsum(lambda n: mp.mpf(r)**(-2*n)/n, [1, mp.inf]))
    print(r, mp.nstr(s1, 12), mp.nstr(1/(mp.mpf(r)**2-1), 12), mp.nstr(s2, 12), mp.nstr(mp.sqrt(mp.log(mp.mpf(r)**2/(mp.mpf(r)**2-1))), 12))
f = lambda t: t+mp.sqrt(mp.log(t*t/(t*t-1)))
print("2+sqrt(log(4/3)) =", mp.nstr(2+mp.sqrt(mp.log(mp.mpf(4)/3)), 10), " 7/5+sqrt(log(49/24)) =", mp.nstr(f(mp.mpf(7)/5), 10), " minimum over t:", min((float(f(mp.mpf(t)/1000)), t/1000) for t in range(1001, 3000)))
print("4.2-check 2+2log3 =", mp.nstr(2+2*mp.log(3), 10), " sqrt(1+2pi) =", mp.nstr(mp.sqrt(1+2*mp.pi), 10))
