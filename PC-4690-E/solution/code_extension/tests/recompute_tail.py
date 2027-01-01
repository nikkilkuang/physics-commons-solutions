"""Test (not a step of the proof): a second implementation of all numbers of Sections 4 and 5, in floating point and written from the text of extension.md, against check_tail_family.py.

python3 recompute_tail.py
For 9 values of c in every window the numbers are computed from their definitions (integrals with scipy.integrate.quad, zeros with brentq).  The program may only deviate to the safe side
(smaller lower bounds, larger upper bounds), and by a few per cent at most."""
import os, sys
import numpy as np
from scipy.integrate import quad, cumulative_trapezoid
from scipy.optimize import brentq, minimize_scalar

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import check_tail_family as program

eta = 0.03
exp, log, inf = np.exp, np.log, np.inf


def text(c, a0, second, rho, d0, v0):
    """the numbers of Sections 4.3, 4.5, 5.1, 5.2, 5.3; rho, d0 and v0 are choices of the program"""
    p = 1 + c
    ell = (lambda u: log(1 + c * u) / c) if c > 0 else (lambda u: u)
    Phi = lambda x: p / (c + exp(-p * x))
    f = lambda x: Phi(x) - 1
    FF = lambda x: ell(exp(p * x)) - ell(1) - x
    Lam = lambda x: log(Phi(x))
    plus = lambda x: max(x, 0.0)
    e0, y0, q, K = exp(-p * a0), a0 - ell(1) - eta, exp(p * eta), exp(p * ell(1))  # (4.7)
    s0, ct = exp(-p * y0), c + q * (K - 1) * e0
    lam, t0 = FF(y0) / y0, brentq(lambda t: FF(t) - y0, 1e-6, a0, xtol=1e-13)  # (4.8)
    X2 = quad(lambda v: p / (ct + q * exp(-p * v)), 0, a0, epsabs=1e-12)[0] - 2 * a0 + ell(1) - ell(e0) - (0 if 2 * s0 <= 1 - c else 2 * s0 / (c * p))  # (4.9) with (4.15)
    low = lambda v: v - ell(e0 * exp(p * v)) + ell(e0) - eta  # (4.14)
    dz, A0, m = plus(-X2) / lam, X2 + lam * t0, min(f(low(t0)), lam - plus(-X2) / a0)  # (4.10)
    g1 = (1 + lam) * t0 - 2 * a0 + X2 + (quad(lambda v: Phi(-v / c), 0, A0, epsabs=1e-12)[0] if c > 0 else 0)  # (4.11)
    ok = [y0 > 2, A0 > 0, m > 0, g1 > -a0, ell(1) / m + ell(e0 * exp(p * rho)) < rho < a0, X2 >= 0 or g1 <= 0, g1 >= 0 or c > 0]  # (4.12), (4.19)
    first = c - 3 + p * (1 - s0) / (c + s0) > 0  # (4.13)
    dLam = p - c * Phi(y0)
    other = c > 0 and Lam(y0) - y0 * dLam > 0 and y0**2 * (1 - c) ** 2 / c + Lam(t0) * (Lam(y0) - y0 * dLam) / c - p**2 * y0**2 * s0 / c**2 > 0
    ok.append(first or other)
    D = lambda v: lam * v if v >= 0 else v / c
    t = np.linspace(0, a0, 40001)
    B = np.array([Phi(max(-a0 - u + rho, -X2 - D(g1 + a0 - u))) for u in t])  # (4.21)
    hbar = np.concatenate([[0], cumulative_trapezoid(B, t)])
    tail = quad(lambda v: Phi(-X2 - D(v)), g1, g1 + 60, points=[0.0] if g1 < 0 else None, limit=400, epsabs=1e-13)[0]
    H = max(hbar[-1], ell(e0 * exp(p * rho)) + tail)  # (4.22)
    last = e0 * (exp(p * H) - 1)
    ex = np.trapezoid(p * exp(-p * t) / (1 + c * exp(-p * t)) * (exp(p * hbar) - 1), t) + last  # (4.23)
    w, phi, j0 = ex + last, Phi(-a0 + H), plus(dz - g1) * plus(f(-X2 - D(g1)))  # (4.24)
    ok += [ex < eta, phi < 1, j0 == 0 or exp(p * j0) <= p * (1 - phi)]  # (5.4)
    d = lambda u: u - ell(1) + ell(exp(-p * u))

    def R(u):  # (5.5): the supremum over W by brute force
        Wp, delta = exp(-p * (y0 - d(u))), min(1.0, q * exp(-p * d(u)))
        W = Wp * np.linspace(1e-4, 1, 4001)
        return np.max(p * W * (c + W * delta) / (c + W) ** 2)

    u = np.linspace(0, a0, 4001)
    qa = phi / (1 - phi) + np.trapezoid(np.minimum(1, Phi(-u + np.interp(u, t, hbar))) * np.array([R(v) for v in u]), u)
    qz = qa
    ok.append(qa < 1)
    if second:  # (5.7), (5.8)
        U = a0 - ell(1) + ell(e0) + (a0 - d0) - quad(lambda v: p / (ct + q * exp(-p * v)), 0, a0 - d0, epsabs=1e-12)[0]
        r = max(phi, Phi(-d0 + np.interp(d0, t, hbar)))
        ok += [U <= 0, p / (ct + q * exp(-p * (a0 - d0))) >= 2, r < 1]
        qz = min(qa, r / (1 - r))
    mum = p * (1 - Phi(plus(-X2)) / Phi(y0))  # (5.9)
    part = lambda v: p * v / (1 + c * exp(p * (y0 - FF(v)))) + 1 / (p * f(low(v))) if f(low(v)) > 0 else 1e9
    mup = 1 / p + min(part(k / 16) for k in range(2, 60) if k / 16 < a0)
    k1 = p * w * (1 + p * H)  # (5.10)
    factor = 1 + dz * p * p / (4 * c) if c > 0 else 1
    if second:  # (5.19), (5.20)
        v5 = g1 - a0
        gam2 = Phi(rho - a0) + Phi(-X2 - lam * g1) / lam
        dPhi = lambda x: Phi(x) * (p - c * Phi(x))
        gam3 = Phi(rho - 2 * a0) + quad(lambda v: dPhi(-X2 - D(v)), v5, v5 + 60, points=[0.0] if v5 < 0 else None, limit=400, epsabs=1e-13)[0]
        F3, Fhat = max(phi, Phi(rho - 2 * a0), Phi(-X2 - D(v5))), Phi(a0 - ell(1) + ell(e0))
        ok += [X2 > 0, g1 > 0, -X2 - D(v5) < 0, gam2 < 1, c - 4 + p * (1 - s0) / (c + s0) >= 0, (1 - c) * (p / (c + s0) - 2) >= 1]
    x1 = 1.0 if second and p / (c + s0) >= 5 and A0 >= 3 * a0 else (1 / c if c > 0 else inf)

    def Psi(th, N):  # (5.10), (5.12), (5.13), (5.16), (5.18), (5.19)
        b = th * (p * w + phi * (1 + p * w)) + k1 * N
        beta = th * phi + b
        if th:
            one = 1 + plus((1 + beta) * qz - (1 - beta)) * mup
            two = qa + (1 + beta) * mup - c / p + plus(beta - 1) * qz * mup
            na = (max(one, two) + beta * (1 + qa)) * factor
        else:
            na = beta * (1 + qa + (1 + qz) * mup) * factor
        nb = ((1 + 1 / m) * na + th / Phi(y0)) / (1 - Phi(rho - 2 * a0))
        J = 0.0 if th else x1 / (1 - phi) * (na * (1 + 1 / m) + Phi(rho - a0) * nb)
        return b, beta, na, nb, (th * F3 + gam3 * Fhat * (nb + J)) / (1 - gam2) if second else p / c * (nb + J)

    hom = Psi(0, 1.0)[4]  # (5.24)
    N = brentq(lambda N: Psi(1, N)[4] - N, 0, 1e7)
    b, beta, na, nb, _ = Psi(1, N)
    bracket = 1 - beta - (1 + beta) * qz
    ok += [hom < 1, beta < 1, bracket > 0, -X2 - lam * v0 <= 0]  # (5.25), (5.26)
    if v0 > 0:
        Y, Yv = exp(-p * y0), exp(-p * (y0 - FF(v0)))
        r0, sv = (c + Y) / (c + Yv), p * Yv / (c + Yv)
        ok.append(r0 - beta * (1 + qa) - qa - (1 + beta) * min(1 - r0 + v0 * sv, Phi(v0) * v0 * sv) >= 0)
    kappa = Phi(-X2 - lam * v0) / lam + dz * p * Phi(-X2 - lam * a0)
    per = -b / Phi(y0) - beta + mum * bracket - na * kappa - nb * Phi(rho - a0) - plus((1 + beta) * qa - (1 - beta)) / m  # (5.27)
    ok.append(per > 0)
    lower = dict(per=per, X2=X2, g=g1, m=m, A0=A0, t0=t0, lam=lam, mu_low=mum)
    upper = dict(hom=hom, ex=ex, H=H, phi=phi, w=w, qz=qz, qa=qa, mu_up=mup, beta=beta, b=b, N=N, na=na, nb=nb, j0=j0, dz=dz)
    return lower, upper, all(ok)


worst, count, wrong, false = {}, 0, [], 0
for c0, c1, a0, second in program.WINDOWS:
    for c in np.linspace(c0, c1, 9):
        c = float(c)
        k = program.chain(c, c, a0, second)
        lower, upper, ok = text(c, a0, second, k["rho"], k["d0"], k["v0"])
        false += not ok
        count += 1
        for group, sign in ((lower, 1), (upper, -1)):
            for name, value in group.items():
                gap = sign * (value - k[name])  # >= 0 is the safe side
                size = max(abs(value), 1e-3)
                worst.setdefault(name, []).append(gap / size)
                if gap < -1e-6 * size:
                    wrong.append((name, round(c, 4), a0, value, k[name]))
for name, v in worst.items():
    print("%-7s relative distance to the number of the text: from %9.2e to %9.2e (safe side: positive)" % (name, min(v), max(v)))
print("%d parameter sets; %d numbers on the unsafe side %s; conditions of the text false in %d cases" % (count, len(wrong), wrong[:5], false))
far = sorted(name for name, v in worst.items() if max(v) > 0.12)
print("numbers more than 12 per cent away:", far)
sys.exit(bool(wrong) or false > 0)
