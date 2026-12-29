"""Explicit formulas used in Appendix B (section11/carryover.md): B1, B2.

 C1  conjugate Poisson kernel of the exterior of a disc: sup |v'| <= (2/pi) log((1+t)/(1-t)) sup |u'|
 C2  with sup |u'| <= pi R on r = R and t = 1/2:  |z_bar - z| <= 2 R log 3 on r = 2R, |z_hat| < 4.2 R on B_{2R}
 C3  the same bound tested on random admissible boundary values (0 <= rho_bar <= pi R on r = R)
 C4  Step 3 of A1: d_r Phi(R,theta) = 2 sin(theta) - 2m/(pi R sin(theta))   (re-derived, not copied)
 C5  odd harmonic u' in the end: gamma_n real for n odd, imaginary for n even; Z_bar commutes with -conj
Run: python3 check_constants.py
"""
import numpy as np, mpmath as mp, sympy as sp
ok = []
def rep(name, cond, extra=""):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ")+name+("  "+extra if extra else ""))

# C1: integral of |conjugate kernel|
mp.mp.dps = 30
for t in (mp.mpf(1)/2, mp.mpf(1)/3, mp.mpf(9)/10):
    k = lambda p: abs(t*mp.sin(p))/(1-2*t*mp.cos(p)+t*t)
    val = 2*mp.quad(k, [0, mp.pi/8, mp.pi/2, mp.pi])/mp.pi
    rep(f"C1 (1/pi) int |t sin/(1-2t cos+t^2)| = (2/pi) log((1+t)/(1-t)), t={mp.nstr(t,4)}",
        abs(val-2/mp.pi*mp.log((1+t)/(1-t))) < mp.mpf(10)**-20, mp.nstr(val, 12))
# C2
b = 2*mp.log(3)
rep("C2 2 log 3 = 2.1972..., 2 + 2 log 3 < 4.2", 2+b < 4.2, mp.nstr(2+b, 8))

# C3: random boundary values, R = 1. u'(R,theta) = g(theta) - sin(theta), 0 <= g <= pi, g(0)=g(pi)=0
rng = np.random.default_rng(3)
n = 4096; th = (np.arange(1, n))*np.pi/n
worst = 0; worst_z = 0
def conj_at(g, r):
    """return v' = z_bar - z on radius r (theta grid incl. ends) for boundary values g on r = 1"""
    u = g - np.sin(th)
    a = 2/n*np.array([np.dot(u, np.sin(k*th)) for k in range(1, 400)])
    k = np.arange(1, 400)
    T = np.linspace(0, np.pi, 1001)
    # u' = sum a_k r^-k sin k theta ; with Z = r e^{i phi}, phi = pi/2 - theta, gamma_k = a_k (sin(k pi/2) - i cos(k pi/2))
    gam = a*(np.sin(k*np.pi/2)-1j*np.cos(k*np.pi/2))
    Z = r*np.exp(1j*(np.pi/2-T))
    H = (gam[None, :]*Z[:, None]**(-k[None, :].astype(float))).sum(1)
    return T, H
for trial in range(300):
    kind = trial % 3
    if kind == 0:   # random step functions with values 0 or pi
        m = rng.integers(1, 12); e = np.sort(rng.uniform(0, np.pi, 2*m)); g = np.zeros_like(th)
        for i in range(m): g[(th > e[2*i]) & (th < e[2*i+1])] = np.pi
    elif kind == 1: # one jump: the extremal type
        c = rng.uniform(0, np.pi); g = np.where(th < c, np.pi, 0.0)
        if rng.random() < .5: g = g[::-1]
    else:           # smooth random
        g = np.pi*0.5*(1+np.sin(rng.uniform(0, 9)*th+rng.uniform(0, 6)))
    T, H = conj_at(g, 2.0)
    worst = max(worst, np.abs(H.imag).max()); worst_z = max(worst_z, np.abs(2*np.cos(T)+H.imag).max())
rep("C3 sup |z_bar - z| on r=2R over 300 random boundary values is below 2 log 3 R", worst < float(b), f"{worst:.4f} < {float(b):.4f}")
rep("C3 sup |z_bar| on r=2R is below 4.2 R", worst_z < 4.2, f"{worst_z:.4f}")

# C4
r, R, m, th_ = sp.symbols('r R m theta', positive=True)
t = R/r
w2 = 2*m/sp.pi*sp.atan(2*t*sp.sin(th_)/(1-t**2))
val = sp.limit(sp.simplify(sp.diff(w2, r)), r, R, '+')
rep("C4 d_r w_2 at r=R equals -2m/(pi R sin theta)", sp.simplify(val+2*m/(sp.pi*R*sp.sin(th_))) == 0)
val = sp.simplify(sp.diff(r*sp.sin(th_)*(1-R**2/r**2), r).subs(r, R))
rep("C4 d_r (rho(1-R^2/r^2)) at r=R equals 2 sin theta", sp.simplify(val-2*sp.sin(th_)) == 0)

# C5 (all numbers converted to mpf first; a double-precision power gave a spurious residual of 1e-16 in the first version)
res = mp.mpf(0)
for n_ in range(1, 9):
    a = mp.mpf(1); gam = a*(mp.sin(n_*mp.pi/2)-1j*mp.cos(n_*mp.pi/2))
    for _ in range(5):
        rr = mp.mpf(float(1+rng.random()*3)); ph = mp.mpf(float(rng.uniform(-np.pi, np.pi)))
        Z = rr*mp.expj(ph); theta = mp.pi/2-ph
        u = a*rr**(-n_)*mp.sin(n_*theta)
        F = lambda W: W+gam*W**(-n_)
        res = max(res, abs(mp.re(gam*Z**(-n_))-u), abs(F(-mp.conj(Z))+mp.conj(F(Z))))
rep("C5 gamma_n = a_n (sin(n pi/2) - i cos(n pi/2)) gives u', and Z+gamma_n Z^-n commutes with Z -> -conj(Z)", res < mp.mpf(10)**-25, "max residual "+mp.nstr(res, 3))
print(f"summary: {sum(ok)} of {len(ok)} checks passed")
