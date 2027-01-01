"""Referee's own implementation (not derived from the author's code).
y = eps*Y1 + eps^2*Y2 (Y1 odd part, Y2 even part of z, eps = sqrt(s)); G = tau y' + y(.-omega)(1+y)(1-cy) is expanded mechanically as a polynomial in eps,
and H_k is the coefficient of e^{ik theta} divided by eps (k odd) or eps^2 (k even).  No formula for c_jl, d_jlm is used."""
import numpy as np
cv = np.convolve

def ks(L): return np.arange(-L, L + 1)
def pad(a, L):
    M = len(a) // 2
    if M >= L: return a[M - L: M + L + 1]
    b = np.zeros(2 * L + 1, complex); b[L - M: L + M + 1] = a; return b

def pmul(P, Q, n1, n2):
    """product of two polynomials in eps whose coefficients are mode arrays (dict power -> array); arrays have half lengths n1, n2"""
    out = {}
    for p, a in P.items():
        for q, b in Q.items():
            r = cv(a, b); out[p + q] = out.get(p + q, 0) + r
    return out

def parts(z):
    n = len(z) // 2; k = ks(n)
    return {1: np.where(k % 2 != 0, z, 0), 2: np.where(k % 2 == 0, z, 0)}

def nonlin(yd, y, c, n):
    """yd (1+y)(1-cy) as polynomial in eps, arrays of half length 3n"""
    lin = {p: pad(a, 3 * n) for p, a in yd.items()}
    yy = pmul(yd, y, n, n); yyy = pmul(yy, y, 2 * n, n)
    out = {p: a.astype(complex) for p, a in lin.items()}
    for p, a in yy.items(): out[p] = out.get(p, 0) + (1 - c) * pad(a, 3 * n)
    for p, a in yyy.items(): out[p] = out.get(p, 0) - c * a
    return out

def collect(P, s, L):
    """divide by eps (odd k) / eps^2 (even k) and insert eps^2 = s; also the derivative with respect to s"""
    k = ks(L); v = np.zeros(2 * L + 1, complex); dv = np.zeros(2 * L + 1, complex)
    for p, a in P.items():
        for par, sh in ((1, 1), (0, 2)):
            m = (k % 2 == par); b = np.where(m, a, 0)
            e = p - sh
            if e % 2 or e < 0:
                assert np.abs(b).max() == 0 or np.abs(b).max() < 1e-13 * max(1, np.abs(a).max()), (p, par)
                continue
            q = e // 2
            v += b * s**q
            if q: dv += b * q * s**(q - 1)
    return v, dv

def H(tau, s, z, om, c):
    """returns H (|k| <= 3n), dH/ds, dH/domega"""
    n = len(z) // 2; k = ks(n)
    zd = np.exp(-1j * k * om) * z
    P = nonlin(parts(zd), parts(z), c, n)
    h, hs = collect(P, s, 3 * n)
    h = h + pad(1j * k * tau * z, 3 * n)
    Q = nonlin(parts(-1j * k * zd), parts(z), c, n)
    hom, _ = collect(Q, s, 3 * n)
    L = 3 * n; h[L] = hs[L] = hom[L] = 0
    return h, hs, hom

