#!/usr/bin/env python3
"""k2: Remark 5 end to end in spherical symmetry with K != 0.

Data g = N(s)^2 ds^2 + rho(s)^2 dOmega^2, K = k N^2 ds^2 + (P/2) rho^2 dOmega^2 .
(dot = d/dl, dl = N ds)
   16 pi mu = 2(1-rho.^2)/rho^2 - 4 rho../rho + 2 k P + P^2/2
   8 pi J_l = k H - P H/2 - P. ,   H = 2 rho./rho .
Right side X (s>0): VACUUM (a slice of Schwarzschild of mass M): rho.^2 = 1-2M/rho+(P rho/2)^2,
P. = H(k-P/2), with a prescribed function P(rho); so the DEC is not strict there.
Left side (ball, s<0): the same (rho,H,P) at s=0, strict DEC.
Steps of Remark 5: (1) lapse profile N with 0<e2<e1; (2) mollification (I2) of A.1 with
gamma,P,k (here kappa-ring = 0, omega = 0). Output: minimum of 16 pi (mu-|J|) over the corner.
Control: without step (1) the mollified data violate the DEC in the transition region or have no reserve.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss

M = 0.10
rho0 = 1.0
gl_x, gl_w = leggauss(80)
phi_raw = lambda t: np.where(np.abs(t) < 1, np.exp(-1/np.maximum(1e-300, 1-t**2)), 0.0)
Zphi = np.sum(gl_w*phi_raw(gl_x))
phi = lambda t: phi_raw(t)/Zphi


def right_side(smax, n):
    """integrate the vacuum side by RK4 in l; returns arrays on a uniform grid"""
    def Pf(r):  return 0.9-0.7*(r-rho0)+0.4*(r-rho0)**2
    def dPf(r): return -0.7+0.8*(r-rho0)
    def rdot(r): return np.sqrt(1-2*M/r+(Pf(r)*r/2)**2)
    h = smax/n
    r = np.empty(n+1); r[0] = rho0
    for i in range(n):
        a = rdot(r[i]); b = rdot(r[i]+h*a/2); c = rdot(r[i]+h*b/2); d = rdot(r[i]+h*c)
        r[i+1] = r[i]+h*(a+2*b+2*c+d)/6
    rd = rdot(r)
    # rho.. from differentiation of rho.^2
    f1 = 2*M/r**2+(Pf(r)*r/2)*(Pf(r)+r*dPf(r))
    rdd = f1/2
    P = Pf(r); Pd = dPf(r)*rd
    k = P/2+Pd/(2*rd/r)
    return r, rd, rdd, P, Pd, k


R0 = right_side(1e-3, 10)
RD0, P0 = R0[1][0], R0[3][0]


class Side:
    """functions of l near 0 as Taylor polynomials (exact values for the formulas)"""
    def __init__(self, rdd, rddd, Pd, Pdd, k0, k1):
        self.c = (rdd, rddd, Pd, Pdd, k0, k1)
    def __call__(self, l):
        rdd, rddd, Pd, Pdd, k0, k1 = self.c
        rho = rho0+RD0*l+rdd*l**2/2+rddd*l**3/6
        rd = RD0+rdd*l+rddd*l**2/2
        r2 = rdd+rddd*l
        P = P0+Pd*l+Pdd*l**2/2
        return rho, rd, r2, P, Pd+Pdd*l, k0+k1*l


def margin(rho, rd, rdd, P, Pd, k):
    mu16 = 2*(1-rd**2)/rho**2-4*rdd/rho+2*k*P+P**2/2
    J8 = k*2*rd/rho-P*rd/rho-Pd
    return mu16-2*np.abs(J8), mu16, J8


# left side: choose strictly positive mu > |J|
left = Side(rdd=R0[2][0]-0.9, rddd=0.3, Pd=R0[4][0]+0.25, Pdd=-0.4, k0=R0[5][0]-0.3, k1=0.7)
ls = np.linspace(-0.05, 0, 200)
print("left side: min 16pi(mu-|J|) near S = %.4f (must be > 0)" % margin(*left(ls))[0].min())
rr = right_side(0.05, 2000)
print("right side (vacuum): max |16 pi mu|, |8 pi J| = %.1e %.1e" % (np.abs(margin(*rr)[1]).max(), np.abs(margin(*rr)[2]).max()))


def build(t, e1, e2, use_profile=True):
    """returns functions of s (arrays allowed): rho,P,k and first/second s-derivatives of rho, first of P,
    and N, N' ; on both sides"""
    # table for the right side in l, with cubic Hermite interpolation
    n = 4000; lmax = 0.06
    tab = right_side(lmax, n); hl = lmax/n
    def right_l(l):
        i = np.clip((l/hl).astype(int), 0, n-1); u = l/hl-i
        def herm(f, df):
            return ((1+2*u)*(1-u)**2*f[i]+u*(1-u)**2*hl*df[i]+u**2*(3-2*u)*f[i+1]+u**2*(u-1)*hl*df[i+1])
        rho = herm(tab[0], tab[1]); P = herm(tab[3], tab[4])
        def Pf(r):  return 0.9-0.7*(r-rho0)+0.4*(r-rho0)**2
        def dPf(r): return -0.7+0.8*(r-rho0)
        rd = np.sqrt(1-2*M/rho+(Pf(rho)*rho/2)**2)
        rdd = (2*M/rho**2+(Pf(rho)*rho/2)*(Pf(rho)+rho*dPf(rho)))/2
        Pd = dPf(rho)*rd
        k = P/2+Pd/(2*rd/rho)
        return rho, rd, rdd, Pf(rho), Pd, k
    def N_left(s):
        if not use_profile: return np.ones_like(s), np.zeros_like(s)
        z = np.maximum(s+t, 1e-12); E = e1*np.exp(-1/z)
        return np.where(s > -t, 1-E, 1.0), np.where(s > -t, -E/z**2, 0.0)
    def N_right(s):
        if not use_profile: return np.ones_like(s), np.zeros_like(s)
        z = np.maximum(t-s, 1e-12); E = e2*np.exp(-1/z)
        return np.where(s < t, 1-E, 1.0), np.where(s < t, E/z**2, 0.0)
    return left, right_l, N_left, N_right


