"""Proposition B.6, direct computation: rho_bar for the wormhole data of part (b) and f = T f_n (numerical support, not part of the proof).

The functions below were written by a reviewer (fresh context, review round 2, `reviews/round2_F_scripts/worm.py`); only this header and
the driver at the end are new.  The data and the profile functions p, s are those of check_wormhole.py, the method is different:
check_wormhole.py computes the map Upsilon_n, from which one INFERS that the critical point leaves B_R; this script computes rho_bar
itself and the zero of dZbar/dZ.
Orbit surface: zeta = mu + i nu, mu mod 2 mu0, 0 <= nu <= pi, q = Phi^4 |dzeta|^2, mu0 = 3, c = 1/2, Sigma shrunk to the point i pi.
Chart: disc |zeta-cen| < rad -> |Z| > a, zeta = 0 -> infinity, Z = 2i/zeta + i beta.  R = 4.1 R_0, N = 1, f = T f_n on R_0 <= r <= R.
Finite elements (Q1) in the ring R_0 <= r <= R; exact Dirichlet-to-Neumann maps on both sides (images on the torus inside, r^-m outside).
  'full' = the real f_n, nt nodes per half period pi/(2n);  'hom' = coefficients averaged over one oscillation (limit of fast oscillation).
1. T = 0: the Laurent coefficients of rho_bar_0 on r = R are compared with the exact ones.
2. 'full', n = 640, T = 0.5, 0.8, 1: number of critical points in r > R (argument principle; half plane) and the position of the zero of
   dZbar/dZ (Newton); if it is < 1 it belongs to the analytic continuation of the exterior series.
3. 'hom': T = 0.745, 0.75 at n = 640 (the crossing), and n = 2560, 10240, 10^6 at T = 1 (limit |Z(x_1)|/R_0 by Steps 3 and 4 of the proof).
Run: python3 check_b6_direct.py        (1 min with OPENBLAS_NUM_THREADS=4, 3 processes, about 5 GB each)
"""
import numpy as np, scipy.sparse as ss, scipy.sparse.linalg as sla, sys, time
MU0, C2, CEN, RAD = 3.0, .5, 1.7, 2.9
ZS = CEN-RAD**2/CEN; BET = -2/ZS         # Z = 2i/zeta - 2i/ZS
AA = 2/abs(ZS)*RAD/CEN                    # image of the circle |zeta-CEN|=RAD
KK = np.arange(-14, 15)
z2Z = lambda z: 2j/z+1j*BET
Z2z = lambda Z: 2j/(Z-1j*BET)
def Phi(m, v): return sum((np.cosh(m+2*k*MU0)-np.cos(v))**-.5+C2*(np.cosh(m+2*k*MU0)+np.cos(v))**-.5 for k in KK)
def Qfac(Z):
    z = Z2z(Z); return Phi(z.real, z.imag)**4*np.abs(z*z/2)**2      # |dzeta/dZ| = |zeta^2/2|
# critical point of rho_bar_0 = Re i sum coth((zeta+2k mu0)/2)
def F0p(z): return sum(-.5j/np.sinh((z+2*k*MU0)/2)**2 for k in range(-12, 13))
def F0pp(z): return sum(.5j*np.cosh((z+2*k*MU0)/2)/np.sinh((z+2*k*MU0)/2)**3 for k in range(-12, 13))
x1 = MU0+1.47j
for _ in range(50): x1 = x1-F0p(x1)/F0pp(x1)
ZX = z2Z(x1)
def circ_in_zeta(a):
    """image in the zeta plane of |Z| = a : centre, radius (real centre)"""
    p, q = Z2z(1j*a), Z2z(-1j*a); return ((p+q)/2).real, abs(p-q)/2
def Tj(z, jmax=5):
    """T_j = sum over all images 1/(z-p)^j, p = 2 mu0 m + 2 pi i l; j = 1..jmax, by derivatives of C = coth/2, C' = 1/4 - C^2"""
    pol = [np.poly1d([1, 0])]                       # C
    for j in range(1, jmax): pol.append(np.polyder(pol[-1])*np.poly1d([-1, 0, .25]))
    out = np.zeros((jmax,)+z.shape, complex)
    from math import factorial
    for m in range(-12, 13):
        C = .5/np.tanh((z+2*m*MU0)/2)
        for j in range(1, jmax+1): out[j-1] += (-1)**(j-1)/factorial(j-1)*pol[j-1](C)
    return out
