"""T15: (E3)(i) at a few complex t with 0<|tau|<=0.01: every zero of N_I(.,t) with 20<=|s|<=R is in |s+t-k|<1/8 for some integer k, one for
 each k (Newton from k-t), except possibly the zero f_+ ~ -1/tau (or its mirror image) if |1/tau|<R.  Count by argument principle on |s|=R and |s|=20.4."""
import cmath, math
from flint import acb, arb, ctx
from nz import NI, NA, NB, jets, mid
import track
ctx.prec = 170
def wind(t, R, n):
    f = lambda s: NI(acb(s.real, s.imag), acb(t.real, t.imag))
    pts = [cmath.rect(R, 2*math.pi*(i+0.37)/n) for i in range(n+1)]
    prev = f(pts[0]); tot = 0; bad = 0
    for p in pts[1:]:
        c = f(p); d = cmath.phase(complex(c/prev)); tot += d; bad += abs(d) > 1.6; prev = c
    return tot/(2*math.pi), bad
import sys
L = ((0.01, 0.7), (0.01, 2.6), (0.01, -2.0), (0.004, 1.5), (0.0095, 3.1))
for r, th in ([L[int(sys.argv[1])]] if len(sys.argv) > 1 else L):
    tau = cmath.rect(r, th); t = -0.5 + tau
    R = 120.0 + 0.5 - 0.5  # lattice points k-t ~ k+1/2: |s|=120 is in the middle between 119.5 and 120.5
    Ri = 20.0
    w1, b1 = wind(t, R, 2800); w0, b0 = wind(t, Ri, 400)
    T = acb(t.real, t.imag)
    mx = 0; cnt = 0
    for k in range(1, 121):
        s0 = k - t
        if not (Ri < abs(s0) < R): continue
        s = track.newton(NI, acb(s0.real, s0.imag), T)[0]
        d = abs(complex(s) - s0); mx = max(mx, d); cnt += 1
    s_inf = -1/tau
    extra = 'yes' if Ri < abs(s_inf - 1.5) < R else 'no'
    print(f"tau={r}*exp({th}i): zeros in 20<|s|<120: {w1-w0:.6f} (bad steps {b1+b0}); lattice zeros {cnt}, max |s-(k-t)|={mx:.2e};  -1/tau={s_inf:.2f} inside: {extra}", flush=True)
