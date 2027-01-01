"""c8: (1) closed form C_5 = (M c_a/2) sqrt(pi c_e), c_a = 4M(1+32M), c_e = 128M^2+M, M = 2 Lam, and C_* = 12 Lam^3 C_5^2 8^6 <= 1.43e15 Lam^11 for all Lam >= 1.
(2) the chain of part (b) with J <= 1.1 e^(1/4) (from H_d <= Lam and gamma_0 <= 1.1 delta only) instead of J <= 2 Lam (from gamma_d <= Lam gamma_0): the constants do not get worse,
    so the hypothesis gamma_d <= Lam gamma_0 can be deleted from (4.13) and from the definition of B_r(Lam,h) without changing C_*(Lam)."""
import mpmath as mp, sys
mp.mp.dps = 40; ok = True
def consts(L, Jmax):
    m = 2*mp.mpf(L); s2 = 64*m; ca = 4*Jmax*(1+s2/2); ce = 2*Jmax*s2+Jmax                    # Jmax: upper bound of J; m: bounds from gamma_d >= (2 Lam)^-1 delta only
    C5 = mp.sqrt(m*ca)*mp.sqrt(mp.pi/8)*mp.sqrt(m)*mp.sqrt(2*ca*ce); return C5, 12*mp.mpf(L)**3*C5**2*mp.mpf(8)**6
for L in (1, 1.5, 3, 10, 100, 1e4, 1e8):
    M = 2*mp.mpf(L); ca = 4*M*(1+32*M); ce = 128*M**2+M; C5 = M*ca/2*mp.sqrt(mp.pi*ce); a, b = consts(L, M); a2, b2 = consts(L, mp.mpf('1.1')*mp.exp(mp.mpf(1)/4))
    g = abs(a/C5-1) < 1e-30 and b/mp.mpf(L)**11 <= mp.mpf('1.43e15') and b2 <= b; ok &= bool(g)
    print(f'Lam = {L:g}: C_* = {mp.nstr(b,5)}, C_*/Lam^11 = {mp.nstr(b/mp.mpf(L)**11,5)}; without the upper bound on gamma_d: C_* = {mp.nstr(b2,5)}  {"ok" if g else "FAIL"}')
print('ALL OK' if ok else 'SOME FAIL'); sys.exit(0 if ok else 1)
