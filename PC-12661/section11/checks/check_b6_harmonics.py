"""Proposition B.6(a) with the true oscillating f, on another surface and by another method than check_b6_direct.py (numerical support, not part
of the proof).  Program of reviewer G (reviews/round3_G_scripts/crossing.py), here with a driver.

Surface: {|Z| >= 1, Re Z >= 0}, flat q; the arcs [15, 36] and [92, 113] (degrees, on |Z| = 1) are glued, the arcs [0, 6], [45, 56], [171, 180] belong to
the axis, the rest of |Z| = 1 is sigma (Neumann).  So O-hat is an annulus.  For f = 0 rho_bar has one critical point x_1, at |Z(x_1)| = 1.198.
R_0 = 1.01, R = 4.1 R_0, N = 1, f = T p (1 - s (1 - cos 2n theta)/2) for R_0 <= r <= R with p = 1 - exp(1 - 1/x), s = exp(-1/(20 x)),
x = (r - R_0)/(R - R_0); f = T for r <= R_0, f = 0 for r >= R.  So f is smooth on r <= R and vanishes on r = R, as in (2.5).
Method: rho_bar = sum u_m(r) sin(m theta) in the ring; the harmonics m_0 + 2 n k decouple into blocks; Cayley steps in log r from r = R to R_0 for the
Dirichlet-to-Neumann map; hat functions on |Z| = 1.  No averaging and no finite elements in the ring.
Expected (Steps 3, 4 of the proof): for T = 1 and large n the critical point is outside r = R; for small T it is inside.
"zero at r/R" is a zero of dZbar/dZ, computed from the series in r > R; a value < 1 belongs to the continuation of this series and is not a critical point.
Run: python3 check_b6_harmonics.py                      (all cases below, 1 min)
     python3 check_b6_harmonics.py n K nsteps T1 T2 ... (K = pairs of harmonics per block)"""
