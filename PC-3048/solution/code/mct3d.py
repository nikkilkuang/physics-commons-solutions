"""Mode-coupling theory in d=3 on a wave-vector grid: structure factors, glass form factors, critical amplitudes and the
couplings of the A3 (and A2) stochastic beta-equation.   Units: hard-core diameter = 1, n = 6 phi/pi.

Conventions (Goetze-Sperl, cond-mat/0205289):  f/(1-f) = F_q[f],   A1 = (1-f_q) dF_q/df_k (1-f_k),
   sum a* a = 1, sum a* a^2 = 1,  phi_q = f_q + (1-f_q) a_q g + ...
   sigma + s(x) = -Gam lap g + mu2 g^2 + J[g] + mu3 g^3.
"""
import numpy as np
from numba import njit, prange
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import make_interp_spline
from scipy.optimize import root

# ---------------------------------------------------------------- structure factor via Baxter factorisation
class SquareWell:
    """Q(r) for hard core + square well of width delta, depth u = u0/kT.  closure 'MSA' (c = u in the well) or 'PY'.
    u = 0 is the Percus-Yevick hard-sphere fluid."""
    def __init__(self, phi, u=0.0, delta=0.03, closure='MSA', n=20, ng=24):
        self.phi, self.u, self.delta, self.closure = phi, u, delta, closure
        self.rho = 6*phi/np.pi
        if u == 0.0:
            a = (1+2*phi)/(1-phi)**2; b = -1.5*phi/(1-phi)**2
            self.a, self.b, self.c = a, b, -a/2-b; self.shell = None; return
        d = delta; e = 12*phi
        x = 0.5*d*(1-np.cos(np.pi*(np.arange(n)+0.5)/n))            # Chebyshev nodes on [0,d]
        w = (-1.0)**np.arange(n)*np.sin(np.pi*(np.arange(n)+0.5)/n)  # barycentric weights
        def interp(y):
            y = np.atleast_1d(y); D = y[:, None]-x[None, :]
            ex = np.abs(D) < 1e-15*d; D = np.where(ex, 1.0, D); W = w/D; A = W/W.sum(1, keepdims=True)
            for i in np.where(ex.any(1))[0]: A[i] = ex[i].astype(float)
            return A
        t, tw = leggauss(ng); t = 0.5*(t+1); tw = 0.5*tw
        fwd = np.zeros((n, n, n)); bwd = np.zeros((n, n, n))          # int_r^d A(s)B(s-r)ds ;  int_0^r A(r-s)B(s)ds
        integ = np.zeros((n, n))                                       # int_r^d A(s) ds
        for j, r in enumerate(x):
            s = r+(d-r)*t; Ia, Ib = interp(s), interp(s-r)
            fwd[j] = np.einsum('g,gi,gk->ik', tw*(d-r), Ia, Ib); integ[j] = (tw*(d-r))@Ia
            s = r*t; bwd[j] = np.einsum('g,gi,gk->ik', tw*r, interp(r-s), interp(s))
        full = (tw*d)@interp(d*t); full1 = (tw*d*d*t)@interp(d*t); at0 = interp(0.0)[0]
        Dm = np.zeros((n, n))                                          # differentiation matrix
        for i in range(n):
            for k in range(n):
                if i != k: Dm[i, k] = w[k]/w[i]/(x[i]-x[k])
            Dm[i, i] = -Dm[i].sum()
        def abc(q1, q3):
            c0 = at0@q3                                                # Q(1)
            P = lambda m: (1-d**(m+1))/(m+1)                           # int_d^1 r^m
            # Q_II = a r^2/2 + b r + c, c = c0 - a/2 - b
            Ia, Ib, Ic = P(2)/2-P(0)/2, P(1)-P(0), P(0); Ja, Jb, Jc = P(3)/2-P(1)/2, P(2)-P(1), P(1)
            k0 = full@q1+full@q3+c0*Ic; k1 = full1@q1+full1@q3+full@q3+c0*Jc
            a, b = np.linalg.solve([[1+e*Ia, e*Ib], [-e*Ja, 1-e*Jb]], [1-e*k0, e*k1])
            return a, b, c0-a/2-b
        def unpack(z): return z[:n], z[n:2*n], z[2*n:]
        gam = 1-np.exp(-u)
        def residual(z):
            q1, q3, G = unpack(z); a, b, c = abc(q1, q3); q3p = Dm@q3
            r3 = np.einsum('jik,i,k->j', fwd, q3, q1)
            G_new = a*(1+x)+b-q3p+e*np.einsum('jik,i,k->j', bwd, G, q1)
            conv = np.einsum('jik,i,k->j', fwd, q3, G)                 # int_r^d G(s-r) q3(s) ds
            corr = integ@(e*conv)                                      # q1 = Q_II + int_r^d e*conv
            q1_new = a*x**2/2+b*x+c+corr
            if closure == 'MSA':
                q3_new = e*r3+u*((1+d)**2-(1+x)**2)/2
            else:
                # q3' = -gam G + e int_r^d q3'(s) q1(s-r) ds, q3(d) = 0
                rhs = -gam*G+e*np.einsum('jik,i,k->j', fwd, q3p, q1); q3_new = -(integ@rhs)
            return np.concatenate([q1_new-q1, q3_new-q3, (G_new-G)*d])
        def guess(v):
            K = v*d; a0 = (1+2*phi-12*phi*K*(1-phi))/(1-phi)**2; b0 = (-1.5*phi+6*phi*K*(1-phi))/(1-phi)**2
            return np.concatenate([a0*x**2/2+b0*x+K-a0/2-b0, K*(1-x/d), np.full(n, K/d)])
        opt = dict(xtol=1e-13, maxfev=20000)
        if closure == 'MSA':
            sol = root(residual, guess(u), method='hybr', options=opt)
        else:                                                          # seed with the MSA solution of equal well strength
            v = gam*7.5
            for _ in range(4):
                closure, u_keep, u = 'MSA', u, v; sol = root(residual, guess(v), method='hybr', options=opt); closure, u = 'PY', u_keep
                v = gam*np.mean(unpack(sol.x)[2]/(1+x))
            sol = root(residual, sol.x, method='hybr', options=opt)
        self.res = np.max(np.abs(residual(sol.x)))
        if self.res > 1e-9: raise RuntimeError(f'structure factor not converged: {self.res:.2e} {sol.message}')
        q1, q3, G = unpack(sol.x); self.a, self.b, self.c = abc(q1, q3)
        tt, ttw = leggauss(60); tt = 0.5*d*(tt+1); ttw = 0.5*d*ttw
        Ix = interp(tt); self.shell = (tt, ttw, Ix@q1-(self.a*tt**2/2+self.b*tt+self.c), Ix@q3); self.G = G; self.x = x
    def Qhat(self, q):
        q = np.asarray(q, float); z = 1j*q; E = np.exp(z)
        small = np.abs(q) < 1e-2; zz = np.where(small, 1.0, z)
        m0 = (E-1)/zz; m1 = (E-m0)/zz; m2 = (E-2*m1)/zz
        ser = lambda m: sum(z**k/np.prod(np.arange(1, k+1, dtype=float))/(k+m+1) for k in range(8))
        m0, m1, m2 = [np.where(small, ser(m), v) for m, v in enumerate((m0, m1, m2))]
        I = self.a*m2/2+self.b*m1+self.c*m0
        if self.shell is not None:
            t, w, d1, q3 = self.shell; ph = np.exp(1j*np.multiply.outer(q, t))
            I = I+ph@(w*d1)+E*(ph@(w*q3))
        return 1-12*self.phi*I
    def S(self, q): return 1/np.abs(self.Qhat(q))**2
    def c_q(self, q): return (1-1/self.S(q))/self.rho

