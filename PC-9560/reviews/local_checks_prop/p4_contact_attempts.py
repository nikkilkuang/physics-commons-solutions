"""p4: attempts to produce a hull T that TOUCHES S, i.e. counterexamples to Prop. 4.4 with (h4) dropped or only localised.
Model near T:  g = dt^2 + C(t)^2 h_T,  T = {t = 0} closed, area A0, flat on a disc.  X0 = C(t)^{-2} d/dt is divergence free, |X0| <= 1, X0 = normal on T,
so T has least area among nearby enclosing surfaces (calibration).  S = {t = -w(rho)} below T, touching T at q = {rho = 0}, with mean curvature H_S = h (0 < h < 3):
      alpha' = h - 2 (C'/C) cos(alpha) - sin(alpha)/(C rho),  rho' = cos(alpha)/C,  t' = -sin(alpha)     (derived by the referee; alpha = angle of S with T).
S can only leave T (it must: |S| >= 12 >> A0) if alpha reaches pi/2 at some rho_sep, and T must contain the disc of radius rho_sep, so A0 >= pi rho_sep^2.
R = -4C''/C - 2C'^2/C^2 on the flat disc.   Units: A0 = 1 at the end (all quantities scale invariant).
 (i)  C = cosh(m t):              R very negative right next to S.  How large must kappa^2 A0 be for contact?
 (ii) C = 1 for |t| <= rho0, cosh(m(|t|-rho0)) beyond: R very negative only at distance > rho0 from T and S, any m.
 (iii) non-flat T: K_T arbitrary subject to (h2) for the discs of S ~ discs of T (linearised separation, R >= -kappa^2): growth of w."""
import numpy as np, sys
def shoot(h, C, dC, rho_max, ds0=1e-3, w_stop=None):
    """RK4 in arclength; returns rho at alpha = pi/2 (or nan), the depth w there, and the largest value of 3.5 pi |D|/l^2 on S (h2)"""
    s = 1e-6; y = np.array([s, -h*s*s/4, h*s/2, np.pi*s*s]); iso = 0.0   # rho, t, alpha, area of the disc of S
    def rhs(y):
        r, t, a, A = y; c = C(t)
        return np.array([np.cos(a)/c, -np.sin(a), h-2*dC(t)/c*np.cos(a)-np.sin(a)/(c*r), 2*np.pi*c*r])
    n = 0
    while y[0] < rho_max and n < 400000:
        ds = min(ds0, 0.2*y[0]+1e-7); k1 = rhs(y); k2 = rhs(y+ds/2*k1); k3 = rhs(y+ds/2*k2); k4 = rhs(y+ds*k3)
        yn = y+ds/6*(k1+2*k2+2*k3+k4); n += 1
        iso = max(iso, 3.5*np.pi*yn[3]/(2*np.pi*C(yn[1])*yn[0])**2)
        if yn[2] >= np.pi/2: return yn[0], -yn[1], iso
        y = yn
    return np.nan, -y[1], iso
print('(i) R very negative next to S:  contact example,  m = 1 before scaling')
print('      h/m        rho_sep*m   w_sep*m   (h2) ratio   H_S sqrt(A0)   kappa^2 A0 (= 6 m^2 pi rho_sep^2)   required by (h5): <= 0.0125')
rows = []
for h in (1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6, 1e-7):
    r, w, iso = shoot(h, np.cosh, np.sinh, 60.0, 2e-3)
    A0 = np.pi*r*r; rows.append((h*A0**0.5, 6*A0)); print(f'   {h:9.1e}  {r:11.4f}  {w:8.4f}  {iso:9.4f}   {h*A0**0.5:12.4e}   {6*A0:14.2f}')
x = np.log([a for a, _ in rows][::-1]); y = np.array([b for _, b in rows][::-1])
target = 3*np.sqrt(1e-9)
print(f'   for H_S sqrt(A0) = 3 sqrt(1e-9) = {target:.2e} (largest value allowed by (h1),(h5)): kappa^2 A0 needed ~ {np.interp(np.log(target), x, y):.0f}, i.e. {np.interp(np.log(target), x, y)*80:.1e} times the bound of (h5)')
print('(ii) R very negative only beyond rho0 = 36 sqrt(A0) (A0 = 1, H_S = 9.5e-5):')
rmax = 1/np.sqrt(np.pi)
for m in (1.0, 1e2, 1e4):
    C = lambda t, m=m: np.cosh(min(m*max(abs(t)-36, 0), 300)); dC = lambda t, m=m: np.sign(t)*m*np.sinh(min(m*max(abs(t)-36, 0), 300))
    r, w, iso = shoot(target, C, dC, rmax, 1e-3)
    print(f'   m = {m:7.0e}: S leaves T: {not np.isnan(r)};  separation at rho = {rmax:.3f} (|disc| = A0): w = {w:.2e} sqrt(A0)  (needed to feel the far region: 36)')
print('(iii) linearised separation  (f w\')\' = (-f\'\' + kappa^2 f/2) w + h f  on T, K_T = -f\'\'/f, constraint (h2): f^2 >= 1.75 F, F = int f <= A0/(2 pi)')
best = 0; rng = np.random.default_rng(1)
kap2 = 1/80; h = target
for trial in range(3000):
    n = 400; u = np.linspace(0, rng.uniform(0.3, 2.5), n+1); du = u[1]-u[0]
    fp = 1+np.cumsum(rng.normal(0, rng.uniform(0, 0.6), n+1)*np.exp(-u/rng.uniform(0.05, 1)))*rng.uniform(0, 1); fp[0] = 1
    if trial == 0: fp = np.where(u < 0.02, 1.0, 0.8751)                    # sharpest cone allowed by (h2)
    f = np.zeros(n+1); F = np.zeros(n+1)
    for i in range(n):
        f[i+1] = f[i]+fp[i]*du; F[i+1] = F[i]+0.5*(f[i]+f[i+1])*du
        if f[i+1]**2 < 1.75*F[i+1]: f[i+1] = np.sqrt(1.75*F[i+1])           # stay admissible for (h2)
    w = np.zeros(n+1); y_ = 0.0; stop = n
    g = np.diff(f)/du                                                      # f' on the cells
    for i in range(1, n+1):
        y_ += h*0.5*(f[i-1]+f[i])*du + 0.5*kap2*0.5*(f[i-1]+f[i])*w[i-1]*du
        if i >= 2: y_ += -(g[i-1]-g[i-2])*w[i-1]
        w[i] = w[i-1]+y_/(0.5*(f[i-1]+f[i]))*du
        if 2*np.pi*F[i] >= 1 or w[i] < 0: stop = i; break
    best = max(best, np.max(w[:stop+1]))
print(f'   3000 random admissible profiles and the extremal cone: largest separation w/sqrt(A0) on a disc of area A0: {best:.2e}   (S has to leave T, i.e. w ~ 1, for a contact example)')
