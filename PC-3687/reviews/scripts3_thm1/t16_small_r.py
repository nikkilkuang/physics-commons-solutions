"""T16: the range r<rho_0=1/100 of (E3)/Remark 2.3 and 'large k' of Steps 3, 4: k=110, 150, 200.
   hat t_k, the two branch points between hat t_{k-1} and hat t_k, the zero pair in the middle of the pair (complex)."""
import sys, time
from flint import acb, arb, ctx
from nz import NI, jets, mid
import track
from t03_branch import branch, that, newton_s, F_derivs
half = arb(1)/2
for k in [int(x) for x in sys.argv[1:]] or [110, 150, 200]:
    T0 = time.time()
    res, r, s, t = branch(k)
    ctx.prec = 160 + 6*k
    (s1, t1, c1, *_), (s2, t2, c2, *_) = res
    a, b = that(k-1) - half, that(k) - half
    order = bool(a < t1) and bool(t1 < t2) and bool(t2 < b)
    tm = ((t1 + t2)/2).mid(); sm = ((s1 + s2)/2).mid(); d = (s2 - s1)/2
    z = track.newton(NI, acb(sm, abs(d)), acb(tm))[0]
    # hat s_k
    S = k + 1 - that(k); x = S - 2/S
    for _ in range(40):
        v = F_derivs(x, b); dx = v[0].real/v[1].real; x = (x - dx).mid()
        if abs(dx) < arb(2)**(-ctx.prec//2): break
    v = F_derivs(x, b)
    print(f"k={k}: |tau*|={float(abs(t1+half)):.8f} (<1/100: {bool(abs(t1+half) < arb('0.01'))}); order hat t_(k-1)<t1*<t2*<hat t_k: {order}; gap={float(t2-t1):.3e} (gap 2^k k={float((t2-t1)*arb(2)**k*k):.3f});"
          f" middle of the pair: s=sigma_k-ish {float(z.real):.6f} + {float(z.imag):.3e} i (complex: {bool(z.imag > 0)});"
          f" hat s_k-S={float(x-S):+.5f} (-2/S={float(-2/S):+.5f}), dF/ds={float(v[1].real):.5f}<0, s'={float((-v[2]/v[1]).real):.1f}>0  [{time.time()-T0:.1f}s]", flush=True)
