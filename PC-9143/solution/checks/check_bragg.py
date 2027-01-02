"""Checks for Proposition 8 (solution.md, §8.11): oscillating bumps in an asymptotically Euclidean metric act as Bragg mirrors.
g = (1+b)(dr^2+f0^2 dtheta^2), bump beta(rho) = exp(-g0 L) chi((rho-L)/delta) cos(2 mu rho), chi(t) = exp(-1/(1-t^2)).
Part 1: surface with a neck (f0(0) = 1, f0 = |r|+c for |r| >= 2), odd functions of angular mode 0: zeros of the exact resonance condition
        alpha_+ A_- = alpha_- A_+ against the approximate equation Phi(s) exp(2isL) = 1 used in the proof.
Part 2: plane with one bump, angular modes m = 0, 7: eigenvalues of the operator distorted in momentum space (xi -> xi+i kappa(xi)) against the
        resonances computed from the ordinary differential equation. This tests the identification of resonances with eigenvalues in part (b).
Part 3: the blocks used in the proof of (8.19), modes 0, 7: the multiplication by beta couples low and high wave numbers with norm ~ exp(-(g0-kappa0)L);
        low-low is small because of the oscillation; without the oscillation it grows like exp((2 kappa0-g0)L)."""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ.setdefault(_v, '2')
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import hankel1, hankel2, jv

def chi(t):
    return np.where(np.abs(t) < 1, np.exp(-1/np.maximum(1-t*t, 1e-300)), 0.)
def X(s):
    t = np.linspace(-1, 1, 2001)[1:-1]; return (chi(t)*np.exp(2j*np.multiply.outer(s, t))).sum(-1)*(t[1]-t[0])
def e_pm(lam, rho, m=0):
    """solutions e_+ ~ exp(i lam rho), e_- ~ exp(-i lam rho) of w'' + (lam^2-(m^2-1/4)/rho^2) w = 0 (up to constant phases, Wronskian -2 i lam)"""
    z = lam*rho; q = np.sqrt(np.pi*z/2); ph = np.exp(1j*np.pi*(m/2+.25)); return q*ph*hankel1(m, z), q/ph*hankel2(m, z)
def bump_transfer(lam, g0, L, mu, delta, m=0, n=3000):
    """A_+, A_- at rho = L-delta for the solution that is e_+ for rho >= L+delta: variation of constants, Runge-Kutta, lam = array"""
    x = np.linspace(L+delta, L-delta, 2*n+1); dx = x[2]-x[0]; E = [e_pm(lam[:, None], x[None, :], m)][0]
    be = np.exp(-g0*L)*chi((x-L)/delta)*np.cos(2*mu*x); c = lam/(-2j)
    def rhs(i, A): w = A[0]*E[0][:, i]+A[1]*E[1][:, i]; return np.array([c*be[i]*w*E[1][:, i], -c*be[i]*w*E[0][:, i]])
    A = np.array([np.ones_like(lam), np.zeros_like(lam)])
    for k in range(n):
        i = 2*k; a = rhs(i, A); b = rhs(i+1, A+dx/2*a); cc = rhs(i+1, A+dx/2*b); d = rhs(i+2, A+dx*cc); A = A+dx/6*(a+2*b+2*cc+d)
    return A
# ---------- part 1 ----------
R0 = 2.
def step(t):
    t = np.clip(t, 1e-9, 1-1e-9); a = np.exp(-1/t); b = np.exp(-1/(1-t)); return a/(a+b)
AA = 1.25                                                              # |P(1)|/2 = A; gamma = 1 < A, g0 = 3 gamma/4
def slope(r): return (1-step(r/R0))*np.tanh(AA**2*r)+step(r/R0)        # f0' >= 0, f0(0) = 1, f0''(0) = A^2
_r = np.linspace(0, R0, 20001); _sl = slope(_r); _sm = slope((_r[1:]+_r[:-1])/2)
_f = CubicSpline(_r, 1+np.concatenate([[0], np.cumsum((_sl[1:]+_sl[:-1]+4*_sm)/6)*_r[1]])); CC = float(_f(R0))-R0      # f0 on [0, R0], f0 = r+CC for r >= R0
def q0(r):
    e = 1e-4; ds = (slope(r+e)-slope(np.abs(r-e))*np.sign(r-e))/(2*e); return ds/(2*_f(r))-slope(r)**2/(4*_f(r)**2)
