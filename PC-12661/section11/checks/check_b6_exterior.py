"""Step 3 in the proof of Proposition B.6(a) ("the ring collapses") for a FLAT metric q, where explicit bounds are available.
(In the write-up: a = 1, R_0 = 1 + w, m is called n, xi and eta are called p and s.  The case of a general q, with the conformal factor of
the wormhole data, is in check_wormhole.py.)

On {|Z| > 1}: q = |dZ|^2, f_m = xi(r) [1 - eta(r)(1 - cos 2 m theta)/2], f_m = 0 for r > R, qbar = q + df_m^2.
Upsilon = conformal homeomorphism of {|Z| >= 1} for qbar, Upsilon(infinity) = infinity, Upsilon = (Z + ...)/c' near infinity.
u = log|Upsilon| solves div(A grad u) = 0, u = 0 on |Z| = 1, u = log|Z| - log c' + o(1).  By symmetry one half period
0 < theta < pi/(2m) with natural conditions is enough.  Outside r = R the exact Dirichlet-to-Neumann map is used.
Checked, for each m:
  (1) |c' Upsilon - Z| <= R m^(-1/2) on |Z| = R_+ = (1+1/m) R                          (area theorem and the symmetry Z -> exp(i pi/m) Z)
  (2) L := log[(R_+ - R m^(-1/2))/c'] <= I_m/(2 pi),  I_m = double integral of (1 + r^-2 f_s^2)/C_S over 1 < r < R_+   (flux step)
  (3) max |Upsilon| on r = R, which must tend to a limit <= 1 + w.
Run: python3 check_b6_exterior.py
"""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
def smooth(t):
    t = np.clip(t, 0, 1); a = np.where(t > 0, np.exp(-1/np.where(t > 0, t, 1)), 0); b = np.where(t < 1, np.exp(-1/np.where(t < 1, 1-t, 1)), 0); return a/(a+b)
def dsmooth(t):
    ti = np.clip(t, 1e-3, 1-1e-3); a, b = np.exp(-1/ti), np.exp(-1/(1-ti)); d = a*b*(1/ti**2+1/(1-ti)**2)/(a+b)**2; return np.where((t > 1e-3) & (t < 1-1e-3), d, 0)
R, w, r2 = 5.2, .03, 1.06
def profile(r):          # xi, eta and their r-derivatives; xi = 1 for r <= r2, xi(R) = 0; eta = 0 for r <= 1+w, eta = 1 for r >= 1+2w
    t = (r-r2)/(R-r2); e = (r-1-w)/w
    tt = np.clip(t, 1e-9, 1); g = np.where(t > 0, np.exp(1-1/tt), 0); dg = np.where(t > 0, np.exp(1-1/tt)/tt**2, 0)/(R-r2)      # g(1) = 1, slope 1 at t = 1
    return 1-g, smooth(e), -dg, dsmooth(e)/w
def grade(a, b, h0, q=1.12, hmax=.02):                # mesh on [a,b], fine at both ends
    left = [a]; h = h0
    while left[-1] < (a+b)/2: left.append(left[-1]+h); h = min(h*q, hmax)
    left = np.array(left[:-1]); return np.concatenate([left, (a+b)-left[::-1]])
