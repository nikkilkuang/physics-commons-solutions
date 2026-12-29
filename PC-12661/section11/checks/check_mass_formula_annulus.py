"""Mass formula (11.4) and Lemma B.3(c) on an orbit surface that is NOT a disc, end to end (numerical support, not part of a proof).

Written by a reviewer (fresh context, review round 2, `reviews/round2_D_scripts/annulus3.py`); only this header and the driver for the call
without arguments are new.
O = {rho > 0} minus the disc D_c = {|Z-p| < a}, p = 41/40, a = 9/40.  The circle dD_c is a circle of the axis, there is no sigma, so
O-hat is an annulus, and by (B3.1) there is exactly one critical point, of order 1.
q = e^{2v} |dZ|^2, b = e^v b0, b0 = rho near the arc of the axis, unit slope at dD_c;  v = m (1+r^2)^(-1/2) + (2/5) z (1+r^2)^-2, so the mass is m.
qbar = q + df^2 (N = 1), f = 0 for r >= R = 8.2, d_n f = 0 on the axis.  f vanishes to high order at r = R, so the mean curvature term at dB_R is zero.
Coordinates omega = (Z-c)/(Z+c) = exp(S + i phi); rho_bar = rho + u', u' by a spectral Galerkin method.
Note (added later): the circle is not a geodesic of q, so the metric q + b^2 dphi^2 of M is only Lipschitz there and its scalar curvature is O(1/t),
t = distance to the circle.  The formula holds all the same: e^U Rbar dV_gbar has a
bounded density with respect to the area of O (dV contains b = O(t)), and U, alpha are smooth up to the circle with alpha = 0 on it, so X is bounded and its flux there is 0.
Test 1:  16 pi m = I1 + I2 + 2P,  I1 = int e^U Rbar dV_gbar,  I2 = 2 int |grad U|^2 dx,  P = 4 pi^2 k rho_bar(x_c).
Test 2:  the two gradient lines that rise from x_c have limits c1, c2 of zbar^e with |c2-c1| = flux of rho_bar into dD_c.
Run: python3 check_mass_formula_annulus.py                     (all cases, 15 s, 3 processes)
     python3 check_mass_formula_annulus.py P NF T m            (one case; P, NF = numbers of modes)
"""
import sys
if len(sys.argv) == 1:
    import os, re, time, subprocess
    from concurrent.futures import ThreadPoolExecutor
    env = dict(os.environ, OPENBLAS_NUM_THREADS='3', OMP_NUM_THREADS='3'); t0 = time.time()
    cases = [(24, 61, .7), (30, 81, .7), (36, 105, .7), (30, 81, 1.5), (36, 105, 1.5), (42, 129, 1.5)]
    def go(c): return c, subprocess.run([sys.executable, os.path.abspath(__file__), str(c[0]), str(c[1]), str(c[2]), '0.3'], capture_output=True, text=True, env=env).stdout
    with ThreadPoolExecutor(3) as ex: res = list(ex.map(go, cases))
    ok = []; last = {}
    for c, o in res:
        n = len(re.findall('critical point Z', o)); d = float(re.search(r'difference=(\S+);', o)[1]); P2 = float(re.search(r'2P=(\S+)', o)[1]); W = float(re.search(r'max W on grid ([\d.]+)', o)[1])
        g = re.search(r'\|c2-c1\| = ([\d.]+),  flux of rho_bar into the axis circle = ([\d.]+)', o); a, b = float(g[1]), float(g[2])
        print(f"T = {c[2]}: modes {c[0]} x {c[1]}: critical points {n}, 2P = {P2:.5f}, I1 + I2 + 2P - 16 pi m = {d:.1e} (16 pi m = 15.0796);  |c2-c1| = {a:.6f}, flux into the circle = {b:.6f}")
        ok.append(n == 1 and abs(a-b) < 1e-3); last[c[2]] = d
    print("PASS" if all(ok) else "FAIL", "one critical point in every case, and |c2-c1| = flux to 1e-3")
    print("PASS" if abs(last[.7]) < 1e-5 and abs(last[1.5]) < 1e-4 else "FAIL", f"mass formula with the largest number of modes: {last[.7]:.1e} (T = 0.7), {last[1.5]:.1e} (T = 1.5)", f"   ({time.time()-t0:.0f} s)")
    sys.exit()
