"""p3: independent confirmation of the statement of Lemma 4.5 by another proof.
Claim (referee): with r = intrinsic distance to d_1V, phi = cos(pi r/(2 rho0)) for r < rho0, 0 else (so phi = 1 on d_1V, phi = 0 on {f >= rho0} since f <= r):
      J_V(phi) <= int_{r<rho0} (xi'^2 - (xi^2)'')(r) <= (pi^2/2) |V| / rho0^2  ( < 8 |V|/rho0^2 ).
Reason: L(t) = length{r=t} satisfies dL <= [2 pi chi(B_t) - int_{B_t} K - oint_{d_1V} k_g] dt (Fiala/Hartman/Shiohama-Tanaka), every component of B_t = {r<t}, t < max r,
touches d_1V and {r=t}, so chi(B_t) <= 0; insert into J and integrate by parts twice, (xi^2)'(0) = (xi^2)'(rho0) = 0.  d_2V: double V across d_2V.

Test A: surfaces of revolution (exact 1D integrals), long/short, with violent curvature.
Test B: V = [0,L] x S^1 with a random conformal metric e^{2w}(dx^2+dy^2) (no symmetry, cut locus present), d_1V = {x=0}, d_2V = {x=L} or beyond reach.
        J_V(phi) = int(|D phi|^2 + 2 phi Dw.D phi) dx dy  (K e^{2w} = -Lap w, k_g ds = d_n w ds_0): P1 finite elements, r by fast marching."""
import numpy as np, heapq, sys
rng = np.random.default_rng(20261230)
C = np.pi**2/2
ok = True
# ---------------- Test A
worst = -9e9
for k in range(400):
    n = 6000; L = rng.uniform(0.3, 6.0); t = np.linspace(0, L, n+1); dt = t[1]-t[0]
    lf = sum(rng.normal(0, 1.2/(j+1)**0.5)*np.cos(rng.uniform(0.3, 9)*t+rng.uniform(0, 6.3)) for j in range(6))
    f = np.exp(lf-lf.max())*rng.uniform(0.02, 2)
    if k % 2: f = f*np.sqrt(np.maximum(1-t/L, 0))          # closes up at t = L (disc-like end)
    rho = L*rng.uniform(0.3, 1.0) if k % 3 else L*0.999
    xi = np.where(t < rho, np.cos(np.pi*np.minimum(t, rho)/(2*rho)), 0)
    dxi = np.diff(xi)/dt; fm = (f[1:]+f[:-1])/2; xm = (xi[1:]+xi[:-1])/2; df = np.diff(f)/dt
    # J/2pi = int xi'^2 f - f'' xi^2 dt - f'(0) xi(0)^2 (+ f'(L) xi(L)^2 = 0)  = int xi'^2 f + 2 xi xi' f' dt
    J = 2*np.pi*np.sum(dxi**2*fm+2*xm*dxi*df)*dt; A = 2*np.pi*np.sum(fm)*dt
    worst = max(worst, J*rho**2/A)
