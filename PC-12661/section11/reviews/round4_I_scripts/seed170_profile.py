# profile of the discrete rho_bar across the places where it is negative (seed 170), and the function f there
import sys, numpy as np
sys.path.insert(0, '/tmp/refI_round4/checks')
import check_random_surfaces as c
from orbit_hp import OrbitHP, lagrange
p = int(sys.argv[1]); (Nx, Nt, holes, handles), A, kind, par = c.setup(170, 1.5); o = OrbitHP(c.r0, c.R, Nx, Nt, holes, handles, p); u = o.solve(A); mx = u[o.used].max()
x0 = np.log(c.r0); L = np.log(c.R)-x0
# f itself from the same random stream
g = np.random.default_rng(170)
def wrap():
    # re-run setup up to the modes: use A to integrate instead -> gradient of f from A is not unique in sign, so rebuild the modes by monkeypatching
    import types
    src = c.setup.__closure__; return None
y = np.linspace(0, 1, 9); B, _ = lagrange(o.xi, y); U = u[o.ids].reshape(-1, p+1, p+1); V = np.einsum('ai,eij,bj->eab', B, U, B)/mx
m = V.min((1, 2)); order = m.argsort()[:400]
# cluster the most negative elements
I = np.rint((o.cx-x0)/o.hx).astype(int); J = np.rint(o.ct/o.ht).astype(int); neg = np.where(m < -2e-3)[0]
print(f'p {p}: elements with minimum below -0.2 percent: {len(neg)}; ranges of cells: x {I[neg].min()}-{I[neg].max()}, theta {J[neg].min()}-{J[neg].max()}')
pic = np.zeros((Nx, Nt)); pic[I, J] = m
lab = {}
for e in m.argsort()[:12]: print(f'   cell ({I[e]},{J[e]}) x {o.cx[e]:.4f} theta {o.ct[e]:.4f}: min {m[e]:.2e} max in the cell {V[e].max():.3f}')
idx = {(i, j): e for e, (i, j) in enumerate(zip(I, J))}
e = m.argmin(); i0, j0 = I[e], J[e]; a, b = np.unravel_index(V[e].argmin(), V[e].shape)
print('values/max along x through the minimum (9 points per cell):')
for i in range(i0-4, i0+5):
    if (i, j0) in idx: print(f'   cell {i}: ', ' '.join(f'{100*v:7.2f}' for v in V[idx[i, j0]][:, b]))
print('values/max along theta through the minimum:')
for j in range(j0-4, j0+5):
    if (i0, j) in idx: print(f'   cell {j}: ', ' '.join(f'{100*v:7.2f}' for v in V[idx[i0, j]][a, :]))
aa, bb, cc = A(np.array([o.cx[e]+o.hx*y[a]]), np.array([o.ct[e]+o.ht*y[b]])); w, v = np.linalg.eigh(np.array([[aa[0], cc[0]], [cc[0], bb[0]]])); print('eigenvalues of A at the minimum', w, 'strong direction (x,theta)', v[:, 1])
