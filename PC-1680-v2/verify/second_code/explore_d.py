"""floating point exploration on D (no proof): where are the extrema of (C2),(C3),(C5)"""
import sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import numpy as np, time
from multiprocessing import Pool
from flint import ctx
ctx.prec = 80
from ops_d import *
import slots
def npm(A): return np.array([[float(A[i, j]) for j in range(A.ncols())] for i in range(A.nrows())])
a1, a2 = 0.78, 0.90
w1, w2 = 0.23284483, 0.08356263
def point(args):
    z1, z2, sg = args
    p = params(t_of_sigma(sg), asqrt)
    q = Geo(arb(z1), arb(z2), p, 2); q.riemann()
    Lm, Li = slots.Larb()
    x, j = xj_jets(arb(z1), arb(z2), 0)
    P = float(P_raw(x, j, p).c[0])
    H = [float(h.c[0]) for h in q.H]
    dl = [float(v.c[0]) for v in q.dlogmu]
    M = npm(slots.M_on_f(q.X, 0)); Z = npm(Li*Z0_slots(q)*Lm)
    C = [-H[i]*dl[i]*np.eye(15)+2*H[i]*npm(slots.SY_on_f(q.Y[i], 0)) for i in range(2)]
    M1 = npm(slots.M_vec(q.X, 0)); Z1 = npm(Z0_vec(q))
    C1 = [-H[i]*dl[i]*np.eye(5)+2*H[i]*npm(slots.SY_vec(q.Y[i], 0)) for i in range(2)]
    sc = N*(P-a1*w1**2*z1**2-a2*w2**2*z2**2)
    S0 = np.eye(15); S0[0, 0] = 0
    al = (a1, a2)
    def Xi(M, Z, C, n):
        A = sc*np.eye(n)+(M+M.T)/2+(Z+Z.T)/2/N
        for i in range(2): A = A-C[i]@C[i].T/(4*N*(H[i]-al[i]))
        return A
    e = [np.linalg.eigvalsh(Xi(M, Z, C, 15)-0.17*S0)[0], np.linalg.eigvalsh(Xi(M, 0*Z, C, 15)-0.17*S0)[0],
         np.linalg.eigvalsh(Xi(M1, Z1, C1, 5))[0], np.linalg.eigvalsh(Xi(M1, 0*Z1, C1, 5))[0]]
    Qm, mu = Q_frame(q)
    J2 = npm(Lm.transpose()*slots.Gram(lambda a, b: Qm[a][b])*Lm*mu)
    J1 = np.array([[float(Qm[a][b]*mu) for b in range(5)] for a in range(5)])
    ev2 = np.linalg.eigvalsh(J2); ev1 = np.linalg.eigvalsh(J1)
    nC = [np.linalg.norm(C[i], 2) for i in range(2)]+[np.linalg.norm(C1[i], 2) for i in range(2)]
    return [z1, z2, sc]+H+e+[ev1[0], ev1[-1], ev2[0], ev2[-1]]+nC+[np.linalg.norm(Z, 2)]
if __name__ == '__main__':
    n1, n2 = 24, 24
    pts = [(-.18+.36*i/n1, -.3+.6*j/n2, s) for s in (fmpq(54, 100), fmpq(57, 100)) for i in range(n1+1) for j in range(n2+1)]
    t0 = time.time()
    with Pool(8) as pool: r = np.array(pool.map(point, pts, chunksize=16))
    print('time', time.time()-t0)
    names = ['z1', 'z2', 'N(P-Va)', 'H1', 'H2', 'T', 'T0', 'V', 'V0', 'J1min', 'J1max', 'J2min', 'J2max', 'C1T', 'C2T', 'C1V', 'C2V', '|Z0|']
    np.save('out/explore_d.npy', r)
    half = len(r)//2
    for h, lab in ((slice(0, half), 'sigma=.54'), (slice(half, None), 'sigma=.57')):
        q = r[h]; print(lab)
        s = np.maximum(abs(q[:, 0])/.18, abs(q[:, 1])/.3)
        for c in range(2, len(names)):
            i, k = q[:, c].argmin(), q[:, c].argmax()
            o = q[s >= .4999]
            io, ko = o[:, c].argmin(), o[:, c].argmax()
            print('%8s min %.6f at (%.3f,%.3f) max %.6f at (%.3f,%.3f) | overlap: min %.6f (%.3f,%.3f) max %.6f (%.3f,%.3f)' % (
                names[c], q[i, c], q[i, 0], q[i, 1], q[k, c], q[k, 0], q[k, 1], o[io, c], o[io, 0], o[io, 1], o[ko, c], o[ko, 0], o[ko, 1]))