import warnings, numpy as np, sympy as sp; warnings.filterwarnings("ignore")
from numpy.polynomial.legendre import leggauss, Legendre
P, NF = int(sys.argv[1]), int(sys.argv[2]); T = float(sys.argv[3]); m = float(sys.argv[4]); n = 5
rho0, a = 41/40, 9/40; c = np.sqrt(rho0**2-a**2); Rb = 8.2; Sc = -np.log((rho0+a-c)/(rho0+a+c))
x, y = sp.symbols('x y', real=True); r2 = x*x+y*y; EPS = sp.Integer(int(sys.argv[5]) if len(sys.argv) > 5 else 100); De = ((x-sp.Rational(41, 40))**2+y*y-sp.Rational(81, 1600))*((x+sp.Rational(41, 40))**2+y*y-sp.Rational(81, 1600)); D = (x-sp.Rational(41, 40))**2+y*y-sp.Rational(81, 1600)
v = sp.Float(m)/sp.sqrt(r2+1)+sp.Rational(2, 5)*y/(1+r2)**2
b0 = x*D/(D+2*sp.Rational(9, 40)*x**2*2*sp.Rational(41, 40)/(r2+1)); b = sp.exp(v)*b0
Nw = (x+1)**2+y*y; aw = sp.sqrt(((x-1)**2+y*y)/Nw); cph = (r2-1)/Nw/aw; sph = 2*y/Nw/aw; Sx = sp.log(aw); ph0 = .6; eta0 = (1+np.cos(ph0))/2
f = sp.Float(T)*(1-(1+cph)/2/sp.Float(eta0))**n*(1+sp.Rational(2, 5)*sph)*(1+sp.Rational(3, 5)*Sx**2*(Sx+sp.log(9))**2)      # d_S f = 0 on both boundary circles, f = 0 for |phi| < ph0
def jet(F): return sp.lambdify((x, y), [F, sp.diff(F, x), sp.diff(F, y), sp.diff(F, x, 2), sp.diff(F, x, y), sp.diff(F, y, 2)], 'numpy', cse=True)
jv, jb, jf0 = jet(v), jet(b), jet(f)
def jf(X, Y):
    o = np.array(jf0(X, Y)); w = (X+1j*Y-1)/(X+1j*Y+1); return np.where((1+w.real/abs(w))/2 < eta0, o, 0.)
def zmap(S, ph):
    w = np.exp(S+1j*ph); return c*(1+w)/(1-w), 2*c*w/(1-w)**2          # Z, dZ/d(S+i phi)
def grad(gx, gy, Zx): return gx*Zx.real+gy*Zx.imag, -gx*Zx.imag+gy*Zx.real     # (d_S, d_phi)
def Amat(S, ph):
    Z, Zx = zmap(S, ph); F = jf(Z.real, Z.imag); V = jv(Z.real, Z.imag)[0]; fs, fp = grad(F[1], F[2], Zx)
    e = np.exp(-2*V)/abs(Zx)**2; W = np.sqrt(1+e*(fs**2+fp**2)); return W-e*fs*fs/W, W-e*fp*fp/W, -e*fs*fp/W
