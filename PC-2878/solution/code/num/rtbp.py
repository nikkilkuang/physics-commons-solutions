"""Floating-point (non-rigorous) numerics for the scaled, Levi-Civita regularised planar RTBP near one primary.
Notation of arXiv:2612.30195 section 2: kappa=mu^(1/3), c=1-mu, Gamma=k^2/4-4/k, variables (Z,w) in C^2,
Khat = |w|^2/2 + 2 Gamma |Z|^2 - 4 - 2|Z|^2 Im(conj(Z) w) - 4 c |Z|^2 T_kappa(Z^2),  X = X_{Khat/4}.
State vector y = (Z1,Z2,w1,w2, A) with A the action integral of lambda=(w.dZ - Z.dw)/2.
"""
import numpy as np, numba as nb
from numba import njit

@njit(cache=True, fastmath=False)
def tide(x, y, kap):
    """T_kappa and its gradient at xi=(x,y), stable for kappa->0."""
    if kap < 1e-3:
        # series in kappa: Legendre expansion, T=sum_{n>=2} (-kap)^(n-2) r^n P_n(cos)
        r2 = x*x+y*y
        P2 = (3*x*x-r2)/2
        P3 = (5*x**3-3*x*r2)/2
        P4 = (35*x**4-30*x*x*r2+3*r2*r2)/8
        T = P2-kap*P3+kap*kap*P4
        Tx = 2*x-kap*(15*x*x-3*r2-6*x*x)/2+kap*kap*(140*x**3-60*x*r2-60*x**3+12*r2*x)/8
        Ty = -y-kap*(-6*x*y)/2+kap*kap*(-60*x*x*y+12*r2*y)/8
        return T, Tx, Ty
    D = (1+kap*x)**2+(kap*y)**2
    s = np.sqrt(D)
    T = (1/s-1+kap*x)/(kap*kap)
    Tx = (1-(1+kap*x)/(D*s))/kap
    Ty = -y/(D*s)
    return T, Tx, Ty

@njit(cache=True)
def field(s, c, kap, Gam, out):
    Z1, Z2, w1, w2 = s[0], s[1], s[2], s[3]
    R = Z1*Z1+Z2*Z2
    x = Z1*Z1-Z2*Z2; y = 2*Z1*Z2
    T, Tx, Ty = tide(x, y, kap)
    J = Z1*w2-Z2*w1
    # Z' = (w - 2 i R Z)/4
    out[0] = (w1+2*R*Z2)/4
    out[1] = (w2-2*R*Z1)/4
    # grad_Z of R*T(Z^2) = 2 Z T + R * 2 conj(Z) grad T
    gx = 2*Z1*T+2*R*(Z1*Tx+Z2*Ty)
    gy = 2*Z2*T+2*R*(Z1*Ty-Z2*Tx)
    # w' = -Gam Z + Z J - (i/2) R w + c grad
    out[2] = -Gam*Z1+Z1*J+0.5*R*w2+c*gx
    out[3] = -Gam*Z2+Z2*J-0.5*R*w1+c*gy
    out[4] = 0.5*(w1*out[0]+w2*out[1]-Z1*out[2]-Z2*out[3])

# Gragg-free: use classical RK of order 8 (Dormand-Prince 8(5,3) nodes, 12 stages) with fixed step
import scipy.integrate._ivp.dop853_coefficients as dc
_A = np.array(dc.A[:12,:12]); _B = np.array(dc.B)
@njit(cache=True)
def rk8(s, h, c, kap, Gam, A, B, K, tmp):
    n = s.shape[0]
    for i in range(12):
        for j in range(n):
            t = s[j]
            for l in range(i):
                a = A[i, l]
                if a != 0.0: t += h*a*K[l, j]
            tmp[j] = t
        field(tmp, c, kap, Gam, K[i])
    for j in range(n):
        t = 0.0
        for i in range(12): t += B[i]*K[i, j]
        s[j] += h*t

def params(mu, k):
    return 1-mu, mu**(1/3), k*k/4-4/k

def crit(mu):
    """scaled R_L, Gamma_L1, k_L1 for primary mass mu (mu=0: Hill)"""
    from scipy.optimize import brentq
    c = 1-mu; kap = mu**(1/3)
    if mu == 0:
        RL = 3**(-1/3)
    else:
        bp = lambda R: -1/R**2+R+c*(2*R/(1-kap*R)+kap*R*R/(1-kap*R)**2)
        RL = brentq(bp, 1e-3, min(1/kap*(1-1e-12), 1.0), xtol=1e-15)
    Gam = 2*(1/RL+RL**2/2+c*RL**2/(1-kap*RL))
    k = brentq(lambda k: k*k/4-4/k-Gam, 1, 50, xtol=1e-14)
    return RL, Gam, k
