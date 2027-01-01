"""Independent test of the chain in A.4 in spherical symmetry (K != 0, no horizon):
 g = psi^4 delta, K = K_l nu nu + K_t gamma (compact support).  Jang equation for w = f_nu/sqrt(1+f_nu^2):
   w' + H w = (1-w^2) K_l + 2 K_t   (' = proper length derivative), gbar = dl^2/(1-w^2) + A^2 dOmega.
 (T1) equality 16 pi m = int(|D^2u|^2/|Du| + R|Du|) for u = h(l) cos(theta) (all level sets are discs) -> normalization of [HKK, Thm 1.2], k=0
 (T2) Schoen-Yau identity: R_gbar = 16pi(mu - J(w)) + |h-K|^2 + 2|q|^2 - 2 div q
 (T3) inequality of (I5): 16 pi m >= 1/4 int |D^2u|^2/|Du| + int rho_* |Du|, rho_* = 16 pi (mu-|J|)."""
import numpy as np
from scipy.integrate import solve_ivp
PI = np.pi
def run(m, wd, amp, seed, sup=3.0):
    rng = np.random.default_rng(seed); c1, c2 = rng.uniform(-1,1,2)
    psi = lambda r: 1 + m/(2*np.sqrt(r*r+wd*wd)); dpsi = lambda r: -m*r/(2*(r*r+wd*wd)**1.5)
    lap = lambda r: -3*m*wd*wd/(2*(r*r+wd*wd)**2.5)
    bump = lambda r: np.where(r < sup*wd, np.exp(-1/np.clip(1-(r/(sup*wd))**2, 1e-12, None)), 0)*np.e
    Kt = lambda r: amp*c1*bump(r); Kl = lambda r: Kt(r) + amp*c2*(r/wd)**2*bump(r)    # regular at 0: Kl-Kt = O(r^2)
    H = lambda r: 2*psi(r)**-3/r*(psi(r)+2*r*dpsi(r)); A = lambda r: psi(r)**2*r
    def rhs(r, y): return psi(r)**2*(-H(r)*y[0] + (1-y[0]**2)*Kl(r) + 2*Kt(r))
    N = 6000; rmax = 4000*wd; r = np.concatenate([np.linspace(1e-4*wd, 6*wd, N), np.geomspace(6*wd, rmax, N)[1:]])
    w0 = (Kl(0.)+2*Kt(0.))/3*psi(0.)**2*r[0]
    sol = solve_ivp(rhs, (r[0], rmax), [w0], t_eval=r, rtol=1e-11, atol=1e-13, method='DOP853'); w = sol.y[0]; assert np.max(np.abs(w)) < 1
    W = lambda x: np.interp(x, r, w)
    # harmonic function: variables h, F = A^2 dh/dlbar ; dlbar/dr = psi^2/sqrt(1-w^2)
    sW = solve_ivp(lambda x, y: [rhs(x, [y[0]])[()] if np.ndim(rhs(x,[y[0]]))==0 else rhs(x,[y[0]]), y[2]/A(x)**2*psi(x)**2/np.sqrt(1-y[0]**2), 2*y[1]*psi(x)**2/np.sqrt(1-y[0]**2)],
                   (r[0], rmax), [w0, r[0], A(r[0])**2/(psi(r[0])**2/np.sqrt(1-w0**2))], t_eval=r, rtol=1e-11, atol=1e-13, method='DOP853')
    w, h, F = sW.y; q2 = 1-w*w; lam = psi(r)**2/np.sqrt(q2); a = A(r); hp = F/a**2          # hp = dh/dlbar
    sc = h[-1]/(a[-1]) ; 
    # normalise: h ~ r at infinity: h = c (r - m/2 + O(1/r)) , use derivative d h/dr at rmax
    c = (hp*lam)[-1]; h, hp = h/c, hp/c
    app = lambda f: np.gradient(f, r, edge_order=2)/lam
    dA = (psi(r)**2 + 2*r*psi(r)*dpsi(r))/lam                                                    # dA/dlbar
    wr = np.array([rhs(x,[y]) for x,y in zip(r,w)]).ravel(); dlam = 2*dpsi(r)/psi(r)*lam + lam*w*wr/q2
    d2psi = lap(r) - 2*dpsi(r)/r; num = psi(r)**2+2*r*psi(r)*dpsi(r); dnum = 2*psi(r)*dpsi(r)+2*psi(r)*dpsi(r)+2*r*dpsi(r)**2+2*r*psi(r)*d2psi
    ddA = (dnum/lam - num*dlam/lam**2)/lam; Rb = -4*ddA/a + 2*(1-dA**2)/a**2
    hpp = 2*h/a**2 - 2*dA*hp/a
    x, wx = np.polynomial.legendre.leggauss(60); 
    Hs2 = (hpp[:,None]*x)**2 + 2*((hp/a - dA*h/a**2)[:,None])**2*(1-x**2) + 2*((-h/a**2 + dA*hp/a)[:,None]*x)**2
    G = np.sqrt((hp[:,None]*x)**2 + (h/a)[:,None]**2*(1-x**2)); 
    I_h = 2*PI*np.sum(wx*Hs2/G,1)*a**2*lam; I_g = 2*PI*np.sum(wx*G,1)*a**2*lam
    trap = lambda f: np.sum((f[1:]+f[:-1])/2*np.diff(r))
    Rg = -8*psi(r)**-5*lap(r); trK = Kl(r)+2*Kt(r); K2 = Kl(r)**2+2*Kt(r)**2; mu16 = Rg + trK**2 - K2
    dl = lambda f: np.gradient(f, r, edge_order=2)/psi(r)**2; J8 = H(r)*(Kl(r)-Kt(r)) - 2*dl(Kt(r))
    # Schoen-Yau: h_ll = w'/(1-w^2)... : graph second fundamental form, components w.r.t. unit nu: D^2f/sqrt(1+f'^2): f'=w/sqrt(1-w^2), f''=w'/(1-w^2)^1.5 -> h_ll = w'/(1-w^2); h_t = H w/2
    wl = wr/psi(r)**2; hll = wl/q2; ht = H(r)*w/2; q = (hll-Kl(r))*w                                  # q_l
    # |h-K|^2_gbar: gbar^{ll} = 1-w^2 ;  |q|^2 = (1-w^2) q_l^2 ; div_gbar q = (1/(A^2 lam)) d/dr (A^2 lam * gbar^{rr} q_r)
    hk2 = (q2*(hll-Kl(r)))**2 + 2*(ht-Kt(r))**2; qbar = np.sqrt(q2)*q; divq = np.gradient(a**2*qbar, r, edge_order=2)/(a**2*lam)
    SY = mu16 - 2*J8*w + hk2 + 2*qbar**2 - 2*divq; k = (r > 0.05*wd) & (r < 5.5*wd)
    err = np.max(np.abs(SY-Rb)[k])/np.max(np.abs(Rb)[k])
    T1 = trap(I_h + Rb*I_g); rho = mu16 - 2*np.abs(J8); T3 = 0.25*trap(I_h) + trap(rho*I_g)
    return 16*PI*m, T1, err, T3, np.max(np.abs(w)), np.min(rho[r<3*wd])
strict = []
for (m, wd, amp, seed, sup) in [(0.3,1,.25,2,1.4), (0.3,1,.3,7,1.4), (0.1,1,.1,9,1.4), (0.05,1,0,0,3), (0.05,1,.15,1,3), (0.3,1,.3,2,3), (0.3,1,.45,3,3), (0.5,1,.5,4,3), (0.02,1,.4,5,3), (0.3,1,.06,2,1.4), (0.3,1,.06,7,1.4), (0.3,1,.08,9,1.4), (0.6,1,.12,11,1.6)]:
    M, T1, e, T3, wm, rm = run(m, wd, amp, seed, sup)
    print('m=%.2f amp=%.2f max|w|=%.3f  16 pi m=%.5f  int(|D2u|^2/|Du|+R|Du|)=%.5f  SY rel.err %.1e   rhs of (I5)=%.5f  (min rho_*=%.3f)' % (m, amp, wm, M, T1, e, T3, rm))
    strict = strict + [amp] if rm > 0 else strict
    assert abs(T1/M-1) < 5e-3 and e < 2e-3 and T3 <= M*(1+1e-3)
print('examples with rho_* > 0 everywhere (amplitudes of K):', strict); assert sum(x > 0 for x in strict) >= 2
print('PASS')
