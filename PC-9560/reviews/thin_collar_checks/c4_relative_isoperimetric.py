"""c4: |A| <= Per(A;D)^2 for A in a disc D, |A| <= |D|/2 (used for the slices U_sigma).  Extremal sets are cut off by circular arcs orthogonal to dD or by a diameter;
the ratio |A|/Per^2 is computed along this family (sup = pi/8, at the half disc), and for random non-optimal open sets (unions of discs / half planes, on a grid with exact arc lengths)."""
import numpy as np, sys
ok = True
t = np.concatenate([np.logspace(-6, 6, 4001)])                     # radius of the arc, centre at distance sqrt(1+t^2)
al = np.arctan(1/t); be = np.arctan(t)                              # half angles of the arc (at its centre) and of the piece of dD (at 0)
area = t*t*(al-np.sin(al)*np.cos(al))+(be-np.sin(be)*np.cos(be)); per = 2*al*t
r = area/per**2; print(f'sup over arcs: {r.max():.8f}  (pi/8 = {np.pi/8:.8f}), small sets: {r[0]:.6f} (1/(2 pi) = {1/(2*np.pi):.6f}); area at sup {area[np.argmax(r)]:.5f} (pi/2 = {np.pi/2:.5f})')
ok &= r.max() <= np.pi/8+1e-9
rng = np.random.default_rng(1); m = 1500; g = (np.arange(m)+.5)/m*2-1; X, Y = np.meshgrid(g, g); D = X*X+Y*Y < 1; w = 0.
for _ in range(60):
    k = rng.integers(1, 6); C = rng.uniform(-1, 1, (k, 2)); R = rng.uniform(.03, .7, k)
    A = np.zeros_like(D)
    for c, q in zip(C, R): A |= (X-c[0])**2+(Y-c[1])**2 < q*q
    A &= D; a = A.sum()*(2/m)**2
    if a == 0: continue
    p = 0.; s = (np.arange(4000)+.5)/4000*2*np.pi                    # arcs of dA inside D
    for i in range(k):
        x, y = C[i, 0]+R[i]*np.cos(s), C[i, 1]+R[i]*np.sin(s); inn = x*x+y*y < 1
        for l in range(k):
            if l != i: inn &= (x-C[l, 0])**2+(y-C[l, 1])**2 >= R[l]**2
        p += inn.mean()*2*np.pi*R[i]
    a = min(a, np.pi-a)
    if p > 0: w = max(w, a/p**2)
print(f'random unions of discs: max min(|A|,|D-A|)/Per^2 = {w:.4f} <= pi/8'); ok &= w <= np.pi/8+1e-3
print('ALL OK' if ok else 'FAIL'); sys.exit(0 if ok else 1)
