"""Test (not a step of the proof): every estimate of Section S6 of slope_bound.md against computed orbits (floating point).

python3 compare_near_tail.py NUMBER PROCESSES [SEED]

For each orbit the program check_near_one_tail.py is evaluated at the point (T, a), once with the constant frak_e of the proof and once with the true value of frak_e for this orbit.
Printed: for every estimate the smallest value of (bound - true value)/(scale); all of them must be >= 0 (up to rounding errors)."""

import os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from check_near_one_tail import box, arb
from orbit_w import Orbit

EPS = 1e-9


def one(arg):
    T, a, sharp = arg
    b = a / (1 - T * T)
    o = Orbit(T, b)
    h, r, z = o.h, o.r, o.zero_down()
    L = lambda mu, u: np.log1p(np.exp(-2 * mu * u)) / mu
    mu, nu, at = 1 - T, 1 + T, np.arctanh(T)
    c, p = mu / nu, 2 / nu
    ell = lambda u: np.log1p(c * u) / c
    lo, hi = -1.0, 0.5  # the zero of x
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if o.w([mid])[0] < -at else (lo, mid)
    s0 = (lo + hi) / 2
    frak = a - ell(1) + ell(np.exp(-p * a)) - nu * (o.w([s0 + b])[0] + at)
    out = {"frak_e <= 1.6e-4": 1.6e-4 - frak, "frak_e >= 0": frak}
    v, B, cells, rows = box((T, T, a, a, max(frak, 0) * (1 + 1e-6) + 1e-12 if sharp else 1.6e-4), True)
    w = o.w
    e1, e2, e3, e4, ej, em = B.eps
    grid = lambda u0, u1: np.linspace(u0, u1, 400)
    s = grid(0, b)
    out["(a)"] = (w(s) - (mu * s - L(mu, b - s) - e1)).min()
    out["(a) upper"] = (mu * s - L(mu, b - s) + L(mu, b) - w(s)).min()
    out["(b)"] = -2 * T * b + e2 - w([2 * b])[0]
    eZ = max(4 * e2 / 3, e1 + L(mu, (mu * b - L(mu, 0) - e1) / nu))
    out["(b) z"] = eZ - abs(nu * (z - b) - mu * b)
    u = grid(0, z - b)
    out["(c)"] = (w(z - u) - (nu * u - L(mu, z - b - u) - 4 * e2 / 3)).min()
    u = grid(0, b)
    out["(d)"] = (-w(z + u) - (nu * u - L(nu, b - u) - e3)).min()
    Y = 2 * h - z - b
    u = grid(0, Y)
    out["(e)"] = (-w(-u) - (mu * u - L(nu, Y - u) - e4)).min()
    j = h - z
    out["(f) j"] = ej - abs(j - 2 * T * b / (1 - T * T))
    out["(f) h"] = ej - abs(h - 2 * b / (1 - T * T))
    # cells: 5 points in every cell
    W, dW, gr = o.W, o.dW, None
    ratio = [float(B.per.mid()) - 1 + 0.1 / b, 1 + (float(B.jp) + 0.1) / b]
    f = lambda x: float(x.upper()) if isinstance(x, arb) else float(x)
    frac = np.linspace(0.02, 0.98, 5)
    wabs = lambda s: np.minimum(np.abs(w(s)), np.abs(w(s + h)))
    sech2 = lambda u: 1 / np.cosh(u) ** 2
    phi = lambda u: u * sech2(u)
    dWs = lambda s: o.at(o.dW, np.asarray(s) / h)
    y = lambda s: dWs(s) - w(s)
    chi = o.chi
    xs = np.linspace(0, 2 * h, 4001)
    sy = np.abs(y(xs)).max()
    X = max(chi, 0.0)
    # for chi < 0 the estimates with chi hold with |chi|
    X = abs(chi)
    out["|w| <= 1.12 b"] = 1.12 * b - np.abs(w(xs)).max()
    out["|w| <= (1+T)(|s|+j)"] = (nu * np.abs(xs - h * np.round(xs / h)) + nu * f(B.jp) - wabs(xs)).min()
    out["y"] = (v["sy0"] + X * v["sy1"] - sy) / v["sy0"]
    Ie = 0
    for side, sg in ((0, 1), (1, -1)):
        n = len(cells[side])
        mid = (np.arange(n)[:, None] + frac[None, :]) / n * ratio[side] * b * sg
        m = np.array([f(c["m"]) for c in cells[side]])
        true = wabs(mid.ravel()).reshape(mid.shape)
        out["m, side %d" % side] = (true - m[:, None]).min()
        k = len(rows[side])
        s = mid[:k]
        arr = lambda g: np.array([g(c) for c in rows[side]])[:, None]
        D = np.abs(w(s.ravel()) + w(s.ravel() + h)).reshape(s.shape)
        bd = arr(lambda c: f(c["D"]))
        out["D, side %d" % side] = (bd - D / T).min() / bd.max()
        D_ = np.abs(w(s.ravel() - b) + w(s.ravel() - b + h)).reshape(s.shape)
        bd = arr(lambda c: f(c["D_"]))
        out["D(.-b), side %d" % side] = (bd - D_ / T).min() / bd.max()
        Ne = np.abs(np.tanh(w(s.ravel())) + np.tanh(w(s.ravel() + h))).reshape(s.shape) / 2
        bd = arr(lambda c: f(c["N"]))
        out["N_e, side %d" % side] = ((bd - Ne / T) / bd).min()
        sr = s.ravel()
        w1, w2, y1, y2 = w(sr), w(sr + h), y(sr), y(sr + h)
        Fv = np.abs(phi(w1) + phi(w2) + (sech2(w1) - sech2(w2)) * (y1 - y2) / 2).reshape(s.shape)
        bd = arr(lambda c: T * (f(c["F"][0]) + X * f(c["F"][1])))
        out["F, side %d" % side] = ((bd - Fv) / bd).min()
        bd = arr(lambda c: T * (f(c["Y0"]) + X * f(c["Y1"])))
        out["Y_e, side %d" % side] = ((bd - np.abs(y1 + y2).reshape(s.shape)) / bd).min()
        dN = np.abs(sech2(w1) * dWs(sr) + sech2(w2) * dWs(sr + h)).reshape(s.shape) / 2
        bd = arr(lambda c: T * (f(c["M0"]) + X * f(c["M1"])))
        out["dN_e, side %d" % side] = ((bd - dN) / bd).min()
    # correlations; the trapezoidal rule on one period
    M = 4096
    s = np.arange(2 * M) * h / M
    N = np.tanh(w(s))
    dN = sech2(w(s)) * dWs(s)
    sh = lambda V: np.roll(V, M)
    No, Ne, dNo, dNe = (N - sh(N)) / 2, (N + sh(N)) / 2, (dN - sh(dN)) / 2, (dN + sh(dN)) / 2
    ft = np.fft.fftfreq(2 * M, 1 / (2 * M)) * np.pi
    shift = lambda V, t: np.fft.ifft(np.fft.fft(V) * np.exp(-1j * ft * t)).real
    der = lambda V: np.fft.ifft(np.fft.fft(V) * 1j * ft).real
    mean = lambda V: V.mean()
    e, co = mean(Ne * shift(Ne, r)), mean(No * shift(No, r))
    out["identity e + c_o = T^2"] = 1e-10 - abs(e + co - T * T)
    E1 = mean(dNe * (shift(Ne, r) + shift(Ne, -r)))
    E2 = mean(dNo * (shift(No, r) + shift(No, -r)))
    Gam = mean(Ne * shift(der(Ne), r)) + mean(No * shift(der(No), r))
    delta = 1 - 2 * r
    out["identity chi r Gamma = E1 + E2"] = 1e-9 - abs(chi * r * Gam - E1 - E2)
    out["e"] = (v["e"] - abs(e) / T**2) / v["e"]
    out["delta lower"] = (delta - T * T + e) / T**2
    out["delta upper"] = (T * T * (1 + v["e"]) / (1 - v["tiny"] / 2) - delta) / T**2
    out["Gamma"] = Gam - (2 - v["tiny"] - v["hat_e"])
    out["E1"] = (v["A0"] + X * v["A1"] - abs(E1) / T**2) / (v["A0"] + X * v["A1"])
    out["E2"] = (v["B0"] + X * v["B1"] - abs(E2) / delta) / (v["B0"] + X * v["B1"])
    out["chi < delta"] = (delta - chi) / delta
    lags = np.linspace(min(r, 1 - r), max(r, 1 - r), 9)
    out["-dc_o >= 2 - tiny"] = min(mean(No * shift(der(No), t)) - (2 - v["tiny"]) for t in lags)
    return (T, a, sharp, frak), out


if __name__ == "__main__":
    n, workers = int(sys.argv[1]), int(sys.argv[2])
    rng = np.random.default_rng(int(sys.argv[3]) if len(sys.argv) > 3 else 1)
    Ts = np.concatenate([[1e-4, 1 / 9, 1 / 9], 1 / 9 * rng.random(n)])
    As = np.concatenate([[7.0, 7.0, 13.0], 7 + 7 * rng.random(n) ** 2])
    jobs = [(float(T), float(a), sharp) for T, a in zip(Ts, As) for sharp in (False, True)]
    worst = {}
    with ProcessPoolExecutor(workers) as pool:
        for key, out in pool.map(one, jobs):
            for name, value in out.items():
                if name not in worst or value < worst[name][0]:
                    worst[name] = (value, key)
    for name, (value, key) in worst.items():
        print("%-34s %12.3e   at T = %.4f, a = %.3f, %s   %s" % (name, value, key[0], key[1], "true frak_e = %.2e" % key[3] if key[2] else "frak_e of the proof", "" if value >= -EPS else "VIOLATED"))
    print("%d orbits, %s" % (len(Ts), "all estimates are true" if all(x[0] >= -EPS for x in worst.values()) else "SOME ESTIMATES ARE VIOLATED"))