def inner_dtn(a, th, Km):
    """DtN map (sine modes) of {|Z| < a} part of the doubled surface: basis G_k = Z^k + (images), k = 1..Km"""
    from math import comb
    Z = a*(np.sin(th)+1j*np.cos(th)); z = Z2z(Z); dz = 1j*z*z/2*Z          # dzeta/ds
    P = np.array([2*MU0*m+2j*np.pi*l for m in range(-7, 8) for l in range(-7, 8) if (m, l) != (0, 0)])
    T = Tj(z, 6); b = 1j*BET; V = np.zeros((Km, len(th))); D = np.zeros((Km, len(th)))
    for k in range(1, Km+1):
        G = Z**k; G1 = k*Z**k; J = min(4, k)
        for p in P:
            t = 2j/(z-p); t1 = -2j/(z-p)**2
            G = G+(t+b)**k-b**k-sum(comb(k, j)*b**(k-j)*t**j for j in range(1, J+1))
            G1 = G1+dz*t1*(k*(t+b)**(k-1)-sum(comb(k, j)*b**(k-j)*j*t**(j-1) for j in range(1, J+1)))
        for j in range(1, J+1):
            c = comb(k, j)*b**(k-j)*(2j)**j; G = G+c*(T[j-1]-z**(-j*1.)); G1 = G1+dz*c*(-j)*(T[j]-z**(-j-1.))
        kap = (-1j)**(k-1)/a**k; V[k-1] = (kap*G).real; D[k-1] = (kap*G1).real
    ht = th[1]-th[0]; S = np.sin(np.outer(np.arange(1, Km+1), th))*2/np.pi*ht
    V, D = V@S.T, D@S.T
    return np.linalg.solve(V, D).T
def sm(t):
    t = np.clip(t, 0, 1); a = np.where(t > 0, np.exp(-1/np.where(t > 0, t, 1)), 0); b = np.where(t < 1, np.exp(-1/np.where(t < 1, 1-t, 1)), 0); return a/(a+b)
def dsm(t):
    ti = np.clip(t, 1e-3, 1-1e-3); a, b = np.exp(-1/ti), np.exp(-1/(1-ti)); return np.where((t > 1e-3) & (t < 1-1e-3), a*b*(1/ti**2+1/(1-ti)**2)/(a+b)**2, 0)
class Prof:
    """p = 1 - step on [R0,R] with p(R)=0 and p'(R) != 0 ; s = smooth step on [R0, R0+w]"""
    def __init__(s, R0, R, w, r2): s.R0, s.R, s.w, s.r2 = R0, R, w, r2
    def __call__(s, r):
        t = np.clip((r-s.r2)/(s.R-s.r2), 1e-9, 1); on = r > s.r2
        g = np.where(on, np.exp(1-1/t), 0); dg = np.where(on, np.exp(1-1/t)/t**2, 0)/(s.R-s.r2)
        return 1-g, sm((r-s.R0)/s.w), -dg, dsm((r-s.R0)/s.w)/s.w
def grade(a, b, h0, q, hmax):
    l = [a]; h = h0
    while l[-1] < (a+b)/2: l.append(l[-1]+h); h = min(h*q, hmax)
    l = np.array(l[:-1]); return np.concatenate([l, (a+b)-l[::-1]])
