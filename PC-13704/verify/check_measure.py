"""Gaussian (b,c) integral of the DHL black-hole problem on a lattice: how does it depend on the lapse n?
S2 = (Dtau/2G) int [-B'C'/N + 3 N B^2/l^2] dr - i pi omega B0^2/G, with C(0)=C(1)=0, B(1)=0, B(0) free.
Lattice with M cells and the standard phase-space normalisation (1/N per (b,c) pair and time step).
Units: exponent = i*khat*{ (b/2)[ -B'C'/n + 3 n u B^2 ] } + khat*pi*B0^2 with khat=R2^2/(G hbar), b=R1/R2, u=R2^2/l^2.
Prediction: Gaussian factor(n) proportional to n^{-1} (pi + i b u n/2)^{-1/2}, i.e. n^{-1} (n-n_p)^{-1/2}, n_p=2 pi i/(u b)."""
import numpy as np
def logdetfactor(n, u, b, khat, M):
    h = 1.0/M; nb, nc = M, M-1                 # B_0..B_{M-1} (B_M=0); C_1..C_{M-1}
    Q = np.zeros((nb+nc, nb+nc), complex)      # exponent = -(1/2) v^T Q v
    def add(i, j, val):                        # adds val * v_i v_j to the exponent
        if i is None or j is None: return
        Q[i, j] -= val; Q[j, i] -= val
    B = lambda i: i if i < M else None
    C = lambda i: nb+i-1 if 1 <= i <= M-1 else None
    pref = 1j*khat*b/2
    for i in range(M):
        for (s1, x) in ((1, i+1), (-1, i)):
            for (s2, y) in ((1, i+1), (-1, i)):
                add(B(x), C(y), pref*(-1/n)*s1*s2/h)
        # exact cell average of 3nuB^2 for linear B: n u (B_i^2 + B_i B_{i+1} + B_{i+1}^2)
        for (x, y, w) in ((i, i, 1), (i, i+1, 1), (i+1, i+1, 1)):
            add(B(x), B(y), pref*n*u*h*w)
    add(0, 0, khat*np.pi)
    ev = np.linalg.eigvals(Q)
    # each time step carries 1/(n h) ; M steps
    return -0.5*np.sum(np.log(ev)) - M*np.log(n), np.linalg.slogdet(Q)[0]
u, b, khat = 1.7, 2.3, 1.1
npole = 2j*np.pi/(u*b); print('n_p =', npole)
pts = [0.3+0.2j, 0.9-0.4j, -0.7+0.5j, 0.2-1.1j, 1.5+0.3j]
for M in (4, 8, 16):
    vals = []
    for n in pts:
        lg, _ = logdetfactor(n, u, b, khat, M)
        vals.append(np.exp(2*lg)*n**2*(np.pi+0.5j*b*u*n))        # squared, so the sign of the root does not matter
    vals = np.array(vals); print('M=%2d: factor^2 * n^2 (pi + i b u n/2), normalised to first point: ' % M, np.round(vals/vals[0], 10))
# The constant: exp(2 logdet) n^2 (pi+i b u n/2)/pi = const(b,khat,M) for every u and n, so the factor is const * n^{-1} (1-n/n_p)^{-1/2} with a constant that does not depend on Lambda.
# This is the normalisation used where the two paths l->iL and l->-iL are compared.
for M in (4, 12):
    c = [np.exp(2*logdetfactor(n, uu, b, khat, M)[0])*n**2*(np.pi+0.5j*b*uu*n) for uu in (1.7, 0.4, 6.0, -0.8, -5.0+0.7j, 0.001) for n in pts[:3]]
    print('M=%2d: the same constant for six values of u and three of n: largest relative deviation %.1e' % (M, max(abs(np.array(c)/c[0]-1))))
