"""Independent numerical model for section 3.

Fields (rescaled coordinates X,Y, p=(0,0), q=(1,0), Z=X(X-1)):
   v = vhat[0] + (1-jets at p(alpha), q(alpha)) + e-part + d*(higher order terms with zero 1-jets at p,q)
p(alpha), q(alpha) = critical points of the first component P (xi=(1,0)), normalised to (0,0),(1,0).
Parameters: th = (bp1,bp2,ap1,ap2, bq1,bq2,aq1,aq2, e1,e2,e3)
"""
import numpy as np
from scipy.integrate import solve_ivp

class Model:
    def __init__(self, c=(-1., 0., 1.), l=(3., 1., 4.), d=0.0, pert=None):
        self.c = np.array(c, float); self.l = np.array(l, float); self.d = d
        # pert: dict with coefficient arrays for higher order terms
        self.pert = pert
        c1, c2, c3 = self.c
        V = np.array([[1, ci, ci**2] for ci in self.c])
        self.Vinv = np.linalg.inv(V)          # (s2,s1,s0) = Vinv @ e

    def field(self, th):
        c1, c2, c3 = self.c; l1, l2, l3 = self.l; d = self.d; pt = self.pert
        bp1, bp2, ap1, ap2, bq1, bq2, aq1, aq2, e1, e2, e3 = th
        s2, s1, s0 = self.Vinv @ np.array([e1, e2, e3])
        if pt is not None:
            u = pt['P']; w = pt['Q']
        def f(t, s, sgn=1.0):
            X, Y = s
            Z = X*(X-1); Zp = 2*X-1
            f1 = Y-c1*Z; f2 = Y-c2*Z; f3 = Y-c3*Z
            t1 = l1*f2*f3; t2 = l2*f1*f3; t3 = l3*f1*f2
            P = t1+t2+t3; Q = Zp*(c1*t1+c2*t2+c3*t3)
            Hp = (1-X)**2*(1+2*X); Hq = X*X*(3-2*X)
            P = P + bp1*Hp + bq1*Hq
            Q = Q + bp2*Hp + ap1*X*(1-X)**2 + ap2*(1-X)*Y + bq2*Hq + aq1*X*X*(X-1) + aq2*X*Y
            Q = Q + s2*Z*Z + s1*Z*Y + s0*Y*Y
            if pt is not None and d != 0:
                P = P + d*(u[0]*Z*Z*X + u[1]*Z*Y*X + u[2]*Y*Y*X + u[3]*Z*Z + u[4]*Z*Y + u[5]*Y*Y)
                Q = Q + d*(w[0]*Z*Z*X*X + w[1]*Z*Y*X*X + w[2]*Y*Y*X*X + w[3]*Z*Z*Y + w[4]*Z*Y*Y + w[5]*Y**3
                           + w[6]*Z*Z*X + w[7]*Z*Y*X + w[8]*Y*Y*X)
            return np.array([sgn*P, sgn*Q])
        return f

def jac(f, z, h=1e-6):
    J = np.zeros((2, 2))
    for k in range(2):
        e = np.zeros(2); e[k] = h
        # 4th order central difference
        J[:, k] = (8*(f(0, z+e)-f(0, z-e)) - (f(0, z+2*e)-f(0, z-2*e)))/(12*h)
    return J

def newton_zero(f, z, h=1e-6, tol=1e-15, it=60):
    z = np.array(z, float)
    for _ in range(it):
        J = jac(f, z, h); dz = np.linalg.solve(J, f(0, z)); z = z-dz
        if np.linalg.norm(dz) < tol: break
    return z

class Saddle:
    def __init__(self, f, z, h):
        self.z = newton_zero(f, z, h)
        J = jac(f, self.z, h)
        w, V = np.linalg.eig(J)
        if np.iscomplexobj(w) and np.max(np.abs(np.imag(w))) > 0: raise RuntimeError('not a saddle (complex)')
        w = np.real(w); V = np.real(V)
        if w[0]*w[1] >= 0: raise RuntimeError('not a saddle')
        iu = int(np.argmax(w)); is_ = 1-iu
        self.mu_p = w[iu]; self.mu_m = -w[is_]
        self.u = V[:, iu]/np.linalg.norm(V[:, iu]); self.s = V[:, is_]/np.linalg.norm(V[:, is_])
        self.lam = self.mu_m/self.mu_p

def shoot(f, z0, direction, sgn, section, scale, Tmax=1e4, rtol=1e-11):
    """integrate the separatrix from z0 in 'direction' (unit vector), time direction sgn, until section(z)=0."""
    delta = 1e-6*scale
    start = z0+delta*direction
    def rhs(t, s):
        v = f(t, s, sgn); n = np.hypot(v[0], v[1]); r = np.hypot(*(s-z0))
        return v/n*min(max(r, delta), 1.0)    # time ~ log distance from the saddle
    ev = lambda t, s: section(s)
    ev.terminal = True
    sol = solve_ivp(rhs, (0, 45), start, method='DOP853', rtol=rtol, atol=1e-13*scale, events=ev)
    if len(sol.t_events[0]) == 0:
        return None
    return sol.y_events[0][0]

