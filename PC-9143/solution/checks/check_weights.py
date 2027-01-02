"""Numerical check of Lemma 4.4 (conjugation by the weights):
   e^{-L g^w} V Op(y) e^{L g^w} = V Op( e^{-L (g o F - g)} (y + O(h^{1-})) ),   L = M log(1/h).
V = exp(-i T(hD)/h) exp(i W(x)/h) is exactly unitary and quantizes the nonlinear symplectic map
F(x,xi) = (x + T'(xi'), xi'),  xi' = xi + W'(x).
Printed: e(h) = || V^* (left side) - Op(e^{-L D} y) || / sup |e^{-L D} y|  and e(h) / (h log(1/h)^2), which should stay bounded.
Controls: the same with D replaced by -D (wrong sign) and by 0 (no weight factor); these errors should not be small.
"""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ.setdefault(_v, '2')     # few BLAS threads, also when the script is run alone
import numpy as np
import sys

BOX = 8.0  # length of the x-interval; dual interval has length 2 pi h N / BOX

def bump(r2):
    out = np.zeros_like(r2); m = r2 < 1
    out[m] = np.exp(1 - 1 / (1 - r2[m])); return out

def g0(x, k):   # real, compactly supported
    return bump((x / 1.6) ** 2 + (k / 1.6) ** 2) * (0.5 + 0.35 * np.sin(1.3 * x + 0.4) * np.cos(0.9 * k))

def y0(x, k):   # amplitude, compactly supported
    return bump(((x - 0.1) / 0.9) ** 2 + ((k + 0.1) / 0.9) ** 2) * np.exp(1j * 0.7 * x)

dW = lambda x: 0.6 * np.sin(x) * np.exp(-x ** 2 / 8)
dT = lambda k: 0.5 * k * np.exp(-k ** 2 / 8)

def F(x, k):
    k1 = k + dW(x); return x + dT(k1), k1

def antiderivative(f, x):    # of f on the (sorted) grid x, high order through a fine Gauss rule on each cell
    t, w = np.polynomial.legendre.leggauss(6)
    a, b = x[:-1], x[1:]
    c = sum(wi * f((a + b) / 2 + ti * (b - a) / 2) for ti, wi in zip(t, w)) * (b - a) / 2
    return np.concatenate([[0.0], np.cumsum(c)])

def weyl(a, N, h):
    dx = BOX / N
    mid = (np.arange(2 * N - 1) - N) * dx / 2 + 0.0      # (x_j + x_k)/2 with x_j = (j - N/2) dx
    xi = np.fft.fftfreq(N, 1 / N) * 2 * np.pi * h / BOX
    A = np.fft.ifft(a(mid[:, None], xi[None, :]), axis=1)  # (1/N) sum_n a(mid, xi_n) e^{2 pi i m n / N}
    j, k = np.arange(N)[:, None], np.arange(N)[None, :]
    K = A[j + k, (j - k) % N]
    K[np.abs(j - k) >= N // 2] = 0
    return K

def run(h, N, M):
    L = M * np.log(1 / h)
    x = (np.arange(N) - N // 2) * BOX / N
    xi = np.fft.fftfreq(N, 1 / N) * 2 * np.pi * h / BOX
    W = antiderivative(dW, x)
    o = np.argsort(xi); T = np.empty(N); T[o] = antiderivative(dT, xi[o])
    eW, eT = np.exp(1j * W / h), np.exp(-1j * T / h)
    V = np.fft.ifft(eT[:, None] * np.fft.fft(np.diag(eW), axis=0), axis=0)
    G = weyl(g0, N, h); G = (G + G.conj().T) / 2
    lam, Q = np.linalg.eigh(G)
    Em = (Q * np.exp(-L * lam)) @ Q.conj().T; Ep = (Q * np.exp(L * lam)) @ Q.conj().T
    Y = weyl(y0, N, h)
    left = V.conj().T @ (Em @ (V @ (Y @ Ep)))
    D = lambda x, k: g0(*F(x, k)) - g0(x, k)
    X, K = np.meshgrid(np.linspace(-1.2, 1.2, 400), np.linspace(-1.2, 1.2, 400))
    res = []
    for s in (1, -1, 0):
        sym = lambda x, k: np.exp(-s * L * D(x, k)) * y0(x, k)
        res.append(np.linalg.norm(left - weyl(sym, N, h), 2) / np.abs(np.exp(-L * D(X, K)) * y0(X, K)).max())
    return res, np.abs(D(X, K)[np.abs(y0(X, K)) > 0]).max(), np.linalg.norm(V.conj().T @ V - np.eye(N), 2)

if __name__ == "__main__":
    # Criterion: the error decreases and error/(h log^2(1/h)) stays below 1.5, whereas the two controls do not decrease as h -> 0
    # and at the smallest h they are at least 3 times larger than the error.
    # (A first version asked for the factor 3 at every h; that fails for M = 2 and h >= 1/40, where the error itself is still large.)
    hs = [(1 / 20, 256), (1 / 40, 512), (1 / 80, 1024)] + ([(1 / 160, 2048)] if "--long" in sys.argv else [])
    ok = True
    for M in (1.0, 2.0):
        prev = None
        for h, N in hs:
            (e, wrong, none), dmax, un = run(h, N, M)
            q = e / (h * np.log(1 / h) ** 2)
            print(f"M={M:.0f} h=1/{round(1/h):<3d} error={e:.4f}  error/(h log^2(1/h))={q:.3f}  wrong sign: {wrong:.3f}  no factor: {none:.3f}  max|D|={dmax:.3f}  |V*V-I|={un:.1e}", flush=True)
            ok &= q < 1.5
            if prev is not None: ok &= e < prev[0] and wrong > 0.95 * prev[1] and none > 0.95 * prev[2]
            prev = (e, wrong, none)
        ok &= min(wrong, none) > 3 * e
    print("OK" if ok else "FAILED"); sys.exit(0 if ok else 1)