# GLL nodes
L = Legendre.basis(P); xi = np.concatenate(([-1.], np.sort(L.deriv().roots().real), [1.])); wg = 2/(P*(P+1)*L(xi)**2)
bw = np.array([1/np.prod(xi[i]-np.delete(xi, i)) for i in range(P+1)])
DS = np.array([[0 if i == j else bw[j]/bw[i]/(xi[i]-xi[j]) for j in range(P+1)] for i in range(P+1)]); DS -= np.diag(DS.sum(1))
SG = (xi-1)*Sc/2; DS *= 2/Sc; wg = wg*Sc/2
assert NF % 2 == 1; ph = 2*np.pi*np.arange(NF)/NF-np.pi+np.pi/NF; dp = 2*np.pi/NF
dj = np.arange(NF)[:, None]-np.arange(NF)[None]; DF = np.where(dj == 0, 0, .5*(-1.)**dj/np.sin(np.where(dj == 0, 1, dj)*np.pi/NF))
SS, PH = np.meshgrid(SG, ph, indexing='ij'); A11, A22, A12 = Amat(SS, PH); w2 = wg[:, None]*dp
Z, Zx = zmap(SS, PH); rs, rp = grad(1., 0., Zx)
N1 = P+1; K = np.zeros((N1, NF, N1, NF)); j = np.arange(NF); i = np.arange(N1)
K[:, j, :, j] += np.einsum('ki,kj,kl->jil', DS, w2*A11, DS)
K[i, :, i, :] += np.einsum('lj,il,lk->ijk', DF, w2*A22, DF)
C = np.einsum('ki,kj,jl->ijkl', DS, w2*A12, DF); K += C; K += C.transpose(2, 3, 0, 1); del C
F1 = w2*((A11-1)*rs+A12*rp); F2 = w2*(A12*rs+(A22-1)*rp); rhs = -(DS.T@F1+F2@DF)
u = np.zeros((N1, NF)); u[0] = -Z.real[0]
rhs = rhs-np.einsum('ijl,l->ij', K[:, :, 0, :], u[0]); I = np.arange(1, P); M = (P-1)*NF
u[1:P] = np.linalg.solve(K[1:P, :, 1:P, :].reshape(M, M), rhs[1:P].ravel()).reshape(P-1, NF); del K
# interpolation of u and its gradient at scattered points
uS, uF = DS@u, u@DF.T
def ev(S, p, *arr):
    S, p = np.broadcast_arrays(S, p); s0 = S.shape; S = S.ravel(); p = p.ravel(); X = 2*S/Sc+1
    d = X[:, None]-xi[None]; ex = np.abs(d) < 1e-14; d[ex] = 1; B = bw/d; hit = ex.any(1); B /= B.sum(1)[:, None]; B[hit] = ex[hit]
    q = p[:, None]-ph[None]; q = (q+np.pi) % (2*np.pi)-np.pi; q[np.abs(q) < 1e-13] = 1e-13; E = np.sin(NF*q/2)/(NF*np.sin(q/2))
    return [np.einsum('ij,jk,ik->i', B, z, E, optimize=True).reshape(s0) for z in arr]
def fields(S, p):
    Z, Zx = zmap(S, p); a0, a1, a2 = ev(S, p, u, uS, uF); r1, r2_ = grad(1., 0., Zx); return Z, Zx, a0+Z.real, a1+r1, a2+r2_
# critical points: Newton from all grid cells with small gradient
def G(X):
    _, _, _, gs, gp = fields(np.array([X[0]]), np.array([X[1]])); return np.array([gs[0], gp[0]])
crit = []
# all zeros of d(rho_bar): sign changes of the gradient field on a fine grid give the winding number of each cell; then Newton with a spectral Hessian
uSS, uSF, uFF = DS@uS, uS@DF.T, uF@DF.T
def hess(X):
    a, b_, c_ = (q[0] for q in ev(X[:1], X[1:], uSS, uSF, uFF)); w = np.exp(X[0]+1j*X[1]); Zxx = 2*c*w*(1+w)/(1-w)**3      # Hessian of rho = Re Z
    return np.array([[a+Zxx.real, b_-Zxx.imag], [b_-Zxx.imag, c_-Zxx.real]])
s1, p1 = np.linspace(-Sc, 0, 121)[1:-1], np.linspace(-np.pi, np.pi, 361); S1, P1 = np.meshgrid(s1, p1, indexing='ij'); keep = np.abs(1-np.exp(S1+1j*P1)) > .02
S1c = np.where(keep, S1, -1.); P1c = np.where(keep, P1, 1.); _, _, _, g1, g2 = fields(S1c, P1c); th_ = np.angle(g1+1j*g2); wr = lambda q: (q+np.pi) % (2*np.pi)-np.pi
wind = wr(th_[1:, :-1]-th_[:-1, :-1])+wr(th_[1:, 1:]-th_[1:, :-1])+wr(th_[:-1, 1:]-th_[1:, 1:])+wr(th_[:-1, :-1]-th_[:-1, 1:]); wind = np.round(wind/(2*np.pi)).astype(int)
ok = keep[1:, 1:] & keep[:-1, :-1] & keep[1:, :-1] & keep[:-1, 1:]; wind = np.where(ok, wind, 0); cells = np.argwhere(wind != 0)
print(f"cells with a non-zero index of the gradient field: {len(cells)}, sum of the indices {wind.sum()} (one critical point of order 1 has index -1)")
for a_, b_ in cells:
    X = np.array([(s1[a_]+s1[a_+1])/2, (p1[b_]+p1[b_+1])/2])
    for _ in range(30): X = X-np.linalg.solve(hess(X), G(X))
    if not any(abs(zmap(*X)[0]-zmap(*q)[0]) < 1e-5 for q, _ in crit): crit.append((X, np.linalg.det(hess(X)))); print(f"   Newton: |grad| = {np.hypot(*G(X)):.1e}")
