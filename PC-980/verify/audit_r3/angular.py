# Written by a separate audit agent (Claude, same model family as the review and preparing agents; not the solver). A numerical test of (R3), not part of the proof. Unchanged apart from this line.
"""Own spin-weighted spheroidal eigenvalues in the run's *shifted* convention:
   lambda = eig of  L_s + alpha^2 sin^2 + 2 s alpha cos - 2 m alpha + (s^2 + 1/4) - s^2 ... (see check below)
   Concretely  A(alpha) = A0 + alpha^2 sin^2(th) + 2 s alpha cos(th) - 2 m alpha,
   A0 = -(1/sin) d(sin d) + (m + s cos)^2/sin^2 + 1/4   (eigenvalues (l+1/2)^2).
Basis: eigenfunctions of A0 (spin-weighted harmonics), cos matrix from Clebsch-Gordan.
"""
import numpy as np

def cos_matrix(m, s, lmin, N):
    l = lmin + np.arange(N, dtype=float)
    diag = np.where(l > 0, -m*s/np.maximum(l*(l+1), 1e-300), 0.0)
    lp = l[:-1] + 1.0
    off = np.sqrt(np.maximum((lp**2 - m**2)*(lp**2 - s**2), 0.0))/(lp*np.sqrt((2*lp - 1)*(2*lp + 1)))
    return np.diag(diag) + np.diag(off, 1) + np.diag(off, -1)

def shifted_matrix(m, s, alpha, N=None):
    lmin = max(abs(m), abs(s))
    if N is None:
        N = int(60 + 2*abs(alpha) + 0.0)
    Cb = cos_matrix(m, s, lmin, N + 2)
    C2 = (Cb @ Cb)[:N, :N]
    C = Cb[:N, :N]
    l = lmin + np.arange(N, dtype=float)
    A = np.diag((l + 0.5)**2) + alpha**2*(np.eye(N) - C2) + 2*s*alpha*C - 2*m*alpha*np.eye(N)
    return A, l

def eigs(m, s, alpha, nlev=10, N=None):
    A, l = shifted_matrix(m, s, alpha, N)
    w = np.linalg.eigvalsh(A)
    return w[:nlev]

if __name__ == '__main__':
    # convergence in N and spin-independence
    for (m, al) in [(2, 1.0), (16, 8.0), (256, 128.0), (256, 1e-6), (64, 31.99)]:
        e1 = eigs(m, 1, al, 5, N=int(80 + 2*al))
        e2 = eigs(m, 1, al, 5, N=int(160 + 3*al))
        e3 = eigs(m, -1, al, 5, N=int(160 + 3*al))
        print(m, al, e1[:3], 'dN', np.max(abs(e1 - e2)), 'ds', np.max(abs(e2 - e3)))
