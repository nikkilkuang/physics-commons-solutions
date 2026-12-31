"""Section 5: linear strip flow in the regime k = n, mean gap 3/n^2 (scaled wavenumber xi = 3/n).
(1) sup_t ||exp(-i xi A t)|| for theta1 != theta2; lower edge of the unstable band; smallest n0 with stability for all n>=n0.
Parts (2),(3) are in sec5_equal.py."""
import numpy as np
from scipy.special import gamma, kv
from scipy.linalg import expm
from scipy.optimize import brentq
def sym(al):
    a = -np.sqrt(np.pi)*gamma(al-.5)/gamma(al)
    p = lambda k: 2*gamma(1-2*al)*np.sin(np.pi*al)*k**(2*al-1)
    q = lambda k: 2*np.sqrt(np.pi)/gamma(al)*(k/2)**(al-.5)*kv(.5-al, k)
    return a, p, q
def Amat(k, al, t1, t2):
    a,p,q = sym(al); return np.array([[t1*p(k), -t2*q(k)],[t1*q(k), -t2*p(k)+(t1+t2)*a]])
def s2(k, al, t1, t2):
    a,p,q = sym(al); return t1*t2*q(k)**2-(t1+t2)**2*(p(k)-a)**2/4
def supnorm(k, al, t1, t2, nt=2000):
    B = Amat(k, al, t1, t2); w,V = np.linalg.eig(B)
    if abs(w.imag).max()>1e-12: return np.inf
    Vi = np.linalg.inv(V); T = np.linspace(0, 2*np.pi/abs(w[0]-w[1]), nt)
    return max(np.linalg.norm((V*np.exp(-1j*w*t))@Vi, 2) for t in T)
print("(1) theta1 != theta2: sup over ALL t of the 2-norm of the flow, xi=3/n; n=10^2..10^6")
for al in (0.05, 0.1, 1/6):
    for t1,t2 in ((1,2),(1,3),(2,1),(1,1.1),(1,1.01)):
        ks = np.geomspace(1e-6, 3, 40001); u = s2(ks, al, t1, t2)>0
        klo = ks[u][0]; khi = ks[u][-1]
        r = [supnorm(3/n, al, t1, t2) for n in (1e2,1e3,1e4,1e5,1e6)]
        lim = (t1+t2)/abs(t1-t2)
        # limit matrix (t1 -t2; t1 -t2): exact sup norm
        B0 = np.array([[t1,-t2],[t1,-t2]],float); P0 = B0/(t1-t2)     # projector; exp(-i mu t B0) = Id+(e^{-i(t1-t2)mu t}-1)P0
        lim2 = max(np.linalg.norm(np.eye(2)+(np.exp(1j*f)-1)*P0,2) for f in np.linspace(0,2*np.pi,721))
        print(f" al={al:.3f} th=({t1},{t2}): unstable xi-band ~[{klo:.4f},{khi:.4f}] -> stable iff n > {3/klo:.1f};  sup-norms", " ".join(f"{x:.3f}" for x in r), f"; limit matrix {lim2:.3f}")
print("\n(2),(3): see sec5_equal.py (multiprecision)")