# ---------------------------------------------------------------- mode-coupling functional
@njit(parallel=True, fastmath=True, cache=True)
def _bilinear(q, c, u, v, pref):
    """pref_q * sum_{k,p} k p [ (q^2+k^2-p^2) c_k + (q^2+p^2-k^2) c_p ]^2 u_k v_p"""
    M = len(q); out = np.zeros(M)
    for i in prange(M):
        q2 = q[i]*q[i]; tot = 0.0
        for j in range(M):
            k2 = q[j]*q[j]; ck = c[j]; s = 0.0
            for l in range(abs(i-j), min(i+j+1, M)):
                p2 = q[l]*q[l]; w = (q2+k2-p2)*ck+(q2+p2-k2)*c[l]; s += q[l]*w*w*v[l]
            tot += q[j]*u[j]*s
        out[i] = pref[i]*tot
    return out
@njit(parallel=True, fastmath=True, cache=True)
def _jac(q, c, wS, f, pref):
    """d/df_k of the quadratic form above with u = v = wS*f"""
    M = len(q); J = np.zeros((M, M))
    for i in prange(M):
        q2 = q[i]*q[i]
        for j in range(M):
            k2 = q[j]*q[j]; ck = c[j]; s = 0.0
            for l in range(abs(i-j), min(i+j+1, M)):
                p2 = q[l]*q[l]; w = (q2+k2-p2)*ck+(q2+p2-k2)*c[l]; s += q[l]*w*w*wS[l]*f[l]
            J[i, j] = 2*pref[i]*q[j]*wS[j]*s
    return J
