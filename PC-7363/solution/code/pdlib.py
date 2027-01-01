"""Python driver of the population-dynamics kernel (single thread per process; parallelism over tasks)."""
import ctypes, os, numpy as np
from math import lgamma, log
_lib = ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)), os.environ.get("PDLIB", "libpd.so")))
_fp = np.ctypeslib.ndpointer(np.float32, flags="C"); _dp = np.ctypeslib.ndpointer(np.float64, flags="C")
_lib.pd_step.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_long, ctypes.c_int, ctypes.c_int, ctypes.c_int, _fp,
                         _dp, _dp, ctypes.c_int, ctypes.c_uint64, ctypes.c_uint64, ctypes.c_long, ctypes.c_long, _dp, ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_int, _dp]
_lib.pd_step.restype = ctypes.c_long
_lib.pd_fill.argtypes = [ctypes.c_void_p, ctypes.c_long, ctypes.c_int, ctypes.c_int, _fp]

def poisson_cdf(c, dmax=400):
    k = np.arange(dmax+1); lp = -c + k*log(c) - np.array([lgamma(x+1) for x in k])
    cdf = np.cumsum(np.exp(lp)); cdf /= cdf[-1]; cdf[-1] = 1.0
    return cdf

def aligned(n, dtype=np.float32, al=64):
    b = np.empty(n*np.dtype(dtype).itemsize+al, np.uint8); o = (-b.ctypes.data) % al
    return b[o:o+n*np.dtype(dtype).itemsize].view(dtype)

