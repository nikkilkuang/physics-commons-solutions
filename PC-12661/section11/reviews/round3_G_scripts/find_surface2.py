"""Random search (reviewer G): one or two glued pairs, sigma arcs (Neumann) allowed next to glued arcs, every boundary circle keeps an axis arc.
Largest |Z| of an exterior critical point for f=0."""
import numpy as np, sys
from multiprocessing import Pool
M = 180; h = np.pi/M; th = np.arange(M+1)*h; K = 4*M; k = np.arange(1, K+1)
S = (2/np.pi)*np.sin(np.outer(k, th[1:-1]))*(4*np.sin(k*h/2)**2/(k**2*h))[:, None]; B = (np.pi/2)*(S.T*k)@S; F = np.pi*S[0]
nt = 120; m = k[:nt]; rs = np.linspace(1.08, 2.2, 24); ph = np.linspace(-1.5, 1.5, 61); Zg = (rs[:, None]*np.exp(1j*ph)).ravel(); Eg = np.exp(-np.outer(np.log(Zg), m+1))*m
def build(pairs, zero):
    par = list(range(M+1))
    def find(i):
        while par[i] != i: i = par[i]
        return i
    for a, b, c, d in pairs:
        for j in range(b-a+1):
            x, y = find(a+j), find(d-j)
            if x != y: par[x] = y
    root = np.array([find(i) for i in range(M+1)]); zr = np.zeros(M+1, bool)
    for i in range(M+1):
        if zero[i]: zr[root[i]] = True
    free = sorted({r for r in root if not zr[r]}); ix = {r: i for i, r in enumerate(free)}; T = np.zeros((M-1, len(free)))
    for i in range(1, M):
        if root[i] in ix: T[i-1, ix[root[i]]] = 1
    return T
def largest(pairs, zero):
    T = build(pairs, zero); x = np.linalg.solve(T.T@B@T, T.T@F); c = S@(T@x); c[0] -= 1; gam = (-(1j)**(k+1)*c)[:nt]
    v = 1-Eg@gam; best = 0; zb = 0
    for z in Zg[np.argsort(abs(v))[:6]]:
        for _ in range(25):
            e = np.exp(-np.log(z)*(m+1)); D = 1-(e*m*gam).sum(); D2 = (e/z*m*(m+1)*gam).sum(); z = z-D/D2 if D2 else z
            if not (1.0 < abs(z) < 3): break
        else:
            if abs(D) < 1e-8 and z.real > 0.02 and abs(z) > best: best, zb = abs(z), z
    return best, zb
def job(seed):
    rng = np.random.default_rng(seed); out = []
    import time; t0 = time.time()
    while time.time()-t0 < 42:
        w = int(rng.integers(4, 60)); a = int(rng.integers(1, 40)); b = a+w
        if b+3 > M-w-2: continue
        c = int(rng.integers(b+2, M-w-1)); d = c+w; zero = np.zeros(M+1, bool); zero[[0, M]] = True
        # axis arcs: near the two ends, and one small arc in the circle [b,c]
        e1, e2 = int(rng.integers(0, a+1)), int(rng.integers(0, M-d+1)); zero[:e1+1] = True; zero[M-e2:] = True
        x = int(rng.integers(b, c)); y = min(c, x+int(rng.integers(1, 12))); zero[x:y+1] = True
        r, z = largest([(a, b, c, d)], zero); out.append((r, a, b, c, d, e1, e2, x, y, complex(z)))
    out.sort(key=lambda t: -t[0]); return len(out), out[:4]
if __name__ == "__main__":
    with Pool(4) as p: res = p.map(job, range(4))
    print('surfaces', sum(r[0] for r in res)); al = sorted(sum((r[1] for r in res), []), key=lambda t: -t[0])
    for t in al[:8]: print("|Z|=%.4f  glued [%d,%d]~[%d,%d], axis [0,%d], [180-%d,180], [%d,%d]  Z=%s" % (*t[:9], np.round(t[9], 4)))