Pt = 0
for X, dJ in crit:
    Zc, _, rc, _, _ = fields(np.array([X[0]]), np.array([X[1]])); Pt += 4*np.pi**2*rc[0]; print(f"critical point Z = {Zc[0]:.6f}, rho_bar = {rc[0]:.9f}, det Hess {'<0 (order 1)' if dJ < 0 else '>=0 ??'}")
# bulk integrals
def dens(S, p):
    Z, Zx, rb, gs, gp = fields(S, p); X, Y = Z.real, Z.imag; V, B = jv(X, Y), jb(X, Y); F = jf(X, Y); J = abs(Zx)**2; em = np.exp(-2*V[0])
    fx, fy = F[1], F[2]; W = np.sqrt(1+em*(fx*fx+fy*fy)); vf = V[1]*fx+V[2]*fy
    hxx, hxy, hyy = F[3]-2*V[1]*fx+vf, F[4]-V[1]*fy-V[2]*fx, F[5]-2*V[2]*fy+vf
    Kd = -(V[3]+V[5])/W+em*(hxx*hyy-hxy**2)/W**3
    n2 = fx*fx+fy*fy; Wx = em*(F[3]*fx+F[4]*fy-n2*V[1])/W; Wy = em*(F[4]*fx+F[5]*fy-n2*V[2])/W; fb = fx*B[1]+fy*B[2]; Q = em*fb/W
    Qx = -2*Q*V[1]+em*(F[3]*B[1]+F[4]*B[2]+B[3]*fx+B[4]*fy)/W-Q*Wx/W; Qy = -2*Q*V[2]+em*(F[4]*B[1]+F[5]*B[2]+B[4]*fx+B[5]*fy)/W-Q*Wy/W
    Lb = W*(B[3]+B[5])+Wx*B[1]+Wy*B[2]-(Qx*fx+Qy*fy+Q*(F[3]+F[5]))
    bs, bp = grad(B[1], B[2], Zx); Us, Up = gs/rb-bs/B[0], gp/rb-bp/B[0]; a1, a2, a3 = Amat(S, p)
    return 4*np.pi*rb*(Kd-Lb/B[0])*J, 4*np.pi*rb*(a1*Us**2+2*a3*Us*Up+a2*Up**2), rb
def gl(a_, b_, k): t, w = leggauss(k); return (b_-a_)/2*t+(a_+b_)/2, (b_-a_)/2*w
# circle |Z| = R in the omega plane: center w0 real, radius r_; the ray phi meets it at |omega| = root
w0 = (Rb**2+c*c)/(Rb**2-c*c); rr = np.sqrt(w0**2-1); phR = np.arccos(1/w0); I1 = I2 = 0.; mx = 0
def add(S, p, w):
    global I1, I2, mx
    d1, d2, rb = dens(S, p); I1 += (d1*w).sum(); I2 += (d2*w).sum(); mx = max(mx, rb.max())
ks, kp = 60, 90
for lo, hi in ((phR, ph0), (ph0, np.pi), (-np.pi, -ph0), (-ph0, -phR)):
    for A_, B_ in zip(np.linspace(lo, hi, 3)[:-1], np.linspace(lo, hi, 3)[1:]):
        p, wp = gl(A_, B_, kp); s, ws = gl(-Sc, 0, ks); add(*np.meshgrid(s, p, indexing='ij'), np.outer(ws, wp))
