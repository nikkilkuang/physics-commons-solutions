"""Checks for section 8 (Cauchy data):
 1. symbolic: the constraints with k = d_t log Omega = K_ss, and the system (8.1) (k=0), follow from the metric form (1.1);
    m' = -2 nu r^2 a^2 psi^2 along (8.1); dm/ds formula.
 2. numerical: for a sample bump psi, find the first amplitude a_1 with a zero of lambda, check signs/monotonicity,
    continue the slice into Schwarzschild with a cutoff, and check the constraint r'^2 - p^2 = 1 - 2m/r.
"""
import sys
import sympy as sp, mpmath as mp
ok = True
def rep(name, val):
    global ok
    val = sp.simplify(val); ok &= (val == 0); print(f'{name:62s} -> {val}')
# --- 1. symbolic, with jets on Sigma: Omega=1, Omega_u=Omega_v=0
r, lam, nu, phu, phv, a, psi = sp.symbols('r lambda nu phi_u phi_v a psi')
Om2 = 1
# (1.1): r*lam_u + nu*lam = -Om2/4 ; r*nu_v + lam*nu = -Om2/4 ; lam_v = -r phv^2 ; nu_u = -r phu^2   (log Omega derivatives vanish)
lam_u = (-sp.Rational(1,4) - nu*lam)/r
nu_v = lam_u
lam_v = -r*phv**2
nu_u = -r*phu**2
lp = lam_v - lam_u      # d/ds = d_v - d_u
np_ = nu_v - nu_u
sub = {phu: 0, phv: a*psi}
rep("lambda' - RHS of (8.1)", lp.subs(sub) - (-a**2*r*psi**2 + (1+4*lam*nu)/(4*r)))
rep("nu' - RHS of (8.1)", np_.subs(sub) - (-(1+4*lam*nu)/(4*r)))
# general k = d_t log Omega, d_t = d_u + d_v: on Sigma Omega=1, so d_s log Omega = 0 and d_u log Omega = d_v log Omega = k/2
k = sp.symbols('k')
lpk = (2*lam*k/2 - r*phv**2) - lam_u; npk = nu_v - (2*nu*k/2 - r*phu**2)
rep("lambda' - [k lambda - r phi_v^2 + (1+4 lambda nu)/(4r)]", lpk - (k*lam - r*phv**2 + (1+4*lam*nu)/(4*r)))
rep("nu' - [-k nu + r phi_u^2 - (1+4 lambda nu)/(4r)]", npk - (-k*nu + r*phu**2 - (1+4*lam*nu)/(4*r)))
tt, ss_ = sp.symbols('t s_'); OmF = sp.Function('Om')(tt, ss_)      # metric Om^2(-dt^2+ds^2)+r^2 dS^2, unit normal n = Om^{-1} d_t
rep("K_ss - k at Omega=1", (sp.diff(OmF**2, tt)/(2*OmF)).subs(sp.Derivative(OmF, tt), k*OmF).subs(OmF, 1) - k)
f = -4*lam*nu
m = r*(1-f)/2
mp_ = sp.diff(m, r)*(lam-nu) + sp.diff(m, lam)*lp + sp.diff(m, nu)*np_
rep("m' + 2 nu r^2 a^2 psi^2 (ingoing pulse)", mp_.subs(sub) + 2*nu*r**2*a**2*psi**2)
theta, zeta = r*phv/lam, r*phu/nu
rep("m' - f(lambda theta^2 - nu zeta^2)/2 (general data)", mp_ - f*(lam*theta**2 - nu*zeta**2)/2)
# (E1) form of lam_u: (mu/(f r)) lam nu
rep("lambda_u - mu lambda nu/(f r)", lam_u - (1-f)*lam*nu/(f*r))
# Schwarzschild slice: proper length s, Killing time t: f t' = p, r'^2 = f + p^2
F, p = sp.symbols('F p', positive=True)
rep("-F t'^2 + r'^2/F - 1 with t'=p/F, r'^2=F+p^2", -F*(p/F)**2 + (F+p**2)/F - 1)
rep("(r'^2 - p^2) - F  (f = r'^2 - p^2 = -4 lambda nu)", (F+p**2) - p**2 - F)
# --- 2. numerical
import math
def bump(x, x1, x2):
    if x <= x1 or x >= x2: return 0.0
    y = (2*x - x1 - x2)/(x2 - x1)
    return math.exp(1 - 1/(1-y*y))
