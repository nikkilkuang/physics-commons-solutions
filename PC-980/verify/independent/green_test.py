# Copied from the review agent's scratch (a separate Claude review agent, not the solver); only change: none.
# Independent numerical sanity test of the mode-uniform real Green bound (R3) of PC-000980
# at compact observers, for physical spin +-1 angular levels on extremal Kerr (M=a=1).
# Written from the equations in solution.md section 1-2 only; no code from the run is used.
#   u'' + V u = delta, V = k^2 - lam + 2 i s k', k = alpha e^y + 2 alpha + d e^{-y}, d = 2 alpha - m
# radiation: right end phase +int k, left end phase -int k.
import sys, json
import numpy as np
from scipy.integrate import solve_ivp


def cos_matrix(s, m, lmin, lmax):
    ls = np.arange(lmin, lmax + 1)
    n = len(ls)
    Cm = np.zeros((n, n))
    for i, l in enumerate(ls):
        Cm[i, i] = -m*s/(l*(l + 1.0))
        if i + 1 < n:
            L = l + 1.0
            Cm[i, i + 1] = Cm[i + 1, i] = np.sqrt((L*L - m*m)*(L*L - s*s))/(L*np.sqrt(4*L*L - 1))
    return ls, Cm


def shifted_lambdas(s, m, alpha, nlev, extra=40):
    lmin = max(abs(m), abs(s))
    lmax = lmin + nlev + extra
    ls, Cm = cos_matrix(s, m, lmin, lmax + 2)
    C2 = (Cm @ Cm)[:len(ls) - 2, :len(ls) - 2]
    C1 = Cm[:len(ls) - 2, :len(ls) - 2]
    ls = ls[:len(ls) - 2]
    A = np.diag(ls*(ls + 1.0) - s*(s + 1.0)) - alpha**2*C2 + 2*s*alpha*C1
    ev = np.sort(np.linalg.eigvalsh(A))[:nlev]
    return ev + (s + 0.5)**2 + alpha**2 - 2*m*alpha


from math import factorial

NT = 16


def _mul(a, b):
    return np.convolve(a, b)[:NT]


def _div(a, b):
    q = np.zeros(NT, complex)
    for n in range(NT):
        q[n] = (a[n] - np.dot(q[:n], b[n:0:-1])) / b[0]
    return q


def _der(a):
    out = np.zeros(NT, complex)
    out[:-1] = a[1:]*np.arange(1, NT)
    return out


def end_data(s, sigma, alpha, d, lam, y0, niter=8):
    # slow-manifold log-derivative b of the pure wave u = exp(i sigma int k) a, via Taylor series in y-y0
    n = np.arange(NT)
    fact = np.array([float(factorial(j)) for j in n])
    k = (alpha*np.exp(y0) + d*np.exp(-y0)*(-1.0)**n)/fact
    k[0] += 2*alpha
    kp = _der(k)
    num0 = -1j*(sigma + 2*s)*kp
    num0[0] += lam
    den = 2j*sigma*k
    b = _div(num0, den)
    for _ in range(niter):
        b = _div(num0 - _der(b) - _mul(b, b), den)
    return 1.0 + 0j, 1j*sigma*k[0] + b[0]


def rhs_factory(s, alpha, d, lam):
    def f(y, w):
        ex = np.exp(y)
        k = alpha*ex + 2*alpha + d/ex
        kp = alpha*ex - d/ex
        V = k*k - lam + 2j*s*kp
        return [w[1], -V*w[0]]
    return f


def solve_column(s, alpha, d, lam, side, ygrid, c_end=12.0):
    import os; c_end = float(os.environ.get("CEND", c_end))
    scale = max(lam, 1.0) + abs(d) + abs(alpha)
    if side == 'R':
        y0 = np.log(c_end*scale/abs(alpha))
        sigma = +1
        tspan = (y0, ygrid[0] - 0.01)
        teval = ygrid[::-1]
    else:
        y0 = np.log(abs(d)/(c_end*scale))
        sigma = -1
        tspan = (y0, ygrid[-1] + 0.01)
        teval = ygrid
    u0, up0 = end_data(s, sigma, alpha, d, lam, y0)
    sol = solve_ivp(rhs_factory(s, alpha, d, lam), tspan, [u0, up0], method='DOP853',
                    rtol=1e-11, atol=1e-30, t_eval=teval)
    assert sol.success, sol.message
    u, up = sol.y[0], sol.y[1]
    if side == 'R':
        u, up = u[::-1], up[::-1]
    return u, up


def green_max(s, m, alpha, lam, ny=81):
    d = 2*alpha - m
    yg = np.linspace(-1, 1, ny)
    uL, uLp = solve_column(s, alpha, d, lam, 'L', yg)
    uR, uRp = solve_column(s, alpha, d, lam, 'R', yg)
    W = uL*uRp - uLp*uR
    Wm = W[ny//2]
    wspread = np.max(abs(W - Wm))/abs(Wm)
    # K(y,y') = uL(min) uR(max) / W
    Kmat = np.where(yg[:, None] <= yg[None, :], uL[:, None]*uR[None, :], uR[:, None]*uL[None, :])/Wm
    return np.max(abs(Kmat)), wspread


if __name__ == '__main__':
    cases = json.loads(sys.argv[1])
    for (s, m, alpha_spec, lev) in cases:
        # alpha_spec: ["thr", eps] -> alpha = m/2 + eps*m ; ["abs", a] -> alpha = a
        if alpha_spec[0] == 'thr':
            alpha = m/2.0 + alpha_spec[1]*m
        else:
            alpha = alpha_spec[1]
        lam = shifted_lambdas(s, m, alpha, lev + 1)[lev]
        B = max(abs(m), abs(alpha), np.sqrt(abs(lam)), 1.0)
        mu2 = lam - m*m  # at threshold mu^2 = lambda(m/2) - m^2
        Kmax, ws = green_max(s, m, alpha, lam)
        print(json.dumps(dict(s=s, m=m, alpha=alpha, d=2*alpha - m, level=lev, lam=round(lam, 6),
                              mu2_at_thr=round(mu2, 4), B=round(B, 3), Kmax=float('%.6g' % Kmax),
                              Kmax_times_B=float('%.6g' % (Kmax*B)), Kmax_over_B=float('%.6g' % (Kmax/B)),
                              W_rel_spread=float('%.2g' % ws))), flush=True)
