# Part F, Section 7: formula (7.1) and the inequalities in the proofs of Proposition 13 and Theorem N++ (b), on the model equation
#   Delta u = (1/2) u sigma   on the flat unit disc, u = 1 on the boundary   (sigma = |S|^2 >= 0, radial),  f = u sigma, Lambda = int f.
# Checks: (1) u(0) = 1 - (1/4 pi) int f log(1/|y|) dA  (sign and factor);
#         (2) Young: u(0) >= 1 - (1/4 pi)[ Lambda log(1/rho) + (1/a)( int f log^+ f + 2 pi rho^{2-a}/(2-a) ) ],  0 < a < 2, rho <= 1;
#         (3) Jensen: int f log(1+|S|) <= (Lambda/(q-2)) log( Lambda^{-1} int f (1+|S|)^{q-2} ),  q > 2;
#         (4) for sigma = (eta/s)^2 on |y| < s:  u(0) + (1/4 pi) int f log(1+|S|) -> 1  as s -> 0, and u(0) -> 0:
#             so the constant 4 pi is the right one for this equation.
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import iv
TM = -12.
def solve(sig, u0, qs):
    # t = log r, u_tt = (1/2) sigma r^2 u, u = u0 and u_t = 0 at t = TM
    def rhs(t, y):
        sg = sig(np.exp(t)); w = 2*np.pi*np.exp(2*t); f = max(y[0], 0)*sg; S = np.sqrt(sg)
        return [y[1], .5*sg*np.exp(2*t)*y[0], w*f, w*f*(-t), w*f*max(np.log(f), 0), w*f*np.log1p(S)] + [w*f*(1+S)**(q-2) for q in qs]
    return solve_ivp(rhs, [TM, 0], [u0] + [0]*(5+len(qs)), method='DOP853', rtol=1e-11, atol=1e-13, max_step=.05).y[:, -1]
rng = np.random.default_rng(1); worst = 0; ok2 = ok3 = True; qs = (2.5, 3., 4., 6.)
for k in range(12):
    n = 4; c = rng.uniform(-9, -.5, n); h = rng.uniform(.1, 3, n); w = rng.uniform(.3, 1.2, n)
    sig = lambda r: sum(h[i]*np.exp(-((np.log(r)-c[i])/w[i])**2) for i in range(n))/r**2
    u0 = 1/solve(sig, 1., ())[0]; y = solve(sig, u0, qs); L, P, F, E = y[2:6]
    worst = max(worst, abs(y[0]-1), abs(u0 - (1 - P/(4*np.pi))))
    for a in (.3, .8, 1.3, 1.9):
        for rho in (1., .3, .1, .01):
            ok2 &= u0 >= 1 - (L*np.log(1/rho) + (F + 2*np.pi*rho**(2-a)/(2-a))/a)/(4*np.pi) - 1e-9
    for q, I in zip(qs, y[6:]): ok3 &= E <= L/(q-2)*np.log(I/L) + 1e-9
print('(1) largest error of u(0) = 1 - (1/4pi) int f log(1/|y|): %.1e' % worst)
print('(2) Young bound holds in all cases:', bool(ok2)); print('(3) Jensen bound holds in all cases:', bool(ok3))
print('(4) sigma = (eta/s)^2 on |y|<s, eta = 0.5:')
for p in (2, 10, 40, 160, 640):
    lg = p*np.log(10.); eta = .5; z = eta/np.sqrt(2); du = z*iv(1, z)     # du = r u_r at r = s if u(0) = 1
    A = iv(0, z) + du*lg; u0 = 1/A; L = 4*np.pi*du/A; E = L*(np.log(eta) + lg + np.log1p(np.exp(-lg)/eta))
    print('   s = 1e-%d: u(0) = %.4f, Lambda = %.4f, E/(4 pi) = %.4f, sum = %.4f' % (p, u0, L, E/4/np.pi, u0 + E/4/np.pi))
assert worst < 1e-7 and ok2 and ok3
