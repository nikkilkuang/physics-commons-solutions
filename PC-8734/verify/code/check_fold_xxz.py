"""Lemma 1 (Section 2.3) for an interacting critical chain: the spin-1/2 XXZ ring, H = sum X X + Y Y + Delta Z Z (S = 1/2), Delta = 1/2 and 1, with exact density matrices.

The hole is the ring of N sites in the state exp(-tau H)|singlets on the bonds (0,1), (2,3), ...>.  The strip is cut out over the first y sites.  The bond that is cut at an end of the rest I is
sum_a J_a O_a O_a, one factor on each side.  To fold the end means that the operators O_a inserted in the ket and in the bra at the end of I are the same:
d rho/d tau = -{H_I, rho} + sum_a J_a O_a rho O_a^+ at both end sites.  This gives pi and the partition function Z_f.
Printed: the smallest C with rho_I <= C pi, and the bound (norm of the ring of 2y sites)^(1/2) Z_f/Z(L) of the proof.  (Directions in which pi has a relative weight below 1e-12 are left out;
the weight of rho_I in them is recorded.)

Usage: python3 check_fold_xxz.py [Delta ...]   writes ../data/fold_xxz_<Delta>.json   (30 s for each value)
"""
import json, sys, time
import numpy as np
from scipy.sparse import csr_matrix, identity, kron
from scipy.sparse.linalg import expm_multiply

X, E, Z = (csr_matrix(np.array(m, float)/2) for m in ([[0, 1], [1, 0]], [[0, 1], [-1, 0]], [[1, 0], [0, -1]]))      # S^x, i S^y, S^z; S^y S^y = -E E on two sites, and S^y rho S^y = E rho E^T
def at(o, i, n): return kron(kron(identity(2**i), o), identity(2**(n - 1 - i)), format='csr')
def ham(n, D, ring): return sum(j*at(o, i, n)@at(o, (i + 1) % n, n) for i in range(n if ring else n - 1) for j, o in ((1, X), (-1, E), (D, Z)))
def singlets(n):
    p = np.ones(1)
    for _ in range(n//2): p = np.kron(p, np.array([0, 1, -1, 0])/2**.5)
    return p
def norm2(n, D, tau): p = expm_multiply(-tau*ham(n, D, True), singlets(n)); return p@p, p

def case(N, y, D, tau):
    ZL, psi = norm2(N, D, tau); n = N - y; M = psi.reshape(2**y, -1)/ZL**.5; rho = M.T@M; H = ham(n, D, False); ends = [(j, at(o, i, n)) for i in (0, n - 1) for j, o in ((1, X), (1, E), (D, Z))]
    s = singlets(n); r = np.outer(s, s); steps = int(np.ceil(8*tau)); logZf = 0
    for _ in range(steps):                                                        # Taylor series of the linear flow; all matrices are real, r and every term are symmetric
        term = r
        for k in range(1, 16): a = -(H@term); term = (a + a.T + sum(j*(o@(o@term).T) for j, o in ends))*(tau/steps/k); r = r + term
        t = np.trace(r); logZf += np.log(t); r = r/t
    w, q = np.linalg.eigh((r + r.T)/2); keep = w > 1e-12*w[-1]; q = q[:, keep]; p = q.T@rho@q; c = np.linalg.eigvalsh(p/np.sqrt(np.outer(w[keep], w[keep])))[-1]
    return float(np.log(c)), float(.5*np.log(norm2(2*y, D, tau)[0]) + logZf - np.log(ZL)), float(1 - np.trace(p))

if __name__ == '__main__':
    for D in [float(a) for a in sys.argv[1:]] or [.5, 1.]:
        out, t0 = [], time.time(); v = np.pi/2 if D == 1 else np.pi*np.sin(np.arccos(D))/(2*np.arccos(D))      # velocity
        for tau in (.5, 1., 2.):
            for N, y in ((8, 2), (10, 2), (12, 2), (10, 4), (12, 4)):
                c, b, left = case(N, y, D, tau); out.append(dict(Delta=D, tau=tau, beta=4*v*tau, N=N, y=y, exact=c, bound=b, left_out=left))
                print(f'Delta = {D:g}, tau = {tau:g} (beta about {4*v*tau:.1f} sites), N = {N}, y = {y}: smallest log C {c:.4f}, bound of the proof {b:.4f}, weight left out {left:.0e}', flush=True)
        print(f'Delta = {D:g}: bound minus smallest log C between {min(q["bound"] - q["exact"] for q in out):.4f} and {max(q["bound"] - q["exact"] for q in out):.4f}; {time.time()-t0:.0f} s')
        json.dump(out, open(f'../data/fold_xxz_{D:g}.json', 'w'), indent=0)