def solve(prof, T, n, mode, nt=400, ref=1, ain=None, Km=40, verbose=False):
    """mode 'hom': homogenized coefficients diag(M,1/M), M = <C/(1+e f_s^2)>;  mode 'full': the real f_n, nt nodes per half period pi/(2n)"""
    R0, R = prof.R0, prof.R; ain = ain or .985*R0
    if mode == 'hom':
        N2 = nt; h0 = .002/ref; s = np.unique(np.concatenate([grade(np.log(ain), np.log(R0), h0, 1.2, .01/ref), grade(np.log(R0), np.log(R0+prof.w), h0/2, 1.1, .003/ref), grade(np.log(R0+prof.w), np.log(R), h0/2, 1.1, .02/ref), [np.log(R)]])); sout = np.log(R)
    else:
        N2 = 2*n*nt; H = np.pi/(2*n); h0 = min(H/6, .003)/ref
        out = np.log(R)+np.cumsum(np.concatenate([[0], np.minimum(h0*1.25**np.arange(60), .6/n)])); out = out[out <= np.log(R)+7/n]
        dec = np.log(R0)-np.cumsum(np.concatenate([[0], np.minimum(h0*1.25**np.arange(60), .6/n)])); dec = dec[dec >= np.log(R0)-7/n]; ain = np.exp(dec[-1])
        s = np.unique(np.concatenate([dec, grade(np.log(R0), np.log(R0+prof.w), h0, 1.15, .004/ref), grade(np.log(R0+prof.w), np.log(R), h0, 1.15, .03/ref), out])); sout = s[-1]
    s = s[np.concatenate([[True], np.diff(s) > 1e-12])]
    ns = len(s)-1; th = np.linspace(0, np.pi, N2+1); ht = np.pi/N2; g = np.array([-1, 1])/np.sqrt(3)/2+.5
    i, j = [a.ravel() for a in np.meshgrid(np.arange(ns), np.arange(N2), indexing='ij')]; hs = np.diff(s)[i]; idx = lambda i, j: i*(N2+1)+j
    loc = [idx(i, j), idx(i+1, j), idx(i, j+1), idx(i+1, j+1)]; E = np.zeros((4, 4, len(i))); I0 = 0.
    xph = (np.arange(400)+.5)/400*np.pi*2
    for gs in g:
        for gt in g:
            r = np.exp(s[i]+gs*hs); t = th[j]+gt*ht; p, a, dp, da = prof(r); inn = 1.*((r < R) & (r > R0))
            e = inn/(Qfac(r*(np.sin(t)+1j*np.cos(t)))*r**2)
            if mode == 'full':
                c = (1-np.cos(2*n*t))/2; fs = T*r*(dp*(1-a*c)-p*da*c); ft = -T*p*a*n*np.sin(2*n*t); C = np.sqrt(1+e*(fs**2+ft**2)); a11, a22, a12 = C-e*fs**2/C, C-e*ft**2/C, -e*fs*ft/C
            else:
                M = np.zeros_like(r)
                for x in xph[:200]:         # by symmetry half a period of cos is enough
                    c = (1-np.cos(x))/2; fs = T*r*(dp*(1-a*c)-p*da*c); ft = T*p*a*n*np.sin(x); M += np.sqrt(1+e*(fs**2+ft**2))/(1+e*fs**2)
                M /= 200; a11, a22, a12 = M, 1/M, 0*M
            wq = hs*ht/4
            ds = [-(1-gt)/hs, (1-gt)/hs, -gt/hs, gt/hs]; dt = [-(1-gs)/ht, -gs/ht, (1-gs)/ht, gs/ht]
            for x in range(4):
                for y in range(4): E[x, y] += wq*(a11*ds[x]*ds[y]+a22*dt[x]*dt[y]+a12*(ds[x]*dt[y]+dt[x]*ds[y]))
    N = (ns+1)*(N2+1); P4 = [(x, y) for x in range(4) for y in range(4)]
    K = ss.csr_matrix((np.concatenate([E[x, y] for x, y in P4]), (np.concatenate([loc[x] for x, y in P4]), np.concatenate([loc[y] for x, y in P4]))), (N, N))
    k = np.arange(1, Km+1); Sm = np.sin(np.outer(k, th))*ht                   # modes: u_m = (2/pi) Sm u
    Min = inner_dtn(np.exp(s[0]), th if N2 >= 400 else np.linspace(0, np.pi, 801), Km)
    first, last = np.arange(0, N2+1), np.arange(N-N2-1, N); Ro = np.exp(sout)
    J, I2 = np.meshgrid(np.arange(N2+1), np.arange(ns+1)); fr = np.where(((J > 0) & (J < N2)).ravel())[0]; pos = -np.ones(N, int); pos[fr] = np.arange(len(fr))
    # K u + (sum over modes) Sm^T (2/pi) k (..)  : outer: + Sm^T diag(k) (2/pi) Sm u = 2 Ro Sm[0];  inner: + Sm^T Min (2/pi) Sm u = 0
    F = np.zeros(N); F[last] = 2*Ro*Sm[0]
    A = K[fr][:, fr].tocsc()
    # Woodbury: A + B D B^T, B = [Sm at last, Sm at first]
    B = np.zeros((len(fr), 2*Km)); B[pos[last[1:-1]], :Km] = Sm[:, 1:-1].T; B[pos[first[1:-1]], Km:] = Sm[:, 1:-1].T
    D = np.zeros((2*Km, 2*Km)); D[:Km, :Km] = np.diag(k)*2/np.pi; D[Km:, Km:] = Min*2/np.pi
    # A itself is singular only up to constants, but Dirichlet at theta=0,pi makes it regular
    lu = sla.splu(A, permc_spec='MMD_AT_PLUS_A', diag_pivot_thresh=0., options=dict(SymmetricMode=True)); y = lu.solve(F[fr]); Y = lu.solve(B)
    u = y-Y@np.linalg.solve(np.eye(2*Km)+D@(B.T@Y), D@(B.T@y)); U = np.zeros(N); U[fr] = u; U = U.reshape(ns+1, N2+1)
    iR = np.argmin(abs(s-np.log(R))); uR = 2/np.pi*np.array([np.sin(m*th)@U[iR]*ht for m in range(1, 4*Km+1)]) if False else 2/np.pi*Sm@U[iR]
    a_ = uR.copy(); a_[0] -= R                 # u - rho = sum a_m (R/r)^m sin m theta
    return dict(a=a_, R=R, R0=R0, N=N, ain=np.exp(s[0]), U=U, s=s, th=th)
