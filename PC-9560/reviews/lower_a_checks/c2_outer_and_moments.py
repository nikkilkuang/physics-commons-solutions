#!/usr/bin/env python3
"""Referee check C2 (Prop. 3.3, outer zone and gluing zone).
 (a) outer zone .7<=s<=1: exact nonlinear constraints from jets for random data; error order; strict DEC margin over many points.
 (b) gluing zone: all ten moments of L(h_0)-16 pi e and D(k_0)-8 pi e v by direct 3D quadrature of the second derivatives
     (no use of the commutator formula); with m_1 from (3.1) they vanish, with a wrong m_1 they do not.
 (c) (F2)/(3.5) sanity: m_1 -> m_* as lambda, kappa -> 0."""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jets import *
PI = np.pi; V = 4*PI/3; rng = np.random.default_rng(77); ok = True
def rep(name, good, info=""):
    global ok; ok &= bool(good); print(("PASS " if good else "FAIL ")+name+"   "+info, flush=True)
def rdata(ratio, a=0.3):
    Q = rng.normal(size=(3, 3)); Ric = (Q+Q.T)/2; Q = rng.normal(size=(3, 3)); K0 = (Q+Q.T)/2
    dK = rng.normal(size=(3, 3, 3)); dK = (dK+dK.transpose(0, 2, 1))/2                      # dK[m][i][j]
    Jv = lambda M: (np.einsum('jij->i', M)-np.einsum('ijj->i', M))/(8*PI)
    dK *= ratio*a/np.linalg.norm(Jv(dK)); Ric += (16*PI*a-np.trace(K0)**2+np.sum(K0**2)-np.trace(Ric))/3*np.eye(3)
    # full Riemann tensor in 3D from Ricci
    d = np.eye(3); S = np.trace(Ric)
    Rm = (np.einsum('ij,kl->ikjl', Ric, d)-np.einsum('il,kj->ikjl', Ric, d)+np.einsum('ij,kl->ikjl', d, Ric)-np.einsum('il,kj->ikjl', d, Ric)
          - S/2*(np.einsum('ij,kl->ikjl', d, d)-np.einsum('il,kj->ikjl', d, d)))               # R_{ikjl}: contraction over k,l gives Ric_ij
    assert np.allclose(np.einsum('ikjk->ij', Rm), Ric)
    return Rm, K0, dK, a, Jv(dK)
gl, wl = np.polynomial.legendre.leggauss(160)
def mk(lam, kap):
    chi1 = lambda s: kap+(1-kap)*step(2*(s-1+lam)/lam)[0]
    def M(s):                             # 4 pi int_s^1 (1-chi1) t^2 dt
        A = np.minimum(s, 1-lam); part = (1-kap)*((1-lam)**3-A**3)/3; lo = np.clip(s, 1-lam, 1-lam/2); hi = 1-lam/2
        x = (lo+hi)[..., None]/2+(hi-lo)[..., None]/2*gl; return 4*PI*(part+np.sum((hi-lo)[..., None]/2*wl*(1-chi1(x))*x*x, -1))
    return chi1, M
def coords(Y): return [J.var(Y, i) for i in range(3)]
def rad(Y):
    y = coords(Y); s = (y[0]*y[0]+y[1]*y[1]+y[2]*y[2])**0.5; return y, s
def tensors(Y, data, lam, kap):
    """jets of h_2+u ds^2, K_1+k'', q, s"""
    Rm, K0, dK, a, b = data; chi1, M = mk(lam, kap); y, s = rad(Y); N = len(Y); R_ = range(3)
    Ms = M(s.v); c1 = chi1(s.v); dM = -4*PI*(1-c1)*s.v**2
    z = 2*(s.v-1+lam)/lam; dc1 = (1-kap)*step(z)[1]*2/lam; ddM = 4*PI*dc1*s.v**2-8*PI*(1-c1)*s.v
    MJ = s.f(Ms, dM, ddM); C1 = s.f(c1, dc1, 0*dc1)      # second derivative of chi1 is not needed: k enters with one derivative
    n = [yi/s for yi in y]; Kq = [sum(K0[i, j]*y[j] for j in R_) for i in R_]; q = sum(Kq[i]*y[i] for i in R_)*0.5
    g2 = [[sum((-Rm[i, k, j, l]/3)*(y[k]*y[l]) for k in R_ for l in R_) for j in R_] for i in R_]
    u = 2*a*MJ/s
    hout = [[g2[i][j]+Kq[i]*Kq[j]+u*n[i]*n[j] for j in R_] for i in R_]
    B = [3*b[i]*MJ/(s*s) for i in R_]; C = [4*PI*b[i]*(s*(C1-1.0))+B[i] for i in R_]
    Bn = sum(B[i]*n[i] for i in R_); Cn = sum(C[i]*n[i] for i in R_); BT = [B[i]-Bn*n[i] for i in R_]
    kout = [[sum(dK[m, i, j]*y[m] for m in R_)+Cn*n[i]*n[j]+BT[i]*n[j]+n[i]*BT[j] for j in R_] for i in R_]
    return y, s, n, q, Kq, hout, kout, c1
