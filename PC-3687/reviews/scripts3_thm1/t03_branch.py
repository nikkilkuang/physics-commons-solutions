"""T3: Step 3 and Step 4.
 * hat t_k from (2.14); zero hat s_k of N_I(.,hat t_k) in [S-1/4,S+1/4]: number of sign changes, sign of dF/ds, dF/dt, s'
 * sigma_k(t): zeros of N_A
 * branch points = real solutions of N_I = dN_I/ds = 0 between hat t_{k-1} and hat t_k (passage of sigma_k),
   with N_ss != 0, N_t != 0 (=> square root), and the sign that decides which half plane the pair enters.
Everything with my own series (nz.py), working precision grows with k.
"""
import sys, math, json
from flint import acb, arb, ctx
from nz import NA, NB, NI, jets, mid
TAB = {6: [(-0.6032033730, 6.929868)], 7: [(-0.6016868922, 7.435100), (-0.5973722662, 7.755345)],
       8: [(-0.5933775091, 8.511647), (-0.5911324029, 8.672453)], 10: [(-0.5796330646, 10.556727), (-0.5791059152, 10.602035)],
       12: [(-0.5691772871, 12.562644), (-0.5690587790, 12.575594)], 14: [(-0.5610440493, 14.559200), (-0.5610175012, 14.562862)],
       16: [(-0.5545649645, 16.554051), (-0.5545589873, 16.555073)]}
half = arb(1)/2
def R(z): return z.real.mid()
def that(k):
    """solve (2.14) by bisection+Newton on tau in (-2/k,0)"""
    f = lambda tau: 1 + (k + 1 - tau + half)*tau - 1/(k + 1 - tau)
    lo, hi = arb(-2)/k, arb(0)
    assert f(lo) < 0 and f(hi) > 0
    for _ in range(ctx.prec):
        m = ((lo + hi)/2).mid()
        if f(m) > 0: hi = m
        else: lo = m
    return ((lo + hi)/2).mid()
def newton_s(fun, s, t, it=60):
    s = acb(s); t = acb(t)
    for _ in range(it):
        j = jets(fun, s, t)
        ds = j[0]/j[1]
        s = mid(s - ds)
        if abs(ds) < arb(2)**(-ctx.prec*2//3): break
    return s
def sigma(k, t):
    s = newton_s(NA, arb(k) - t, t)
    assert abs(s.real + t - k) < 0.125, (k, s, t)
    return R(s)
def F_derivs(s, t):
    a = jets(NA, s, t); b = jets(NB, s, t)
    G = b[0]/a[0]; Gs = (b[1]*a[0]-b[0]*a[1])/a[0]**2; Gt = (b[2]*a[0]-b[0]*a[2])/a[0]**2
    tau = acb(t)+half
    return ((acb(s)+half)*tau+1+G, tau+Gs, acb(s)+half+Gt)
def newton2(s, t):
    s, t = acb(s), acb(t)
    for it in range(80):
        n, ns, nt, nss, nst, ntt = jets(NI, s, t)
        # unknown (ds,dt): n + ns ds + nt dt = 0 ; ns + nss ds + nst dt = 0
        det = ns*nst - nt*nss
        ds = (-n*nst + nt*ns)/det
        dt = (-ns*ns + n*nss)/det
        s, t = mid(s+ds), mid(t+dt)
        if abs(ds)+abs(dt) < arb(2)**(-ctx.prec//2): break
    else: raise RuntimeError('newton2: no convergence')
    return s, t, it
def main(ks):
    out = {}
    for k in ks:
        ctx.prec = 160 + 6*k
        th = that(k); t = th - half; S = k + 1 - th
        # zero in [S-1/4,S+1/4]
        npts = 40
        vals = [F_derivs(S - arb(1)/4 + arb(i)/(2*npts), t) for i in range(npts+1)]
        sg = [1 if v[0].real > 0 else -1 for v in vals]
        nchg = sum(1 for i in range(npts) if sg[i] != sg[i+1])
        dneg = all(v[1].real < 0 for v in vals); dpos = all(v[2].real > 0 for v in vals)
        s = S
        for _ in range(60):
            v = F_derivs(s, t); ds = v[0].real/v[1].real; s = (s - ds).mid()
            if abs(ds) < arb(2)**(-ctx.prec*2//3): break
        v = F_derivs(s, t)
        sp = -v[2].real/v[1].real
        sk, sk1 = sigma(k, t), sigma(k+1, t)
        ok = bool(sk < s) and bool(s < sk1)
        out[k] = (float(th), float(s))
        print(f"k={k}: tauhat={float(th):.10f} S={float(S):.5f} shat-S={float(s-S):+.5f} (S*(shat-S)={float((s-S)*S):+.3f}) sign changes={nchg} dF/ds<0:{dneg} dF/dt>0:{dpos} s'={float(sp):.3f} in I_k:{ok}")
    return out
def branch(k, verbose=True):
    """two branch points at the passage of sigma_k"""
    ctx.prec = 160 + 6*k
    # t_c : s0(t) = sigma_k(t), s0 root of (s+1/2)tau+1-1/s = 0, i.e. tau = -(1-1/s)/(s+1/2)
    s = arb(k) + 0.55
    for _ in range(40):
        t = -(1-1/s)/(s+half) - half
        s = sigma(k, t)
    a = jets(NA, s, t); b = NB(acb(s), acb(t))
    r = -(b/a[1]).real     # G ~ -r/(s-sigma)
    tau = t + half
    d = 2*(r/abs(tau)).sqrt()
    v = 1/tau**2 + 1
    res = []
    for sgn in (-1, 1):
        s1, t1, it = newton2(s + sgn*d/2, t + sgn*d/v)
        n, ns, nt, nss, nst, ntt = jets(NI, s1, t1)
        # near (s1,t1): nss/2 ds^2 + nt dt = 0 -> ds^2 = -2 nt/nss dt ; real on side where -2nt/nss dt>0
        c = (-2*nt/nss)
        res.append((s1.real.mid(), t1.real.mid(), c.real, abs(s1.imag)+abs(t1.imag), abs(n), abs(ns)))
    return res, r, s, t
if __name__ == '__main__':
    ks = list(range(3, 21)) + [25, 30, 40, 50]
    main(ks)
    print()
    prev = None
    for k in list(range(7, 21)) + [24, 28, 32, 40]:      # k=6 (only one branch point): see t19_k6.py
        try:
            res, r, s, t = branch(k)
        except Exception as e:
            print('k', k, 'failed', repr(e)); continue
        ctx.prec = 160+6*k
        thm, thk = that(k-1) - half, that(k) - half
        for i, (s1, t1, c, im, n, ns) in enumerate(res):
            inside = bool(thm < t1) and bool(t1 < thk)
            tb = ''
            if k in TAB:
                q = min(TAB[k], key=lambda x: abs(x[0]-float(t1)))
                tb = f" |dt_table|={abs(q[0]-float(t1)):.1e} |ds_table|={abs(q[1]-float(s1)):.1e}"
            print(f"k={k} #{i+1}: t*={t1.str(14, radius=False)} s*={s1.str(12, radius=False)} im={float(im):.0e} ds^2/dt={float(c):+.4f} in(that_{k-1},that_{k}):{inside}{tb}")
        gap = float(res[1][1]-res[0][1])
        print(f"      gap={gap:.4e}  gap*2^k={gap*2**k:.4f}  4 sqrt(r|tau|^3)={float(4*(r*abs(t+half)**3).sqrt()):.4e}  residue r*4^k={float(r*arb(4)**k):.4f}")
