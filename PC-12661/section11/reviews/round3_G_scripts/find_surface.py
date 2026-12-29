"""Search (reviewer G): one glued pair of arcs on |Z|=1 (annulus), rest axis or sigma; f=0.  Largest |Z| of the critical point in the exterior."""
import numpy as np, os
M = 360; h = np.pi/M; th = np.arange(M+1)*h; K = 4*M; k = np.arange(1, K+1)
S = (2/np.pi)*np.sin(np.outer(k, th[1:-1]))*(4*np.sin(k*h/2)**2/(k**2*h))[:, None]
B = (np.pi/2)*(S.T*k)@S; F = np.pi*S[0]
def tmat(pairs, sig):
    par = list(range(M+1))
    def find(i):
        while par[i] != i: i = par[i]
        return i
    zero = np.ones(M+1, bool)
    for a, b, c, d in pairs:                                   # node a+j ~ d-j
        zero[a+1:b] = False; zero[c+1:d] = False
        for j in range(b-a+1):
            x, y = find(a+j), find(d-j)
            if x != y: par[x] = y
    for a, b in sig: zero[a+1:b] = False
    root = np.array([find(i) for i in range(M+1)]); zr = np.zeros(M+1, bool)
    for i in range(M+1):
        if zero[i]: zr[root[i]] = True
    free = sorted({r for r in root if not zr[r]}); ix = {r: i for i, r in enumerate(free)}
    T = np.zeros((M-1, len(free)))
    for i in range(1, M):
        if root[i] in ix: T[i-1, ix[root[i]]] = 1
    return T
def zero_out(c, n=400):                                        # u = r sin + sum c_m r^-m sin(m th); largest zero of dZbar/dZ
    gam = -(1j)**(k+1)*c; m = k[:n]
    rs = np.linspace(1.02, 2.2, 60); ph = np.linspace(-np.pi/2, np.pi/2, 241); Z = (rs[:, None]*np.exp(1j*ph)).ravel()
    D = lambda Z: 1-np.exp(-np.outer(np.log(Z), m+1))@(m*gam[:n]); D2 = lambda Z: np.exp(-np.outer(np.log(Z), m+2))@(m*(m+1)*gam[:n])
    v = D(Z); best = 0
    for z in Z[np.argsort(abs(v))[:12]]:
        z = np.array([z])
        for _ in range(30): z = z-D(z)/D2(z)
        if abs(D(z))[0] < 1e-9 and 1.01 < abs(z[0]) < 2.3 and z[0].real > 0: best = max(best, abs(z[0])); zb = z[0]
    return best, (zb if best else None)
if __name__ == "__main__":
    res = []
    for a in (2, 6, 12, 20):
        for wd in (20, 40, 60, 80, 100):
            b = a+wd
            for c in range(b+4, M-wd-3, 24):
                T = tmat([(a, b, c, c+wd)], []); x = np.linalg.solve(T.T@B@T, T.T@F); cc = S@(T@x); cc[0] -= 1; r, z = zero_out(cc)
                res.append((r, a, b, c, c+wd, z))
    res.sort(key=lambda t: -t[0]); [print("|Z| = %.4f  arcs [%d,%d]~[%d,%d] of %d,  Z = %s" % (r[0], *r[1:5], M, np.round(r[5], 4))) for r in res[:6]]
