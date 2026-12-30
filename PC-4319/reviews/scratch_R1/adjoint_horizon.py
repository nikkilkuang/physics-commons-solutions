"""Referee R1: Lemma 3.3 INCLUDING the horizons, on the glued metric (5.4) (one centred hole), regular tensors only.
If a boundary term at a horizon had been overlooked, the defect would not vanish.  Control: a tensor violating (4.4) (a1 != a2 at the horizon)."""
import numpy as np
from uniform_test import background, ML
rng = np.random.default_rng(5)
def run(m, l, par, n=400, violate=False, period_mismatch=None):
    T = np.log(4/m); t = (np.arange(n)+.5)*T/n
    rho, N, S = background(m, t)
    args = [N.d(q) for q in range(4)]+[S.d(q) for q in range(4)]*2+[float(l*(l+1))]
    def ev(fn):
        A = fn(*args); return np.array([[np.broadcast_to(np.asarray(A[i][j], float), (n,)) for j in range(7)] for i in range(7)]).copy()
    M0, M1, M2 = [ev(fn) for fn in ML]
    for i in range(7): M0[i, i] += 3
    w0 = np.pi/T; K = 14
    def ser(kind):
        c = rng.normal(size=K)/(1+np.arange(K))
        kk = np.arange(K)*w0
        if kind == 'cos': return np.array([sum(c[j]*np.cos(kk[j]*t) for j in range(K)), sum(-c[j]*kk[j]*np.sin(kk[j]*t) for j in range(K)), sum(-c[j]*kk[j]**2*np.cos(kk[j]*t) for j in range(K))])
        return np.array([sum(c[j]*np.sin(kk[j]*t) for j in range(K)), sum(c[j]*kk[j]*np.cos(kk[j]*t) for j in range(K)), sum(-c[j]*kk[j]**2*np.sin(kk[j]*t) for j in range(K))])
    def mul(a, b): return np.array([a[0]*b[0], a[1]*b[0]+a[0]*b[1], a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]])
    def ten():
        a = np.zeros((7, 3, n))
        if par == 'even':
            sg = np.array([np.sin(w0*t), w0*np.cos(w0*t), -w0**2*np.sin(w0*t)])
            a[1] = ser('cos'); a[0] = a[1]+mul(mul(sg, sg), ser('cos'))
            if violate: a[0] = a[0]+np.array([np.ones(n), 0*t, 0*t])
            a[3] = ser('cos')
            if l >= 1: a[2] = ser('sin')
            if l >= 2: a[4] = ser('cos')
        else:
            a[5] = ser('sin')
            if l >= 2: a[6] = ser('cos')
        return a
    def L(a): return np.einsum('ijn,jn->in', M0, a[:, 0])+np.einsum('ijn,jn->in', M1, a[:, 1])+np.einsum('ijn,jn->in', M2, a[:, 2])
    Lm = l*(l+1)
    def ip(b, a):
        return (b[0]*a[0]+b[1]*a[1]+2*Lm*b[2]*a[2]+2*b[3]*a[3]-Lm*(b[3]*a[4]+b[4]*a[3])+Lm*(Lm-1)*b[4]*a[4]+2*Lm*b[5]*a[5]+2*Lm*(Lm-2)*b[6]*a[6])
    # E in the orthonormal frame:  ' = (1/S) d/dt
    N0, N1, N2 = N.d(0), N.d(1), N.d(2); S0, S1, S2 = S.d(0), S.d(1), S.d(2)
    Np, Sp = N1/S0, S1/S0; Npp = N2/S0**2-N1*S1/S0**3; Spp = S2/S0**2-S1**2/S0**3
    r00 = -(Npp+2*Np*Sp/S0)/N0; r11 = -(Npp/N0+2*Spp/S0); r22 = 1/S0**2-Spp/S0-(Sp/S0)**2-Np*Sp/(N0*S0)
    R = r00+r11+2*r22; e0, e1, e2 = r00-R/2+3, r11-R/2+3, r22-R/2+3
    def tr(a): return a[0]+a[1]+2*a[3]-Lm*a[4]
    def Ek(a): return e0*a[0]+e1*a[1]+e2*(2*a[3]-Lm*a[4])
    def Z(a):
        t_, s_ = tr(a), Ek(a)
        z = np.zeros((7, n)); z[0] = -.5*t_*e0+.5*s_; z[1] = -.5*t_*e1+.5*s_; z[3] = -.5*t_*e2+.5*s_
        return z
    dv = N0*S0**3*T/n
    a, b = ten(), ten()
    La, Lb = L(a), L(b)
    I = lambda f: (f*dv).sum()
    x1, x2, x3 = I(ip(La, b[:, 0])), I(ip(a[:, 0], Lb) if False else ip(Lb, a[:, 0])), I(ip(Z(a[:, 0]), b[:, 0]))
    scale = I(np.abs(ip(La, b[:, 0])))+I(np.abs(ip(Lb, a[:, 0])))
    return x1, x2, x3, (x1-x2-x3)/scale, max(np.abs(e0).max(), np.abs(e1).max(), np.abs(e2).max())
if __name__ == '__main__':
    for m in (0.05, 0.01):
        for (l, par) in [(0, 'even'), (1, 'even'), (1, 'odd'), (2, 'even'), (2, 'odd'), (3, 'even')]:
            out = []
            for n in (200, 400, 800, 1600, 3200, 6400):
                rng = np.random.default_rng(77); globals()['rng'] = rng
                out.append(run(m, l, par, n))
            print(f'm={m} l={l} {par:4s}: <La,b>={out[-1][0]: .8e} <a,Lb>={out[-1][1]: .8e} <Za,b>={out[-1][2]: .8e}; relative defect for n=200..6400:', ' '.join('%8.1e' % o[3] for o in out))
    o = []
    for n in (400, 800, 1600, 3200):
        globals()['rng'] = np.random.default_rng(77); o.append(run(0.05, 0, 'even', n, violate=True)[3])
    print('control, tensor violating (4.4) (not regular):', ['%.1e' % z for z in o])