def run(m, nt=48, ref=1, T=1.):
    nt *= ref; H = np.pi/(2*m); h0 = min(H/8, .002)/ref; pts = [0, np.log(1+w), np.log(1+2*w), np.log(R)]; q = 1+.12/ref
    s = np.unique(np.concatenate([grade(pts[0], pts[1], h0, q, .02/ref), grade(pts[1], pts[2], h0, q, .003/ref), grade(pts[2], pts[3], h0, q, .02/ref)]))
    s = s[np.concatenate([[True], np.diff(s) > 1e-12])]; ns = len(s)-1; th = np.linspace(0, H, nt+1); ht = H/nt
    g = np.array([-1, 1])/np.sqrt(3)/2+.5; K = []; I = J = []; I = []; J = []; Im = 0.
    idx = lambda i, j: i*(nt+1)+j
    i, j = np.meshgrid(np.arange(ns), np.arange(nt), indexing='ij'); i, j = i.ravel(), j.ravel(); hs = np.diff(s)[i]
    loc = [idx(i, j), idx(i+1, j), idx(i, j+1), idx(i+1, j+1)]; E = np.zeros((4, 4, len(i)))
    for gs in g:
        for gt in g:
            S = s[i]+gs*hs; r = np.exp(S); X = 2*m*(th[j]+gt*ht); xi, eta, dxi, deta = profile(r); c = (1-np.cos(X))/2
            fs = T*r*(dxi*(1-eta*c)-xi*deta*c); ft = -T*xi*eta*m*np.sin(X); C = np.sqrt(1+(fs**2+ft**2)/r**2)
            a11, a22, a12 = C-fs**2/r**2/C, C-ft**2/r**2/C, -fs*ft/r**2/C; wq = hs*ht/4
            Im += (wq*(1+fs**2/r**2)/C).sum()
            ds = [-(1-gt)/hs, (1-gt)/hs, -gt/hs, gt/hs]; dt = [-(1-gs)/ht, -gs/ht, (1-gs)/ht, gs/ht]
            for p in range(4):
                for q_ in range(4): E[p, q_] += wq*(a11*ds[p]*ds[q_]+a22*dt[p]*dt[q_]+a12*(ds[p]*dt[q_]+dt[p]*ds[q_]))
    I = np.concatenate([loc[p] for p in range(4) for q_ in range(4)]); J = np.concatenate([loc[q_] for p in range(4) for q_ in range(4)]); V = np.concatenate([E[p, q_] for p in range(4) for q_ in range(4)])
    n = (ns+1)*(nt+1); K = sp.csr_matrix((V, (I, J)), (n, n))
    M = np.zeros((nt+1, nt+1)); M[np.arange(nt+1), np.arange(nt+1)] = 2; M[0, 0] = M[-1, -1] = 1; M += np.diag(np.ones(nt), 1)+np.diag(np.ones(nt), -1)*1.0; M[np.arange(1, nt), np.arange(1, nt)] = 4; M[0, 0] = M[-1, -1] = 2; M *= ht/6
    k = np.arange(1, nt//2+1); Ck = np.cos(np.outer(k, 2*m*th)); P = (2/H)*(Ck@M)                       # P u = Fourier coefficients a_k on r = R
    D = (H/2)*P.T@np.diag(2*m*k)@P; last = np.arange(ns*(nt+1), n); K = K+sp.csr_matrix((D.ravel(), (np.repeat(last, nt+1), np.tile(last, nt+1))), (n, n))
    F = np.zeros(n); F[last] = M@np.ones(nt+1); free = np.arange(nt+1, n); u = np.zeros(n); u[free] = sla.spsolve(K[free][:, free].tocsc(), F[free])
    uR = u[last]; mean = (M@uR).sum()/H; lc = np.log(R)-mean; ak = P@uR; a = np.exp(-2*m*k*np.log(1+1/m)); X = np.linspace(0, 2*np.pi, 721)
    Rp = R*(1+1/m); dev = Rp*np.abs(np.exp((ak*a)@np.exp(1j*np.outer(k, X)))-1).max(); Itot = Im*4*m+2*np.pi*np.log(1+1/m)
    L = np.log((Rp-R/np.sqrt(m))/np.exp(lc)) if Rp > R/np.sqrt(m) else -np.inf
    return n, np.exp(uR.max()), np.exp(uR.min()), np.exp(lc), dev, R/np.sqrt(m), L, Itot/(2*np.pi)
if __name__ == '__main__':
    ok = True; print(f"R = {R}, w = {w}, amplitude T = 1;  limit bound 1 + w = {1+w}")
    for m in (0, 2, 10, 40, 160, 640, 2560, 10240):
        if m == 0:
            o = run(4, T=0.); e = abs(o[1]-R)+abs(o[3]-1); ok &= e < 1e-6; print(f"  test f = 0: max|Upsilon| on r=R = {o[1]:.8f} (exact {R}), c' = {o[3]:.8f} (exact 1)"); continue
        a, b = run(m), run(m, ref=2); c1, c2 = b[4] <= b[5], b[6] <= b[7]; ok &= bool(c1 and c2)
        print(f"  m = {m:5d}: |Upsilon| on r=R in [{b[2]:.5f}, {b[1]:.5f}] (coarser grid: {a[1]:.5f});  c' = {b[3]:.5f};  (1) {b[4]:.2e} <= {b[5]:.2e} {c1};  (2) L = {b[6]:.4f} <= I/(2 pi) = {b[7]:.4f} {c2};  {b[0]} unknowns")
    print("ALL PASS" if ok else "FAILED")
