"""Independent numerical test of (30c): integrate TOV + Hartle first and second order (rigid), using the l=2 system
re-derived in derive_hartle.py/compare25.py, and compute Qbar = -M Q2 / J1^2 by matching to the exterior
(h, v) = Kerr particular + delta (h_D, v_D).  Units G=c=1, densities include no 4 pi.
Compare with the lower bound 1 + 9(1+C)(1-2C)^2/(50C), C = max m/r; also track the barrier (30d)."""
import numpy as np
from scipy.integrate import solve_ivp, quad
import sys

PI4 = 4*np.pi

def A_T(C):
    I1 = 30*quad(lambda x: x**2*(1-x)**2/(1-2*C*x), 0, 1, epsabs=1e-14, epsrel=1e-13)[0]
    I2 = 30*quad(lambda x: x**2*(1-x)**2/(1-2*C*x)**2, 0, 1, epsabs=1e-14, epsrel=1e-13)[0]
    b = 1-2*C
    return I1/b, -I2/(2*b)

def Zbar(c):
    return 3*c-24*c**2/5-96*c**3/25-128*c**4/25

PFLOOR = 0.0
def solve(rho_of_p, pc, rtol=1e-11):
    """state: m, p, lnN(raw), wb, y2=r^4 j wb', hP, vP, hH, vH ; integrate in x=ln r"""
    rhoc = rho_of_p(pc)
    r0 = 1e-5/np.sqrt(rhoc)
    m0 = PI4/3*rhoc*r0**3
    def rhs(x, y):
        r = np.exp(x)
        m, p, nu, wb, y2, hP, vP, hH, vH = y
        pp = max(p, 0.0)
        rho = rho_of_p(pp)
        c = m/r; z = PI4*r**2*pp; t = PI4*r**2*rho
        b = 1-2*c; d = c+z; Y = t+z
        dm = PI4*r**3*rho          # r dm/dr
        dp = -(rho+pp)*d/b         # r dp/dr
        dnu = 2*d/b                # r dnu/dr (nu = log g_tt magnitude, raw)
        j = np.exp(-nu/2)*np.sqrt(b)
        dwb = y2/(r**3*j)          # r dwb/dr
        dy2 = 4*r**3*j*Y*wb/b      # r dy2/dr
        wbp = y2/(r**4*j)
        K = r**4*j**2*wbp**2/36
        S2 = 2/3*r**2*j**2*Y*wb**2/b
        S = 6*K+S2
        gam = -2*d/b+(Y-2*c)/d
        dhP = gam*hP+2*vP/d+(d/b)*S+(S-12*K)/(2*d)
        dvP = 2*(d/b)*hP-(1+d/b)*S
        dhH = gam*hH+2*vH/d
        dvH = 2*(d/b)*hH
        return [dm, dp, dnu, dwb, dy2, dhP, dvP, dhH, dvH]
    def surf(x, y):
        return y[1] - PFLOOR*pc
    surf.terminal = True; surf.direction = -1
    d2 = PI4/3*(rhoc+3*pc)
    y0 = [m0, pc, 0.0, 1.0, 0.0, 0.0, 0.0, r0**2, d2*r0**4/2]
    # first-order start: wb'' ~ (16 pi/5)(rho+p) wb r  -> y2 ~ r^4 * (16pi/5)(rhoc+pc) r
    y0[4] = r0**4*(16*np.pi/5)*(rhoc+pc)*r0
    sol = solve_ivp(rhs, [np.log(r0), np.log(r0)+40], y0, method='DOP853', rtol=rtol, atol=1e-300,
                    events=surf, dense_output=True, max_step=0.02)
    if len(sol.t_events[0]) == 0:
        raise RuntimeError(sol.message)
    xe = sol.t_events[0][0]; ye = sol.y_events[0][0]
    R = np.exp(xe); M = ye[0]
    # max m/r and barrier diagnostics along the solution
    xs = np.linspace(np.log(r0)+1e-9, xe, 4000)
    Ys = sol.sol(xs)
    rs = np.exp(xs); cs = Ys[0]/rs; zs = PI4*rs**2*np.maximum(Ys[1], 0)
    C = cs.max()
    rhos = np.array([rho_of_p(max(pv, 0)) for pv in Ys[1]])
    pratio = np.max(np.maximum(Ys[1], 0)/rhos)
    lo = cs <= 0.25
    bar1 = np.max(zs[lo]-Zbar(cs[lo])) if lo.any() else -1
    hi = ~lo
    Hs = 3*(cs+zs)/((3*cs+zs)*np.sqrt(1-2*cs))
    bar2 = np.max(Hs[hi]-93*np.sqrt(2)/56) if hi.any() else -1
    # normalise j to exterior: j_true = j_raw * lam, lam = exp((nu_raw(R) - ln(1-2M/R))/2)
    m, p, nu, wb, y2, hP, vP, hH, vH = ye
    lam = np.exp((nu-np.log(1-2*M/R))/2)
    J = lam*y2/6                    # J1 = r^4 j wb'/6 at R with true j
    hP, vP = lam**2*hP, lam**2*vP   # particular scales with j^2
    K = J**2/R**4
    hK, vK = K*(1+R/M), K
    Cs = M/R
    A, T = A_T(Cs)
    hD, vD = A/R**3, Cs*T/R**3
    # hP + l hH = hK + delta hD ; vP + l vH = vK + delta vD
    Mat = np.array([[hH, -hD], [vH, -vD]]); rhs_ = np.array([hK-hP, vK-vP])
    l, delta = np.linalg.solve(Mat, rhs_)
    Qbar = 1+M*delta/J**2
    bound = 1+9*(1+C)*(1-2*C)**2/(50*C)
    bound30a = 1+2*(1-2*C)**2/(25*C)
    return dict(M_R=M/R, C=C, Qbar=Qbar, bound=bound, bound30a=bound30a, pmax_over_rho=pratio, bar1=bar1, bar2=bar2)