@njit(parallel=True, fastmath=True, cache=True)
def _grad(q, c, c1, c2, wS, f, pref, L, R, lapB, d):
    """sum_k L_k sum_{p,l} T0 f_l R_p [ W^2 lap(ln B) + W lap W - |grad W|^2 ],  W = K.P c_p + K.l c_l  (P = K-l, l fixed)"""
    M = len(q); out = np.zeros(M)
    for i in prange(M):
        K = q[i]; K2 = K*K; tot = 0.0
        for j in range(M):
            p = q[j]; p2 = p*p; s = 0.0
            for l in range(abs(i-j), min(i+j+1, M)):
                el = q[l]; l2 = el*el
                KP = 0.5*(K2+p2-l2); Kl = 0.5*(K2+l2-p2); Pl = 0.5*(K2-p2-l2)
                W = KP*c[j]+Kl*c[l]
                # grad W = (K+P) c_p + KP c'_p P/p + l c_l   = K*A + P*B + l*C
                A = c[j]; B = c[j]+KP*c1[j]/p; C = c[l]
                g2 = A*A*K2+B*B*p2+C*C*l2+2*A*B*KP+2*A*C*Kl+2*B*C*Pl
                lapW = 2*d*c[j]+2*(KP+p2)/p*c1[j]+KP*(c2[j]+(d-1)*c1[j]/p)
                s += el*wS[l]*f[l]*(W*W*lapB[i]+W*lapW-g2)
            tot += p*wS[j]*R[j]*s
        out[i] = 2*4*pref[i]*L[i]*tot      # factor 4: [..]^2 = 4 W^2
    return out