def one_sided_margin(fun, Nf, s):
    """constraints of g = N^2 ds^2 + gamma_s (the old functions of l evaluated at l = s; Remark 5 replaces ds by N ds)"""
    rho, rs, rss, P, Ps, k = fun(s)
    N, Np = Nf(s)
    rd = rs/N; rdd = rss/N**2-Np*rs/N**3; Pd = Ps/N
    return margin(rho, rd, rdd, P, Pd, k)[0]


def mollified_margin(parts, sigma, nn=801):
    """(I2): convolve gamma=rho^2, P, k in the proper normal coordinate of the new metric.
    Normal coordinate: l(s) = int_0^s N.  We work with functions of l."""
    leftf, rightf, NL, NR = parts
    # l(s) and s(l) on a fine grid (trapezoid with Gauss correction is enough: N is smooth on each side)
    m = 40001; smax = 0.02
    sg = np.linspace(-smax, 0, m); Nl = NL(sg)[0]
    lg = np.concatenate([[0], np.cumsum((Nl[1:]+Nl[:-1])/2*(sg[1]-sg[0]))]); lg -= lg[-1]
    sr = np.linspace(0, smax, m); Nr = NR(sr)[0]
    lr = np.concatenate([[0], np.cumsum((Nr[1:]+Nr[:-1])/2*(sr[1]-sr[0]))])
    def data(l):
        """gamma=rho^2, d gamma/dl, d2 gamma/dl2, P, dP/dl, k one-sided"""
        out = np.empty((6,)+l.shape)
        for mask, f, Nf, L, S in ((l < 0, leftf, NL, lg, sg), (l >= 0, rightf, NR, lr, sr)):
            if not mask.any(): continue
            sv = np.interp(l[mask], L, S)
            rho, rs, rss, P, Ps, k = f(sv)
            N, Np = Nf(sv)
            rd = rs/N; rdd = rss/N**2-Np*rs/N**3
            out[:, mask] = np.array([rho**2, 2*rho*rd, 2*rd**2+2*rho*rdd, P, Ps/N, k])
        return out
    l = np.linspace(-1.5*sigma, 1.5*sigma, nn)
    # convolution f^sigma(l) = int f(l - sigma t) phi(t) dt ; split at the jump
    G = np.zeros((6, nn)); jump = data(np.array([1e-15]))[1]-data(np.array([-1e-15]))[1]
    for j, lj in enumerate(l):
        t0 = np.clip(lj/sigma, -1, 1)               # l - sigma t = 0
        for a, b in ((-1, t0), (t0, 1)):
            if b-a < 1e-14: continue
            tt = (a+b)/2+(b-a)/2*gl_x; ww = (b-a)/2*gl_w*phi(tt)
            G[:, j] += (data(lj-sigma*tt)*ww).sum(axis=1)
    gam, gamd, gamdd, P, Pd, k = G
    gamdd = gamdd+jump*phi(l/sigma)/sigma            # distributional part of gamma''
    rho = np.sqrt(gam); rd = gamd/(2*rho); rdd = (gamdd/2-rd**2)/rho
    return l, margin(rho, rd, rdd, P, Pd, k)[0]


ok = True
for t, e1, e2 in ((0.25, 0.02, 0.008), (0.2, 0.05, 0.02)):
    parts = build(t, e1, e2)
    leftf, rightf, NL, NR = parts
    s1 = np.linspace(-0.05, 0, 400); s2 = np.linspace(0, 0.05, 400)
    mL = one_sided_margin(leftf, NL, s1); mR = one_sided_margin(rightf, NR, s2)
    Hm = 2*RD0/rho0/NL(np.array([0.0]))[0][0]; Hp = 2*RD0/rho0/NR(np.array([0.0]))[0][0]
    print(f"t={t} e1={e1} e2={e2}: after step (1): min margin left {mL.min():.3e}, right {mR.min():.3e}; H_- - H_+ = {Hm-Hp:.3e}")
    ok &= mL.min() > 0 and mR.min() > 0 and Hm > Hp
    for sigma in (1e-3, 1e-4, 1e-5, 1e-6):
        l, m = mollified_margin(parts, sigma)
        print(f"   sigma={sigma:.0e}: min over |l|<1.5 sigma of 16pi(mu-|J|) after mollification: {m.min(): .4e}   (max {m.max():.2e})")
    ok &= m.min() > 0
parts = build(0.25, 0, 0, use_profile=False)
for sigma in (1e-3, 1e-5):
    l, m = mollified_margin(parts, sigma)
    print(f"control without step (1), sigma={sigma:.0e}: min 16pi(mu-|J|) = {m.min(): .4e}")
print("ALL OK" if ok else "CHECK FAILED")
