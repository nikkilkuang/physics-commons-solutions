# Written by a separate audit agent (Claude, same model family as the review and preparing agents; not the solver). A numerical test of (R3), not part of the proof. Unchanged apart from this line.
"""Own radial Green-function code for (R2):  u'' + V u = g,  V = k^2 - lam + 2 i s k',
k = alpha x + 2 alpha + d/x,  d = 2 alpha - m,  y = log x,  primes = d/dy  (M = a = 1).
Radiation: outgoing ~exp(+i int k dy) at x->inf, ~exp(-i int k dy) (= e^{i d/x}) at x->0.
Ends: integrate inward along complex rays on which the outgoing column is recessive outward
(so initial-data errors are damped by exp(-2*damp)).  Core: 4th-order Magnus on a y-grid
adapted to the local scale.  Green kernel with unit derivative jump: K = uL(y<) uR(y>) / W.
"""
import numpy as np
from scipy.integrate import solve_ivp

def kfun(al, d, x):
    return al*x + 2*al + d/x
def kpfun(al, d, x):
    return al*x - d/x
def Vfun(s, al, d, lam, x):
    k = kfun(al, d, x); kp = kpfun(al, d, x)
    return k*k - lam + 2j*s*kp

def _ray(s, al, d, lam, z1, phi, rhomax, inv):
    """Riccati W = z u_z / u for x^2 u_xx + x u_x + V u = 0 (in xi = 1/x if inv), along
    z = z1 + rho e^{i phi}, rho from rhomax to 0 (growth direction of the outgoing column).
    dW/dz = -(V + W^2)/z.  Returns W at z1 (right: W = u_y/u, left: W = -u_y/u)."""
    e = np.exp(1j*phi)
    def V_of(z):
        x = 1.0/z if inv else z
        return Vfun(s, al, d, lam, x)
    def rhs(rho, Y):
        z = z1 + rho*e
        W = Y[0] + 1j*Y[1]
        dW = -e*(V_of(z) + W*W)/z
        return [dW.real, dW.imag]
    z = z1 + rhomax*e
    q = np.sqrt(V_of(z) + 0j)
    kz = kfun(al, d, (1.0/z if inv else z))
    if abs(q - kz) > abs(-q - kz):
        q = -q
    W0 = 1j*q
    sol = solve_ivp(rhs, [rhomax, 0.0], [W0.real, W0.imag], method='DOP853', rtol=1e-12, atol=1e-12)
    W = sol.y[0, -1] + 1j*sol.y[1, -1]
    return 1.0 + 0j, W

def end_data(s, al, d, lam, kend, phi=np.pi/4, damp=30.0, kendL=None):
    if kendL is None:
        kendL = kend
    """Return (xL, uL, uL_y), (xR, uR, uR_y) at the inner points of the two rays."""
    # right: solve al x + 2al + d/x = kend
    a, b, c = al, 2*al - kend, d
    xR = (-b + np.sqrt(b*b - 4*a*c))/(2*a)
    rhoR = max(damp/(al*np.sin(phi)), 0.5*xR)
    uR, uRy = _ray(s, al, d, lam, xR, phi, rhoR, inv=False)
    # left: xi = 1/x, k = d xi + 2al + al/xi ; solve |k| = kend with sign(d)
    sg = np.sign(d)
    # d xi + 2 al + al/xi = sg*kend  -> d xi^2 + (2al - sg kend) xi + al = 0
    A2, B2, C2 = d, 2*al - sg*kendL, al
    disc = np.sqrt(B2*B2 - 4*A2*C2)
    roots = np.array([(-B2 + disc)/(2*A2), (-B2 - disc)/(2*A2)])
    roots = roots[roots > 0]
    xiL = roots.max()
    phiL = phi*sg                    # e^{i d xi} recessive for Im(d xi) > 0
    rhoL = max(damp/(abs(d)*np.sin(phi)), 0.5*xiL)
    uL, m_uLy = _ray(s, al, d, lam, xiL, phiL, rhoL, inv=True)
    return (1.0/xiL, uL, -m_uLy), (xR, uR, uRy)

def make_grid(s, al, d, lam, yL, yR, c=0.2, hmax=0.02, extra=None):
    ya = np.linspace(yL, yR, 400001)
    x = np.exp(ya)
    k = kfun(al, d, x); kp = kpfun(al, d, x)
    q = np.sqrt(np.abs(k*k - lam) + 2*np.abs(kp) + 1.0)
    dens = np.maximum(q/c, 1.0/hmax)
    S = np.concatenate([[0.0], np.cumsum(0.5*(dens[1:] + dens[:-1])*np.diff(ya))])
    n = int(np.ceil(S[-1])) + 1
    g = np.interp(np.linspace(0, S[-1], n), S, ya)
    if extra is not None:
        ex = np.asarray([e for e in extra if yL < e < yR])
        g = np.unique(np.concatenate([g, ex]))
        g = g[np.concatenate([[True], np.diff(g) > 1e-12])]
    return g

