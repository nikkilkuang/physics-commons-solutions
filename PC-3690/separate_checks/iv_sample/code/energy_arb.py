"""Rigorous (Arb) pieces: constants of (A),(B),(C) at s=5/2 and the six kernels.
Physical metric H, G = H^{-1}.
  xi(5)xi(4) E3 = sum_v [J1(pi H[v]) - J_{3/2}(pi H[v])/4] + sum_v [J_{3/2}(pi G[v]) - J1(pi G[v])/4]
                + sum_{L in (Z^5,G)} (2/A) J4(2 pi A) + sum_{L in (Z^5,H)} (2/A) J_{-1}(2 pi A)
                - 5/8 - xi(2)(1/5 + c) - xi'(2)
  xi(5) E1      = sum_v [J_{5/2}(pi H[v]) + J0(pi G[v])] - 1/5 - c
  Wilson        = zeta(5) (E1 + (pi/15) E3),   c = (gamma - log 4 pi)/2,
sums over v != 0 up to sign (multiples included) and over ALL rank-2 sublattices (sigma_1(index)).
J_u(x) = x^{-u} Gamma(u, x).  All kernels used are positive, decreasing for the arguments that occur
(q >= 79/64 at any competitor; see REPORT), so dropping any charge keeps a valid lower bound."""
from flint import arb, ctx
ctx.prec = 96
PI = arb.pi()
GAMMA = arb.const_euler()
GL = arb.const_glaisher()
def xi(s):
    s = arb(s); return PI ** (-s / 2) * (s / 2).gamma() * s.zeta()
C_LAURENT = (GAMMA - (4 * PI).log()) / 2
XI2 = xi(2)
XI2P = (PI / 6) * (GAMMA / 2 + arb(2).log() + PI.log() / 2 - 12 * GL.log())   # xi'(2)
XI5, XI4, ZETA5 = xi(5), xi(4), arb(5).zeta()
C3 = arb(-5) / 8 - XI2 * (arb(1) / 5 + C_LAURENT) - XI2P
C1 = -arb(1) / 5 - C_LAURENT
N3 = XI5 * XI4
def J(u, x):
    return x.gamma_upper(arb(u)) * (-arb(u) * x.log()).exp()
# kernels in the squared length q (vectors) or the area A (planes); derivative w.r.t. q or A
def kern(name, t):
    if name == 'KH3':   x = PI * t; return J(1, x) - J(1.5, x) / 4
    if name == 'KG3':   x = PI * t; return J(1.5, x) - J(1, x) / 4
    if name == 'KH1':   x = PI * t; return J(2.5, x)
    if name == 'KG1':   x = PI * t; return J(0, x)
    if name == 'PG3':   return 2 / t * J(4, 2 * PI * t)
    if name == 'PH3':   return 2 / t * J(-1, 2 * PI * t)
    raise KeyError(name)
def dkern(name, t):
    # dJ_u(x)/dx = -J_{u+1}(x)
    if name == 'KH3':   x = PI * t; return -PI * (J(2, x) - J(2.5, x) / 4)
    if name == 'KG3':   x = PI * t; return -PI * (J(2.5, x) - J(2, x) / 4)
    if name == 'KH1':   x = PI * t; return -PI * J(3.5, x)
    if name == 'KG1':   x = PI * t; return -PI * J(1, x)
    if name in ('PG3', 'PH3'):
        u = 4 if name == 'PG3' else -1; x = 2 * PI * t
        return -2 / (t * t) * J(u, x) - 2 / t * 2 * PI * J(u + 1, x)
    raise KeyError(name)
def finish(obj, S3, S1=None):
    """objective value from the kernel sums (S3: E3 sum incl. planes, S1: E1 sum)."""
    E3 = (S3 + C3) / N3
    if obj == 'E3': return E3
    E1 = (S1 + C1) / XI5
    return ZETA5 * (E1 + PI / 15 * E3)
def scale(obj):
    """d objective / d S3 and d objective / d S1 (positive constants)."""
    if obj == 'E3': return 1 / N3, arb(0)
    return ZETA5 * PI / 15 / N3, ZETA5 / XI5
