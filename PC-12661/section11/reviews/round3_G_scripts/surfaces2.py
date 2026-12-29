"""Independent random test (reviewer G): surfaces obtained from {|Z|>=1, Re Z>=0} by gluing arcs of the half circle |Z|=1,
other arcs are axis (rhobar=0) or sigma (Neumann).  Any genus / number of boundary circles.  Core of zero thickness, R=1.
Tests: B1a (max <= pi), (B2.2), critical points in r<=sqrt5, Lemma B.4 (|zbar^e|<=2+2log3 on r=2), number of zeros of dZbar.
"""
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
M = 360; h = np.pi/M; th = np.arange(M+1)*h; K = 4*M; k = np.arange(1, K+1)
S = (2/np.pi)*np.sin(np.outer(k, th[1:-1]))*(4*np.sin(k*h/2)**2/(k**2*h))[:, None]     # sine coefficients of hat functions
B = (np.pi/2)*(S.T*k)@S; F = np.pi*S[0]                      # int 2 sin(th) psi = 2*(pi/2)*psi_1
def euler_boundary(nseg, pairs):
    """number of boundary circles of the half disc exterior (disc) with pairs of segments glued; boundary contains free segments"""
    return None
def surface(npairs):
    n = 2*npairs; # n glued arcs, n+1 free arcs, integer grid lengths
    ln = rng.integers(8, 36, npairs); labels = rng.permutation(np.repeat(np.arange(npairs), 2))
    tot = sum(2*ln); free = rng.dirichlet(np.ones(n+1)*rng.choice([.3, 1., 3.]))*(M-tot); free = np.maximum(3, free.astype(int)); free[-1] = M-tot-free[:-1].sum()
    if free[-1] < 3: return None
    pos = 0; arcs = []; fr = []
    for i in range(n):
        fr.append((pos, pos+free[i])); pos += free[i]; L = ln[labels[i]]; arcs.append((labels[i], pos, pos+L)); pos += L
    fr.append((pos, M))
    return labels, arcs, fr
def solve(labels, arcs, fr):
    npairs = len(arcs)//2; par = list(range(M+1))
    def find(i):
        while par[i] != i: i = par[i]
        return i
    for p in range(npairs):
        (_, a, b), (_, c, d) = [A for A in arcs if A[0] == p]
        for j in range(b-a+1):
            x, y = find(a+j), find(d-j)
            if x != y: par[x] = y
    zero = np.zeros(M+1, bool); zero[[0, M]] = True; nsig = 0
    for (a, b) in fr:
        L = b-a; zero[a:b+1] = True
        if L > 8 and rng.random() < .6:                      # a sigma arc strictly inside this free arc
            s, e = sorted(rng.choice(np.arange(a+2, b-1), 2, replace=False))
            if e-s > 4: zero[s+1:e] = False; nsig += 1
    root = np.array([find(i) for i in range(M+1)]); zr = np.zeros(M+1, bool)
    for i in range(M+1):
        if zero[i]: zr[root[i]] = True
    free = sorted({r for r in root if not zr[r]}); ix = {r: i for i, r in enumerate(free)}
    T = np.zeros((M-1, len(free)))
    for i in range(1, M):
        if root[i] in ix: T[i-1, ix[root[i]]] = 1
    x = np.linalg.solve(T.T@B@T, T.T@F); u = T@x
    return u, nsig
# chi of the glued surface: exterior half disc + infinity = disc (chi 1); gluing two boundary arcs lowers chi by 1
def analyse(u):
    c = S@u; c[0] -= 1; gam = -(1j)**(k+1)*c
    def D(Z, n=500): return 1-np.sum((k[:n]*gam[:n])[None]*np.exp(-np.outer(np.log(Z), k[:n]+1)), 1)
    def zbe(Z, n=500): return (Z+np.sum(gam[:n][None]*np.exp(-np.outer(np.log(Z), k[:n])), 1)).imag
    ph = np.linspace(-np.pi, np.pi, 1601)
    out = {}
    out['max'] = u.max()/np.pi
    out['b22'] = max((abs(D(r*np.exp(1j*ph))-1)*(r*r-1)).max() for r in (1.03, 1.1, 1.3, 1.6, 2., 3.))
    out['zb'] = abs(zbe(2*np.exp(1j*ph))).max()
    r0 = 1.02; w = np.unwrap(np.angle(D(r0*np.exp(1j*ph)))); out['nz'] = -int(round((w[-1]-w[0])/2/np.pi)) 
    w = np.unwrap(np.angle(D(np.sqrt(5)*np.exp(1j*ph)))); out['nz5'] = -int(round((w[-1]-w[0])/2/np.pi))
    return out
best = dict(max=0, b22=0, zb=0, nz5=0); cnt = 0; nzs = {}
while cnt < 40:
    q = int(rng.integers(1, 4)); s = surface(q)
    if s is None: continue
    u, ns = solve(*s); o = analyse(u); cnt += 1
    for a in best: best[a] = max(best[a], o[a])
    nzs.setdefault((q, ns), []).append(o['nz'])
print('largest: max rhobar/(pi R) %.3f (<=1);  (B2.2) %.3f (<=4);  |zbar^e| on r=2R %.3f (<=4.197);  zeros beyond sqrt5 %d' % (best['max'], best['b22'], best['zb'], best['nz5']))
print('number of surfaces', cnt, '; zeros of dZbar in r>1.02 (doubled plane), by (number of glued pairs, number of sigma arcs):', {a: sorted(set(v)) for a, v in sorted(nzs.items())})