# ---------------------------------------------------------------- (a)
def outer(Y, r, data, lam, kap, cub, qua):
    K0 = data[1]; y, s, n, q, Kq, hout, kout, c1 = tensors(Y, data, lam, kap); R_ = range(3); d = np.eye(3)
    z0, z1, z2 = step((s.v-0.7)/0.2); z1 = z1/0.2; z2 = z2/0.04
    # third derivative of zeta by finite difference of z2 (needed for the 2-jet of df and the 1-jet of Hess f)
    e = 1e-5; z3 = (step((s.v+e-0.7)/0.2)[2]-step((s.v-e-0.7)/0.2)[2])/0.04/(2*e)
    Z0, Z1, Z2 = s.f(z0, z1, z2), s.f(z1, z2, z3), s.f(z2, z3, 0*z3)
    df = [Z1*q*n[i]+Z0*Kq[i] for i in R_]
    Hf = [[Z2*q*n[i]*n[j]+Z1*(q*(float(i == j)-n[i]*n[j])/s+n[i]*Kq[j]+Kq[i]*n[j])+Z0*K0[i, j] for j in R_] for i in R_]
    g = [[float(i == j)+r**2*(hout[i][j]-df[i]*df[j])+r**3*Z0*sum(cub[k, i, j]*y[k]*y[(k+1) % 3]*y[(k+2) % 3]+cub[k, j, i]*y[k]*y[k]*y[k] for k in R_) for j in R_] for i in R_]
    K = [[r*Hf[i][j]+r**2*kout[i][j]+r**3*Z0*sum(qua[k, i, j]*y[k]*y[k] for k in R_) for j in R_] for i in R_]
    m, Jv, G, gi = constraints(g, K); return m/(16*PI), Jv/(8*PI), gi, c1
W = rng.normal(size=(600, 3)); W /= np.linalg.norm(W, axis=1)[:, None]; Y = W*(0.7+0.3*rng.random(600))[:, None]
for ratio in (0.3, 0.9):
    data = rdata(ratio); a, b = data[3], data[4]; lam, kap = 0.08, 0.02
    cub = rng.normal(size=(3, 3, 3))/10; cub = cub+cub.transpose(0, 2, 1); qua = rng.normal(size=(3, 3, 3))/10; qua = qua+qua.transpose(0, 2, 1); er = []; mar = []
    for r in (4e-3, 2e-3, 1e-3, 1e-7):
        mu, Jv, gi, c1 = outer(Y, r, data, lam, kap, cub, qua)
        er.append(max(np.max(abs(mu/r**2-c1*a)), np.max(abs(Jv/r**2-c1[:, None]*b)))); mar.append(np.min(mu-np.sqrt(np.einsum('nij,ni,nj->n', gi, Jv, Jv)))/r**2)
    rate = np.log2(np.array(er[:2])/np.array(er[1:3]))
    rep("(a) |J|/mu=%.1f: (mu,J)=r^2 chi_1(a,b)+O(r^3) on 600 points" % ratio, np.all(rate > 0.9), "sup error/r^2 %s, rates %s; min (mu-|J|)/r^2 at the smallest r: %.5f (claimed limit kappa(a-|b|) = %.5f)" % (["%.2e" % z for z in er], ["%.2f" % z for z in rate], mar[-1], kap*(a-np.linalg.norm(b))))
# ---------------------------------------------------------------- (b)
NR = int(sys.argv[1]) if len(sys.argv) > 1 else 64
zc, wc = np.polynomial.legendre.leggauss(28); ph = 2*PI*np.arange(56)/56
A = np.array([[np.sqrt(1-c*c)*np.cos(p), np.sqrt(1-c*c)*np.sin(p), c] for c in zc for p in ph]); wA = np.repeat(wc, 56)*2*PI/56
sr, wr = np.polynomial.legendre.leggauss(NR); sr = 0.625+0.035*sr; wr = 0.035*wr
Yq = (sr[:, None, None]*A[None]).reshape(-1, 3); Wq = (wr[:, None]*sr[:, None]**2*wA[None]).reshape(-1)
def params(data, lam, kap):
    a, b = data[3], data[4]; v = b/a; gm = 1/np.sqrt(1-v@v); chi1, M = mk(lam, kap)
    I1 = V*(1-0.343)-M(np.array([0.7]))[0]                      # 4 pi int_.7^1 chi_1 s^2
    x = 0.625+0.035*gl; Vchi = 4*PI*(np.sum(0.035*wl*step((x-0.59)/0.07)[0]*x*x)+(0.343-0.66**3)/3)
    m1 = (a*(V-I1-kap*Vchi)-gm**2*kap*(0.343*V-Vchi))/gm
    return v, gm, m1, V*a/gm
