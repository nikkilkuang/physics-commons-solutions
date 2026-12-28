"""Floating point, no proof: what happens to (C3) and (C5) when an undetermined definition of the text is read differently.
(a) the 15 slots in the column-wise order of the upper triangle instead of the row-wise order;
(b) mu = sqrt(-det g) in the coordinates (x^0,phi,psi) instead of the frame e_a (only (2 pi)^2 divided out)."""
import sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from explore_d import *
S0 = np.diag([0.]+[1.]*14)
Lm = npm(slots.Larb()[0]); Li = np.linalg.inv(Lm)
col = [(a, b) for b in range(5) for a in range(b+1)]
L2 = Lm[[col.index(s) for s in SLOTS]]
T = np.linalg.inv(L2)@Lm; Ti = np.linalg.inv(T)
p = params(t_of_sigma(fmpq(54, 100)), asqrt)
detF = abs(F[0][0]*(F[1][1]*F[2][2]-F[1][2]*F[2][1]))
print('(b) 1/|det F| for the orbit frame: %.6f' % (1/detF))
for z in ((0, 0), (0, -.1), (.1, .1), (.18, .3), (-.18, -.3)):
    q = Geo(arb(z[0]), arb(z[1]), p, 3); q.riemann()
    M = npm(slots.M_on_f(q.X, 0)); Z = Li@npm(Z0_slots(q))@Lm
    H = [float(h.c[0]) for h in q.H]
    C = [-H[i]*float(q.dlogmu[i].c[0])*np.eye(15)+2*H[i]*npm(slots.SY_on_f(q.Y[i], 0)) for i in range(2)]
    x, j = xj_jets(arb(z[0]), arb(z[1]), 0)
    s = N*(float(P_raw(x, j, p).c[0])-a1*w1**2*z[0]**2-a2*w2**2*z[1]**2)
    def xi(M, Z, C):
        A = s*np.eye(15)+(M+M.T)/2+(Z+Z.T)/2/N-0.17*S0
        for i, al in enumerate((a1, a2)): A = A-C[i]@C[i].T/(4*N*(H[i]-al))
        return np.linalg.eigvalsh(A)[0]
    Qm, mu = Q_frame(q)
    J1 = np.linalg.eigvalsh(np.array([[float(Qm[a][b]*mu) for b in range(5)] for a in range(5)]))
    print('z=(%.2f,%.2f)  (a) smallest eigenvalue of Xi_N-gamma S_0: row-wise %.5f, column-wise %.5f    (b) eigenvalues of J_1: frame (%.4f,%.4f), coordinates (%.4f,%.4f)' % (
        *z, xi(M, Z, C), xi(T@M@Ti, T@Z@Ti, [T@c@Ti for c in C]), J1[0], J1[-1], J1[0]/detF, J1[-1]/detF))