def propagators(s, al, d, lam, y):
    h = np.diff(y)
    c1, c2 = 0.5 - np.sqrt(3)/6, 0.5 + np.sqrt(3)/6
    V1 = Vfun(s, al, d, lam, np.exp(y[:-1] + c1*h))
    V2 = Vfun(s, al, d, lam, np.exp(y[:-1] + c2*h))
    Vb = 0.5*(V1 + V2)
    p = (np.sqrt(3)/12)*h*h*(V2 - V1)
    # Omega = [[p, h], [-h Vb, -p]]
    dl = np.sqrt(p*p - h*h*Vb + 0j)
    ch = np.cosh(dl)
    sc = np.where(np.abs(dl) > 1e-8, np.sinh(dl)/np.where(np.abs(dl) > 1e-8, dl, 1.0), 1.0 + dl*dl/6)
    E = np.empty((len(h), 2, 2), complex)
    E[:, 0, 0] = ch + sc*p; E[:, 0, 1] = sc*h
    E[:, 1, 0] = -sc*h*Vb;  E[:, 1, 1] = ch - sc*p
    return E

def sweep(E, Y0, forward=True):
    n = E.shape[0] + 1
    Ua = [0j]*n; Ub = [0j]*n; LN = [0.0]*n
    a, b = complex(Y0[0]), complex(Y0[1])
    nr = (abs(a)**2 + abs(b)**2)**0.5; a /= nr; b /= nr; ln = float(np.log(nr))
    lg = np.log
    if forward:
        e00, e01, e10, e11 = (E[:, 0, 0].tolist(), E[:, 0, 1].tolist(), E[:, 1, 0].tolist(), E[:, 1, 1].tolist())
        Ua[0] = a; Ub[0] = b; LN[0] = ln
        rng = range(n - 1); off = 1
    else:
        e00, e01, e10, e11 = (E[:, 1, 1].tolist(), (-E[:, 0, 1]).tolist(), (-E[:, 1, 0]).tolist(), E[:, 0, 0].tolist())
        Ua[-1] = a; Ub[-1] = b; LN[-1] = ln
        rng = range(n - 2, -1, -1); off = 0
    acc = 0.0
    for i in rng:
        a, b = e00[i]*a + e01[i]*b, e10[i]*a + e11[i]*b
        nr = abs(a) + abs(b)
        a /= nr; b /= nr; acc = nr
        ln += lg(acc) if False else 0.0
        j = i + off
        Ua[j] = a; Ub[j] = b; LN[j] = nr
    LNa = np.array(LN)
    # LN currently holds per-step norms (except the start entry); accumulate logs
    if forward:
        steps = np.log(LNa[1:]); LNa = np.concatenate([[LNa[0]], LNa[0] + np.cumsum(steps)])
    else:
        steps = np.log(LNa[:-1])[::-1]; cum = LNa[-1] + np.cumsum(steps)
        LNa = np.concatenate([cum[::-1], [LNa[-1]]])
    U = np.empty((n, 2), complex); U[:, 0] = Ua; U[:, 1] = Ub
    return U, LNa

class Green:
    def __init__(self, s, m, al, lam, kend=None, c=0.05, hmax=0.02, phi=np.pi/4, damp=30.0, extra=None, d=None, kendL=None):
        self.s, self.m, self.al, self.lam = s, m, al, lam
        if d is None:
            d = 2*al - m
        self.d = d
        Ks = np.sqrt(max(lam, 1.0))
        if kend is None:
            kend = max(8*Ks, 8*abs(m), 64.0)
        self.kend = kend
        (xL, uL0, uLy0), (xR, uR0, uRy0) = end_data(s, al, d, lam, kend, phi, damp, kendL)
        self.yL, self.yR = np.log(xL), np.log(xR)
        y = make_grid(s, al, d, lam, self.yL, self.yR, c, hmax, extra)
        self.y = y
        E = propagators(s, al, d, lam, y)
        self.UL, self.LNL = sweep(E, [uL0, uLy0], True)
        self.UR, self.LNR = sweep(E, [uR0, uRy0], False)
        Wn = self.UL[:, 0]*self.UR[:, 1] - self.UL[:, 1]*self.UR[:, 0]
        lW = np.log(np.abs(Wn)) + self.LNL + self.LNR
        self.logW = np.median(lW)
        self.W_spread = lW.max() - lW.min()
        # phase consistency of W
        ph = np.angle(Wn)
        self.W_phase_spread = np.ptp(np.unwrap(ph))
        self.aL = np.log(np.abs(self.UL[:, 0])) + self.LNL
        self.aR = np.log(np.abs(self.UR[:, 0])) + self.LNR

    def logK(self, i, j):
        lo, hi = min(i, j), max(i, j)
        return self.aL[lo] + self.aR[hi] - self.logW

    def sup_weighted(self, lw, mask=None):
        """sup over i<=j in mask of log|K| - lw_i - lw_j; returns (value, i, j)."""
        a = self.aL - lw; b = self.aR - lw
        if mask is not None:
            a = np.where(mask, a, -np.inf); b = np.where(mask, b, -np.inf)
        pm = np.maximum.accumulate(a)
        arg = np.zeros(len(a), int); best = -np.inf; bi = 0
        for_idx = np.arange(len(a))
        # argmax of prefix: recompute cheaply
        cand = pm + b
        j = int(np.argmax(cand))
        i = int(np.argmax(a[:j + 1]))
        return cand[j] - self.logW, i, j

    def idx(self, yv):
        return int(np.argmin(np.abs(self.y - yv)))