def moments(data, lam, kap, m1, v, gm):
    a, b = data[3], data[4]; y, s, n, q, Kq, hout, kout, c1 = tensors(Yq, data, lam, kap); R_ = range(3)
    Lm = np.eye(3)+(gm-1)*np.outer(v, v)/(v@v); X = [sum(Lm[i, j]*y[j] for j in R_) for i in R_]; R2 = sum(X[i]*X[i] for i in R_)
    t_ = np.linspace(0, 1, 2001); eta = 1-step(t_)[0]                                  # eta_0 on [gamma, 2 gamma]
    tt = gm*(1+t_); cst = 4*PI*kap*(gm**2/2+np.trapezoid(eta*tt, tt))                  # U(0) of the halo
    U = m1*R2**-0.5+(cst-2*PI/3*kap*R2)                                                # outside the dust, inside eta_0=1
    Up = [(-m1)*(X[i]*R2**-1.5)-4*PI/3*kap*X[i] for i in R_]                           # d_i U in X
    dyU = [sum(Lm[j, i]*Up[j] for j in R_) for i in R_]; dtU = gm*sum(v[i]*Up[i] for i in R_)
    Q = gm**2*np.outer(v, v)+Lm.T@Lm; Q0 = gm**2*v+gm*(Lm.T@v)                         # dT^2+|dX|^2 in (t,y)
    h3 = [[2.0*Q[i, j]*U for j in R_] for i in R_]; k3 = [[Q[i, j]*dtU-Q0[j]*dyU[i]-Q0[i]*dyU[j] for j in R_] for i in R_]
    c = s.f(*[f/0.07**k for k, f in enumerate(step((s.v-0.59)/0.07))])
    h0 = [[c*hout[i][j]+(1.0-c)*h3[i][j] for j in R_] for i in R_]; k0 = [[c*kout[i][j]+(1.0-c)*k3[i][j] for j in R_] for i in R_]
    e = c.v*kap*a+(1-c.v)*gm**2*kap                                                    # rho = kappa here (no dust in the annulus)
    F0 = L(h0)-16*PI*e; F1 = D(k0)-8*PI*e[:, None]*v
    mom = np.concatenate([[Wq@F0], Wq@(F0[:, None]*Yq), Wq@F1, Wq@np.cross(Yq, F1)]); return mom, Wq@abs(F0), Wq@np.linalg.norm(F1, axis=1)
for ratio in (0.25, 0.7, 0.92):
    data = rdata(ratio); lam, kap = 0.01, 0.001*(1-ratio**2); v, gm, m1, ms = params(data, lam, kap)
    mom, n0, n1 = moments(data, lam, kap, m1, v, gm); bad, _, _ = moments(data, lam, kap, 1.01*m1, v, gm)
    rel = max(np.max(abs(mom[:4]))/n0, np.max(abs(mom[4:]))/n1); relb = max(np.max(abs(bad[:4]))/n0, np.max(abs(bad[4:]))/n1)
    rep("(b) |J|/mu=%.2f: ten moments vanish with m_1 of (3.1)" % ratio, rel < 2e-8 and relb > 1e-3, "max rel. moment %.1e; with 1.01 m_1: %.1e; m_1/m_*=%.4f; |int F1 - v/2 int F0| (wrong m_1) = %.1e" % (rel, relb, m1/ms, np.max(abs(bad[4:7]-v/2*bad[0]))))
# ---------------------------------------------------------------- (c)
data = rdata(0.8); r_ = [params(data, l_, l_/10)[2]/params(data, l_, l_/10)[3] for l_ in (1e-2, 1e-3, 1e-4, 1e-5)]
rep("(c) m_1/m_* -> 1 as lambda,kappa -> 0", abs(r_[-1]-1) < 1e-4 and all(x < 1 for x in r_), str(["%.6f" % x for x in r_]))
print("ALL PASS" if ok else "SOME FAILED"); sys.exit(0 if ok else 1)