class Pop:
    """population for a weight f (array of length p, symmetric, sum f = p)."""
    def __init__(self, f, U=1 << 17, W=None, seed=1, stratify=1, Ke=8):
        """W: window of population members from which the messages of one vertex are drawn (distinct members); default: power of 2 with W^2<=U, 128<=W<=512, so that members of a window have different windows as parents"""
        if W is None: W = min(512, max(128, 1 << int(np.log2(max(U, 1))/2)))
        f = np.asarray(f, float); self.p = len(f); self.seed = seed; self.W = W; self.U = (U//W)*W; self.stratify = stratify; self.Ke = Ke
        self.Ls = ((2*self.p+16+15)//16)*16; self.A = aligned(self.U*self.Ls); self.B = aligned(self.U*self.Ls); self.t = 0
        self.set_f(f); self.reset()
    def set_f(self, f):
        f = np.asarray(f, float); p = self.p; assert len(f) == p and p % 2 == 0
        assert np.allclose(f[1:], f[1:][::-1], atol=1e-9) and f.min() >= 0
        f = f*p/f.sum(); self.f = f; self.ff = f.astype(np.float32).copy()
        nz = np.nonzero(f)[0]; self.m0, self.m1 = int(nz[0]), int(nz[-1])
        h = f[:p//2+1].copy(); h[1:p//2] *= 2; self.fcdf = np.cumsum(h)/p; self.fcdf[-1] = 1.0
    def reset(self):
        """planted initial condition nu=delta_0  =>  H = f"""
        _lib.pd_fill(self.A.ctypes.data, self.U, self.p, self.Ls, self.ff); self.t = 0
    def step(self, alpha, nubar=None, gs=0):
        st = np.zeros(16); G = np.zeros(self.p); dc = poisson_cdf(2*alpha); assert 1-dc[min(self.W-self.Ke-2, 400)] < 1e-3, "window too small for this degree"
        nb = None if nubar is None else nubar.ctypes.data
        rc = _lib.pd_step(self.A.ctypes.data, self.B.ctypes.data, self.U, self.W, self.p, self.Ls, self.ff, self.fcdf, dc, len(dc)-1,
                     self.seed, self.t, 0, self.U//self.W, st, nb, self.stratify, self.Ke, gs, G)
        assert rc == 0, "kernel: parameters outside the range of its arrays"
        self.A, self.B = self.B, self.A; self.t += 1; n = st[4]
        if gs: G /= st[13]; G[1:] = (G[1:]+G[1:][::-1])/2; self.G = G; self.eG = float(np.sum(self.f*G)/self.p)   # G symmetrized, e = sum_a n f_a G_a
        lz, le = st[0]/n, st[1]/n; vz = st[5]/n-lz**2; ve = st[6]/n-le**2
        return dict(Sigma=alpha*le-lz, lz=lz, le=le, m=st[2]/n, q=st[3]/n, fail=st[7], sq=np.sqrt(max(st[8]/n-(st[3]/n)**2, 0)/n), sS=np.sqrt((vz+alpha**2*ve)/n), dqda=2*st[10]/n, nblk=st[11]/n, nbin=st[12]/n)

def flat(p, d, contact=1.0):
    """flat weight on d<=|a|<=p-d; the two contact bins a=d,p-d carry the factor `contact` (1: paper's convention; 0.5: trapezoidal)"""
    f = np.zeros(p); f[d:p-d+1] = 1.0; f[d] = f[p-d] = contact
    return f*p/f.sum()

def ks(f):
    p = len(f); k = np.arange(1, p//2+1); lam = np.array([np.sum(f*np.cos(2*np.pi*kk*np.arange(p)/p))/p for kk in k])
    i = np.argmax(np.abs(lam)); return 1/(2*lam[i]**2), int(k[i])

def fold_point(f, Qs, U=1 << 16, seed=1, burn=60, meas=100, alpha0=None, W=None, Ke=8, kappa=0.3, verbose=False, P=None, maxrelax=400):
    """alpha(Q): population dynamics at fixed overlap q=Q (alpha is adapted by a PI controller). Returns one dict per Q (descending order advised)."""
    own = P is None
    if own: P = Pop(f, U=U, seed=seed, W=W, Ke=Ke)
    ab = alpha0; out = []
    s = P.step(ab); q = s['q']
    for Q in Qs:
        n = 0
        while q > Q+0.02 and n < maxrelax:          # let the overlap relax quickly to the target: alpha lowered progressively
            s = P.step(ab*(1-min(0.02*n, 0.30))); q = s['q']; n += 1
        rec = []
        for it in range(burn+meas):
            g = max(s['dqda'], 1e-4)
            e = (Q-q)/g; e = np.clip(e, -3, 3); ab += kappa*e; al = ab+e*(1-kappa)
            s = P.step(al); q = s['q']; rec.append((al, q, s['Sigma'], s['m'], s['lz'], s['le'], s['dqda'], s['fail']))
        r = np.array(rec)[burn:]; nb = 5; bl = np.array_split(np.arange(len(r)), nb)
        bm = np.array([r[b].mean(0) for b in bl]); mean = r.mean(0); err = bm.std(0, ddof=1)/np.sqrt(nb)
        out.append(dict(Q=Q, alpha=mean[0], alpha_err=err[0], q=mean[1], Sigma=mean[2], Sigma_err=err[2], m=mean[3], lz=mean[4], le=mean[5], dqda=mean[6], fail=r[:, 7].sum(), relax=n))
        if verbose: print({k: (round(float(v), 5)) for k, v in out[-1].items()}, flush=True)
    return out

def fold_analysis(f, Qs, U=1 << 15, seed=1, burn=25, meas=40, alpha0=38., gs=2, kappa=0.3, W=None, Ke=8, P=None, deg=2):
    """constrained runs at the overlaps Qs (descending); polynomial fits in Q give the fold (Q_d, alpha_d), Sigma_d, e_d and the gradients
       dalpha_d/df_a = -(alpha/p) G'_a/e' ,  dSigma_d/df_a = -(alpha/p) G_a - e dalpha_d/df_a   (defined modulo a constant: sum df=0)."""
    if P is None: P = Pop(f, U=U, seed=seed, W=W, Ke=Ke)
    p = P.p; ab = alpha0; s = P.step(ab); q = s['q']; rows = []; Gs = []
    for Q in Qs:
        n = 0
        while q > Q+0.02 and n < 200: s = P.step(ab*(1-min(0.02*n, 0.30))); q = s['q']; n += 1
        rec = []; Gm = np.zeros(p); ng = 0
        for it in range(burn+meas):
            e = np.clip((Q-q)/max(s['dqda'], 1e-4), -3, 3); ab += kappa*e; al = ab+e*(1-kappa)
            s = P.step(al, gs=gs if it >= burn else 0); q = s['q']
            if it >= burn: rec.append((al, q, al*P.eG-s['lz'], P.eG, s['m'], s['fail'])); Gm += P.G; ng += 1
        r = np.array(rec); bm = np.array([x.mean(0) for x in np.array_split(r, 5)]); rows.append(np.r_[r.mean(0), bm.std(0, ddof=1)[:4]/5**.5]); Gs.append(Gm/ng)
    rows = np.array(rows); Gs = np.array(Gs); x = rows[:, 1]; x0 = x.mean()
    deg = min(deg, len(x)-1); ca = np.polyfit(x-x0, rows[:, 0], deg); xx = np.linspace(x.min(), x.max(), 2001)-x0; i = np.argmin(np.polyval(ca, xx)); xd = xx[i]
    cS = np.polyfit(x-x0, rows[:, 2], deg); ce = np.polyfit(x-x0, rows[:, 3], deg); cG = np.polyfit(x-x0, Gs, deg)
    ev = lambda c: np.polyval(c, xd); dv = lambda c: np.polyval(np.polyder(c), xd)
    G = np.array([ev(cG[:, a]) for a in range(p)]); dG = np.array([dv(cG[:, a]) for a in range(p)])
    return dict(alpha_d=float(ev(ca)), Q_d=float(xd+x0), Sigma_d=float(ev(cS)), e=float(ev(ce)), de=float(dv(ce)), G=G, dG=dG, rows=rows, interior=bool(0 < i < 2000))