for sg in (1, -1):
    t, wt = gl(0, 1, kp); p = sg*phR*(1-t*t); wp = wt*2*t*phR; root = w0*np.cos(p)-np.sqrt(np.maximum(w0**2*np.cos(p)**2-1, 0)); top = np.log(root)
    s, ws = gl(0, 1, ks); add(-Sc+s[:, None]*(top+Sc)[None], np.broadcast_to(p, (ks, kp)), np.outer(ws, wp)*(top+Sc)[None])
i_in = (I1, I2); t, wt = gl(0, 1, 60); th, wth = gl(0, np.pi, 80); TT, TH = np.meshgrid(t, th, indexing='ij'); r = Rb/TT; Zo = r*(np.sin(TH)+1j*np.cos(TH)); om = (Zo-c)/(Zo+c); lo = np.log(om)
d1, d2, _ = dens(np.minimum(lo.real, -1e-300), lo.imag); jac = r*Rb/TT**2*np.outer(wt, wth)/abs(zmap(lo.real, lo.imag)[1])**2; o1, o2 = (d1*jac).sum(), (d2*jac).sum()
tot = I1+I2+o1+o2+2*Pt
print(f"P={P} NF={NF} T={T} m={m}: I1={I1+o1:.8f} I2={I2+o2:.8f} 2P={2*Pt:.8f} sum={tot:.8f} 16 pi m={16*np.pi*m:.8f} difference={tot-16*np.pi*m:.2e};  max W on grid {(A11+A22).max()/2:.2f};  max rho_bar/(pi R) = {mx/np.pi/Rb:.3f}")
# Lemma B.3(c): the two gradient lines that go up from the critical point have limits c1, c2 of zbar^e with |c2-c1| = flux into Gamma_c
flux = (A11[0]*(uS[0]+rs[0])+A12[0]*(uF[0]+rp[0])).sum()*dp
th = (np.arange(400)+.5)*np.pi/400; Zr = Rb*(np.sin(th)+1j*np.cos(th)); lo = np.log((Zr-c)/(Zr+c)); ur = ev(lo.real, lo.imag, u)[0]; nn = np.arange(1, 41); an = 2/400*np.sin(np.outer(nn, th))@ur
def ze(Z): r = abs(Z); th = np.arctan2(Z.real, Z.imag); return Z.imag-(an*(Rb/r)**nn*np.cos(nn*th)).sum()
def rhsf(X):
    a1, a2, a3 = Amat(X[0], X[1]); _, _, _, g1, g2 = fields(X[:1], X[1:]); g = np.array([a1*g1[0]+a3*g2[0], a3*g1[0]+a2*g2[0]]); return g/(g[0]*g1[0]+g[1]*g2[0])
for X, _ in crit:
    h = 1e-5; J = np.array([(G(X+h*e)-G(X-h*e))/(2*h) for e in np.eye(2)]).T; a1, a2, a3 = Amat(X[0], X[1]); ew, ev_ = np.linalg.eig(np.array([[a1, a3], [a3, a2]])@J); e = ev_[:, np.argmax(ew)]; res = []
    def dirf(Y):
        k_ = rhsf(Y); return k_/np.hypot(*k_)
    for sg in (1, -1):
        Y = X+sg*1e-4*e; k = 0
        while abs(zmap(Y[0], Y[1])[0]) < 2.5*Rb and k < 4000:
            hh = min(.02*min(1, abs(1-np.exp(Y[0]+1j*Y[1]))), .15*np.hypot(*(Y-X))); k += 1
            k1 = dirf(Y); k2 = dirf(Y+hh/2*k1); k3 = dirf(Y+hh/2*k2); k4 = dirf(Y+hh*k3); Y = Y+hh/6*(k1+2*k2+2*k3+k4)
        res.append(ze(zmap(Y[0], Y[1])[0])); print(f"   upward line {sg:+d}: zbar^e = {res[-1]:.7f} at r = {abs(zmap(Y[0], Y[1])[0]):.2f} ({k} steps)")
    print(f"   |c2-c1| = {abs(res[0]-res[1]):.7f},  flux of rho_bar into the axis circle = {abs(flux):.7f}  (bounds of Lemma B.4: |zhat| < {4.2*Rb:.2f})")
