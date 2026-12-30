"""Tabulated log-likelihood of the Z line shape: Breit-Wigner (Gamma_Z of the task) x Crystal Ball + an exponential background.

The likelihood of a pair is written for ln m (the momentum scale factors act on ln m), with a resolution proportional to the
pair's own estimated relative mass resolution.
"""
import numpy as np
from scipy.signal import fftconvolve


class Shape:
    def __init__(self, gamma, peak=91.09, alpha=1.7, n=1.2, fbkg=0.03, slope=-0.03, lo=70.0, hi=110.0):
        self.ms = np.arange(40.0, 145.0, 0.05)
        self.ls = np.linspace(np.log(0.25), np.log(9.0), 90)
        g, dx = self.ms, self.ms[1] - self.ms[0]
        u = np.arange(-40, 40 + 1e-9, dx)
        bw = (gamma / 2 / np.pi) / ((g - peak) ** 2 + gamma ** 2 / 4)
        inside = (g > lo) & (g < hi)
        bk = np.exp(slope * (g - 75.0))
        bk /= bk[inside].sum() * dx
        A, B = (n / alpha) ** n * np.exp(-alpha ** 2 / 2), n / alpha - alpha
        T = np.zeros((len(self.ls), len(g)))
        for i, l in enumerate(self.ls):
            t = u / np.exp(l)
            cb = np.where(t > -alpha, np.exp(-t ** 2 / 2), A * np.maximum(B - np.minimum(t, -alpha), 1e-3) ** (-n))
            cb /= cb.sum()
            s = np.maximum(fftconvolve(bw, cb, mode="same"), 1e-12)
            s /= s[inside].sum() * dx
            T[i] = np.log((1 - fbkg) * s + fbkg * bk)
        self.T, self.dx, self.dl, self.f0, self.bk, self.dbk = T, dx, self.ls[1] - self.ls[0], fbkg, bk, slope * bk
        self.dT = np.gradient(T, dx, axis=1)                     # d ln p / dm
        self.dS = np.gradient(T, self.dl, axis=0)                # d ln p / d ln sigma
        p = np.exp(T) * inside
        p /= p.sum(1, keepdims=True)
        self.info_grid = (p * self.dT ** 2).sum(1)               # Fisher information on a mass shift, 1/GeV^2

    def ev(self, tab, m, sig):
        x = np.clip((m - self.ms[0]) / self.dx, 0, len(self.ms) - 1.001)
        y = np.clip((np.log(sig) - self.ls[0]) / self.dl, 0, len(self.ls) - 1.001)
        j, i = x.astype(np.int64), y.astype(np.int64)
        fx, fy = x - j, y - i
        return (1 - fy) * ((1 - fx) * tab[i, j] + fx * tab[i, j + 1]) + fy * ((1 - fx) * tab[i + 1, j] + fx * tab[i + 1, j + 1])

    def mix(self, m, sig, f):
        """ln p, d ln p / dm, d ln p / d ln sigma and d ln p / df for a background fraction f per pair (the tables hold the fraction f0)"""
        p, x = np.exp(self.ev(self.T, m, sig)), np.clip((m - self.ms[0]) / self.dx, 0, len(self.ms) - 1.001)
        j = x.astype(np.int64)
        b, db = (t[j] + (x - j) * (t[j + 1] - t[j]) for t in (self.bk, self.dbk))
        A = (1 - f) / (1 - self.f0)
        B = f - self.f0 * A
        q = A * p + B * b
        return np.log(q), (A * p * self.ev(self.dT, m, sig) + B * db) / q, A * p * self.ev(self.dS, m, sig) / q, (b - (p - self.f0 * b) / (1 - self.f0)) / q

    def info(self, sig):
        return np.interp(np.log(sig), self.ls, self.info_grid)
