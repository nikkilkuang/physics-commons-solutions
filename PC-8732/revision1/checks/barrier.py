"""Reflection amplitude r'(w) of the Regge-Wheeler barrier for waves from past null infinity, with phase; own code (does not use the run's scripts).
Units r_h = 2M = 1, T_H = 1/(4 pi).  psi = exp(-i w x) at the horizon, psi = A_in exp(-i w x) + A_out exp(+i w x) at large r, x = r + ln(r-1).
r' = A_out/A_in = [f, a^*],  Gamma = 1/|A_in|^2 = 1 - |r'|^2.   Integration in y = ln(r-1), all frequencies at once (DOP853), asymptotic series at the outer end."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ.setdefault(_v, "1")      # one thread per process; the scripts use process pools
import numpy as np
from scipy.integrate import solve_ivp
TH = 1/(4*np.pi)
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
def g(x):                                                           # ln(1+x) + x ln(1+1/x): no cancellation, also for very large and very small x
    x = np.maximum(np.asarray(x, float), 0); y = np.where(x > 1e-300, x, 1.); return np.where(x > 1e-300, np.log1p(x)+x*np.log1p(1/y), 0.)
def solve(s, l, w, rmax=None):
    w = np.asarray(w, float); L = l*(l+1); b = 1-s*s; rmax = rmax or max(60., (30+.7*L)/w.min()); k = len(w)
    y0, y1 = np.log(1e-10), np.log(rmax-1); x0 = 1+1e-10+y0; p = np.exp(-1j*w*x0)
    def rhs(y, u):
        r = 1+np.exp(y); v = np.exp(y)/r*(L/r**2+b/r**3); return np.concatenate([r*u[k:], r*(v-w*w)*u[:k]])
    u = solve_ivp(rhs, (y0, y1), np.concatenate([p, -1j*w*p]), method="DOP853", rtol=1e-10, atol=1e-12).y[:, -1]
    r = rmax; x = r+np.log(r-1); a = [np.ones(k, complex)]
    for n in range(1, 22): a.append(((n*(n-1)-L)*a[-1]-((n-2)*(n-1)+(n-2)+b)*(a[-2] if n > 1 else 0*w))/(2j*w*n))
    t = np.array([c*r**-float(n) for n, c in enumerate(a)]); m = np.abs(t); cut = np.array([next((n for n in range(6, 21) if m[n, i] > m[n-1, i]), 21) for i in range(k)])
    keep = np.arange(22)[:, None] < cut; h = (t*keep).sum(0); hp = -(np.arange(22)[:, None]*t*keep).sum(0)/r; f = 1-1/r
    e = np.exp(1j*w*x); o, do = e*h, e*(1j*w*h+f*hp); i, di = o.conj(), do.conj(); W = o*di-do*i; ps, dp = u[:k], u[k:]
    Ain, Aout = (o*dp-do*ps)/W, (ps*di-dp*i)/W; return Aout/Ain, 1/np.abs(Ain)**2       # Gamma from 1/|A_in|^2: accurate also where it is tiny
CH = [(1, l) for l in (1, 2, 3, 4, 5)]+[(2, l) for l in (2, 3, 4, 5)]
def table(name, w, chans=CH):                                       # cached; nw frequencies split into groups, one process per (channel, group)
    fn = os.path.join(DATA, name+".npz")
    if os.path.exists(fn):
        d = np.load(fn)
        if len(d["w"]) == len(w) and np.allclose(d["w"], w): return {tuple(c): (d["r"][i], d["G"][i]) for i, c in enumerate(d["ch"])}
    from concurrent.futures import ProcessPoolExecutor
    parts = np.array_split(np.arange(len(w)), 8); jobs = [(c, q) for c in chans for q in parts]; R = np.zeros((len(chans), len(w)), complex); G = np.zeros((len(chans), len(w)))
    with ProcessPoolExecutor(5) as ex:
        for (c, q), (r, gm) in zip(jobs, ex.map(solve, [c[0] for c, _ in jobs], [c[1] for c, _ in jobs], [w[q] for _, q in jobs])): R[chans.index(c), q] = r; G[chans.index(c), q] = gm
    os.makedirs(DATA, exist_ok=True); np.savez(fn, w=w, ch=np.array(chans), r=R, G=G); return {c: (R[i], G[i]) for i, c in enumerate(chans)}