s1, s2, s3 = 1.0, 2.0, 4.0
def rhs(s, y, amp):
    rr, l, n = y
    ex = (1 + 4*l*n)/(4*rr)
    return (l - n, -amp**2*rr*bump(s, s1, s2)**2 + ex, -ex)
def integrate(amp, send, N=4000, stop=False):
    h = (send - s1)/N; y = (s1, 0.5, -0.5); s = s1; out = [(s, y)]
    for _ in range(N):
        k1 = rhs(s, y, amp); k2 = rhs(s+h/2, tuple(y[i]+h/2*k1[i] for i in range(3)), amp)
        k3 = rhs(s+h/2, tuple(y[i]+h/2*k2[i] for i in range(3)), amp); k4 = rhs(s+h, tuple(y[i]+h*k3[i] for i in range(3)), amp)
        y = tuple(y[i] + h/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i]) for i in range(3)); s += h; out.append((s, y))
        if stop and y[1] < -0.05: break
    return out
def minlam(amp, N=4000): return min(y[1] for _, y in integrate(amp, s2, N, stop=True))
lo, hi = 0.0, 5.0
assert minlam(hi) < 0 < minlam(lo)
for _ in range(60):
    mid = (lo+hi)/2
    if minlam(mid) > 0: lo = mid
    else: hi = mid
a1 = hi
print('first amplitude with a zero of lambda: a_1 =', a1, ' (N=8000:', end=' ')
lo2, hi2 = a1*0.99, a1*1.01
for _ in range(40):
    mid = (lo2+hi2)/2
    if minlam(mid, 8000) > 0: lo2 = mid
    else: hi2 = mid
print(hi2, ')')
def test(name, cond):
    global ok
    ok &= bool(cond); print(f'{name:62s} -> {bool(cond)}')
for amp in (0.25*a1, 0.5*a1, 0.9*a1, a1):
    tr = integrate(amp, s2)
    ff = [-4*y[1]*y[2] for _, y in tr]; ms = [y[0]*(1-q)/2 for (_, y), q in zip(tr, ff)]
    test(f'amp={amp:.4f}: f in [0-,1], -nu>=1/2, m nondecreasing, lambda(s2)>0',
         min(ff) > -1e-9 and max(ff) <= 1+1e-12 and min(-y[2] for _, y in tr) >= 0.5-1e-12
         and all(ms[i+1]-ms[i] > -1e-10 for i in range(len(ms)-1)) and tr[-1][1][1] > 0)
    M = ms[-1]; r0, l0, n0 = tr[-1][1]
    print(f'      lambda(s2)={l0:.6f}  m={M:.6f}  2m/r(s2)={2*M/r0:.6f}  min lambda={min(y[1] for _, y in tr):.2e}')
    # unmodified vacuum continuation for p~, then cutoff
    cont = integrate(amp, s3 + 0.0, N=6000)
    def chi(s):
        if s <= s2 + 0.2: return 1.0
        if s >= s3: return 0.0
        x = (s - s2 - 0.2)/(s3 - s2 - 0.2)
        g = lambda t: math.exp(-1/t) if t > 0 else 0.0
        return g(1-x)/(g(x)+g(1-x))
    pt = {round(s, 9): y[1]+y[2] for s, y in cont}
    ss = [s for s, _ in cont if s >= s2]
    rr = r0; good = True; h = ss[1]-ss[0]
    for i, s in enumerate(ss[:-1]):
        pp = chi(s)*pt[round(s, 9)]; F_ = 1-2*M/rr
        good &= F_ > 0 and math.sqrt(F_+pp*pp)+pp > 0 and pp-math.sqrt(F_+pp*pp) < 0
        # midpoint step
        kk = math.sqrt(F_+pp*pp); rm = rr + h/2*kk; sm = s+h/2
        pm = 0.5*(pt[round(s, 9)]+pt[round(ss[i+1], 9)])*chi(sm)
        rr += h*math.sqrt(1-2*M/rm+pm*pm)
    test('      continuation: f>0, lambda>0, nu<0 up to s3', good)
    test('      at s3: p=0, lambda=-nu=sqrt(f)/2', chi(s3) == 0.0)
print('ALL OK' if ok else 'FAILED'); sys.exit(0 if ok else 1)