def core(lam, n=1500):
    """w odd, w(0) = 0, w'(0) = 1, for -w''+q0 w = lam^2 w on [0, R0] (Magnus integrator of order 4, exact for constant q0); returns alpha_+, alpha_-"""
    H = R0/n; g = (np.arange(n)+.5)*H; qa, qb = q0(g-H*3**.5/6), q0(g+H*3**.5/6); w, v = np.zeros_like(lam), np.ones_like(lam)
    for k in range(n):
        a = 3**.5/12*H*H*(qa[k]-qb[k]); c = H*((qa[k]+qb[k])/2-lam**2); D = np.sqrt(a*a+H*c+0j); C, S = np.cosh(D), np.sinh(D)/D
        w, v = (C+S*a)*w+S*H*v, S*c*w+(C-S*a)*v
    rho = R0+CC; ep, em = e_pm(lam, rho); eps = 1e-3/np.abs(lam).max()
    dp, dm = [(x-y)/(2*eps) for x, y in zip(e_pm(lam, rho+eps), e_pm(lam, rho-eps))]
    return (w*dm-v*em)/(-2j*lam), (v*ep-w*dp)/(-2j*lam)
def secant(F, x, it=12):
    y = x+1e-3; fx, fy = F(x), F(y)
    for _ in range(it):
        d = np.where(np.abs(fy-fx) > 0, fy-fx, 1); z = y-fy*(y-x)/d; z = np.where(np.abs(y-x) < 1e-11, y, z); x, fx, y = y, fy, z; fy = F(y)
    return y
def approx(Phi_log, L, ns):
    s = np.pi*ns/L+0j
    for _ in range(60): s = np.pi*ns/L+1j/(2*L)*Phi_log(s)
    return s
def part1():
    print(f"part 1: neck with |P(1)|/2 = A = {AA}; gamma = 1, g0 = 0.75; h = 1/mu;  s = lam-mu: exact zeros, approximate equation, Im z/h")
    for mu, L in ((100., 15.), (400., 25.), (1600., 40.)):
        g0, delta = .75, .5; tau = -CC; ph = np.angle(np.exp(2j*mu*tau))
        lg = lambda s: np.log((mu+s)*delta/4*X(delta*s))-g0*L-1j*np.pi/2+1j*ph+2j*s*tau      # log Phi, Phi = -(i(mu+s)delta/4) e^{-g0 L} e^{2i(mu+s)tau} X(delta s)
        ns = np.arange(-int(L/8), int(L/8)+1); s0 = approx(lg, L, ns)
        def F(s):
            lam = mu+s; ap, am = core(lam); A = bump_transfer(lam, g0, L, mu, delta, n=int(20*mu)); return ap/am*A[1]-A[0]
        s1 = secant(F, s0, 5); err = np.abs(s1-s0).max(); z = (1+s1/mu)**2; i = np.argmin(np.abs(s1.real))
        print(f"   mu = {mu:5.0f}, L = {L:3.0f}: {len(ns)} zeros, |F| <= {np.abs(F(s1)).max():.0e}, largest difference {err:.1e};  s = {s1[i]:.5f} / {s0[i]:.5f};  Im z/h between {(z.imag*mu).min():.4f} and {(z.imag*mu).max():.4f};  distances {np.diff(s1.real).min():.4f} .. {np.diff(s1.real).max():.4f} (pi/L = {np.pi/L:.4f})", flush=True)
        assert err < 3/mu and np.all(np.abs(z.real-1) < 1/mu) and np.all(z.imag*mu > -.75) and np.all(z.imag < 0) and np.abs(F(s1)).max() < 1e-6
# ---------- parts 2, 3 ----------
def grid(tmax, n_panel, k=16):
    x, w = np.polynomial.legendre.leggauss(k); e = np.linspace(0, tmax, n_panel+1); h = np.diff(e)/2
    return (e[:-1, None]+h[:, None]*(x+1)).ravel(), (h[:, None]*w).ravel()
def distorted(m, kap, lam0, g0, L, mu, delta, tmax, npan, tmin=0.):
    """multiplication by beta on the distorted space, mode m, in t = |xi| (orthonormal discretization), as a product of two matrices, and zeta(t) = t-i k(t);
    0 <= k <= kap, k = kap for lam0/2 <= t <= 2 lam0"""
    t, w = grid(tmax-tmin, npan); t = t+tmin; k = lambda t: kap*step((t-lam0/4)/(lam0/4))*step((3*lam0-t)/lam0)
    eps = 1e-5; z = t-1j*k(t); dz = 1-1j*(k(t+eps)-k(t-eps))/(2*eps)
    x, wx = grid(2*delta, max(8, int(mu*delta/3)), 16); x = x+L-delta; be = np.exp(-g0*L)*chi((x-L)/delta)*np.cos(2*mu*x)
    Jm = jv(m, np.multiply.outer(z, x)); s = np.sqrt(w*t)
    return s[:, None]*Jm*(be*x*wx), (Jm*(z*dz*w/s)[:, None]).T, z, t          # kernel J_m(z_t rho) beta(rho) J_m(z_t' rho) rho drho z' dz'