def orient(vec, target):
    return vec if np.dot(vec, target) > 0 else -vec

def side_gap(f, v, w, scale):
    """gap (relative) of the connection v->w across the perpendicular bisector."""
    dvec = w.z-v.z; L = np.linalg.norm(dvec); t = dvec/L; n = np.array([-t[1], t[0]]); m = 0.5*(v.z+w.z)
    sec = lambda s: np.dot(s-m, t)
    a = shoot(f, v.z, orient(v.u, dvec), 1.0, sec, L)
    b = shoot(f, w.z, orient(w.s, -dvec), -1.0, sec, L)
    if a is None or b is None: raise RuntimeError('side separatrix does not reach the section')
    return np.dot(a-b, n)/L

def long_gap(f, v, w, scale_v, scale_w, dirv, dirw):
    """gap in the coordinate c=Y/Z on X=1/2 of the connection v->w; dirv/dirw = sign of X-direction in which the separatrices start"""
    sec = lambda s: s[0]-0.5
    a = shoot(f, v.z, orient(v.u, np.array([dirv, 0.])), 1.0, sec, max(scale_v, 1e-3))
    b = shoot(f, w.z, orient(w.s, np.array([dirw, 0.])), -1.0, sec, max(scale_w, 1e-3))
    if a is None or b is None: raise RuntimeError('long separatrix does not reach X=1/2')
    Z = -0.25
    return (a[1]-b[1])/Z

def local_triangle(c, l, side, eps, l_override=None):
    """fields (3.1): returns (b1,b2,a1,a2), vertices relative to p(alpha) or q(alpha); branch X of the paper.
       side='p': l_i = Y + c_i X ; side='q': l_i = Y - c_i X'."""
    s = 1.0 if side == 'p' else -1.0
    g = np.array([[s*ci, 1.0] for ci in c])     # gradients of ell_i (x,y)
    h0 = np.array([-eps, 0., 0.]) if side == 'p' else np.array([0., 0., eps])
    l = np.array(l)
    idx = [(0, 1, 2), (1, 0, 2), (2, 0, 1)]
    # linear part of P: sum l_i (h_j ell_k + h_k ell_j); h = h0 + g@s
    def linP(h):
        r = np.zeros(2)
        for i, j, k in idx: r += l[i]*(h[j]*g[k]+h[k]*g[j])
        return r
    A = np.column_stack([linP(g @ np.array([1., 0.])), linP(g @ np.array([0., 1.]))])
    sft = np.linalg.solve(A, -linP(h0)); h = h0+g@sft
    b1 = sum(l[i]*h[j]*h[k] for i, j, k in idx)
    # second component: J grad ell_i = (ell_y, -ell_x) = (1, -s c_i)
    b2 = sum(-s*c[i]*l[i]*h[j]*h[k] for i, j, k in idx)
    a = np.zeros(2)
    for i, j, k in idx: a += -s*c[i]*l[i]*(h[j]*g[k]+h[k]*g[j])
    def inter(i, j): return np.linalg.solve(np.array([g[i], g[j]]), -np.array([h[i], h[j]]))
    if side == 'p': verts = {'I': inter(1, 2), 'S1': inter(0, 2), 'M': inter(0, 1)}
    else: verts = {'Ip': inter(0, 1), 'S2': inter(0, 2), 'Mp': inter(1, 2)}
    return np.array([b1, b2, a[0], a[1]]), verts

ARROWS = [('I', 'S1'), ('S1', 'M'), ('M', 'I'), ('Ip', 'Mp'), ('Mp', 'S2'), ('S2', 'Ip'), ('S1', 'Ip'), ('Ip', 'I'), ('I', 'S2')]

def saddles(model, th, epsp, epsq, guess):
    f = model.field(th)
    S = {}
    for k in ('I', 'S1', 'M'): S[k] = Saddle(f, guess[k], 1e-4*epsp)
    for k in ('Ip', 'S2', 'Mp'): S[k] = Saddle(f, guess[k], 1e-4*epsq)
    return f, S

def gaps(model, th, epsp, epsq, guess):
    f, S = saddles(model, th, epsp, epsq, guess)
    g = [side_gap(f, S['I'], S['S1'], epsp), side_gap(f, S['S1'], S['M'], epsp), side_gap(f, S['M'], S['I'], epsp),
         side_gap(f, S['Ip'], S['Mp'], epsq), side_gap(f, S['Mp'], S['S2'], epsq), side_gap(f, S['S2'], S['Ip'], epsq),
         long_gap(f, S['S1'], S['Ip'], epsp, epsq, 1, -1), long_gap(f, S['Ip'], S['I'], epsq, epsp, -1, 1),
         long_gap(f, S['I'], S['S2'], epsp, epsq, 1, -1)]
    return np.array(g), S
