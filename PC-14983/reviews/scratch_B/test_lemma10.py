"""Lemma 10: check (i) gap = eta*omega_k*j_k (Melnikov), (ii) dim ker omega = 3 = span d(3.1)/dh, (iii) rank 3 on the slice B_p modulo the curve."""
import numpy as np
from scipy.integrate import solve_ivp, quad
np.set_printoptions(precision=6, suppress=True, linewidth=150)
rng = np.random.default_rng(3)
def run(c, l, h):
    c = np.array(c); l = np.array(l); h = np.array(h)
    g = np.array([[ci, 1.0] for ci in c]); idx = [(0, 1, 2), (1, 0, 2), (2, 0, 1)]
    Jg = np.array([[gi[1], -gi[0]] for gi in g])
    L = lambda z: g@z+h
    def q(z, hh=h):
        LL = g@z+hh; return sum(l[i]*LL[j]*LL[k]*Jg[i] for i, j, k in idx)
    V = {}
    for i, j in ((0, 1), (0, 2), (1, 2)): V[(i, j)] = np.linalg.solve(np.array([g[i], g[j]]), -h[[i, j]])
    # affine perturbation basis: a0 + a1 x + a2 y for both components (6)
    basis = [np.eye(6)[k].reshape(2, 3) for k in range(6)]
    aff = lambda M, z: M @ np.array([1., z[0], z[1]])
    # omega_k(qdot): first order normal component on the perturbed chord / S_k
    def lin(z):
        e = 1e-6; return np.array([[(q(z+e*np.eye(2)[b])-q(z-e*np.eye(2)[b]))[a]/(2*e) for b in range(2)] for a in range(2)])
    def omega(M):
        out = np.zeros(3)
        for k in range(3):
            vs = [v for ij, v in V.items() if k in ij]; A, B = vs
            dA = np.linalg.solve(lin(A), -aff(M, A)); dB = np.linalg.solve(lin(B), -aff(M, B))
            # m_k affine with m_k(A) = -g_k.dA, m_k(B) = -g_k.dB ; along the line parametrised by s
            mA, mB = -g[k]@dA, -g[k]@dB
            t = (B-A); mid = A+0.5*t; m_mid = 0.5*(mA+mB); gm = (mB-mA)/np.dot(t, t)*t    # gradient along the line
            # K_k at mid
            e = 1e-6; n = g[k]/np.dot(g[k], g[k]); K = (q(mid+e*n)-q(mid-e*n))@g[k]/(2*e)
            val = aff(M, mid)@g[k]-K*m_mid+q(mid)@gm      # = omega_k S_k(mid)
            S = 0.25*np.dot(t, t)
            out[k] = val/S
        return out
    Om = np.array([omega(M) for M in basis]).T
    print('rank of omega on the 6-dim space of affine fields:', np.linalg.matrix_rank(Om, tol=1e-6), ' singular values', np.linalg.svd(Om)[1])
    # derivatives of (3.1) with respect to h
    D = []
    for i in range(3):
        e = 1e-6; F = lambda z: (q(z, h+e*np.eye(3)[i])-q(z, h-e*np.eye(3)[i]))/(2*e)
        f0 = F(np.zeros(2)); fx = F(np.array([1., 0]))-f0; fy = F(np.array([0, 1.]))-f0; D.append(np.column_stack([f0, fx, fy]).reshape(-1))
    D = np.array(D).T; print('omega applied to d(3.1)/dh_i (should vanish):', np.abs(Om@D).max(), ' rank', np.linalg.matrix_rank(D, tol=1e-6))
    # Melnikov check
    def gapk(M, eta, k):
        f = lambda z: q(z)+eta*aff(M, z)
        vs = [v for ij, v in V.items() if k in ij]
        t0 = vs[1]-vs[0]; mid = 0.5*(vs[0]+vs[1])
        if q(mid)@t0 < 0: vs = vs[::-1]
        def zero(z):
            for _ in range(30):
                e = 1e-6; J = np.array([[(f(z+e*np.eye(2)[b])-f(z-e*np.eye(2)[b]))[a]/(2*e) for b in range(2)] for a in range(2)]); dz = np.linalg.solve(J, f(z)); z = z-dz
                if np.linalg.norm(dz) < 1e-14: break
            return z, J
        A, JA = zero(vs[0]); B, JB = zero(vs[1]); t = B-A; t /= np.linalg.norm(t); mid = 0.5*(vs[0]+vs[1])
        t00 = (vs[1]-vs[0])/np.linalg.norm(vs[1]-vs[0])
        def sh(z0, J, sg):
            w, U = np.linalg.eig(J); i = int(np.argmax(sg*np.real(w))); v = np.real(U[:, i]); v = v*np.sign(v@(sg*t))
            r = lambda tt, s: sg*f(s)
            ev = lambda tt, s: (s-mid)@t00
            ev.terminal = True
            s = solve_ivp(r, (0, 1e4), z0+1e-7*v, method='DOP853', rtol=1e-12, atol=1e-14, events=ev); return s.y_events[0][0]
        a, b = sh(A, JA, 1), sh(B, JB, -1)
        return (a-b)@g[k]        # gap in the coordinate L_k
    def jk(k):
        vs = [v for ij, v in V.items() if k in ij]; A, B = vs
        if q(0.5*(A+B))@(B-A) < 0: A, B = B, A
        T = B-A; Ln = np.linalg.norm(T); T /= Ln
        qs = lambda s: q(A+s*T)@T          # ds/dt
        e = 1e-6; n = g[k]/np.dot(g[k], g[k]); K = lambda s: (q(A+s*T+e*n)-q(A+s*T-e*n))@g[k]/(2*e)
        # int S exp(-int_0^t K) dt = int S/qs exp(-int K/qs ds) ds ; qs = c s(Ln-s), S = s(Ln-s)
        cc = qs(Ln/2)/(Ln**2/4); K0, K1 = K(0.), K(Ln)       # K affine in s
        # int_{Ln/2}^s K/(c s (L-s)) ds
        ex = lambda s: (K0/(cc*Ln))*np.log(s/(Ln-s))+((K1-K0)/Ln/cc)*(-np.log((Ln-s)/(Ln/2)))
        return quad(lambda s: np.exp(-ex(s))/cc, 0, Ln, limit=200)[0]
    M = rng.normal(size=(2, 3)); eta = 1e-5; om = omega(M)
    for k in range(3):
        gg = (gapk(M, eta, k)-gapk(M, -eta, k))/(2*eta)
        print('  side %d: d gap/d eta (numerical) = %.6f ; omega_k*j_k = %.6f  (omega_k=%.5f, j_k=%.5f)' % (k+1, gg, om[k]*jk(k), om[k], jk(k)))
    # restriction to B_p: first component without linear part (xi=(1,0)) at the critical point of P: affine fields with zero P-gradient
    Bp = [np.array([[1, 0, 0], [0, 0, 0]]), np.array([[0, 0, 0], [1, 0, 0]]), np.array([[0, 0, 0], [0, 1, 0]]), np.array([[0, 0, 0], [0, 0, 1]])]
    R = np.array([omega(np.array(b, float)) for b in Bp]).T; print('omega on B_p: singular values', np.linalg.svd(R)[1], ' (rank 3 <=> d g^p/d w^p invertible)')
run((-1., 0., 1.), (3., 1., 4.), (-1.3, .2, .4)); print()
run((-1., .3, 1.5), (1.5, 1., 1.7), (0.7, .2, -.4)); print()
run((-.2, .3, 2.5), (.4, 2., 1.1), (0.7, .2, .9))