def part2():
    print("part 2: plane with one bump, kappa0 = 0.6, g0 = 0.75, mu = 20, L = 10: eigenvalues of the distorted operator / zeros of the exact condition")
    mu, L, delta, g0, kap = 20., 10., .5, .75, .6
    for m in (0, 7):
        B1, B2, z, t = distorted(m, kap, mu, g0, L, mu, delta, 4*mu, 64)
        lam = np.sqrt(np.linalg.eigvals(np.linalg.solve(np.eye(len(z))+B1@B2, np.diag(z**2)))); lam = np.where(lam.real < 0, -lam, lam)
        sel = lam[(np.abs(lam.real-mu) < 1.2) & (lam.imag > -kap+.07)]; sel = sel[np.argsort(sel.real)]
        a = (-1)**m*(-1j)                                                           # J_m = (H1+H2)/2: alpha_+/alpha_- = exp(-i pi(m+1/2))
        def F(l): A = bump_transfer(l, g0, L, mu, delta, m, 1000); return a*A[1]-A[0]
        dif = np.abs(secant(F, sel, 8)-sel).max()
        print(f"   m = {m}: {len(sel)} eigenvalues with |Re s| < 1.2, Im s > -0.53 (s = lam-mu); largest distance to a zero {dif:.1e}; s =", " ".join(f"{x-mu:.4f}" for x in sel[:5]), "...", flush=True)
        # conversely: zeros found from many starting points
        st = (mu+np.linspace(-1.1, 1.1, 30)[:, None]-1j*np.linspace(.15, .5, 4)[None, :]).ravel()
        with np.errstate(all='ignore'): zz = secant(F, st.astype(complex), 12); Fz = np.abs(F(zz))
        zz = zz[np.isfinite(zz) & (np.abs(zz.real-mu) < 1.15) & (zz.imag > -kap+.08) & (zz.imag < 0) & (Fz < 1e-8)]
        far = max(np.abs(sel-x).min() for x in zz); nz = len(set(np.round(zz, 5))); print(f"      zeros found from 120 starting points: {nz}, each within {far:.1e} of an eigenvalue")
        assert len(sel) >= 5 and dif < 1e-5 and far < 1e-5 and nz >= len(sel)-2
def norm2(B1, B2):
    v = np.random.default_rng(0).normal(size=B2.shape[1])+0j; s = 0
    for _ in range(200):
        v /= np.linalg.norm(v); u = B1@(B2@v); n = np.linalg.norm(u); v = B2.conj().T@(B1.conj().T@u)
        if abs(n-s) < 1e-4*n: break
        s = n
    return n
def part3():
    print("part 3: blocks of beta on the distorted space (kappa0 = 0.6, g0 = 0.75, lam0 = 6 fixed, mu = L^2); low: |xi| < 18 (contains the distorted region), high: 2mu-45 < |xi| < 2mu+45")
    Ls = (8., 12., 16., 20.)
    for m in (0, 7):
        out = []
        for L in Ls:
            row = []
            for mu in (L*L, 0.):
                lo, hi = [distorted(m, .6, 6., .75, L, mu, .5, *a) for a in ((18., int(18*(L+1)/14)+6), (2*mu+45., int(90*(L+1)/14)+6, max(0., 2*mu-45)))]
                if mu: row += [norm2(lo[0], lo[1]), norm2(lo[0], hi[1]), norm2(hi[0], lo[1]), norm2(hi[0], hi[1])]
                else: row += [norm2(lo[0], lo[1])]
            out.append(row)
        out = np.array(out); g = np.log(out[-1]/out[0])/12
        for name, k, want in (("low-low  ", 0, "small"), ("low-high ", 1, "-0.15 = kappa0-g0"), ("high-low ", 2, "-0.15 = kappa0-g0"), ("high-high", 3, "at most exp(-g0 L)"), ("low-low without oscillation", 4, "+0.45 = 2kappa0-g0")):
            print(f"   m = {m}: {name}: " + " ".join(f"{x:.2e}" for x in out[:, k]) + f"   growth rate {g[k]:+.3f}   (expected {want})", flush=True)
        assert g[0] < -.15 and abs(g[1]+.15) < .05 and abs(g[2]+.15) < .05 and np.all(out[:, 3] <= np.exp(-.75*np.array(Ls))) and abs(g[4]-.45) < .05 and np.all(out[:, 0] < out[:, 1])
if __name__ == "__main__":
    part1(); part2(); part3(); print("PASS")