def symbols(s, z, om, c):
    """S1[i], S2[i], i = j mod 2, half length 2n:  dH_k/dz_j = e^{-ij om} S1_{k-j} + S2_{k-j} + delta ij tau"""
    n = len(z) // 2; k = ks(n)
    zd = np.exp(-1j * k * om) * z
    y, yd = parts(z), parts(zd)
    yy = pmul(y, y, n, n)
    P1 = {0: np.zeros(4 * n + 1, complex)}; P1[0][2 * n] = 1
    for p, a in y.items(): P1[p] = P1.get(p, 0) + (1 - c) * pad(a, 2 * n)
    for p, a in yy.items(): P1[p] = P1.get(p, 0) - c * a
    P2 = {}
    for p, a in yd.items(): P2[p] = P2.get(p, 0) + (1 - c) * pad(a, 2 * n)
    for p, a in pmul(yd, y, n, n).items(): P2[p] = P2.get(p, 0) - 2 * c * a
    l = ks(2 * n); out = []
    for P in (P1, P2):
        res = []
        for par in (0, 1):            # parity of j: column has the factor eps^(2-par)... (eps for odd j, eps^2 for even j)
            fj = 1 if par else 2
            v = np.zeros(4 * n + 1, complex)
            for p, a in P.items():
                for lp in (0, 1):      # parity of l = k - j
                    kp = (par + lp) % 2; fk = 1 if kp else 2
                    b = np.where(l % 2 == lp, a, 0)
                    e = p + fj - fk
                    if e % 2 or e < 0:
                        assert np.abs(b).max() < 1e-13 * max(1, np.abs(a).max()), (p, par, lp); continue
                    v += b * s**(e // 2)
            res.append(v)
        out.append(res)
    return out  # out[0][par] = S1, out[1][par] = S2

def D(tau, s, z, om, c, kappa, Jc, Kr):
    """matrix of D_xH: rows k = -Kr..-1,1..Kr, columns tau, s, -Jc..-2, 2..Jc.  kappa = 0 (mode omega) or alpha (mode alpha)"""
    n = len(z) // 2
    h, hs, hom = H(tau, s, z, om, c)
    k = np.concatenate([np.arange(-Kr, 0), np.arange(1, Kr + 1)])
    j = np.concatenate([np.arange(-Jc, -1), np.arange(2, Jc + 1)])
    S1, S2 = symbols(s, z, om, c)
    l = k[:, None] - j[None, :]
    ins = np.abs(l) <= 2 * n; li = np.where(ins, l + 2 * n, 0)
    par = (j % 2)
    M = np.zeros(l.shape, complex)
    for q in (0, 1):
        m = par == q
        M[:, m] = (np.exp(-1j * j[m] * om)[None, :] * S1[q][li[:, m]] + S2[q][li[:, m]]) * ins[:, m]
    for a, jj in enumerate(j):
        M[Kr + jj - 1 if jj > 0 else Kr + jj, a] += 1j * jj * tau
    sel = lambda v: pad(v, Kr)[np.concatenate([np.arange(0, Kr), np.arange(Kr + 1, 2 * Kr + 1)])]
    ct = sel(1j * ks(n) * z) + kappa * sel(hom)
    return np.column_stack([ct, sel(hs), M]), sel(h), sel(hom), k, j

def full_A_times(A, N, tau_m, k, Y):
    """A Y for rows k of Y (columns of Y arbitrary); result rows tau, s, (k with |k|>=2, same order)"""
    low = np.abs(k) <= N
    X = A @ Y[low]
    high = Y[~low] / (1j * k[~low] * tau_m)[:, None]
    kk = k[np.abs(k) >= 2]
    out = np.zeros((2 + len(kk), Y.shape[1]), complex)
    out[:2] = X[:2]
    kl = np.concatenate([np.arange(-N, -1), np.arange(2, N + 1)])
    pos = {v: i for i, v in enumerate(kk)}
    out[[2 + pos[v] for v in kl]] = X[2:]
    out[[2 + pos[v] for v in k[~low]]] = high
    return out, kk

def lag(T):
    t = np.array([-.5, -1/6, 1/6, .5])
    return np.array([np.prod([(T - t[b]) / (t[a] - t[b]) for b in range(4) if b != a]) for a in range(4)])
def dlag(T):
    t = np.array([-.5, -1/6, 1/6, .5]); o = []
    for a in range(4):
        r = [b for b in range(4) if b != a]; den = np.prod([t[a] - t[b] for b in r])
        o.append(sum(np.prod([T - t[b] for b in r if b != q]) for q in r) / den)
    return np.array(o)

def unpack(x):
    """[tau, s, z_-n..z_-2, z_2..z_n] -> tau, s, z array"""
    n = len(x) // 2; z = np.zeros(2 * n + 1, complex)
    z[:n - 1] = x[2:n + 1]; z[n + 2:] = x[n + 1:]; z[n - 1] = z[n + 1] = 1
    return x[0].real, x[1].real, z

def newton(tau, s, z, mode, par, c, n=None, it=30, tol=1e-14):
    """own Newton iteration in double precision, |k| <= n"""
    if n: z = pad(z, n).copy()
    n = len(z) // 2
    for i in range(it):
        om, kap = (par, 0.) if mode == 'omega' else (par * tau, par)
        M, h, _, k, j = D(tau, s, z, om, c, kap, n, n)
        d = np.linalg.solve(M, h)
        tau -= d[0].real; s -= d[1].real
        z = z.copy(); zz = z[np.abs(ks(n)) >= 2] - d[2:]; zz = (zz + zz[::-1].conj()) / 2
        z[np.abs(ks(n)) >= 2] = zz
        if np.abs(d).sum() < tol * 100: break
    return tau, s, z, np.abs(d).sum()

def norm_x(dt, ds, dz):
    n = len(dz) // 2
    return 16 * abs(dt) + 8 * abs(ds) + (np.abs(ks(n)) * np.abs(dz)).sum()

if __name__ == '__main__':
    rng = np.random.default_rng(5)
    for mode in ('omega', 'alpha'):
        for s in (0., .03, .7):
            n = 9; kk = ks(n)
            z = (rng.normal(size=2 * n + 1) + 1j * rng.normal(size=2 * n + 1)) * np.exp(-.4 * np.abs(kk)); z[n] = 0; z[n - 1] = z[n + 1] = 1    # not symmetric on purpose
            tau, c, par = .8, .37, (1.3 if mode == 'omega' else 2.1)
            f = lambda t, ss, zz: H(t, ss, zz, par if mode == 'omega' else par * t, c)[0]
            M, h, hom, k, j = D(tau, s, z, par if mode == 'omega' else par * tau, c, 0. if mode == 'omega' else par, n + 6, 3 * n + 8)
            sel = lambda v: pad(v, 3 * n + 8 + 0)[np.abs(ks(3 * n + 8)) >= 1]
            # (1) against the physical-space definition by FFT, s > 0
            if s > 0:
                P = 256; th = 2 * np.pi * np.arange(P) / P
                eps = np.sqrt(s); w = np.where(kk % 2 != 0, eps, s)
                om = par if mode == 'omega' else par * tau
                E = np.exp(1j * np.outer(th, kk)); y = E @ (w * z); yd = E @ (w * z * np.exp(-1j * kk * om)); yp = E @ (1j * kk * w * z)
                G = np.fft.fft(tau * yp + yd * (1 + y) * (1 - c * y)) / P
                e1 = max(abs(G[q % P] / (eps if q % 2 else s) - h[a]) for a, q in enumerate(k))
            else: e1 = float('nan')
            # (2) columns against exact finite differences (H is a polynomial of degree <= 3 in every z_j, of degree 2 in s, linear in tau in the mode omega)
            ex = lambda g: (8 * (g(1.) - g(-1.)) - (g(2.) - g(-2.))) / 12
            e2 = 0
            for a, jj in enumerate(j):
                if abs(jj) > n: continue
                u = np.zeros(2 * n + 1, complex); u[n + jj] = 1
                e2 = max(e2, np.abs(sel(ex(lambda q: f(tau, s, z + q * u))) - M[:, 2 + a]).max())
            e3 = np.abs(sel(ex(lambda q: f(tau, s + q, z))) - M[:, 1]).max()
            hh = 1e-2; cf8 = [4/5, -1/5, 4/105, -1/280]
            e4 = np.abs(sel(sum(cc * (f(tau + (q + 1) * hh, s, z) - f(tau - (q + 1) * hh, s, z)) for q, cc in enumerate(cf8)) / hh) - M[:, 0]).max()
            print(mode, 's=%.2f' % s, 'H vs FFT %.1e; columns z_j %.1e, s %.1e, tau %.1e' % (e1, e2, e3, e4))