def dZbar(res, W, km=None):
    """d Zbar/dZ at Z = R W; (R/r)^m sin(m theta) = Re( g_m W^-m ), with theta measured from the z axis"""
    a = res['a']; m = np.arange(1, len(a)+1); g = a*(np.sin(m*np.pi/2)-1j*np.cos(m*np.pi/2)); W = np.asarray(W, complex); return 1-(m*g/res['R']*W[..., None]**(-m-1.)).sum(-1)
def count(res, rad=1.):
    ph = np.linspace(-np.pi, np.pi, 40001); v = dZbar(res, rad*np.exp(1j*ph)); w = np.unwrap(np.angle(v)); return int(round(-(w[-1]-w[0])/(2*np.pi))), abs(v).min()
def newton(res, W):
    a = res['a']; m = np.arange(1, len(a)+1); g = a*(np.sin(m*np.pi/2)-1j*np.cos(m*np.pi/2))/res['R']
    for _ in range(80):
        f = 1-(m*g*W**(-m-1.)).sum(); d = (m*(m+1)*g*W**(-m-2.)).sum(); st = f/d; st = st if abs(st) < .03 else .03*st/abs(st); W = W-st
    return W, abs(f)
R0 = 1.03*AA; R = 4.1*R0; prof = Prof(R0, R, .03*AA, R0)
def case(a):
    T, n, mode, kw = a; t = time.time(); r = solve(prof, T, n, mode, **kw); c, mn = count(r); W, res = newton(r, 1.02*ZX/abs(ZX))
    return a, r['N'], c//2, mn, abs(W), res, time.time()-t
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    ok = []
    def chk(name, c, det=''): ok.append(bool(c)); print(("PASS " if c else "FAIL ")+name, det, flush=True)
    lim = abs(ZX)/R0; print(f"x_1 = {x1:.6f}, |Z(x_1)|/R_0 = {lim:.4f}, R_0 = {R0:.4f}, R = {R:.4f}")
    th = np.linspace(0, np.pi, 4001); z = Z2z(R*(np.sin(th)+1j*np.cos(th))); rb = sum(1j/np.tanh((z+2*k*MU0)/2) for k in range(-12, 13)).real
    ex = 2/np.pi*np.array([np.trapezoid(rb*np.sin(m*th), th) for m in range(1, 41)]); ex[0] -= R
    r = solve(prof, 0., 1, 'hom', nt=400, ref=1); chk("1. T = 0: Laurent coefficients agree with the exact ones", abs(r['a']-ex).max() < 1e-4, f"largest error {abs(r['a']-ex).max():.1e}")
    full = [(T, 640, 'full', dict(nt=8, ref=1)) for T in (.5, .8, 1.)]; hom = [(T, n, 'hom', dict(nt=400, ref=1)) for T, n in ((.745, 640), (.75, 640), (1., 640), (1., 2560), (1., 10240), (1., 10**6))]
    with ProcessPoolExecutor(3) as ex_: res = list(ex_.map(case, full+hom))
    for (T, n, mode, kw), N, c, mn, W, rs, dt in res: print(f"     {mode:4s} T = {T:<5g} n = {n:7d}: critical points in r > R: {c};  zero of dZbar/dZ at r/R = {W:.4f} (residual {rs:.0e});  min |dZbar/dZ| on r = R {mn:.4f}   ({N} unknowns, {dt:.0f} s)")
    w = {(a[0], a[1], a[2]): (c, W) for a, N, c, mn, W, rs, dt in res}
    chk("2. n = 640: no critical point in r > R for T = 0.5, one for T = 0.8 and T = 1", [w[T, 640, 'full'][0] for T in (.5, .8, 1.)] == [0, 1, 1])
    chk("   real f_n and averaged coefficients agree for T = 1 to 1e-3", abs(w[1., 640, 'full'][1]-w[1., 640, 'hom'][1]) < 1e-3)
    chk("3. crossing between T = 0.745 and T = 0.75 (averaged coefficients)", w[.745, 640, 'hom'][0] == 0 and w[.75, 640, 'hom'][0] == 1)
    h = [w[1., n, 'hom'][1] for n in (640, 2560, 10240, 10**6)]; chk("   T = 1: r/R grows with n and stays below the limit", all(a < b for a, b in zip(h, h[1:])) and h[-1] < lim and lim-h[-1] < .005, f"limit - value at n = 10^6: {lim-h[-1]:.4f}")
    print("ALL PASS" if all(ok) else "SOME FAILED")
