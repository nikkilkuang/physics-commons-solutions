"""Independent check of solution.md (2)-(6), (9), (12) for PC-8028 (reviewer's own code).

For a covariance xi and the uniform grid t_j = j/K:
  * evaluate D(lambda) by the Bellman recursion (3) on a fine spatial grid
    (Gaussian convolutions by FFT on a padded grid, inner maximisation by grid search
    + vectorised golden-section refinement);
  * minimise D over lambda >= 0 WITHOUT using the derivative formula (Powell);
  * recompute q_j = ||E[Y|H_j]||^2 for Y = sgn(X_K) by an independent forward pass
    (pushforward of the state density), and the pairings E[Y G_j];
  * report D_K, E[YS] (equals D_K iff the energy identity (6) holds), the shifted
    coefficient C_K = sum_{j<K} sqrt(v_j) E[Y G_{j+1}] (the value the sparse algorithm
    realises as smoothing -> 0), and the bound sqrt(v_K) of (12).
Usage: python -I grid_dp.py <xi-name> <K> [h]
"""
import sys
import numpy as np
from scipy.optimize import minimize
from scipy.signal import fftconvolve

XIS = {  # name: (V = xi', description)
    "sk":    (lambda t: t,                  "xi=t^2/2 (SK)"),
    "p4":    (lambda t: 4 * t**3,           "xi=t^4"),
    "xor4":  (lambda t: t**3,               "xi=t^4/4 (Boolean 4-XOR)"),
    "mix24": (lambda t: 0.5 * t + 2 * t**3, "xi=t^2/4+t^4/2"),
}
name, K = sys.argv[1], int(sys.argv[2])
h = float(sys.argv[3]) if len(sys.argv) > 3 else 0.004
V = XIS[name][0]
t = np.arange(K + 1) / K
v = np.diff(V(t))
sd = np.sqrt(v)
L = 6 * np.sqrt(V(1.0)) + 4.0
x = np.arange(-L, L + h / 2, h)
x = x - (x[0] + x[-1]) / 2 + h / 2  # 0 is not a grid point
NX = len(x)
A0 = np.linspace(-1, 1, 401)
GR = (np.sqrt(5) - 1) / 2


def kern(s, deriv=False):
    n = int(np.ceil(9 * s / h))
    u = np.arange(-n, n + 1) * h
    k = np.exp(-u * u / (2 * s * s))
    k /= k.sum()
    return (k * u / s, n) if deriv else (k, n)


def smooth(f, s, deriv=False, mode="lin"):
    """(E f(y + sG))_y on grid (or E[G f(y+sG)] if deriv).
    Padding: linear extrapolation (mode lin) or constant (mode const)."""
    k, n = kern(s, deriv)
    if mode == "lin":
        sl, sh = (f[1] - f[0]) / h, (f[-1] - f[-2]) / h
        left = f[0] + sl * (np.arange(-n, 0) * h)
        right = f[-1] + sh * (np.arange(1, n + 1) * h)
    else:
        left, right = np.full(n, f[0]), np.full(n, f[-1])
    fp = np.concatenate([left, f, right])
    # sum_u f(y+u) k(u) = correlation; use convolution with reversed kernel
    return fftconvolve(fp, k[::-1], mode="valid")


def interp(f, q):
    sl, sh = (f[1] - f[0]) / h, (f[-1] - f[-2]) / h
    out = np.interp(q, x, f)
    lo, hi = q < x[0], q > x[-1]
    out[lo] = f[0] + sl * (q[lo] - x[0])
    out[hi] = f[-1] + sh * (q[hi] - x[-1])
    return out


def maximise(Hg, lam):
    obj = lambda a: interp(Hg, x[:, None] + lam * a) - lam * a * a / 2 if a.ndim == 2 else \
        interp(Hg, x + lam * a) - lam * a * a / 2
    val = obj(A0[None, :])
    k = val.argmax(1)
    lo = A0[np.clip(k - 1, 0, len(A0) - 1)]
    hi = A0[np.clip(k + 1, 0, len(A0) - 1)]
    for _ in range(45):
        c = hi - GR * (hi - lo)
        d = lo + GR * (hi - lo)
        better = obj(c) > obj(d)
        hi = np.where(better, d, hi)
        lo = np.where(better, lo, c)
    a = (lo + hi) / 2
    return a, obj(a)


