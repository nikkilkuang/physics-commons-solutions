"""Model test of the price functional of Step 4 ((4.12), q_i, Young angle, g concave) in the regime where the curvature term
(kappa^2/2)|Sigma| is NOT small compared with 2 pi (this is the new regime theta large).
X = {z>=0}, metric psi^4 delta, psi = 1 + exp(-k|x-p|)/|x-p|, p=(0,0,b): scalar curvature R = -8 k^2 (psi-1)/psi^5 <= 0, >= -.6554 k^2.
E contains p (second end), Sigma = boundary of E in {z>0} is a disc with boundary on S={z=0}, D = E cap S, price lambda for |D|:
g(lambda) = min |Sigma|+lambda|D|.  Critical points: minimal discs with cos(gamma) = -lambda inside E.  Shooting from the axis (vectorized RK4).
Tests:  dg/dlambda = s^+=|D|;  -ds^+/dlambda >= u^2/Q(1), u = l/sin(gamma), Q(1) = 2 pi - (1/2)int(R+|A|^2) + (1/sin gamma) oint H_S;
        -ds^+/dlambda >= u^2/q,  q = 2 pi + H_max u + (kappa^2/2)|Sigma|, kappa^2 = max(-R on Sigma)   (= the q_i of (4e) with 3 replaced by max H_S).
Only the part of the family with -ds^+/dlambda > 0 and Q(1) > 0 (candidates for minimizers) is used."""
import numpy as np
from scipy.interpolate import CubicSpline

def family(k, b, z0, rn):
    def psi_grad(rho, z):
        r = np.sqrt(rho * rho + (z - b) ** 2); e = np.exp(-k * r)
        f = -e * (k * r + 1) / r ** 2
        return 1 + e / r, f * rho / r, f * (z - b) / r
    Rsc = lambda p: -8 * k * k * (p - 1) / p ** 5
    def f(y):
        rho, z, th = y[0], y[1], y[2]; p, gr, gz = psi_grad(rho, z)
        dn = (-gr * np.sin(th) + gz * np.cos(th)) / p
        with np.errstate(all='ignore'):
            sr = np.where(rho > 1e-13, np.sin(th) / np.where(rho > 1e-13, rho, 1), 0.0)
        thp = np.where(rho > 1e-13, -sr + 4 * dn, 2 * dn)
        kap = (-np.where(rho > 1e-13, sr, thp) + 2 * dn) / p ** 2
        dA = 2 * np.pi * rho * p ** 4
        return np.array([np.cos(th), np.sin(th), thp, dA, dA * 2 * kap * kap, dA * Rsc(p)])
    def step(y, h):
        k1 = f(y); k2 = f(y + h / 2 * k1); k3 = f(y + h / 2 * k2); k4 = f(y + h * k3)
        return y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    n = len(z0); y = np.zeros((6, n)); y[1] = z0
    done = np.zeros(n, bool); dead = np.zeros(n, bool); end = np.full((6, n), np.nan); kk = np.zeros(n)
    h = 4e-3 * rn
    for _ in range(1700):
        act = ~(done | dead)
        if not act.any(): break
        ya = y[:, act]; yn = step(ya, h); idx = np.where(act)[0]
        kk[idx] = np.maximum(kk[idx], -Rsc(psi_grad(ya[0], ya[1])[0]))
        cr = yn[1] <= 0
        if cr.any():
            yc = ya[:, cr]; hh = np.full(cr.sum(), h / 2)
            for _ in range(8):
                yt = step(yc, hh); hh = hh - yt[1] / np.sin(yt[2])
            end[:, idx[cr]] = step(yc, hh); done[idx[cr]] = True
        bad = (~cr) & ((yn[0] < 0) | ~np.isfinite(yn).all(axis=0)); dead[idx[bad]] = True
        y[:, idx] = yn
    return end, kk, done, psi_grad

tot = 0; bad = 0
print('   k   b/r_n   lambda-range        s^+-range        max kappa^2|Sigma|/2  max|g\'/s-1|   min(-s\'Q(1)/u^2)   min(-s\'q/u^2)')
for k in (0.0, 1.0, 3.0, 8.0, 20.0, 60.0, 200.0):
    psi0 = lambda r: 1 + np.exp(-k * r) / r
    rr = np.exp(np.linspace(np.log(1e-4), np.log(5), 40001)); rn = rr[np.argmin(rr * psi0(rr) ** 2)]     # minimal sphere of the radial metric
    for frac in (0.1, 0.2, 0.35, 0.5, 0.7, 0.85):
        b = frac * rn
        z0 = b + rn * np.linspace(0.75, 1.30, 141)
        end, kk, done, pg = family(k, b, z0, rn)
        # area of the disc {rho<x} in S
        xg = np.concatenate([[0], np.exp(np.linspace(np.log(1e-5 * rn), np.log(6 * rn), 6000))])
        S0 = CubicSpline(xg, 2 * np.pi * xg * pg(xg, 0.0)[0] ** 4).antiderivative()
        rho, th, ar, A2, IR = end[0], end[2], end[3], end[4], end[5]; lam = -np.cos(th)
        ok = done & (lam > 0.02) & (lam < 0.995) & (np.sin(th) < 0) & (rho < 5.9 * rn) & (rho > 0)
        # keep one connected range of z0
        if ok.sum() < 15: continue
        i = np.where(ok)[0]; runs = np.split(i, np.where(np.diff(i) > 1)[0] + 1); i = max(runs, key=len)
        if len(i) < 15: continue
        z = z0[i]; rho, lam, ar, A2, IR, ck = rho[i], lam[i], ar[i], A2[i], IR[i], kk[i]
        p, _, gz = pg(rho, 0.0); H = 4 * gz / p ** 3; s = S0(rho); l = 2 * np.pi * rho * p ** 2; u = l / np.sqrt(1 - lam ** 2)
        Q = 2 * np.pi - 0.5 * (IR + A2) + H * u; q = 2 * np.pi + np.maximum(H, 0) * u + 0.5 * ck * ar
        L = CubicSpline(z, lam)(z, 1); dS = CubicSpline(z, s)(z, 1); dG = CubicSpline(z, ar + lam * s)(z, 1)
        with np.errstate(all='ignore'):
            ds = dS / L; dg = dG / L
        sel = np.zeros(len(z), bool); sel[4:-4] = True
        sel &= (ds < 0) & (Q > 0) & (np.abs(L) > 1e-2 * np.max(np.abs(L)))
        if sel.sum() < 5: continue
        rat = (-ds * Q / u ** 2)[sel]; rat2 = (-ds * q / u ** 2)[sel]; err = np.max(np.abs(dg / s - 1)[sel])
        tot += sel.sum(); bad += np.sum(rat < 1 - 1e-3) + np.sum(rat2 < 1 - 1e-3)
        print(f'{k:5.0f} {frac:5.2f}   [{lam[sel].min():.3f},{lam[sel].max():.3f}]   [{s[sel].min():9.3g},{s[sel].max():9.3g}]   {(0.5*ck*ar)[sel].max():9.3f}         {err:.1e}      {rat.min():9.4f}        {rat2.min():9.4f}')
print('tested', tot, 'surfaces; violations of the two inequalities:', bad)