okA = worst <= C*(1+1e-3); ok &= okA
print(f'{"ok  " if okA else "FAIL"} A: 400 surfaces of revolution: max J rho0^2/|V| = {worst:.4f}  (claim <= pi^2/2 = {C:.4f}; Lemma 4.5 states 8)')
# ---------------- Test B
def fmm(c, hx, hy):                                  # |D r| = c, r = 0 on x = 0, periodic in y
    nx, ny = c.shape; r = np.full((nx, ny), np.inf); done = np.zeros((nx, ny), bool); r[0] = 0; H = [(0.0, 0, j) for j in range(ny)]
    while H:
        d, i, j = heapq.heappop(H)
        if done[i, j]: continue
        done[i, j] = True
        for a, b in ((i-1, j), (i+1, j), (i, (j-1) % ny), (i, (j+1) % ny)):
            if a < 0 or a >= nx or done[a, b]: continue
            rx = min(r[a-1, b] if a > 0 and done[a-1, b] else np.inf, r[a+1, b] if a < nx-1 and done[a+1, b] else np.inf)
            ry = min(r[a, (b-1) % ny] if done[a, (b-1) % ny] else np.inf, r[a, (b+1) % ny] if done[a, (b+1) % ny] else np.inf)
            f = c[a, b]; best = np.inf
            if rx < np.inf: best = min(best, rx+f*hx)
            if ry < np.inf: best = min(best, ry+f*hy)
            if rx < np.inf and ry < np.inf:
                A_, B_, C_ = 1/hx**2+1/hy**2, -2*(rx/hx**2+ry/hy**2), rx*rx/hx**2+ry*ry/hy**2-f*f
                D = B_*B_-4*A_*C_
                if D >= 0:
                    s = (-B_+D**0.5)/(2*A_)
                    if s >= max(rx, ry): best = min(best, s)
            if best < r[a, b]: r[a, b] = best; heapq.heappush(H, (best, a, b))
    return r
def J_fem(w, phi, hx, hy):                          # split each cell into 2 triangles, periodic in y
    P = np.concatenate([phi, phi[:, :1]], 1); W = np.concatenate([w, w[:, :1]], 1); tot = area = 0.0
    for (a, b, c_) in (((0, 0), (1, 0), (0, 1)), ((1, 1), (0, 1), (1, 0))):
        s = 1 if a == (0, 0) else -1
        g = lambda M: M[a[0]:M.shape[0]-1+a[0], a[1]:M.shape[1]-1+a[1]]
        gb = lambda M: M[b[0]:M.shape[0]-1+b[0], b[1]:M.shape[1]-1+b[1]]
        gc = lambda M: M[c_[0]:M.shape[0]-1+c_[0], c_[1]:M.shape[1]-1+c_[1]]
        px, py = s*(gb(P)-g(P))/hx, s*(gc(P)-g(P))/hy; wx, wy = s*(gb(W)-g(W))/hx, s*(gc(W)-g(W))/hy
        pm = (g(P)+gb(P)+gc(P))/3; wm = (g(W)+gb(W)+gc(W))/3
        tot += np.sum(px**2+py**2+2*pm*(wx*px+wy*py))*hx*hy/2; area += np.sum(np.exp(2*wm))*hx*hy/2
    return tot, area
res = []
for k in range(14):
    nx, ny = 161, 160; Lx = rng.uniform(1.0, 2.2); hx, hy = Lx/(nx-1), 1.0/ny
    X, Y = np.meshgrid(np.linspace(0, Lx, nx), np.arange(ny)*hy, indexing='ij'); w = np.zeros_like(X)
    for _ in range(7):
        m = rng.integers(0, 4); w += rng.normal(0, 0.45)*np.cos(2*np.pi*m*Y+rng.uniform(0, 6.3))*np.cos(rng.uniform(0, 5)*X+rng.uniform(0, 6.3))
    if k % 2: w -= rng.uniform(0.5, 2.0)*X          # narrowing (disc-like) end
    r = fmm(np.exp(w), hx, hy); rho = rng.uniform(0.45, 0.98)*r.max()
    phi = np.where(r < rho, np.cos(np.pi*np.minimum(r, rho)/(2*rho)), 0)
    J, A = J_fem(w, phi, hx, hy); res.append(J*rho**2/A)
    touched = (r[-1] < rho).any()
    print(f'     B{k:02d}: rho0/max r = {rho/r.max():.2f}, far boundary inside {{r<rho0}}: {str(bool(touched)):5s}  J rho0^2/|V| = {res[-1]:8.4f}')
okB = max(res) <= C*(1+3e-2); ok &= okB
print(f'{"ok  " if okB else "FAIL"} B: 14 random metrics without symmetry: max = {max(res):.4f} <= {C:.4f} (3 percent tolerance for the grid)')
print('ALL PASS' if ok else 'FAILED'); sys.exit(0 if ok else 1)