import numpy as np, sys, time, subprocess
if len(sys.argv) == 1:                                       # driver
    ok = []
    def chk(name, c): ok.append(bool(c)); print(("PASS " if c else "FAIL ")+name, flush=True)
    def call(*a):
        out = subprocess.run([sys.executable, __file__, *map(str, a)], capture_output=True, text=True).stdout; print(out, end='', flush=True); res = {}
        for l in out.splitlines():
            if l.startswith('T='): res[float(l[2:].split()[0])] = (int(l.split('plane):')[1].split(';')[0])//2, float(l.split('r/R=')[1].split(',')[0]))
        return res
    c = call('control'); a = call(180, 8, 800, .95, 1, 2); b = call(180, 12, 800, 1); d = call(360, 5, 900, .4, 1)
    chk("n = 180: no critical point in r > R for T = 0.95, one for T = 1 and T = 2", [a[t][0] for t in (.95, 1, 2)] == [0, 1, 1])
    chk("n = 360: no critical point in r > R for T = 0.4, one for T = 1", [d[t][0] for t in (.4, 1)] == [0, 1])
    chk("n = 180, T = 1: same position with 12 instead of 8 pairs of harmonics to 2e-4", abs(a[1][1]-b[1][1]) < 2e-4)
    print("ALL PASS" if all(ok) else "SOME FAILED"); sys.exit(0)
CONTROL = sys.argv[1] == 'control'
if CONTROL: sys.argv[1:] = ['24', '2', '10']
n, K, NS = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); Ts = [float(t) for t in sys.argv[4:]]
R0 = float(__import__('os').environ.get('R0', '1.01')); R = 4.1*R0; eta = .05; L = np.log(R/R0); NQ = 8192
modes = np.array([[2*n*(j//2+j%2)+(-1)**j*0+(m0 if j % 2 == 0 else -m0) for j in range(2*K)] for m0 in range(1, n)]+[[n*(2*j+1) for j in range(2*K)]]+[[2*n*(j+1) for j in range(2*K)]])
nb, sz = modes.shape; J = modes[:, :, None]; Kk = modes[:, None, :]; dm = np.abs(J-Kk); sm = J+Kk; sg = np.sign(J-Kk)
okd, oks = dm % (2*n) == 0, sm % (2*n) == 0; qd, qs = dm//(2*n), sm//(2*n); qmax = max(qd.max(), qs.max())
psi = (np.arange(NQ)+.5)*2*np.pi/NQ; cpsi, spsi = np.cos(psi), np.sin(psi); hpsi = np.exp(-1j*np.pi/NQ*np.arange(qmax+1))
def prof(r):
    x = max((r-R0)/(R-R0), 1e-9); g = np.exp(1-1/x); s = np.exp(-eta/x); return 1-g, -g/x**2/(R-R0), s, s*eta/x**2/(R-R0)
def coef(r, T):                                              # Fourier coefficients of E=1/A_ss (even) and F=A_sth/A_ss (odd)
    p, dp, s, ds = prof(r); c = (1-cpsi)/2; fr = T*(dp*(1-s*c)-p*ds*c); ft = -T*p*s*n*spsi/r          # f_theta/r = -T p s n sin(2n th)/r
    D = np.sqrt(1+fr**2+ft**2); den = 1+ft**2; e = np.fft.rfft(D/den)[:qmax+1]*hpsi/NQ; f = np.fft.rfft(-fr*ft/den)[:qmax+1]*hpsi/NQ; return e.real, -f.imag
kd = modes[:, :, None].astype(float); kr = modes[:, None, :].astype(float); I2 = np.eye(2*sz)[None]
def ham(r, T):
    e, f = coef(r, T); a, b = np.where(okd, e[np.where(okd, qd, 0)], 0), np.where(oks, e[np.where(oks, qs, 0)], 0)
    fa, fb = np.where(okd, sg*f[np.where(okd, qd, 0)], 0), np.where(oks, f[np.where(oks, qs, 0)], 0); Fsc = fa+fb
    H = np.empty((nb, 2*sz, 2*sz)); H[:, :sz, :sz] = -Fsc*kr; H[:, :sz, sz:] = a-b; H[:, sz:, :sz] = kd*(a+b)*kr; H[:, sz:, sz:] = kd*Fsc.transpose(0, 2, 1); return H
def grid():                                                  # graded towards both ends
    t = np.linspace(0, 1, NS+1); return L*(t-.9*np.sin(2*np.pi*t)/(2*np.pi))
def ring(T):
    Lam = np.zeros((nb, sz, sz)); ii = np.arange(sz); Lam[:, ii, ii] = modes; g = np.zeros((nb, sz, 1)); g[0, 0, 0] = 2*R; P = np.broadcast_to(np.eye(sz), Lam.shape).copy(); q = np.zeros_like(g); s = grid()
    if T == 0: s = np.array([0., L]); 
    for i in range(len(s)-1, 0, -1):
        h = s[i]-s[i-1]
        if T == 0:
            ch, sh = np.cosh(h*np.minimum(modes, 200)), np.sinh(h*np.minimum(modes, 200)); C = np.zeros((nb, 2*sz, 2*sz)); C[:, ii, ii] = ch; C[:, sz+ii, sz+ii] = ch; C[:, ii, sz+ii] = -sh/modes; C[:, sz+ii, ii] = -sh*modes
        else: H = ham(R0*np.exp((s[i]+s[i-1])/2), T)*h/2; C = np.linalg.solve(I2+H, I2-H)
        X, Y, Zz, W = C[:, :sz, :sz], C[:, :sz, sz:], C[:, sz:, :sz], C[:, sz:, sz:]; G = np.linalg.inv(X-Y@Lam); Ln = -(Zz-W@Lam)@G
        Yg = Y@g; g = W@g+Ln@Yg; P = P@G; q = q-P@Yg; Lam = (Ln+Ln.transpose(0, 2, 1))/2
    return Lam, g, P, q
# surface: hat functions on |Z|=1 with M nodes
M = 540; mul = M//180; hh = np.pi/M; Kf = 4*M; k = np.arange(1, Kf+1); th = np.arange(M+1)*hh
S = (2/np.pi)*np.sin(np.outer(k, th[1:-1]))*(4*np.sin(k*hh/2)**2/(k**2*hh))[:, None]
par = list(range(M+1)); zero = np.zeros(M+1, bool)
def find(i):
    while par[i] != i: i = par[i]
    return i
a, b, c, d = (mul*t for t in (15, 36, 92, 113)); zero[:6*mul+1] = True; zero[M-9*mul:] = True; zero[45*mul:56*mul+1] = True
for j in range(b-a+1):
    x, y = find(a+j), find(d-j)
    if x != y: par[x] = y
root = np.array([find(i) for i in range(M+1)]); zr = np.zeros(M+1, bool)
for i in range(M+1):
    if zero[i]: zr[root[i]] = True
fr = sorted({r for r in root if not zr[r]}); ix = {r: i for i, r in enumerate(fr)}; TT = np.zeros((M-1, len(fr)))
for i in range(1, M):
    if root[i] in ix: TT[i-1, ix[root[i]]] = 1
ST = S@TT
def solve(T):
    Lam, g, P, q = ring(T); s0 = np.log(R0); Kd = modes[:, :, None]*np.eye(sz)[None]; ex = np.exp(-modes*s0)[:, :, None]
    Ri = np.linalg.inv(Kd+Lam); Rf0 = Ri@(Kd-Lam); tau0 = Ri@g; Rf = ex*Rf0*ex.transpose(0, 2, 1); tau = ex*tau0; In = np.linalg.inv(np.eye(sz)[None]+Rf)
    L1 = Kd@(np.eye(sz)[None]-Rf)@In; g1 = 2*Kd@In@tau
    LS = k[:, None]*ST; rhs = np.zeros(Kf)
    for bl in range(nb):
        m = modes[bl]; ok = m <= Kf; mm = m[ok]-1; LS[mm] = L1[bl][np.ix_(ok, ok)]@ST[mm]; rhs[mm] = g1[bl][ok, 0]
    A = ST.T@LS; x = np.linalg.solve(A, ST.T@rhs); c1 = ST@x
    v = np.where(modes <= Kf, c1[np.minimum(modes, Kf)-1], 0)[:, :, None]; beta = In@(v-tau); bh = ex*beta; uR0 = Rf0@bh+tau0+bh; uR = (P@uR0+q)[:, :, 0]
    m = modes.ravel(); c = uR.ravel()/R; o = np.argsort(m); m, c = m[o], c[o]; c[0] -= 1; return m, c, np.abs(A-A.T).max(), (TT@x).max()
def analyse(m, c):
    keep = m <= 400; m, c = m[keep].astype(float), c[keep]; gam = -(1j)**((m+1) % 4)*c
    D = lambda z: 1-np.exp(-np.outer(np.log(z), m+1))@(m*gam); D2 = lambda z: np.exp(-np.outer(np.log(z), m+2))@(m*(m+1)*gam)
    ph = np.linspace(-np.pi, np.pi, 4001); v = D(1.0002*np.exp(1j*ph)); w = np.unwrap(np.angle(v)); nz = -round((w[-1]-w[0])/2/np.pi)
    z = np.array([np.exp(1j*np.arctan2(1.0096, .6457))])
    for _ in range(60):
        st = D(z)/D2(z); z = z-st*min(1, .05/abs(st[0]))
    return nz, z[0], abs(D(z))[0]
if __name__ == "__main__" and CONTROL:                        # f = 0: critical point from the expansion on |Z| = 1
    A = ST.T@(k[:, None]*ST); x = np.linalg.solve(A, 2*ST[0]); c1 = ST@x; c1[0] -= 1; kk = k[:600].astype(float); gam = -(1j)**((k[:600]+1) % 4)*c1[:600]; z = .6457+1.0096j
    for _ in range(40): e = np.exp(-np.log(z)*(kk+1)); z = z-(1-(e*kk*gam).sum())/((e/z*kk*(kk+1)*gam).sum())
    print(f"f = 0: critical point at |Z(x_1)| = {abs(z):.5f}, |Z(x_1)|/R_0 = {abs(z)/R0:.4f}")
elif __name__ == "__main__":
    t0 = time.time(); print(f"n={n} K={K} steps={NS} R0={R0} R={R:.4f} blocks {nb} x {sz}, largest mode {modes.max()}")
    for T in Ts:
        m, c, asy, mx = solve(T); nz, z, rs = analyse(m, c)
        print(f"T={T:<7g} zeros of dZbar/dZ in r>R (doubled plane): {nz};  zero at r/R={abs(z):.5f}, angle {np.degrees(np.angle(z)):.3f} (residual {rs:.0e});  max rhobar on core/(pi R)={mx/np.pi/R:.4f}  asym {asy:.0e}  ({time.time()-t0:.0f} s)", flush=True)