def bellman(lam, keep=False):
    U = np.abs(x)
    pol = [None] * K
    for i in range(K - 1, 0, -1):
        Hg = smooth(U, sd[i])          # H_i = E U_{i+1}(. + sqrt(v_{i+1}) G)
        if lam[i - 1] <= 1e-12:
            a, U = np.zeros(NX), Hg
        else:
            a, U = maximise(Hg, lam[i - 1])
        pol[i] = a
    D = float(np.interp(0.0, x, smooth(U, sd[0]))) - 0.5 * float(np.dot(lam, t[1:K]))
    return (D, pol) if keep else D


def pushforward(p, T):
    """Distribute probability vector p located at T(x) onto grid by linear binning."""
    pos = (T - x[0]) / h
    j = np.clip(np.floor(pos).astype(int), 0, NX - 2)
    w = np.clip(pos - j, 0, 1)
    out = np.zeros(NX)
    np.add.at(out, j, p * (1 - w))
    np.add.at(out, j + 1, p * w)
    return out


def forward(lam, pol):
    T = [None] * (K + 1)
    for i in range(1, K):
        T[i] = x + lam[i - 1] * pol[i]
    m = [None] * (K + 1)
    m[K] = np.sign(x)
    for i in range(K - 1, 0, -1):
        m[i] = interp(smooth(m[i + 1], sd[i], mode="const"), T[i])
    p = [None] * (K + 1)
    p[1] = np.exp(-x ** 2 / (2 * v[0]))
    p[1] /= p[1].sum()
    for i in range(1, K):
        p[i + 1] = smooth(pushforward(p[i], T[i])[::-1], sd[i], mode="const")[::-1]
        p[i + 1] = np.maximum(p[i + 1], 0)
        p[i + 1] /= p[i + 1].sum()
    q = np.array([0.0] + [float(p[i] @ m[i] ** 2) for i in range(1, K + 1)])
    EYG = np.zeros(K + 1)
    EYG[1] = float(np.interp(0.0, x, smooth(m[1], sd[0], deriv=True, mode="const")))
    for j in range(2, K + 1):
        EYG[j] = float(p[j - 1] @ interp(smooth(m[j], sd[j - 1], deriv=True, mode="const"), T[j - 1]))
    gap = [float(np.sqrt(p[i] @ (pol[i] - m[i]) ** 2)) if lam[i - 1] > 1e-9 else float("nan")
           for i in range(1, K)]
    return q, EYG, gap, float(p[1] @ m[1])


if __name__ == "__main__":
    lam0 = np.array([float(s) for s in sys.argv[4].split(",")]) if len(sys.argv) > 4 else np.full(K - 1, 1.0)
    res = minimize(lambda l: bellman(np.maximum(l, 0)), lam0, method="Powell",
                   bounds=[(0, 60)] * (K - 1), options={"xtol": 1e-6, "ftol": 1e-13, "maxfev": 40000})
    lam = np.maximum(res.x, 0)
    D, pol = bellman(lam, True)
    q, EYG, gap, EY1 = forward(lam, pol)
    EYS = float(np.dot(sd, EYG[1:]))
    C = float(np.dot(sd[:K - 1], EYG[2:]))
    print(f"{XIS[name][1]}  K={K}  h={h}  Powell ok={res.success} nfev={res.nfev}")
    print("lambda*  =", np.array2string(lam, precision=5))
    print("q_j-t_j  =", np.array2string(q - t, precision=6))
    print("||a_i-E[Y|H_i]||:", np.array2string(np.array(gap), precision=5), f"  E[Y|H_1] mean {EY1:.1e}")
    print(f"D_K={D:.6f}  E[YS]={EYS:.6f}  C_K={C:.6f}  D_K-C_K={D - C:.6f}  sqrt(v_K)={sd[-1]:.6f}"
          f"  E|S|={np.sqrt(2 * V(1.0) / np.pi):.6f}")