class MCT:
    def __init__(self, sf, M=300, h=0.2):
        self.sf, self.M, self.h = sf, M, h; q = h*(np.arange(M)+0.5); self.q = q; self.n = sf.rho
        self.S = sf.S(q); self.c = sf.c_q(q)
        self.pref = self.n*self.S*h*h/(32*np.pi**2*q**5)
    def F(self, f, g=None):
        g = f if g is None else g; return _bilinear(self.q, self.c, self.S*f, self.S*g, self.pref)
    def jac(self, f): return _jac(self.q, self.c, self.S, f, self.pref)
    def solve_f(self, f0=None, tol=1e-13, itmax=20000):
        """maximal solution: monotone iteration from f=1 followed by Newton polishing when it converges"""
        f = np.ones(self.M) if f0 is None else f0.copy()
        for it in range(itmax):
            m = self.F(f); fn = m/(1+m); e = np.max(np.abs(fn-f)); f = fn
            if e < tol: break
        return f, it
    def bordered(self, f, s, ell, f0, w, itmax=60):
        """solve f/(1-f) - F[f] = sig*w (component form) with ell.(f-f0) = s ; returns f, sig"""
        sig = 0.0
        for it in range(itmax):
            r = np.concatenate([f/(1-f)-self.F(f)-sig*w, [ell@(f-f0)-s]])
            J = np.zeros((self.M+1,)*2); J[:-1, :-1] = np.diag(1/(1-f)**2)-self.jac(f); J[:-1, -1] = -w; J[-1, :-1] = ell
            dx = np.linalg.solve(J, -r); f = f+dx[:-1]; sig += dx[-1]
            if np.max(np.abs(dx)) < 1e-13: break
        return f, sig
    def critical(self, f):
        """eigenvectors a*, a of A1 for the largest eigenvalue, normalised; lambda, X, zeta, mu3"""
        A1 = (1-f)[:, None]*self.jac(f)*(1-f)[None, :]
        w, V = np.linalg.eig(A1); i = np.argmax(w.real); E = w[i].real; a = V[:, i].real
        w2, U = np.linalg.eig(A1.T); k = np.argmax(w2.real); b = U[:, k].real
        a = a*np.sign(a[np.argmax(np.abs(a))]); b = b*np.sign(b[np.argmax(np.abs(b))])
        a = a*(b@a)/(b@a**2); b = b/(b@a)
        A2aa = (1-f)*self.F((1-f)*a); lam = b@A2aa
        rhs = A2aa-a*a; rhs = rhs-a*(b@rhs)
        X = np.linalg.solve(np.eye(self.M)-A1+np.outer(a, b)*E, rhs); X = X-a*(b@X)
        zeta = b@(a*X+a**3/2); mu3 = 2*zeta-2*b@((1-f)*self.F((1-f)*a, (1-f)*X))
        return dict(E=E, a=a, b=b, lam=lam, X=X, zeta=zeta, mu3=mu3, A1=A1)
    def gradient(self, f, cr, d=3):
        """Gamma: E(Q) = 1 - Gamma Q^2"""
        q = self.q; e = 0.01; sf = self.sf
        cs = [sf.c_q(np.abs(q+m*e)) for m in (-2, -1, 0, 1, 2)]
        c1 = (cs[0]-8*cs[1]+8*cs[3]-cs[4])/(12*e); c2 = (-cs[0]+16*cs[1]-30*cs[2]+16*cs[3]-cs[4])/(12*e*e)
        lS = [np.log(sf.S(np.abs(q+m*e))) for m in (-2, -1, 0, 1, 2)]
        s1 = (lS[0]-8*lS[1]+8*lS[3]-lS[4])/(12*e); s2 = (-lS[0]+16*lS[1]-30*lS[2]+16*lS[3]-lS[4])/(12*e*e)
        sp = make_interp_spline(np.concatenate([-q[:6][::-1], q]), np.log(1-np.concatenate([f[:6][::-1], f])), k=5)
        l1 = s1+sp.derivative(1)(q)-2/q; l2 = s2+sp.derivative(2)(q)+2/q**2; lapB = l2+(d-1)*l1/q
        out = _grad(q, self.c, c1, c2, self.S, f, self.pref, cr['b']*(1-f), (1-f)*cr['a'], lapB, d)
        return -out.sum()/(4*d)
    def f0(self, f):
        """q -> 0 limit of the form factor"""
        q = self.q; e = 0.01; c1 = (self.sf.c_q(np.abs(q-2*e))-8*self.sf.c_q(np.abs(q-e))+8*self.sf.c_q(q+e)-self.sf.c_q(q+2*e))/(12*e)
        S0 = float(self.sf.S(np.array([0.0]))[0]); x = q*c1; c = self.c
        m = self.n*S0/(4*np.pi**2)*np.sum(q**2*self.S**2*f**2*(c**2+2*c*x/3+x**2/5))*self.h
        return m/(1+m), S0
    def comparison(self, f, cr, dsig_dlnn):
        """q -> 0 quantities and two expressions quoted for comparison in Sec. 6 (the noise strength itself is computed in noise_strength.py):
        D_fixc = (dsigma/dn at fixed c(q))^2 n Fc(0);  D_ljs = mu^2 n Fc(0) with the single vertex of arXiv:2512.13092, mu = sum a* c S f"""
        f0, S0 = self.f0(f); Fc0 = S0*f0; b, S, c, n = cr['b'], self.S, self.c, self.n
        mu = b@(c*S*f)
        dfix = b@((1-f)*(self.F(f)*(1/n+c*S)+2*self.F(f, c*S*f)))
        full = dsig_dlnn/n
        return dict(f0=f0, S0=S0, Fc0=Fc0, mu=mu, dsdn_fixc=dfix, dsdn=full,
                    D_fixc=dfix**2*n*Fc0, D_ljs=mu**2*n*Fc0)
