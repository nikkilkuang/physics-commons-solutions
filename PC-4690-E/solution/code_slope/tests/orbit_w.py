"""Floating-point orbits of w'(s) = -(tanh w(s - b) + T) and their derivative in log b (tests only).

theta = s/h in R/2Z, W(theta) = w(h theta), W(0) = 0;  W'(theta) = -h (tanh W(theta - b/h) + T).  Newton's method with trigonometric interpolation on M points."""

import numpy as np


class Orbit:
    def __init__(self, T, b, M=768, start=None):
        self.T, self.b, self.M = T, b, M
        th = self.th = 2 * np.arange(M) / M
        k = self.k = np.fft.fftfreq(M, 1 / M) * np.pi  # e^{i k theta}
        kd = k.copy()
        kd[M // 2] = 0
        F, Fi = np.fft.fft(np.eye(M), axis=0), lambda X: np.fft.ifft(X, axis=0).real
        Dm = Fi(1j * kd[:, None] * F)
        if start is None:
            h = 2 * b / (1 - T * T)
            z = 2 * b / (1 + T)
            s = th * h
            top, bot = (1 - T) * b, (1 + T) * b
            W = np.interp(s, [0, b, z, z + b, 2 * h], [0, top - 0.7, 0, -bot + 0.7, 0])
            W = np.fft.ifft(np.fft.fft(W) * np.exp(-((k * 0.25) ** 2) / 2 / h**2 * 4)).real
        else:
            W, h = start
        for it in range(60):
            r = b / h
            S = Fi(np.exp(-1j * k * r)[:, None] * F)  # the shift (the highest mode is negligible)
            N = np.tanh(W)
            NS = S @ N
            res = Dm @ W + h * (NS + T)
            J = np.zeros((M + 1, M + 1))
            J[:M, :M] = Dm + h * S * (1 - N**2)[None, :]
            J[:M, M] = NS + T + h * (Dm @ NS) * (b / h**2)  # d/dh of N(theta - b/h)
            J[M, 0] = 1
            step = np.linalg.solve(J, -np.append(res, W[0]))
            size = np.abs(step).max()
            fac = 1.0 if size < 1 else 1 / size
            W, h = W + fac * step[:M], h + fac * step[M]
            if size < 1e-11:
                break
        else:
            raise RuntimeError("no convergence %g" % size)
        self.W, self.h, self.r = W, h, b / h
        r = b / h
        S = Fi(np.exp(-1j * k * r)[:, None] * F)
        N = np.tanh(W)
        NS = S @ N
        J[:M, :M] = Dm + h * S * (1 - N**2)[None, :]
        J[:M, M] = NS + T + h * (Dm @ NS) * (b / h**2)
        rhs = -h * (-(1 / h)) * (Dm @ NS)  # minus the derivative of the residual with respect to b
        d = np.linalg.solve(J, np.append(rhs, 0.0))
        self.dW, self.dh = b * d[:M], b * d[M]  # b d/db
        self.chi = 1 - self.dh / h
        self.residual = np.abs(Dm @ W + h * (NS + T)).max()

    def at(self, values, theta):
        """trigonometric interpolation of values on the grid at the points theta"""
        c = np.fft.fft(values) / self.M
        keep = np.abs(c) > 1e-17
        return (np.exp(1j * np.outer(theta, self.k[keep])) @ c[keep]).real

    def w(self, s):
        return self.at(self.W, np.asarray(s) / self.h)

    def zero_down(self):
        lo, hi = 0.3 * self.h, 1.5 * self.h
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if self.w([mid])[0] > 0 else (lo, mid)
        return (lo + hi) / 2


if __name__ == "__main__":
    import time

    for T in (0.005, 0.05, 1 / 9):
        for a in (7.0, 9.0, 12.0):
            t = time.time()
            o = Orbit(T, a / (1 - T * T))
            P1 = 2 * (1 - o.chi) / o.r
            print(
                "T %.4f a %4.1f h %.8f  h - 2b/(1-T^2) %.2e  chi %.6e  delta %.6e  (P'-4)/rho %.6f  res %.1e  last mode %.1e  %.1f s"
                % (T, a, o.h, o.h - 2 * o.b / (1 - T * T), o.chi, 1 - 2 * o.r, (P1 - 4) * (1 - T * T) / (4 * T * T), o.residual, abs(np.fft.fft(o.W)[o.M // 2 - 3]) / o.M, time.time() - t)
            )