if __name__ == '__main__':
    out = []
    def report(name, res):
        ok = res['Qbar'] > res['bound']
        print(f"{name:40s} M/R={res['M_R']:.5f} C={res['C']:.5f} Qbar={res['Qbar']:.6f} bound30c={res['bound']:.6f} "
              f"ratio-1={(res['Qbar']-1)/(res['bound']-1):.3f} p/rho max={res['pmax_over_rho']:.3f} "
              f"barrier1={res['bar1']:.2e} barrier2={res['bar2']:.2e} {'OK' if ok else 'VIOLATION'}", flush=True)
    # constant density
    for pc in []:
        report(f'const density pc/rho={pc}', solve(lambda p: 1.0, pc))
    # causal linear rho = p + 1
    for pc in []:
        report(f'rho=p+1 pc={pc}', solve(lambda p: p+1.0, pc))
    # Newtonian-type polytropes p = K rho^(1+1/n) (rho = energy density), K=1
    for n in [0.5, 1.0, 1.5, 2.5]:
        G = 1+1/n
        for pc in [1e-3, 0.05, 0.3]:
            rho = lambda p, G=G: (p)**(1/G) if p > 0 else 0.0
            # surface density zero: use rho floor tiny to keep rho>0 in interior
            PFLOOR = 1e-12
            globals()['PFLOOR'] = 1e-12
            try:
                report(f'polytrope n={n} pc={pc}', solve(lambda p, G=G: max(p, 1e-300)**(1/G), pc, rtol=1e-10))
            except Exception as ex:
                print('polytrope fail', n, pc, ex)
            globals()['PFLOOR'] = 0.0
    # stiff core p=rho joined to constant density: rho = max(p, 1)
    for pc in [1.2, 2, 5, 20]:
        report(f'rho=max(p,1) pc={pc}', solve(lambda p: max(p, 1.0), pc))
    # rho = max(p, 1) + small envelope: two density layers
    for (pc, rho2, pt) in [(1.0, 0.2, 0.05), (1.0, 0.05, 0.02), (0.8, 0.3, 0.2), (1.0, 0.5, 0.3)]:
        report(f'two-layer pc={pc} rho2={rho2} pt={pt}', solve(lambda p, rho2=rho2, pt=pt: 1.0 if p > pt else rho2, pc))
